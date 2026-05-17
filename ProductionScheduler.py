# =====================================================================
# FILE: ProductionScheduler.py
# Deterministic production scheduler for the uploaded college timetable
# =====================================================================

from collections import defaultdict
from dataclasses import dataclass
from model import Room, Teacher, Department, TBD_TIMESLOT, TBD_ROOM, TBD_TEACHER, is_fully_assigned

SPORTS_ROOM_ID = 999

PARALLEL_CODES = {"ISL", "ETH", "TQ", "MUS", "CRST"}
LAB_CODES = {"CHEM", "PHY", "BIO", "COMP"}


@dataclass
class SchedulerConfig:
    # Dynamic/data-driven scattering controls. Pass your DB/API values here
    # without changing solver code. Bigger penalty = stronger preference.
    scatter_adjacent_same_subject_penalty: int = 90000
    scatter_same_day_repeat_penalty: int = 300000
    scatter_week_distribution_penalty: int = 1000000
    scatter_week_repair_passes: int = 10
    scatter_recent_slot_window: int = 1
    max_same_subject_per_day: int = 1
    prefer_scatter_labs: bool = False  # keep False because labs must be back-to-back
    allow_dynamic_teachers: bool = False  # production default: do not create fake teachers


def norm(subject):
    return subject.code.upper().replace(".", "").strip() if subject else ""


def is_music_crst(subject):
    c = norm(subject)
    return c.startswith("MUS") or c.startswith("MU") or c.startswith("CRST") or c.startswith("CRS")


def is_sports(subject):
    return norm(subject).startswith("SPORT")


def is_hped(subject):
    return norm(subject).startswith("HPED")


def is_cb(subject):
    return norm(subject) == "CB" or "CHARACTER" in norm(subject)


def same_or_next(a, b, tolerance=5):
    if a.day != b.day:
        return False
    ae = a.end_time.hour * 60 + a.end_time.minute
    bs = b.start_time.hour * 60 + b.start_time.minute
    return 0 <= bs - ae <= tolerance


def time_key(ts):
    return (ts.day, ts.start_time, ts.end_time)


