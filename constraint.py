# =====================================================================
# FILE: constraint.py (FIXED - Syntax error fixed at line 570)
# =====================================================================

from collections import defaultdict
from model import SubSection, Section, Timeslot, TBD_TIMESLOT, TBD_ROOM, TBD_TEACHER, is_tbd_assignment, is_fully_assigned
from lesson import Lesson

# Constants
SPORTS_ROOM_ID = 999
MUSIC_ROOM_IDS = {30, 31}
CRST_ROOM_IDS = {30, 31}

# Subject code normalization mappings
ISLAMIYAT_CODES = {'ISL', 'ISLAMIYAT', 'ISLAMIC'}
ETHICS_CODES = {'ETH', 'ETHICS', 'ET', 'ETHIC'}
TQ_CODES = {'TQ', 'TRANSLATION OF QURAN', 'QURAN'}
MUSIC_CODES = {'MU', 'MUSIC', 'MUSICAL'}
CRST_CODES = {'CRST', 'CHRISTIAN', 'CHRISTIAN STUDIES', 'CRS'}
CORE_SUBJECTS = {'ENG', 'ENGLISH', 'MATH', 'MATHEMATICS', 'PHY', 'PHYSICS'}
SPORTS_CODES = {'SPORTS', 'SPORT', 'PHYSICAL EDUCATION'}
HPED_CODES = {'HPED', 'HPE', 'PHYSICAL EDUCATION'}
CB_CODES = {'CB', 'CHARACTER BUILDING'}


def normalize_subject_code(code: str) -> str:
    """Normalize subject code for consistent comparison"""
    return code.upper().strip()


def is_subject_in_codes(subject, code_set):
    """Check if subject code matches any in the set"""
    if subject is None:
        return False
    code = normalize_subject_code(subject.code)
    for c in code_set:
        if c in code or code in c:
            return True
    return False


