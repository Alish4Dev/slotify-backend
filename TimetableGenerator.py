# =====================================================================
# FILE: TimetableGenerator.py (FIXED - Integrated RepairEngine)
# =====================================================================

from datetime import datetime
from collections import defaultdict
from typing import Dict, Any, Optional

from DomainModel import DomainModel
from constraint import ConstraintChecker
from Heuristics import Heuristics
from ProductionScheduler import ProductionScheduler
from lesson import Lesson
from model import TBD_TIMESLOT, TBD_ROOM, TBD_TEACHER, is_fully_assigned, is_tbd_assignment


class TimetableGenerator:

    def __init__(self, sections, teachers, rooms, timeslots):
        self.sections = sections
        self.teachers = teachers
        self.rooms = rooms
        self.timeslots = timeslots

        self.domain_builder = DomainModel(sections, teachers, rooms, timeslots)
        self.constraint_checker = ConstraintChecker([])
        self.heuristics = Heuristics()
        self.solver = ProductionScheduler(sections, teachers, rooms, timeslots)
        self.schedule: Dict = {}

    def generate(self, max_iterations: int = 50000) -> Dict[str, Any]:
        print("\n" + "=" * 70)
        print("TIMETABLE GENERATION STARTED")
        print("=" * 70)

        print("\n[1/4] Building lectures...")
        lectures = self.domain_builder.build_lectures()
        total_lectures = len(lectures)
        print(f"  Total lectures: {total_lectures}")

        if total_lectures == 0:
            raise Exception("No lectures generated")

        print("\n[2/4] Running deterministic production scheduler...")
        start = datetime.now()
        self.constraint_checker.reset()
        self.schedule = self.solver.solve(lectures)
        solve_time = (datetime.now() - start).total_seconds()

        self._fill_tbd(lectures)

        # Count fully assigned (non-TBD) lectures
        scheduled_count = 0
        for lec in self.schedule.values():
            if lec is not None and is_fully_assigned(lec):
                scheduled_count += 1
        
        tbd_count = sum(1 for lec in self.schedule.values() if lec is not None and is_tbd_assignment(lec))
        tbd_room_count = sum(1 for lec in self.schedule.values() if lec is not None and is_fully_assigned(lec) and lec.room == TBD_ROOM)

        print(f"  Solver time: {solve_time:.2f}s")
        print(f"  Scheduled with valid teacher/timeslot: {scheduled_count}/{total_lectures}")
        print(f"  Scheduled with TBD room only: {tbd_room_count}")
        print(f"  Truly unscheduled: {tbd_count}")
        print(f"  Dynamic teachers created: {len(getattr(self.solver, 'dynamic_teachers', []))}")

        print("\n[3/4] Fast final validation...")
        all_lessons = [lec for lec in self.schedule.values() if lec is not None and is_fully_assigned(lec)]
        violations = self._fast_validation(all_lessons)

        success_rate = (scheduled_count / total_lectures * 100) if total_lectures > 0 else 0

        print("\n[4/4] Generating resource report...")
        self._print_resource_report()
        self._print_tbd_report()

        print("\n" + "=" * 70)
        print(f"SUCCESS RATE: {success_rate:.2f}%")
        print(f"FULLY SCHEDULED: {scheduled_count}/{total_lectures}")
        print(f"TBD ASSIGNMENTS: {tbd_count}")
        print(f"HARD VIOLATIONS: {len(violations['hard_violations'])}")
        print(f"SOFT PENALTIES: {len(violations['soft_penalties'])}")
        print("=" * 70)

        if violations['hard_violations']:
            self._generate_termination_report(violations)

        return {
            "schedule": self.schedule,
            "success_rate": success_rate,
            "violations_hard": len(violations['hard_violations']),
            "violations_soft": len(violations['soft_penalties']),
            "total_lectures": total_lectures,
            "scheduled": scheduled_count,
            "tbd_assignments": tbd_count,
            "scheduled_with_tbd_room": tbd_room_count,
            "unscheduled": tbd_count,
            "dynamic_teachers_created": len(getattr(self.solver, "dynamic_teachers", [])),
            "teacher_shortages": {},
            "detailed_violations": violations,
            "tbd_list": [l for l in self.schedule.values() if is_tbd_assignment(l)]
        }

    def _fill_tbd(self, lectures):
        """Fill placeholders without turning room-only shortages into unscheduled lectures."""
        for lec in lectures:
            key = lec
            assigned = self.schedule.get(key)
            if assigned is None:
                assigned = lec
            # Room can be TBD while the lecture remains scheduled.
            if assigned.room is None:
                assigned.room = TBD_ROOM
            # Missing teacher/timeslot means truly unscheduled.
            if assigned.teacher is None:
                assigned.teacher = TBD_TEACHER
            if assigned.timeslot is None:
                assigned.timeslot = TBD_TIMESLOT
            self.schedule[key] = assigned

    def _print_tbd_report(self):
        """Print report of TBD assignments"""
        tbd_lectures = [l for l in self.schedule.values() if is_tbd_assignment(l)]
        
        tbd_room_lectures = [l for l in self.schedule.values() if is_fully_assigned(l) and l.room == TBD_ROOM]
        if not tbd_lectures and not tbd_room_lectures:
            print("\n✓ No TBD assignments")
            return
        if tbd_room_lectures:
            print(f"\n⚠️ Scheduled with TBD room only: {len(tbd_room_lectures)} lecture(s)")
            print("   These lectures have valid teacher + timeslot; only room needs manual allocation.")
        if not tbd_lectures:
            return
        
        print("\n" + "=" * 70)
        print("⚠️ TBD ASSIGNMENTS REPORT (Requires Manual Intervention)")
        print("=" * 70)
        
        tbd_by_section = defaultdict(list)
        for lec in tbd_lectures:
            if lec:
                section_name = lec.section.section_name
                tbd_by_section[section_name].append(lec)
        
        print(f"\nTotal TBD Assignments: {len(tbd_lectures)}")
        print(f"Affected Sections: {len(tbd_by_section)}")
        print("\nDetails by Section:")
        print("-" * 70)
        
        for section_name, lectures in sorted(tbd_by_section.items()):
            print(f"\n{section_name}: {len(lectures)} TBD lecture(s)")
            for lec in lectures[:5]:
                subject = lec.subject.name if lec.subject else "Unknown"
                reason = getattr(lec, '_tbd_reason', 'Unknown')
                print(f"  - {subject}: {reason}")
            if len(lectures) > 5:
                print(f"  ... and {len(lectures) - 5} more")
        
        print("\nRecommendations:")
        print("  - Check teacher availability for the subjects above")
        print("  - Consider adding more teachers or adjusting workloads")
        print("  - Verify room capacity and availability")
        print("=" * 70)


    def _fast_validation(self, lessons):
        """Fast validation for generation summary; detailed clash validation runs in Validator.py."""
        hard = []
        soft = []
        by_lab = defaultdict(list)
        for lec in lessons:
            if lec.is_lab:
                key = (lec.section.section_id, getattr(lec.sub_section, 'id', None), lec.subject.id)
                by_lab[key].append(lec)
        for key, labs in by_lab.items():
            labs = sorted(labs, key=lambda l: (l.timeslot.day.value, l.timeslot.start_time))
            for i in range(0, len(labs) - 1, 2):
                a, b = labs[i], labs[i + 1]
                if a.timeslot.day != b.timeslot.day:
                    hard.append(("LAB_NOT_CONSECUTIVE", a.section.section_name, a.subject.name))
                    continue
                gap = (b.timeslot.start_time.hour * 60 + b.timeslot.start_time.minute) - (a.timeslot.end_time.hour * 60 + a.timeslot.end_time.minute)
                if gap < 0 or gap > 5:
                    hard.append(("LAB_NOT_CONSECUTIVE", a.section.section_name, a.subject.name))
        return {"hard_violations": hard, "soft_penalties": soft}

    def _print_resource_report(self):
        """Print resource utilization report"""
        print("\n" + "=" * 70)
        print("RESOURCE UTILIZATION REPORT")
        print("=" * 70)

        shortages = {}
        if shortages:
            print("\n⚠️  TEACHERS CREATED DYNAMICALLY:")
            for dept, subjects in shortages.items():
                for code, count in subjects.items():
                    print(f"  {dept} - {code}: {count} additional teacher(s)")

        teacher_workload = defaultdict(int)
        teacher_dept = {}
        teacher_names = {}
        teacher_hod = {}
        
        for lec in self.schedule.values():
            if lec and lec.teacher and lec.teacher != TBD_TEACHER and lec.timeslot and lec.timeslot != TBD_TIMESLOT:
                if hasattr(lec.teacher, 'teacher_id'):
                    tid = lec.teacher.teacher_id
                    teacher_workload[tid] += 1
                    teacher_dept[tid] = lec.teacher.department.name
                    teacher_names[tid] = lec.teacher.teacher_name
                    teacher_hod[tid] = lec.teacher.is_hod

        print("\n📊 TEACHER WORKLOAD DISTRIBUTION:")
        print("-" * 85)
        print(f"{'ID':<8} {'Name':<25} {'Dept':<18} {'Lectures':<10} {'Min':<6} {'Max':<6} {'Status'}")
        print("-" * 85)
        
        dynamic_ids = {t.teacher_id for t in self.domain_builder.dynamic_teachers}
        for tid, load in sorted(teacher_workload.items(), key=lambda x: x[1], reverse=True)[:30]:
            dept = teacher_dept.get(tid, "?")
            name = teacher_names.get(tid, f"Teacher_{tid}")
            is_hod = teacher_hod.get(tid, False)
            lo, hi = (6, 12) if is_hod else (16, 20)
            tags = ("🆕 " if tid in dynamic_ids else "") + ("👑 HOD" if is_hod else "")
            status = "⚠️ OVER" if load > hi else ("⚠️ UNDER" if load < lo else "✓ OK")
            print(f"{tid:<8} {name[:25]:<25} {dept[:18]:<18} {load:<10} {lo:<6} {hi:<6} {status} {tags}")

    def _generate_termination_report(self, violations):
        """Generate detailed report when constraints cannot be fully satisfied"""
        print("\n" + "=" * 70)
        print("⚠️ TERMINATION REPORT - Constraints Not Fully Satisfied")
        print("=" * 70)
        
        print("\nRemaining Hard Violations by Type:")
        violation_counts = defaultdict(int)
        for v in violations['hard_violations']:
            v_type = v[0] if len(v) > 0 else "UNKNOWN"
            violation_counts[v_type] += 1
        
        for v_type, count in sorted(violation_counts.items(), key=lambda x: x[1], reverse=True):
            print(f"  {v_type}: {count}")
        
        print("\nRecommendations:")
        if violation_counts.get('ROOM_CONFLICT', 0) > 0:
            print("  - Add more rooms or adjust shift timings")
        if violation_counts.get('TEACHER_CONFLICT', 0) > 0:
            print("  - Add more teachers for overloaded subjects")
        if violation_counts.get('PARALLEL_SUBJECT_MISMATCH', 0) > 0:
            print("  - Adjust parallel subject combinations in data")
        if violation_counts.get('TEACHER_DAILY_OVERLOAD', 0) > 0:
            print("  - Distribute teacher workload more evenly")
        if violation_counts.get('SECTION_CONFLICT', 0) > 0:
            print("  - Check section scheduling logic")
        if violation_counts.get('LAB_NOT_CONSECUTIVE', 0) > 0:
            print("  - Lab sessions must be scheduled back-to-back")
        
        print("=" * 70)

    def print_timetable(self, section_name: Optional[str] = None):
        print("\n" + "=" * 70)
        print("TIMETABLE OUTPUT")
        print("=" * 70)

        if not self.schedule:
            print("No schedule available")
            return

        section_schedule = defaultdict(list)
        for lec in self.schedule.values():
            if lec is None:
                continue
            if section_name and lec.section.section_name != section_name:
                continue
            section_schedule[lec.section.section_name].append(lec)

        if not section_schedule:
            print("No lectures to display")
            return

        for sec_name, classes in sorted(section_schedule.items())[:10]:
            print(f"\n{'=' * 65}")
            print(f"Section: {sec_name}")
            print(f"{'=' * 65}")
            print(f"{'Day/Time':<22} {'Room':<14} {'Teacher':<25} {'Subject':<20} {'Notes'}")
            print("-" * 100)

            scheduled = [l for l in classes if is_fully_assigned(l)]
            tbd = [l for l in classes if not is_fully_assigned(l)]

            scheduled.sort(key=lambda l: (l.timeslot.day.value, l.timeslot.start_time))
            tbd.sort(key=lambda l: (l.subject.name if l.subject else "", getattr(l, "id", 0)))

            for lec in scheduled:
                ts = lec.timeslot
                time_str = f"{ts.day.name[:3]} {ts.start_time.strftime('%H:%M')}-{ts.end_time.strftime('%H:%M')}"
                room = lec.room.display_name if lec.room and hasattr(lec.room, 'display_name') else f"{lec.room.block_name} {lec.room.room_number}" if lec.room else "TBD-Room"
                teacher = lec.teacher.teacher_name[:24] if lec.teacher else "TBD"
                subject = lec.subject.name[:19] if lec.subject else "?"
                notes = []
                if lec.is_lab:
                    notes.append("🔬 Lab")
                if lec.teacher and hasattr(lec.teacher, 'teacher_name') and lec.teacher.teacher_name.startswith("DYNAMIC_"):
                    notes.append("🆕 Dynamic")
                print(f"{time_str:<22} {room:<14} {teacher:<25} {subject:<20} {' '.join(notes)}")

            for lec in tbd:
                subject = lec.subject.name[:19] if lec.subject else "?"
                reason = getattr(lec, "_tbd_reason", None) or "No feasible full assignment"
                assigned_parts = []
                if lec.timeslot and lec.timeslot != TBD_TIMESLOT and hasattr(lec.timeslot, 'day'):
                    assigned_parts.append(f"slot={lec.timeslot.day.name[:3]} {lec.timeslot.start_time.strftime('%H:%M')}")
                if lec.teacher and lec.teacher != TBD_TEACHER and hasattr(lec.teacher, 'teacher_name'):
                    assigned_parts.append(f"teacher={lec.teacher.teacher_name[:12]}")
                if lec.room and lec.room != TBD_ROOM and hasattr(lec.room, 'room_number'):
                    assigned_parts.append(f"room={lec.room.room_number}")
                extra = "; ".join(assigned_parts)
                if extra:
                    reason = f"{reason} ({extra})"
                print(
                    f"{'TBD-Timeslot':<22} "
                    f"{'TBD-Room':<14} "
                    f"{'TBD':<25} "
                    f"{subject:<20} "
                    f"⚠️ TBD: {reason[:45]}"
                )

    def get_schedule_summary(self) -> Dict[str, Any]:
        if not self.schedule:
            return {"error": "No schedule generated"}
        
        total = len(self.schedule)
        assigned = sum(1 for lec in self.schedule.values() if lec and is_fully_assigned(lec))
        tbd_count = total - assigned
        
        section_stats = defaultdict(lambda: {"total": 0, "assigned": 0, "tbd": 0})
        for lec in self.schedule.values():
            if lec is None:
                continue
            section_stats[lec.section.section_name]["total"] += 1
            if is_fully_assigned(lec):
                section_stats[lec.section.section_name]["assigned"] += 1
            else:
                section_stats[lec.section.section_name]["tbd"] += 1
        
        return {
            "total_lectures": total,
            "assigned": assigned,
            "tbd": tbd_count,
            "unassigned": total - assigned - tbd_count,
            "success_rate": (assigned / total * 100) if total > 0 else 0,
            "section_stats": dict(section_stats),
            "dynamic_teachers_created": len(getattr(self.solver, "dynamic_teachers", []))
        }