class ProductionScheduler:
    def __init__(self, sections, teachers, rooms, timeslots, config=None):
        self.sections = sections
        self.teachers = teachers
        self.rooms = rooms
        self.timeslots = timeslots
        self.config = config or SchedulerConfig()
        self.teacher_by_subject = defaultdict(list)
        for t in teachers:
            for s in t.subjects_taught:
                self.teacher_by_subject[s.id].append(t)

        self.sports_room = Room(SPORTS_ROOM_ID, "Sports", "Ground", 9999, False, False, [])
        self.normal_rooms = [r for r in rooms if not r.is_lab and not r.is_fixed]
        self.lab_rooms = [r for r in rooms if r.is_lab]
        self.fixed_rooms = defaultdict(list)
        for r in rooms:
            for s in r.fixed_for:
                self.fixed_rooms[norm(s)].append(r)

        self.teacher_load = defaultdict(int)
        self.teacher_daily = defaultdict(lambda: defaultdict(int))
        self.teacher_slots = defaultdict(set)
        self.teacher_day_slots = defaultdict(lambda: defaultdict(list))
        self.room_slots = set()
        self.section_slots = defaultdict(list)  # (group_key, slot_id) -> lectures
        self.parent_slots = defaultdict(list)   # (parent_section_id, slot_id) -> lectures; controls parent/subsection overlap
        self.subject_day_count = defaultdict(int)
        self.section_subject_teacher = {}
        self.section_subject_required = defaultdict(int)
        self.schedule = {}
        self.dynamic_teachers = []
        self._dynamic_counter = max((t.teacher_id for t in teachers), default=1000) + 1

        # Human-style compactness controls.  These only affect ordering of
        # otherwise feasible slots; hard constraints remain unchanged.
        self.section_total_required = defaultdict(int)
        self.section_friday_target = defaultdict(int)
        self._slot_position_cache = {}
        self.parent_day_slot_keys = defaultdict(set)
        self.parent_day_lecture_count = defaultdict(int)
        self.parent_friday_lecture_count = defaultdict(int)


    def add_dynamic_teacher(self, subject):
        # Use the department of the first qualified teacher as a sensible default.
        base = next((t for t in self.teachers if subject in t.subjects_taught), None)
        dept = base.department if base else Department(900, "DYN", "Dynamic")
        t = Teacher(self._dynamic_counter, f"DYNAMIC_{subject.code}_{self._dynamic_counter}", dept, 20, False)
        self._dynamic_counter += 1
        t.add_subject_taught(subject)
        self.dynamic_teachers.append(t)
        self.teachers.append(t)
        self.teacher_by_subject[subject.id].append(t)
        return t

    def max_load(self, teacher):
        return 12 if teacher.is_hod else 20

    def group_key(self, lec):
        g = lec.sub_section if lec.sub_section else lec.section
        return getattr(g, "section_id", getattr(g, "id", None))

    def parent_key(self, lec):
        return lec.section.section_id

    def is_parent_lesson(self, lec):
        return lec.sub_section is None

    def same_subsection(self, a, b):
        if a.sub_section is None or b.sub_section is None:
            return False
        return getattr(a.sub_section, "id", None) == getattr(b.sub_section, "id", None)

    def parent_subsection_ok(self, lec, ts, parallel_pack=None):
        """
        A parent-section lecture blocks the full section, including all subsections.
        Subsection lectures may run together only with sibling subsection lectures,
        never with a parent/common lecture and never two lectures for the same subsection.
        """
        key = (self.parent_key(lec), time_key(ts))
        existing = list(self.parent_slots[key])
        pack = list(parallel_pack or [])
        candidates = existing + [x for x in pack if x is not lec]

        if self.is_parent_lesson(lec):
            if not candidates:
                return True
            # Parent/full-section overlap is allowed only for declared parallel
            # subject pairs such as Islamiyat/Ethics or TQ/Music/CRST.
            return self.compatible_parallel_group(candidates + [lec])

        for other in candidates:
            # A subsection lecture cannot overlap a whole-section/common lecture
            # unless the whole-section lecture is part of the same explicit
            # parallel religion/music pack. Normal common courses must be alone.
            if self.is_parent_lesson(other):
                if not self.compatible_parallel_group(candidates + [lec]):
                    return False
            if self.same_subsection(lec, other):
                return False
        return True

    def compatible_parallel_group(self, lessons):
        codes = {norm(l.subject) for l in lessons}
        if codes <= {"ISL", "ETH"}:
            return True
        if all((c.startswith("TQ") or c.startswith("MU") or c.startswith("MUS") or c.startswith("CRST") or c.startswith("CRS")) for c in codes):
            return True
        return False

    def consecutive_teacher_ok(self, teacher, ts):
        # Teacher cannot teach 4 consecutive periods. We allow at most 3 in a row.
        day_slots = self.teacher_day_slots[teacher.teacher_id][ts.day]
        candidate = sorted(day_slots + [ts], key=lambda x: x.start_time)
        run = 1
        for i in range(len(candidate) - 1):
            if same_or_next(candidate[i], candidate[i + 1], 5):
                run += 1
                if run >= 4:
                    return False
            else:
                run = 1
        return True

    def rooms_for(self, lec):
        c = norm(lec.subject)
        students = lec.sub_section.student_count if lec.sub_section else lec.section.student_count
        if is_sports(lec.subject):
            return [self.sports_room]
        if lec.is_lab:
            selected = []
            for r in self.lab_rooms:
                fixed_codes = {norm(s) for s in r.fixed_for}
                if any(c.startswith(fc) or fc.startswith(c) for fc in fixed_codes) or not fixed_codes:
                    if r.capacity >= students:
                        selected.append(r)
            return selected or [r for r in self.lab_rooms if r.capacity >= students]
        if c.startswith("ETH"):
            return [r for r in self.fixed_rooms.get("ETH", []) if r.capacity >= students]
        if c.startswith("MUS") or c.startswith("MU"):
            return [r for k, rs in self.fixed_rooms.items() if k.startswith("MUS") or k.startswith("MU") for r in rs if r.capacity >= students]
        if c.startswith("CRST") or c.startswith("CRS"):
            return [r for k, rs in self.fixed_rooms.items() if k.startswith("CRST") or k.startswith("CRS") for r in rs if r.capacity >= students]
        return [r for r in self.normal_rooms if r.capacity >= students]

    def teacher_for(self, lec, ts=None):
        if is_cb(lec.subject) and lec.section.advisor and lec.subject in lec.section.advisor.subjects_taught:
            return lec.section.advisor
        key = (lec.section.section_id, lec.subject.id)
        existing = self.section_subject_teacher.get(key)
        if existing:
            # Keep one teacher per section-subject where possible, but do not
            # let a full or conflicting cached teacher block scheduling when
            # other qualified teachers are still underloaded.
            if self.teacher_load[existing.teacher_id] < self.max_load(existing):
                if ts is None or is_music_crst(lec.subject) or time_key(ts) not in self.teacher_slots[existing.teacher_id]:
                    return existing
        candidates = list(self.teacher_by_subject.get(lec.subject.id, []))
        if not candidates:
            return None
        def score(t):
            conflict = 1 if ts and ts.schedule_id in self.teacher_slots[t.teacher_id] and not is_music_crst(lec.subject) else 0
            overload = 1 if self.teacher_load[t.teacher_id] >= self.max_load(t) else 0
            min_target = 6 if t.is_hod else 18
            under = 0 if self.teacher_load[t.teacher_id] < min_target else 1
            return (overload, conflict, under, self.teacher_daily[t.teacher_id][ts.day] if ts else 0, self.teacher_load[t.teacher_id])
        required = max(1, self.section_subject_required.get(key, 1))
        for t in sorted(candidates, key=score):
            # Reserve enough weekly capacity for the whole section-subject so all
            # its lectures can keep one teacher.
            if self.teacher_load[t.teacher_id] + required <= self.max_load(t):
                self.section_subject_teacher[key] = t
                return t

        # All existing teachers lack enough free capacity for the whole subject
        # block. In production, do NOT create hundreds of fake teachers.
        # Pick the least-loaded real qualified teacher if they can take this one
        # lecture; otherwise return None and let the scheduler try another slot.
        for t in sorted(candidates, key=score):
            if self.teacher_load[t.teacher_id] < self.max_load(t):
                self.section_subject_teacher[key] = t
                return t

        if self.config.allow_dynamic_teachers:
            t = self.add_dynamic_teacher(lec.subject)
            self.section_subject_teacher[key] = t
            return t
        return None

    def can_place_one(self, lec, ts, room, teacher, parallel_pack=None):
        if teacher is None or room is None:
            return False
        if not is_music_crst(lec.subject):
            if time_key(ts) in self.teacher_slots[teacher.teacher_id]:
                return False
        if self.teacher_load[teacher.teacher_id] >= self.max_load(teacher):
            return False
        if self.teacher_daily[teacher.teacher_id][ts.day] >= 8:
            return False
        if not self.consecutive_teacher_ok(teacher, ts):
            return False
        if not is_sports(lec.subject) and not is_music_crst(lec.subject):
            if (time_key(ts), room.room_id) in self.room_slots:
                return False
        if not self.parent_subsection_ok(lec, ts, parallel_pack):
            return False
        gk = self.group_key(lec)
        existing = self.section_slots[(gk, time_key(ts))]
        if existing:
            pack = existing + ([lec] if not parallel_pack else list(parallel_pack))
            if not self.compatible_parallel_group(pack):
                return False
        # Weekly subject scattering: for theory lectures, prefer one lecture of
        # the same subject per day while another unused day exists. Labs are
        # exempt because a 2-period lab must be back-to-back on the same day.
        same_day_count = self.subject_day_count[(self.parent_key(lec), lec.subject.id, ts.day)]
        if not lec.is_lab and same_day_count >= self.config.max_same_subject_per_day:
            unused_days = {
                s.day for s in lec.section.shift_timeslots
                if self.subject_day_count[(self.parent_key(lec), lec.subject.id, s.day)] == 0
            }
            if unused_days:
                return False
        return True

    def place(self, lec, ts, room, teacher):
        lec.timeslot = ts
        lec.room = room
        lec.teacher = teacher
        self.schedule[lec] = lec
        self.teacher_load[teacher.teacher_id] += 1
        self.teacher_daily[teacher.teacher_id][ts.day] += 1
        self.teacher_slots[teacher.teacher_id].add(time_key(ts))
        self.teacher_day_slots[teacher.teacher_id][ts.day].append(ts)
        if room != TBD_ROOM and not is_sports(lec.subject) and not is_music_crst(lec.subject):
            self.room_slots.add((time_key(ts), room.room_id))
        self.section_slots[(self.group_key(lec), time_key(ts))].append(lec)
        pk = self.parent_key(lec)
        sk = time_key(ts)
        self.parent_slots[(pk, sk)].append(lec)
        self.parent_day_slot_keys[(pk, ts.day)].add(sk)
        self.parent_day_lecture_count[(pk, ts.day)] += 1
        if ts.day.name == "FRIDAY":
            self.parent_friday_lecture_count[pk] += 1
        self.subject_day_count[(pk, lec.subject.id, ts.day)] += 1

    def unplace(self, lec):
        if not is_fully_assigned(lec):
            return
        ts, room, teacher = lec.timeslot, lec.room, lec.teacher
        self.teacher_load[teacher.teacher_id] -= 1
        self.teacher_daily[teacher.teacher_id][ts.day] -= 1
        self.teacher_slots[teacher.teacher_id].discard(time_key(ts))
        if ts in self.teacher_day_slots[teacher.teacher_id][ts.day]:
            self.teacher_day_slots[teacher.teacher_id][ts.day].remove(ts)
        if room != TBD_ROOM and not is_sports(lec.subject) and not is_music_crst(lec.subject):
            self.room_slots.discard((time_key(ts), room.room_id))
        arr = self.section_slots[(self.group_key(lec), time_key(ts))]
        if lec in arr:
            arr.remove(lec)
        pk = self.parent_key(lec)
        sk = time_key(ts)
        parr = self.parent_slots[(pk, sk)]
        if lec in parr:
            parr.remove(lec)
        if not parr:
            self.parent_day_slot_keys[(pk, ts.day)].discard(sk)
        self.parent_day_lecture_count[(pk, ts.day)] -= 1
        if ts.day.name == "FRIDAY":
            self.parent_friday_lecture_count[pk] -= 1
        self.subject_day_count[(pk, lec.subject.id, ts.day)] -= 1
        lec.timeslot = lec.room = lec.teacher = None

    def _slot_position(self, section, ts):
        """Return the period position of a timeslot inside the section shift."""
        key = (section.section_id, ts.schedule_id)
        if key in self._slot_position_cache:
            return self._slot_position_cache[key]
        ordered = sorted(section.shift_timeslots, key=lambda x: (x.day.value, x.start_time))
        same_day = [x for x in ordered if x.day == ts.day]
        for i, slot in enumerate(same_day):
            if slot.schedule_id == ts.schedule_id:
                self._slot_position_cache[key] = i
                return i
        self._slot_position_cache[key] = 999
        return 999

    def _parent_slots_by_day(self, parent_id, day):
        return list(self.parent_day_slot_keys.get((parent_id, day), set()))

    def _projected_internal_gaps(self, section, parent_id, extra_ts=None):
        """
        Count only middle gaps inside a day's first and last occupied period.
        Empty periods at the start or end are allowed.
        Uses cached parent/day slot sets so full generation stays fast.
        """
        total = 0
        days = {slot.day for slot in section.shift_timeslots}
        if extra_ts is not None:
            days.add(extra_ts.day)
        for day in days:
            slot_keys = set(self.parent_day_slot_keys.get((parent_id, day), set()))
            if extra_ts is not None and extra_ts.day == day:
                slot_keys.add(time_key(extra_ts))
            if len(slot_keys) <= 1:
                continue
            positions = set()
            for candidate in section.shift_timeslots:
                if candidate.day == day and time_key(candidate) in slot_keys:
                    positions.add(self._slot_position(section, candidate))
            if not positions:
                continue
            first, last = min(positions), max(positions)
            total += sum(1 for pos in range(first, last + 1) if pos not in positions)
        return total

    def _friday_lecture_count(self, parent_id):
        return self.parent_friday_lecture_count.get(parent_id, 0)

    def _section_day_lecture_count(self, parent_id, day):
        return self.parent_day_lecture_count.get((parent_id, day), 0)

    def gap_score(self, parent_id, ts, section=None, pack_size=1):
        """
        Prefer human-style compact blocks and proper Friday use.
        This does not permit any hard-constraint violation; it only ranks valid slots.
        """
        if section is None:
            section = next((s for s in self.sections if s.section_id == parent_id), None)
        if section is None:
            return 0

        current_gaps = self._projected_internal_gaps(section, parent_id)
        projected_gaps = self._projected_internal_gaps(section, parent_id, ts)
        gap_delta = projected_gaps - current_gaps

        # Very strong: more than one internal gap in a whole week is almost forbidden.
        score = projected_gaps * 10000 + max(0, projected_gaps - 1) * 50000 + max(0, gap_delta) * 8000

        # Prefer adding adjacent slots to an existing day's block.
        existing = self._parent_slots_by_day(parent_id, ts.day)
        if existing:
            cur_pos = self._slot_position(section, ts)
            positions = []
            for sk in existing:
                for candidate in section.shift_timeslots:
                    if time_key(candidate) == sk:
                        positions.append(self._slot_position(section, candidate))
                        break
            if positions:
                if cur_pos == min(positions) - 1 or cur_pos == max(positions) + 1:
                    score -= 2500
                elif min(positions) <= cur_pos <= max(positions):
                    score += 12000
                else:
                    score += min(abs(cur_pos - p) for p in positions) * 300
        else:
            # Starting a new day is okay, but avoid using too many separate days before Friday target is met.
            score += 600

        # Friday utilization: keep 3-5 lectures on Friday where possible, like the sample formats.
        friday_target = self.section_friday_target.get(parent_id, 4)
        friday_count = self._friday_lecture_count(parent_id)
        if ts.day.name == "FRIDAY":
            if friday_count < friday_target:
                score -= 7000
            else:
                score += 1200 * max(0, friday_count + pack_size - friday_target)
        else:
            if friday_count < friday_target:
                score += 2500

        # Avoid overloading a single Mon-Thu day with too many lectures when Friday is still available.
        day_count = self._section_day_lecture_count(parent_id, ts.day)
        if ts.day.name != "FRIDAY" and day_count >= 6 and friday_count < friday_target:
            score += 5000

        # Stable tie-breaker keeps earlier slots within the chosen compact block.
        score += self._slot_position(section, ts) * 5 + ts.day.value
        return score

    # -----------------------------------------------------------------
    # DYNAMIC SUBJECT SCATTERING / ANTI-EXHAUSTION SOFT LOGIC
    # -----------------------------------------------------------------
    def _assigned_parent_lessons_on_day(self, parent_id, day):
        out = []
        for (pk, sk), items in self.parent_slots.items():
            if pk == parent_id and sk[0] == day:
                out.extend([x for x in items if is_fully_assigned(x)])
        return out

    def _same_subject_nearby_count(self, lec, ts):
        if lec.is_lab and not self.config.prefer_scatter_labs:
            return 0
        parent_id = self.parent_key(lec)
        candidate_pos = self._slot_position(lec.section, ts)
        count = 0
        for other in self._assigned_parent_lessons_on_day(parent_id, ts.day):
            if other is lec:
                continue
            if other.is_lab and not self.config.prefer_scatter_labs:
                continue
            if other.subject.id != lec.subject.id:
                continue
            other_pos = self._slot_position(lec.section, other.timeslot)
            if abs(other_pos - candidate_pos) <= self.config.scatter_recent_slot_window:
                count += 1
        return count

    def subject_scatter_score(self, lec, ts):
        if lec.is_lab and not self.config.prefer_scatter_labs:
            return 0
        parent_id = self.parent_key(lec)
        same_day_count = self.subject_day_count[(parent_id, lec.subject.id, ts.day)]
        nearby_count = self._same_subject_nearby_count(lec, ts)
        # Weekly spreading has first priority: use unused days before repeating
        # the same subject on a day. Squared same-day count makes the 2nd copy
        # expensive and the 3rd copy almost impossible unless no feasible day exists.
        return (
            nearby_count * self.config.scatter_adjacent_same_subject_penalty
            + (same_day_count ** 2) * self.config.scatter_week_distribution_penalty
            + same_day_count * self.config.scatter_same_day_repeat_penalty
        )

    def placement_score(self, lec, ts, pack_size=1):
        return self.subject_scatter_score(lec, ts) + self.gap_score(self.parent_key(lec), ts, lec.section, pack_size)

    def schedule_pack(self, lessons, preferred_pair=False):
        # Try each timeslot; pack may contain parallel lessons at same time.
        slots = lessons[0].section.shift_timeslots
        parent_id = lessons[0].section.section_id
        # Fast ordering: avoid calling expensive weekly gap projection for every
        # lecture/slot. Final compact_middle_gaps() still improves human style.
        slot_order = sorted(slots, key=lambda x: (
            sum(self.subject_scatter_score(l, x) for l in lessons),
            self._section_day_lecture_count(parent_id, x.day),
            x.day.value,
            x.start_time,
        ))
        for ts in slot_order:
            chosen = []
            ok = True
            for lec in lessons:
                teacher = self.teacher_for(lec, ts)
                placed = False
                rooms = self.rooms_for(lec)
                for room in sorted(rooms, key=lambda r: r.capacity):
                    if self.can_place_one(lec, ts, room, teacher, parallel_pack=lessons):
                        chosen.append((lec, ts, room, teacher))
                        # reserve temporarily to avoid two non-shared rooms in pack
                        self.place(lec, ts, room, teacher)
                        placed = True
                        break
                if not placed:
                    ok = False
                    break
            if ok:
                return True
            for lec, *_ in reversed(chosen):
                self.unplace(lec)

        return False

    def schedule_lab_pair(self, lab1, lab2):
        """Schedule a 2-period lab atomically in the same lab, same teacher, back-to-back."""
        slots = sorted(lab1.section.shift_timeslots, key=lambda x: (x.day.value, x.start_time))
        pairs = [(slots[i], slots[i + 1]) for i in range(len(slots) - 1) if same_or_next(slots[i], slots[i + 1], 5)]

        # Spread lab pairs across days where possible, but keep each pair consecutive.
        pairs = sorted(pairs, key=lambda p: (
            self.subject_day_count[(self.parent_key(lab1), lab1.subject.id, p[0].day)],
            self._section_day_lecture_count(self.parent_key(lab1), p[0].day),
            p[0].day.value,
            p[0].start_time,
        ))

        for ts1, ts2 in pairs:
            teacher = self.teacher_for(lab1, ts1)
            if teacher is None:
                continue
            for room in sorted(self.rooms_for(lab1), key=lambda r: r.capacity):
                if not self.can_place_one(lab1, ts1, room, teacher):
                    continue
                self.place(lab1, ts1, room, teacher)
                if self.can_place_one(lab2, ts2, room, teacher):
                    self.place(lab2, ts2, room, teacher)
                    return True
                self.unplace(lab1)

        # If the ONLY blocker is real lab-room availability, still schedule
        # the lab pair with a valid teacher and consecutive timeslots, using
        # TBD_ROOM for both periods.
        for ts1, ts2 in pairs:
            teacher = self.teacher_for(lab1, ts1)
            if teacher is None:
                continue
            if not self.can_place_without_real_room(lab1, ts1, teacher):
                continue
            self.place_without_real_room(lab1, ts1, teacher)
            if self.can_place_without_real_room(lab2, ts2, teacher):
                self.place_without_real_room(lab2, ts2, teacher)
                return True
            self.unplace(lab1)
        return False


    # -----------------------------------------------------------------
    # FINAL HUMAN-STYLE REPAIR PASSES
    # -----------------------------------------------------------------
    def _lesson_is_locked_pack(self, lec):
        """Do not move labs or atomic parallel lessons during compaction."""
        if lec is None or not is_fully_assigned(lec):
            return True
        if lec.is_lab:
            return True
        pk = self.parent_key(lec)
        sk = time_key(lec.timeslot)
        pack = [x for x in self.parent_slots.get((pk, sk), []) if x is not lec]
        if pack and self.compatible_parallel_group(pack + [lec]):
            return True
        return False

    def _empty_middle_slots_for_section_day(self, section, day):
        slots = [ts for ts in section.shift_timeslots if ts.day == day]
        slots = sorted(slots, key=lambda x: x.start_time)
        occupied = set()
        for (pk, sk), items in self.parent_slots.items():
            if pk == section.section_id and items and sk[0] == day:
                occupied.add(sk)
        if len(occupied) < 2:
            return []
        positions = {time_key(ts): i for i, ts in enumerate(slots)}
        used_positions = sorted(positions[k] for k in occupied if k in positions)
        if not used_positions:
            return []
        lo, hi = min(used_positions), max(used_positions)
        return [slots[i] for i in range(lo, hi + 1) if time_key(slots[i]) not in occupied]

    def _movable_later_lessons(self, section, day, gap_ts):
        gap_pos = self._slot_position(section, gap_ts)
        candidates = []
        for lec in list(self.schedule.values()):
            if not is_fully_assigned(lec):
                continue
            if lec.section != section or lec.timeslot.day != day:
                continue
            if self._lesson_is_locked_pack(lec):
                continue
            if self._slot_position(section, lec.timeslot) > gap_pos:
                candidates.append(lec)
        # Move the nearest later lesson first; this shifts a block left like a human editor.
        return sorted(candidates, key=lambda l: self._slot_position(section, l.timeslot))

    def _try_move_to_slot(self, lec, target_ts):
        old_ts, old_room, old_teacher = lec.timeslot, lec.room, lec.teacher
        old_subject_day = self.subject_day_count[(self.parent_key(lec), lec.subject.id, old_ts.day)]
        self.unplace(lec)
        # Prefer the same teacher to preserve section-subject consistency.
        teachers = [old_teacher]
        if old_teacher is None or old_teacher == TBD_TEACHER:
            teachers = [self.teacher_for(lec, target_ts)]
        # Prefer same room, then smallest valid room.
        rooms = []
        if old_room and old_room != TBD_ROOM and old_room in self.rooms_for(lec):
            rooms.append(old_room)
        for r in sorted(self.rooms_for(lec), key=lambda x: x.capacity):
            if r not in rooms:
                rooms.append(r)
        for teacher in teachers:
            for room in rooms:
                if self.can_place_one(lec, target_ts, room, teacher):
                    self.place(lec, target_ts, room, teacher)
                    return True
        # Restore exactly if move failed.
        self.place(lec, old_ts, old_room, old_teacher)
        return False

    def compact_middle_gaps(self, max_passes=6):
        """Reduce internal section gaps without touching hard constraint logic."""
        for _ in range(max_passes):
            changed = False
            for section in sorted(self.sections, key=lambda s: s.section_name):
                for day in sorted({ts.day for ts in section.shift_timeslots}, key=lambda d: d.value):
                    gaps = self._empty_middle_slots_for_section_day(section, day)
                    for gap_ts in gaps:
                        for lec in self._movable_later_lessons(section, day, gap_ts):
                            if self._try_move_to_slot(lec, gap_ts):
                                changed = True
                                break
            if not changed:
                break

    def _movable_subject_repeats(self):
        """Return normal lectures that are causing same-subject same-day repeats."""
        repeated = []
        for lec in list(self.schedule.values()):
            if not is_fully_assigned(lec):
                continue
            if self._lesson_is_locked_pack(lec):
                continue
            pk = self.parent_key(lec)
            key = (pk, lec.subject.id, lec.timeslot.day)
            if self.subject_day_count[key] > 1:
                repeated.append(lec)
        return sorted(
            repeated,
            key=lambda l: (
                -self.subject_day_count[(self.parent_key(l), l.subject.id, l.timeslot.day)],
                l.section.section_name,
                norm(l.subject),
                l.timeslot.day.value,
                l.timeslot.start_time,
            ),
        )

    def redistribute_subjects_across_week(self, max_passes=None):
        """
        Strong weekly scattering repair.
        It moves duplicate same-subject lectures away from the same day to unused
        days for that section-subject. It never moves labs/parallel packs and it
        never breaks teacher, room, section, capacity, or fixed-room constraints.
        """
        if max_passes is None:
            max_passes = self.config.scatter_week_repair_passes
        for _ in range(max_passes):
            changed = False
            for lec in self._movable_subject_repeats():
                old_day = lec.timeslot.day
                pk = self.parent_key(lec)
                # Keep at least one copy on the original day; move only extras.
                if self.subject_day_count[(pk, lec.subject.id, old_day)] <= 1:
                    continue

                candidate_days = []
                for ts in lec.section.shift_timeslots:
                    if ts.day == old_day:
                        continue
                    same_count = self.subject_day_count[(pk, lec.subject.id, ts.day)]
                    candidate_days.append((same_count, self._section_day_lecture_count(pk, ts.day), ts.day))
                days = []
                seen = set()
                for same_count, day_load, day in sorted(candidate_days, key=lambda x: (x[0], x[1], x[2].value)):
                    if day not in seen:
                        days.append(day); seen.add(day)

                old_ts = lec.timeslot
                best_slots = [
                    ts for day in days for ts in lec.section.shift_timeslots
                    if ts.day == day and self.subject_day_count[(pk, lec.subject.id, ts.day)] == 0
                ]
                if not best_slots:
                    # If every day already has the subject, still try the least-loaded day.
                    best_slots = [ts for day in days for ts in lec.section.shift_timeslots if ts.day == day]
                best_slots = sorted(best_slots, key=lambda ts: (self.placement_score(lec, ts, 1), ts.day.value, ts.start_time))

                for target_ts in best_slots:
                    if target_ts.day == old_day:
                        continue
                    if self._try_move_to_slot(lec, target_ts):
                        changed = True
                        break
                    # _try_move_to_slot restores on failure.
                if changed:
                    break
            if not changed:
                break

    def can_place_without_real_room(self, lec, ts, teacher, parallel_pack=None):
        """Used only when every real room is exhausted; keeps valid timeslot and teacher."""
        if teacher is None or teacher == TBD_TEACHER:
            return False
        if not is_music_crst(lec.subject) and time_key(ts) in self.teacher_slots[teacher.teacher_id]:
            return False
        if self.teacher_load[teacher.teacher_id] >= self.max_load(teacher):
            return False
        if self.teacher_daily[teacher.teacher_id][ts.day] >= 8:
            return False
        if not self.consecutive_teacher_ok(teacher, ts):
            return False
        if not self.parent_subsection_ok(lec, ts, parallel_pack):
            return False
        existing = self.section_slots[(self.group_key(lec), time_key(ts))]
        if existing:
            pack = existing + ([lec] if not parallel_pack else list(parallel_pack))
            if not self.compatible_parallel_group(pack):
                return False
        same_day_count = self.subject_day_count[(self.parent_key(lec), lec.subject.id, ts.day)]
        if not lec.is_lab:
            unused_days = [
                s.day for s in lec.section.shift_timeslots
                if self.subject_day_count[(self.parent_key(lec), lec.subject.id, s.day)] == 0
            ]

            if same_day_count >= 1 and unused_days:
                return False
        return True

    def place_without_real_room(self, lec, ts, teacher):
        lec.timeslot = ts
        lec.teacher = teacher
        lec.room = TBD_ROOM
        self.schedule[lec] = lec
        self.teacher_load[teacher.teacher_id] += 1
        self.teacher_daily[teacher.teacher_id][ts.day] += 1
        self.teacher_slots[teacher.teacher_id].add(time_key(ts))
        self.teacher_day_slots[teacher.teacher_id][ts.day].append(ts)
        self.section_slots[(self.group_key(lec), time_key(ts))].append(lec)
        pk = self.parent_key(lec)
        sk = time_key(ts)
        self.parent_slots[(pk, sk)].append(lec)
        self.parent_day_slot_keys[(pk, ts.day)].add(sk)
        self.parent_day_lecture_count[(pk, ts.day)] += 1
        if ts.day.name == "FRIDAY":
            self.parent_friday_lecture_count[pk] += 1
        self.subject_day_count[(pk, lec.subject.id, ts.day)] += 1

    def assign_unplaced_with_valid_slot_teacher(self, lectures):
        """
        Last resort: when rooms are exhausted, still allocate a valid timeslot
        and subject-qualified teacher. The exported unscheduled file then shows
        only Room as missing instead of Timeslot, Room, Teacher.
        """
        for lec in [l for l in lectures if not is_fully_assigned(l)]:
            # clear old TBD objects before trying partial placement
            if lec.timeslot == TBD_TIMESLOT:
                lec.timeslot = None
            if lec.teacher == TBD_TEACHER:
                lec.teacher = None
            if lec.room == TBD_ROOM:
                lec.room = None
            slots = sorted(lec.section.shift_timeslots, key=lambda ts: (self.placement_score(lec, ts, 1), ts.day.value, ts.start_time))
            placed = False
            dyn_teacher = None
            for ts in slots:
                primary = self.teacher_for(lec, ts)
                trial_teachers = []
                if primary is not None:
                    trial_teachers.append(primary)
                # Do not create fake teachers by default. Only use a dynamic
                # teacher when explicitly enabled in SchedulerConfig.
                if self.config.allow_dynamic_teachers:
                    if dyn_teacher is None:
                        dyn_teacher = self.add_dynamic_teacher(lec.subject)
                    trial_teachers.append(dyn_teacher)
                for teacher in trial_teachers:
                    if self.can_place_without_real_room(lec, ts, teacher):
                        self.section_subject_teacher[(lec.section.section_id, lec.subject.id)] = teacher
                        self.place_without_real_room(lec, ts, teacher)
                        placed = True
                        break
                if placed:
                    break
            if not placed:
                lec.mark_tbd("No feasible slot/teacher after hard constraints")
                self.schedule[lec] = lec

    def _day_load(self, lec, day):
        gk = self.group_key(lec)
        return sum(1 for (group, _slot), items in self.section_slots.items() if group == gk for l in items if l.timeslot.day == day)

    def _room_day_use(self, room, day):
        return sum(1 for lec in self.schedule.values() if is_fully_assigned(lec) and lec.room == room and lec.timeslot.day == day)

    def solve(self, lectures):
        print("  ProductionScheduler: preparing section demand...")
        by_section = defaultdict(list)
        self.section_subject_required.clear()
        self.section_total_required.clear()
        self.section_friday_target.clear()
        self.parent_day_slot_keys.clear()
        self.parent_day_lecture_count.clear()
        self.parent_friday_lecture_count.clear()
        for lec in lectures:
            by_section[lec.section].append(lec)
            self.section_subject_required[(lec.section.section_id, lec.subject.id)] += 1
            self.section_total_required[lec.section.section_id] += 1
            self.schedule[lec] = lec

        for sec in self.sections:
            total = self.section_total_required.get(sec.section_id, 0)
            # A practical target matching the attached sample: Friday normally
            # carries 3-5 lectures, depending on the section's total load.
            self.section_friday_target[sec.section_id] = min(5, max(3, round(total * 0.18))) if total else 0

        handled = set()

        print("  ProductionScheduler: scheduling labs as atomic pairs...")
        # Labs first as atomic pairs
        lab_groups = defaultdict(list)
        for lec in lectures:
            if lec.is_lab:
                lab_groups[(self.group_key(lec), lec.subject.id)].append(lec)
        lab_items = sorted(lab_groups.values(), key=lambda xs: (xs[0].section.section_name, norm(xs[0].subject)))
        for labs in lab_items:
            labs.sort(key=lambda l: l.index)
            for i in range(0, len(labs) - 1, 2):
                if self.schedule_lab_pair(labs[i], labs[i + 1]):
                    handled.update([labs[i], labs[i + 1]])

        print("  ProductionScheduler: scheduling parallel religion/music pairs...")
        # Strict atomic parallel pairs:
        #   Islamiyat - Ethics
        #   TQ - Music
        #   TQ - CRST
        # Each pair gets the same day/timeslot, but each lecture still receives
        # its own subject-qualified teacher and own allowed room.
        for sec, lecs in by_section.items():
            nonlabs = [l for l in lecs if not l.is_lab]
            isl = sorted([l for l in nonlabs if norm(l.subject).startswith("ISL")], key=lambda l: l.index)
            eth = sorted([l for l in nonlabs if norm(l.subject).startswith("ETH")], key=lambda l: l.index)
            tq = sorted([l for l in nonlabs if norm(l.subject).startswith("TQ")], key=lambda l: l.index)
            mus = sorted([l for l in nonlabs if norm(l.subject).startswith("MU") or norm(l.subject).startswith("MUS")], key=lambda l: l.index)
            crst = sorted([l for l in nonlabs if norm(l.subject).startswith("CRST") or norm(l.subject).startswith("CRS")], key=lambda l: l.index)

            for a, b in zip(isl, eth):
                if self.schedule_pack([a, b], preferred_pair=True):
                    handled.update([a, b])

            tq_used = set()
            for a, b in zip(tq, mus):
                if self.schedule_pack([a, b], preferred_pair=True):
                    handled.update([a, b]); tq_used.add(a)
            remaining_tq = [x for x in tq if x not in tq_used and x not in handled]
            for a, b in zip(remaining_tq, crst):
                if self.schedule_pack([a, b], preferred_pair=True):
                    handled.update([a, b]); tq_used.add(a)

        print("  ProductionScheduler: scheduling subsection elective blocks...")
        # Subsection elective blocks: sibling subsections of the same parent are
        # scheduled in parallel where possible. Whole-section/common lectures use
        # the parent section and therefore cannot overlap these subsection blocks.
        for sec in self.sections:
            if not sec.sub_sections:
                continue
            sub_lecs = [l for l in lectures if l.section == sec and l.sub_section is not None and not l.is_lab and not is_fully_assigned(l)]
            by_round = defaultdict(list)
            for l in sub_lecs:
                # index groups weekly rounds; subject id in key avoids merging duplicate copies wrongly
                by_round[l.index].append(l)
            for _, pack in sorted(by_round.items()):
                # at most one lecture per subsection in a parallel block
                chosen, seen_ss = [], set()
                for l in sorted(pack, key=lambda x: (x.sub_section.id, norm(x.subject))):
                    if l.sub_section.id not in seen_ss:
                        chosen.append(l); seen_ss.add(l.sub_section.id)
                if len(chosen) >= 2 and self.schedule_pack(chosen):
                    handled.update(chosen)

        print("  ProductionScheduler: scheduling remaining normal lectures...")
        # Remaining normal lectures, most constrained first
        remaining = [l for l in lectures if l not in handled and not l.is_lab and not is_fully_assigned(l)]
        def priority(l):
            c = norm(l.subject)
            return (0 if is_cb(l.subject) else 1, len(self.rooms_for(l)), len(self.teacher_by_subject.get(l.subject.id, [])), l.section.section_name, c)
        for lec in sorted(remaining, key=priority):
            self.schedule_pack([lec])

        print("  ProductionScheduler: compacting gaps and redistributing subjects...")
        # First remove middle gaps, then repair weekly subject distribution again.
        # This prevents compaction from pulling English/Urdu/Math back onto the
        # same day when another valid day exists.
        self.compact_middle_gaps(max_passes=8)
        self.redistribute_subjects_across_week()

        print("  ProductionScheduler: assigning remaining valid teacher/timeslot with TBD_ROOM...")
        # If a valid teacher and timeslot exists but every real room is blocked,
        # keep the lecture scheduled and mark only the room as TBD.
        self.assign_unplaced_with_valid_slot_teacher(lectures)

        print("  ProductionScheduler: finalizing true TBDs...")
        # Only lectures without a valid teacher or timeslot stay truly unscheduled.
        for lec in lectures:
            if not is_fully_assigned(lec):
                lec.mark_tbd("No feasible slot/teacher after hard constraints")
                self.schedule[lec] = lec
        return self.schedule