class ConstraintChecker:
    def __init__(self, lessons):
        self.lessons = lessons
        self.violations = {"hard_violations": [], "soft_penalties": []}
        self.subject_combinations = []
        self.common_parent_courses = set()

    def reset(self):
        self.violations = {"hard_violations": [], "soft_penalties": []}

    def is_consistent(self, lesson):
        if lesson is None:
            return False
        return is_fully_assigned(lesson)

    def set_common_parent_courses(self, course_ids):
        self.common_parent_courses = set(course_ids)

    def evaluate_constraints(self):
        self.violations["hard_violations"] = []
        self.violations["soft_penalties"] = []

        self.violations["hard_violations"] += self.room_conflict()
        self.violations["hard_violations"] += self.teacher_conflict()
        self.violations["hard_violations"] += self.section_conflict()
        self.violations["hard_violations"] += self.room_type_mismatch()
        self.violations["hard_violations"] += self.teacher_not_qualified()
        self.violations["hard_violations"] += self.room_capacity_violation()
        self.violations["hard_violations"] += self.lab_not_consecutive()
        self.violations["hard_violations"] += self.fixed_room_violation()
        self.violations["hard_violations"] += self.subsection_room_conflict()
        self.violations["hard_violations"] += self.advisor_teaching_cb_violation()
        self.violations["hard_violations"] += self.parallel_subject_mismatch()
        self.violations["hard_violations"] += self.teacher_workload_violation()
        self.violations["hard_violations"] += self.teacher_daily_load_violation()
        self.violations["hard_violations"] += self.unassigned_lesson_penalty()
        self.violations["hard_violations"] += self.islamiyat_ethics_parallel()
        self.violations["hard_violations"] += self.quran_music_christian_parallel()
        self.violations["hard_violations"] += self.no_consecutive_4_lectures()
        self.violations["hard_violations"] += self.single_teacher_per_subject_per_section()
        self.violations["hard_violations"] += self.subject_max_daily_lectures()
        self.violations["hard_violations"] += self.subject_no_consecutive_3()

        self.violations["soft_penalties"] += self.minimize_gaps()
        self.violations["soft_penalties"] += self.distribute_lectures_across_week()
        self.violations["soft_penalties"] += self.balanced_weekly_distribution()
        self.violations["soft_penalties"] += self.avoid_same_day_core_overload()

        return self.violations

    def _is_tbd(self, lesson):
        """Standardized TBD check"""
        return is_tbd_assignment(lesson)

    def _is_sports(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return is_subject_in_codes(lesson.subject, SPORTS_CODES)

    def _is_hped(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return is_subject_in_codes(lesson.subject, HPED_CODES)

    def _is_music_or_crst_room(self, room):
        if room is None:
            return False
        return room.room_id in MUSIC_ROOM_IDS or room.room_id in CRST_ROOM_IDS

    def _is_ethics_room(self, room):
        if room is None:
            return False
        if room.is_fixed and room.fixed_for:
            for subject in room.fixed_for:
                if is_subject_in_codes(subject, ETHICS_CODES):
                    return True
        return False

    def _is_music_crst_subject(self, lesson):
        """Check if subject is Music or CRST - these teachers can be in multiple places"""
        if lesson is None or lesson.subject is None:
            return False
        return (is_subject_in_codes(lesson.subject, MUSIC_CODES) or 
                is_subject_in_codes(lesson.subject, CRST_CODES))

    def _is_islamiyat(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return is_subject_in_codes(lesson.subject, ISLAMIYAT_CODES)

    def _is_ethics(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return is_subject_in_codes(lesson.subject, ETHICS_CODES)

    def _is_tq(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return is_subject_in_codes(lesson.subject, TQ_CODES)

    def _is_music(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return is_subject_in_codes(lesson.subject, MUSIC_CODES)

    def _is_crst(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return is_subject_in_codes(lesson.subject, CRST_CODES)

    def _is_valid_parallel_pair(self, a, b):
        """Check if two lectures form a valid parallel pair - EXACT matching"""
        if a is None or b is None:
            return False
        
        # Islamiyat + Ethics
        if (self._is_islamiyat(a) and self._is_ethics(b)) or \
           (self._is_islamiyat(b) and self._is_ethics(a)):
            return True
        
        # TQ + Music
        if (self._is_tq(a) and self._is_music(b)) or \
           (self._is_tq(b) and self._is_music(a)):
            return True
        
        # TQ + CRST
        if (self._is_tq(a) and self._is_crst(b)) or \
           (self._is_tq(b) and self._is_crst(a)):
            return True

        # Music + CRST may share the same fixed hall when TQ/Music/CRST are run as one parallel block
        if (self._is_music(a) and self._is_crst(b)) or \
           (self._is_music(b) and self._is_crst(a)):
            return True
        
        return False

    def _is_common_parent_course(self, lesson):
        if lesson is None or lesson.subject is None:
            return False
        return lesson.subject.id in self.common_parent_courses

    # =====================================================================
    # HARD CONSTRAINTS
    # =====================================================================

    def room_conflict(self):
        """Check for room double-booking - Music/CRST rooms allow sharing"""
        seen = {}
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot is None or l.room is None:
                continue
            
            if self._is_sports(l) and not self._is_hped(l):
                continue
            
            if l.room == TBD_ROOM:
                continue
            
            # Music and CRST rooms are shared assembly halls - NO conflict
            if self._is_music_or_crst_room(l.room):
                continue
            
            key = (l.timeslot.schedule_id, l.room.room_id)
            if key in seen:
                violations.append(("ROOM_CONFLICT", l.id, seen[key].id,
                                   f"Room {l.room.display_name} double-booked at {l.timeslot.day} {l.timeslot.start_time}"))
            else:
                seen[key] = l
        return violations

    def teacher_conflict(self):
        """Check for teacher double-booking - Music/CRST teachers exempt"""
        seen = {}
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot is None or l.teacher is None:
                continue
            if l.teacher == TBD_TEACHER:
                continue
            
            # Music/CRST teachers can teach multiple sections simultaneously - SKIP CHECK
            if self._is_music_crst_subject(l):
                continue
            
            key = (l.timeslot.schedule_id, l.teacher.teacher_id)
            if key in seen:
                violations.append(("TEACHER_CONFLICT", l.id, seen[key].id,
                                   f"Teacher {l.teacher.teacher_name} double-booked at {l.timeslot.day} {l.timeslot.start_time}"))
            else:
                seen[key] = l
        return violations

    def section_conflict(self):
        """Check for section double-booking with parent/subsection rules"""
        violations = []
        for i in range(len(self.lessons)):
            for j in range(i + 1, len(self.lessons)):
                a, b = self.lessons[i], self.lessons[j]
                
                if self._is_tbd(a) or self._is_tbd(b):
                    continue
                    
                if a.timeslot is None or b.timeslot is None:
                    continue
                if a.timeslot.schedule_id != b.timeslot.schedule_id:
                    continue
                    
                ga = a.sub_section if a.sub_section else a.section
                gb = b.sub_section if b.sub_section else b.section
                
                # Same group
                if ga == gb:
                    # ONLY valid parallel overlaps are allowed
                    if self._is_valid_parallel_pair(a, b):
                        continue
                    name = ga.section_name if hasattr(ga, 'section_name') else (ga.name if hasattr(ga, 'name') else str(ga))
                    violations.append(("SECTION_CONFLICT", a.id, b.id,
                                       f"{name} has two lectures at same time"))
                
                # SubSection vs Parent Section
                elif isinstance(ga, SubSection) and isinstance(gb, Section) and ga.parent_section == gb:
                    a_is_common = self._is_common_parent_course(a)
                    b_is_common = self._is_common_parent_course(b)
                    
                    if a_is_common and b_is_common:
                        # Same course - must have same teacher AND same room
                        if a.teacher != b.teacher or a.room != b.room:
                            violations.append(("SECTION_CONFLICT", a.id, b.id, 
                                               f"Common parent course {a.subject.code} must have same teacher/room in parent and subsection"))
                        continue
                    
                    # Different courses - must have different teacher AND different room
                    if a.teacher == b.teacher or a.room == b.room:
                        violations.append(("SECTION_CONFLICT", a.id, b.id, 
                                           f"SubSection {ga.name} conflicts with parent {gb.section_name}"))
                        
                elif isinstance(gb, SubSection) and isinstance(ga, Section) and gb.parent_section == ga:
                    a_is_common = self._is_common_parent_course(a)
                    b_is_common = self._is_common_parent_course(b)
                    
                    if a_is_common and b_is_common:
                        if a.teacher != b.teacher or a.room != b.room:
                            violations.append(("SECTION_CONFLICT", a.id, b.id,
                                               f"Common parent course {a.subject.code} must have same teacher/room"))
                        continue
                    
                    if a.teacher == b.teacher or a.room == b.room:
                        violations.append(("SECTION_CONFLICT", a.id, b.id,
                                           f"SubSection {gb.name} conflicts with parent {ga.section_name}"))
        return violations

    def room_type_mismatch(self):
        """Check if lab subjects are in lab rooms"""
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.room is None or l.room == TBD_ROOM:
                continue
            if l.room.is_lab != l.is_lab:
                violations.append(("ROOM_TYPE_MISMATCH", l.id,
                                 f"is_lab={l.is_lab} but room.is_lab={l.room.is_lab} [{l.subject.code}]"))
        return violations

    def teacher_not_qualified(self):
        """Check if teacher is qualified for subject"""
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.teacher and l.teacher != TBD_TEACHER and l.get_subject() not in l.teacher.subjects_taught:
                violations.append(("NOT_QUALIFIED", l.id,
                                 f"Teacher {l.teacher.teacher_name} not qualified for {l.subject.name}"))
        return violations

    def room_capacity_violation(self):
        """Check if room capacity is sufficient"""
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.room is None or l.room == TBD_ROOM:
                continue
            if self._is_music_or_crst_room(l.room):
                continue
            students = l.sub_section.student_count if l.sub_section else l.section.student_count
            try:
                if students > int(l.room.capacity):
                    violations.append(("CAPACITY_EXCEEDED", l.id,
                                     f"students={students} > capacity={l.room.capacity}"))
            except Exception:
                pass
        return violations

    def lab_not_consecutive(self):
        """Check if lab sessions are back-to-back, allowing normal passing-time gaps."""
        violations = []
        lab_groups = defaultdict(list)
        
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.is_lab and l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                group_key = group.section_id if hasattr(group, 'section_id') else group.id
                lab_groups[(group_key, l.subject.id)].append(l)
        
        for key, labs in lab_groups.items():
            if len(labs) != 2:
                continue
            labs.sort(key=lambda x: (x.timeslot.day.value, x.timeslot.start_time))
            if not self.are_consecutive_with_tolerance(labs[0].timeslot, labs[1].timeslot, tolerance=5):
                violations.append(("LAB_NOT_CONSECUTIVE", labs[0].id, labs[1].id,
                                   f"{labs[0].subject.code} lab sessions not back-to-back"))
        return violations

    def fixed_room_violation(self):
        """Check if fixed rooms are used for correct subjects"""
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.room and l.room.is_fixed and l.room.fixed_for:
                if l.room == TBD_ROOM:
                    continue
                is_valid = False
                for fixed_subject in l.room.fixed_for:
                    if l.get_subject().id == fixed_subject.id:
                        is_valid = True
                        break
                if not is_valid:
                    violations.append(("FIXED_ROOM_VIOLATION", l.id))
        return violations

    def subsection_room_conflict(self):
        """Check if two subsections share a room at same time with different subjects"""
        violations = []
        subs = [l for l in self.lessons if l.sub_section and l.timeslot and l.room]
        for i in range(len(subs)):
            for j in range(i + 1, len(subs)):
                a, b = subs[i], subs[j]
                
                if self._is_tbd(a) or self._is_tbd(b):
                    continue
                    
                if a.section != b.section:
                    continue
                if a.sub_section == b.sub_section:
                    continue
                if a.timeslot.schedule_id == b.timeslot.schedule_id:
                    if a.subject.id == b.subject.id:
                        if a.teacher != b.teacher:
                            violations.append(("SUBSECTION_TEACHER_MISMATCH", a.id, b.id,
                                               f"Same subject {a.subject.code} in subsections must have same teacher"))
                        continue
                    if a.room == b.room:
                        violations.append(("SUBSECTION_ROOM_CONFLICT", a.id, b.id,
                                           f"Different subjects {a.subject.code}/{b.subject.code} in subsections share room at same time"))
        return violations

    def advisor_teaching_cb_violation(self):
        """Check if CB is taught by section advisor - HARD constraint now"""
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if is_subject_in_codes(l.subject, CB_CODES) and l.section.advisor and l.teacher and l.teacher != TBD_TEACHER:
                if l.teacher != l.section.advisor:
                    violations.append(("CB_NOT_ADVISOR", l.id,
                                     f"CB must be taught by section advisor {l.section.advisor.teacher_name}"))
        return violations

    def parallel_subject_mismatch(self):
        """Check if configured parallel subjects are scheduled together by lecture index.

        The data has unequal counts for some combinations (for example TQ=2,
        Music=1, CRST=1). Therefore only the matching pairs up to min(counts)
        are required to be parallel; extra TQ lectures are scheduled normally.
        """
        violations = []
        parallel_map = defaultdict(lambda: defaultdict(list))

        for lesson in self.lessons:
            if self._is_tbd(lesson) or lesson.timeslot is None:
                continue
            group = lesson.sub_section if lesson.sub_section else lesson.section
            group_key = group.section_id if hasattr(group, 'section_id') else group.id

            for sc in lesson.get_subject_combinations():
                if lesson.subject.id in (sc.subject1.id, sc.subject2.id):
                    pair_key = (group_key, tuple(sorted([sc.subject1.id, sc.subject2.id])))
                    parallel_map[pair_key][lesson.subject.id].append(lesson)

        for (group_key, subj_pair), subject_lessons in parallel_map.items():
            subj1_id, subj2_id = subj_pair
            all_pair_lessons = subject_lessons.get(subj1_id, []) + subject_lessons.get(subj2_id, [])
            if not all_pair_lessons:
                continue
            s1_sample = subject_lessons.get(subj1_id, [None])[0]
            s2_sample = subject_lessons.get(subj2_id, [None])[0]

            # TQ/Music and TQ/CRST are not index-zip constraints because TQ has
            # two weekly lectures while Music and CRST usually have one each.
            # Correct rule: every Music/CRST lecture must share a timeslot with
            # some TQ lecture in the same group, and one TQ may pair with Music
            # while the other TQ pairs with CRST.
            if (s1_sample and s2_sample) and (
                (self._is_tq(s1_sample) and (self._is_music(s2_sample) or self._is_crst(s2_sample))) or
                (self._is_tq(s2_sample) and (self._is_music(s1_sample) or self._is_crst(s1_sample)))
            ):
                tqs = [l for l in all_pair_lessons if self._is_tq(l)]
                others = [l for l in all_pair_lessons if self._is_music(l) or self._is_crst(l)]
                for other in others:
                    if not any(tq.timeslot.schedule_id == other.timeslot.schedule_id for tq in tqs):
                        violations.append(("PARALLEL_SUBJECT_MISMATCH", other.id,
                                           f"{other.subject.code} must be parallel with a TQ lecture"))
                continue

            lessons1 = sorted(subject_lessons.get(subj1_id, []), key=lambda l: l.index)
            lessons2 = sorted(subject_lessons.get(subj2_id, []), key=lambda l: l.index)

            for l1, l2 in zip(lessons1, lessons2):
                if l1.timeslot.schedule_id != l2.timeslot.schedule_id:
                    violations.append(("PARALLEL_SUBJECT_MISMATCH", l1.id, l2.id,
                                     f"{l1.subject.code} and {l2.subject.code} must be parallel"))

        return violations

    def teacher_workload_violation(self):
        """Check teacher weekly workload limits - Regular=20, HOD=12"""
        workload = defaultdict(int)
        limits = {}
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.teacher and l.teacher != TBD_TEACHER:
                workload[l.teacher] += 1
                limits[l.teacher] = 12 if l.teacher.is_hod else 20
        return [("WORKLOAD_OVER_LIMIT", t.teacher_id, count, limits[t], "HoD" if t.is_hod else "Regular")
                for t, count in workload.items() if count > limits[t]]

    def teacher_daily_load_violation(self):
        """Check teacher daily load - HARD violation if >8"""
        daily = defaultdict(lambda: defaultdict(int))
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.teacher and l.teacher != TBD_TEACHER and l.timeslot:
                daily[l.teacher.teacher_id][l.timeslot.day] += 1
        violations = []
        for tid, days in daily.items():
            for day, count in days.items():
                if count > 8:
                    violations.append(("TEACHER_DAILY_OVERLOAD", tid, day.name, count, 8))
        return violations

    def single_teacher_per_subject_per_section(self):
        """Check that each subject in a section has one teacher"""
        violations = []
        teacher_per_subject = defaultdict(dict)
        
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.teacher and l.teacher != TBD_TEACHER and l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                group_key = group.section_id if hasattr(group, 'section_id') else group.id
                key = (group_key, l.subject.id)
                
                if key in teacher_per_subject:
                    if teacher_per_subject[key] != l.teacher.teacher_id:
                        group_name = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
                        violations.append(("MULTIPLE_TEACHERS_SAME_SUBJECT", l.id,
                                          f"Section {group_name}, Subject {l.subject.code} has multiple teachers"))
                else:
                    teacher_per_subject[key] = l.teacher.teacher_id
        
        return violations

    def subject_max_daily_lectures(self):
        """Check max 2 lectures per subject per day"""
        violations = []
        daily_count = defaultdict(int)
        
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                group_key = group.section_id if hasattr(group, 'section_id') else group.id
                
                key = (group_key, l.subject.id, l.timeslot.day)
                daily_count[key] += 1
        
        for (group_key, subj_id, day), count in daily_count.items():
            if count > 2:
                violations.append(("SUBJECT_DAILY_OVERLOAD", 
                                  f"Subject {subj_id} has {count} lectures on {day} (>2)"))
        
        return violations

    def subject_no_consecutive_3(self):
        """Check no 3 consecutive lectures of same subject"""
        violations = []
        
        grouped = defaultdict(list)
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                group_key = (group.section_id if hasattr(group, 'section_id') else group.id, 
                            l.subject.id, l.timeslot.day)
                grouped[group_key].append(l)
        
        for group_key, lectures in grouped.items():
            lectures.sort(key=lambda x: x.timeslot.start_time)
            
            for i in range(len(lectures) - 2):
                if self.are_consecutive_exact(lectures[i].timeslot, lectures[i+1].timeslot) and \
                   self.are_consecutive_exact(lectures[i+1].timeslot, lectures[i+2].timeslot):
                    subject_name = lectures[0].subject.code if lectures[0].subject else str(group_key[1])
                    violations.append(("SUBJECT_3_CONSECUTIVE", 
                                      f"Subject {subject_name} has 3 consecutive slots"))
                    break
        
        return violations

    def unassigned_lesson_penalty(self):
        """Check for unassigned lectures - FIXED precedence bug"""
        violations = []
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            # Check if any of timeslot, room, or teacher is None
            if (l.timeslot is None or l.room is None or l.teacher is None):
                violations.append(("UNASSIGNED", l.id))
        return violations

    def no_consecutive_4_lectures(self):
        """Check no 4 consecutive lectures for a teacher"""
        violations = []
        teacher_slots = defaultdict(lambda: defaultdict(list))
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.teacher and l.teacher != TBD_TEACHER and l.timeslot:
                teacher_slots[l.teacher.teacher_id][l.timeslot.day].append(l.timeslot)
        for tid, days in teacher_slots.items():
            for day, slots in days.items():
                slots.sort(key=lambda s: s.start_time)
                run = 1
                for i in range(1, len(slots)):
                    if self.are_consecutive_exact(slots[i - 1], slots[i]):
                        run += 1
                        if run >= 4:
                            violations.append(("CONSECUTIVE_4_LECTURES", tid,
                                               f"{day.name}: {run} consecutive slots"))
                            break
                    else:
                        run = 1
        return violations

    def balanced_weekly_distribution(self):
        """Soft: balance weekly distribution"""
        penalties = []
        subject_day_dist = defaultdict(lambda: defaultdict(set))
        subject_total = defaultdict(int)
        
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                group_key = (group.section_id if hasattr(group, 'section_id') else group.id, l.subject.id)
                subject_day_dist[group_key][l.timeslot.day].add(l.id)
                subject_total[group_key] += 1
        
        for (group_key, subj_id), days in subject_day_dist.items():
            total = subject_total[group_key]
            num_days = len(days)
            if total >= 3 and num_days <= 2:
                penalties.append(("BALANCED_WEEKLY_VIOLATION", 
                                 f"Subject {subj_id}: {total} lectures on only {num_days} days"))
        
        return penalties

    def avoid_same_day_core_overload(self):
        """Soft: avoid more than two core-subject lectures in one group/day."""
        penalties = []
        daily_core = defaultdict(list)
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot and is_subject_in_codes(l.subject, CORE_SUBJECTS):
                group = l.sub_section if l.sub_section else l.section
                key = (group, l.timeslot.day)
                daily_core[key].append(l)
        for (group, day), items in daily_core.items():
            if len(items) > 2:
                gn = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
                penalties.append(("CORE_SUBJECT_DAILY_OVERLOAD", gn, day.name, len(items)))
        return penalties

    def minimize_gaps(self):
        """
        Soft gap rule:
        - Free time at the start or end of the day is not a gap.
        - Middle gaps are discouraged.
        - One middle gap of up to one normal timeslot is allowed per group/week
          when no fully compact placement exists.
        """
        penalties = []
        section_lectures = defaultdict(list)
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                section_lectures[group].append(l)

        for group, lectures in section_lectures.items():
            weekly_middle_gaps = []
            by_day = defaultdict(list)
            for l in lectures:
                by_day[l.timeslot.day].append(l)

            for day, day_lectures in by_day.items():
                day_lectures.sort(key=lambda x: x.timeslot.start_time)
                for i in range(len(day_lectures) - 1):
                    cur, nxt = day_lectures[i], day_lectures[i + 1]
                    cur_end = cur.timeslot.end_time.hour * 60 + cur.timeslot.end_time.minute
                    nxt_start = nxt.timeslot.start_time.hour * 60 + nxt.timeslot.start_time.minute
                    gap = nxt_start - cur_end
                    if gap > 5:
                        weekly_middle_gaps.append((day, gap))

            allowed_one_slot_gap_used = False
            gn = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
            for day, gap in weekly_middle_gaps:
                if gap <= 60 and not allowed_one_slot_gap_used:
                    allowed_one_slot_gap_used = True
                    continue
                penalties.append(("MIDDLE_GAP", gn, day.name, f"{gap} min gap"))

        return penalties

    def distribute_lectures_across_week(self):
        """Soft: distribute lectures across week"""
        penalties = []
        sec_days = defaultdict(set)
        sec_total = defaultdict(int)
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                sec_days[group].add(l.timeslot.day)
                sec_total[group] += 1
        for group, days in sec_days.items():
            total = sec_total[group]
            if total > 5 and len(days) <= 2:
                gn = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
                penalties.append(("LECTURES_CONCENTRATED", gn,
                                  f"{total} lectures on only {len(days)} days"))
        return penalties

    def islamiyat_ethics_parallel(self):
        """Check Islamiyat/Ethics parallel constraint"""
        violations = []
        
        section_lectures = defaultdict(list)
        for l in self.lessons:
            if self._is_tbd(l):
                continue
            if l.timeslot:
                group = l.sub_section if l.sub_section else l.section
                section_lectures[group].append(l)
        
        for group, lectures in section_lectures.items():
            islamiyat = []
            ethics = []
            
            for l in lectures:
                if self._is_islamiyat(l):
                    islamiyat.append(l)
                elif self._is_ethics(l):
                    ethics.append(l)
            
            for i in range(min(len(islamiyat), len(ethics))):
                isl = islamiyat[i]
                eth = ethics[i]
                
                if isl.timeslot and eth.timeslot:
                    if isl.timeslot.schedule_id != eth.timeslot.schedule_id:
                        gn = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
                        violations.append(("ISLAMIYAT_ETHICS_NOT_PARALLEL", isl.id,
                                           f"Islamiyat must be parallel with Ethics in {gn}"))
        
        return violations

    def quran_music_christian_parallel(self):
        """Check that Music and CRST run parallel with a TQ lecture when present."""
        violations = []
        section_lectures = defaultdict(list)
        for l in self.lessons:
            if self._is_tbd(l) or l.timeslot is None:
                continue
            group = l.sub_section if l.sub_section else l.section
            section_lectures[group].append(l)

        for group, lectures in section_lectures.items():
            gn = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
            tqs = [l for l in lectures if self._is_tq(l)]
            musics = [l for l in lectures if self._is_music(l)]
            crsts = [l for l in lectures if self._is_crst(l)]

            for music in musics:
                if not any(tq.timeslot.schedule_id == music.timeslot.schedule_id for tq in tqs):
                    violations.append(("TQ_MUSIC_NOT_PARALLEL", music.id,
                                       f"Music must be parallel with TQ in {gn}"))
            for crst in crsts:
                if not any(tq.timeslot.schedule_id == crst.timeslot.schedule_id for tq in tqs):
                    violations.append(("TQ_CRST_NOT_PARALLEL", crst.id,
                                       f"CRST must be parallel with TQ in {gn}"))
        return violations

    # =====================================================================
    # UTILITY FUNCTIONS
    # =====================================================================

    def are_consecutive_exact(self, a: Timeslot, b: Timeslot) -> bool:
        """Check if timeslots are exactly consecutive (no gap tolerance)"""
        if a is None or b is None or a.day != b.day:
            return False
        a_end = a.end_time.hour * 60 + a.end_time.minute
        b_start = b.start_time.hour * 60 + b.start_time.minute
        return a_end == b_start

    def are_consecutive_with_tolerance(self, a: Timeslot, b: Timeslot, tolerance: int = 5) -> bool:
        """Check if timeslots are consecutive within tolerance minutes"""
        if a is None or b is None or a.day != b.day:
            return False
        a_end = a.end_time.hour * 60 + a.end_time.minute
        b_start = b.start_time.hour * 60 + b.start_time.minute
        return abs(a_end - b_start) <= tolerance

    def is_cb(self, lesson: Lesson) -> bool:
        if lesson.teacher == TBD_TEACHER:
            return False
        return is_subject_in_codes(lesson.get_subject(), CB_CODES)
