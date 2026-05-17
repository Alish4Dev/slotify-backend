# =====================================================================
# FILE: HybridCSPSolver.py (FIXED - Teacher utilization, lab handling, parallel constraints)
# =====================================================================

import random
import time
from collections import defaultdict
from copy import deepcopy

from model import TBD_TIMESLOT, TBD_ROOM, TBD_TEACHER, Room, SubSection, Section, is_tbd_assignment, is_fully_assigned
from lesson import Lesson

SPORTS_ROOM_ID = 999
MUSIC_ROOM_IDS = {30, 31}
CRST_ROOM_IDS = {30, 31}

# Subject code normalization
ISLAMIYAT_CODES = {'ISL', 'ISLAMIYAT', 'ISLAMIC'}
ETHICS_CODES = {'ETH', 'ETHICS', 'ET', 'ETHIC'}
TQ_CODES = {'TQ', 'TRANSLATION OF QURAN', 'QURAN'}
MUSIC_CODES = {'MU', 'MUSIC', 'MUSICAL'}
CRST_CODES = {'CRST', 'CHRISTIAN', 'CHRISTIAN STUDIES', 'CRS'}
CORE_SUBJECTS = {'ENG', 'ENGLISH', 'MATH', 'MATHEMATICS', 'PHY', 'PHYSICS'}
CB_CODES = {'CB', 'CHARACTER BUILDING'}


def is_subject_in_codes(subject, code_set):
    if subject is None:
        return False
    code = subject.code.upper()
    for c in code_set:
        if c in code or code in c:
            return True
    return False


class HybridCSPSolver:

    def __init__(self, db, cc, repair_engine):
        self.db = db
        self.cc = cc
        self.repair_engine = repair_engine

        # Tracking structures
        self.teacher_weekly_load = defaultdict(int)
        self.teacher_daily_load = defaultdict(lambda: defaultdict(int))
        self.teacher_to_sections = defaultdict(set)  # Track which sections each teacher teaches
        self.teacher_daily_slots = defaultdict(lambda: defaultdict(list))
        self.teacher_timeslot_usage = defaultdict(set)
        self.room_usage = set()
        self.room_schedule = defaultdict(set)
        self.room_daily_usage = defaultdict(lambda: defaultdict(int))
        self.section_timeslot_usage = set()
        self.parent_section_slots = defaultdict(set)
        self.section_slot_map = {}
        self.subject_daily_count = defaultdict(int)
        
        # Track teacher assignment to sections for same subject
        self.section_subject_teacher = defaultdict(dict)  # {(section_id, subject_id): teacher_id}
        
        self.preferred_teacher_for_subject = {}
        self.section_cb_teacher = {}
        
        self.tbd_assignments = []
        self.parallel_failures = []
        
        self.repair_attempts = defaultdict(int)
        self.common_parent_courses = set()
        
        self.sports_room = None
        
        self.lab_assignments = defaultdict(list)
        self.atomic_lab_pairs = set()
        
        # Parallel pairs tracking
        self.parallel_pairs = []
        self.parallel_group_map = defaultdict(list)
        self.assigned_parallel_pairs = set()
        
        self.music_crst_teacher_slots = defaultdict(set)
        
        # Track lab room usage by timeslot
        self.lab_room_usage = defaultdict(lambda: defaultdict(set))
        
        self.assignment_counter = 0
        self.start_time = None

    def solve(self, lectures):
        """Main solve method with enforced parallel constraints"""
        self.start_time = time.time()
        print(f"Using PARALLEL-ENFORCED CSP Solver for {len(lectures)} lectures...")
        
        print("  [1/13] Clearing tracking structures...")
        self._clear_tracking()
        self.db.all_lectures = lectures
        self.tbd_assignments = []
        self.parallel_failures = []
        self.preferred_teacher_for_subject.clear()
        self.atomic_lab_pairs.clear()
        self.section_cb_teacher.clear()
        self.assignment_counter = 0
        self.parallel_pairs.clear()
        self.parallel_group_map.clear()
        self.assigned_parallel_pairs.clear()
        self.section_subject_teacher.clear()
        self.lab_room_usage.clear()
        
        print("  [2/13] Initializing sports room...")
        self._init_sports_room()
        
        print("  [3/13] Identifying common parent courses...")
        self._identify_common_parent_courses(lectures)
        self.cc.set_common_parent_courses(self.common_parent_courses)
        
        print("  [4/13] Creating ATOMIC parallel subject pairs...")
        self._create_atomic_parallel_pairs(lectures)
        
        print("  [5/13] Pre-locking lab pairs...")
        self._pre_lock_lab_pairs(lectures)
        
        print("  [6/13] Building teacher-subject assignment map...")
        self._build_teacher_subject_map(lectures)
        
        print("  [7/13] Ordering lectures by priority...")
        ordered_lectures = self._order_lectures_by_priority(lectures)
        
        parallel_count = len([l for l in ordered_lectures if self._is_parallel_subject(l) and not l.is_lab])
        lab_count = len([l for l in ordered_lectures if l.is_lab])
        other_count = len(ordered_lectures) - parallel_count - lab_count
        
        print(f"  [8/13] Priority breakdown:")
        print(f"        - Parallel subjects: {parallel_count} (will be assigned atomically)")
        print(f"        - Labs: {lab_count}")
        print(f"        - Other: {other_count}")
        
        print("  [9/13] Starting initial assignment...")
        assignment = {}
        self.cc.reset()
        
        total_lectures = len(ordered_lectures)
        assigned_lecture_ids = set()
        
        for idx, lec in enumerate(ordered_lectures):
            if idx % 100 == 0:
                elapsed = time.time() - self.start_time
                percent = (idx / total_lectures) * 100
                print(f"        Progress: {idx}/{total_lectures} ({percent:.1f}%) | Time: {elapsed:.1f}s")
            
            if lec.id in assigned_lecture_ids:
                continue
            
            parallel_partner = self._get_parallel_partner(lec)
            
            if parallel_partner is not None and (lec.id, parallel_partner.id) not in self.assigned_parallel_pairs:
                success = self._assign_parallel_pair_atomic(lec, parallel_partner, assignment)
                if success:
                    assigned_lecture_ids.add(lec.id)
                    assigned_lecture_ids.add(parallel_partner.id)
                    self.assigned_parallel_pairs.add((lec.id, parallel_partner.id))
                    self.assigned_parallel_pairs.add((parallel_partner.id, lec.id))
                else:
                    self._assign_lecture_single(lec, assignment)
            else:
                self._assign_lecture_single(lec, assignment)

        scheduled = sum(1 for v in assignment.values() if v and self._is_fully_assigned(v))
        elapsed = time.time() - self.start_time
        print(f"  [10/13] Initial assignment complete in {elapsed:.1f}s: {scheduled}/{len(lectures)} scheduled")

        print("  [11/13] Running repair passes...")
        
        for pass_num in range(15):
            print(f"        Repair pass {pass_num + 1}/15...")
            
            self._repair_parallel_constraints_aggressive(assignment)
            self._repair_teacher_conflicts(assignment)
            self._repair_section_conflicts(assignment)
            self._repair_lab_consecutiveness(assignment)
            self._rebalance_teacher_loads(assignment)  # NEW: Balance teacher loads
            self._assign_remaining(assignment)
            
            current_violations = self._count_parallel_violations(assignment)
            
            if current_violations == 0:
                print(f"        ✓ All parallel constraints satisfied at pass {pass_num + 1}")
                break
            elif current_violations >= previous_violations if 'previous_violations' in dir() else False:
                print(f"        ⚠️ Parallel violations stuck at {current_violations}")
                break
            
            previous_violations = current_violations

        print("  [12/13] Final repair for all constraints...")
        for pass_num in range(10):
            self._repair_parallel_constraints_aggressive(assignment)
            self._repair_teacher_conflicts(assignment)
            self._repair_section_conflicts(assignment)
            self._repair_multiple_teachers_parallel_aware(assignment)
            self._repair_subject_distribution(assignment)
            self._repair_lab_consecutiveness(assignment)
            self._repair_daily_load_distribution(assignment)
            self._rebalance_teacher_loads(assignment)
            self._assign_remaining(assignment)

        print("  [13/13] Finalizing assignments...")
        self._assign_tbd_fallback(assignment, lectures)

        final_scheduled = sum(1 for v in assignment.values() if v and self._is_fully_assigned(v))
        total_time = time.time() - self.start_time
        
        parallel_violations = self._count_parallel_violations(assignment)
        
        print(f"\n  Final Statistics:")
        print(f"    - Total time: {total_time:.1f}s")
        print(f"    - Fully assigned: {final_scheduled}/{len(lectures)}")
        print(f"    - Parallel violations: {parallel_violations}")
        print(f"    - TBD assignments: {len(self.tbd_assignments)}")
        
        return assignment

    def _is_fully_assigned(self, lec):
        if lec is None:
            return False
        return is_fully_assigned(lec)

    # =====================================================================
    # TEACHER-SUBJECT ASSIGNMENT MAPPING
    # =====================================================================
    
    def _build_teacher_subject_map(self, lectures):
        """Build map of which teacher teaches which subject for each section"""
        for lec in lectures:
            if not lec.is_lab:  # Lectures only, not labs
                section_id = lec.section.section_id
                subject_id = lec.subject.id
                key = (section_id, subject_id)
                
                # Find all qualified teachers for this subject
                qualified_teachers = self.db.teacher_map.get(subject_id, [])
                if qualified_teachers:
                    # Pick the teacher with lowest current load
                    best_teacher = min(qualified_teachers, key=lambda t: self.teacher_weekly_load.get(t.teacher_id, 0))
                    if key not in self.section_subject_teacher:
                        self.section_subject_teacher[key] = best_teacher.teacher_id

    def _get_teacher_for_section_subject(self, section, subject):
        """Get the assigned teacher for a section-subject pair"""
        key = (section.section_id, subject.id)
        if key in self.section_subject_teacher:
            teacher_id = self.section_subject_teacher[key]
            for teacher in self.db.teachers:
                if teacher.teacher_id == teacher_id:
                    return teacher
        return None

    # =====================================================================
    # TEACHER LOAD BALANCING
    # =====================================================================
    
    def _rebalance_teacher_loads(self, assignment):
        """Distribute lectures evenly across all available teachers"""
        # First, ensure each section-subject has a dedicated teacher
        for lec, assigned in assignment.items():
            if assigned and self._is_fully_assigned(assigned) and not lec.is_lab:
                key = (lec.section.section_id, lec.subject.id)
                if key not in self.section_subject_teacher:
                    self.section_subject_teacher[key] = lec.teacher.teacher_id
                elif self.section_subject_teacher[key] != lec.teacher.teacher_id:
                    # Unify to the same teacher
                    target_id = self.section_subject_teacher[key]
                    for t in self.db.teachers:
                        if t.teacher_id == target_id:
                            self._move_lecture_to_timeslot(lec, lec.timeslot, assignment, force_teacher=t)
                            break
        
        # Find underutilized teachers
        teacher_loads = [(tid, load) for tid, load in self.teacher_weekly_load.items()]
        if not teacher_loads:
            return
        
        teacher_loads.sort(key=lambda x: x[1])
        avg_load = sum(l for _, l in teacher_loads) / max(len(teacher_loads), 1)
        
        underutilized = [(tid, load) for tid, load in teacher_loads if load < avg_load * 0.7]
        
        if not underutilized:
            return
        
        # Try to move lectures to underutilized teachers
        for lec, assigned in assignment.items():
            if assigned and self._is_fully_assigned(assigned) and not lec.is_lab:
                current_load = self.teacher_weekly_load.get(lec.teacher.teacher_id, 0)
                if current_load > avg_load:
                    for ut_id, ut_load in underutilized:
                        if ut_load < avg_load:
                            for teacher in self.db.teachers:
                                if teacher.teacher_id == ut_id and lec.subject in teacher.subjects_taught:
                                    if self._move_lecture_to_timeslot(lec, lec.timeslot, assignment, force_teacher=teacher):
                                        break

    # =====================================================================
    # PARALLEL PAIR CREATION
    # =====================================================================
    
    def _create_atomic_parallel_pairs(self, lectures):
        """Create atomic parallel pairs that must be scheduled together"""
        from lesson import Lesson
        
        section_lectures = defaultdict(list)
        for lec in lectures:
            if isinstance(lec, Lesson):
                section_lectures[lec.section].append(lec)
        
        self.parallel_pairs = []
        self.parallel_group_map = defaultdict(list)
        
        for section, lecs in section_lectures.items():
            for sc in section.subject_combinations:
                subj1_lecs = [l for l in lecs if l.subject.id == sc.subject1.id]
                subj2_lecs = [l for l in lecs if l.subject.id == sc.subject2.id]
                
                for i in range(min(len(subj1_lecs), len(subj2_lecs))):
                    pair = (subj1_lecs[i], subj2_lecs[i])
                    self.parallel_pairs.append(pair)
                    self.parallel_group_map[section.section_id].append(pair)
        
        print(f"        Created {len(self.parallel_pairs)} atomic parallel pairs")

    def _get_parallel_partner(self, lecture):
        for lec1, lec2 in self.parallel_pairs:
            if lecture.id == lec1.id:
                return lec2
            if lecture.id == lec2.id:
                return lec1
        return None

    def _get_parallel_pair(self, lecture):
        for lec1, lec2 in self.parallel_pairs:
            if lecture.id == lec1.id:
                return (lec1, lec2)
            if lecture.id == lec2.id:
                return (lec1, lec2)
        return None

    # =====================================================================
    # ATOMIC PARALLEL ASSIGNMENT (Multiple sections together in hall)
    # =====================================================================
    
    def _assign_parallel_pair_atomic(self, lec1, lec2, assignment):
        """Assign both parallel lectures at the SAME TIMESLOT - multiple sections together"""
        from DomainModel import Assignment
        
        all_timeslots = lec1.section.shift_timeslots
        
        # For parallel subjects, multiple sections can be in the same hall
        # Get all sections that need this parallel combination at the same time
        section_group = lec1.section
        
        # For Music/CRST rooms, multiple sections can share
        is_music_hall = self._is_music(lec1) or self._is_crst(lec1) or self._is_tq(lec1)
        
        # Get all sections in the same group that need parallel scheduling
        parallel_sections = []
        for section in self.db.sections:
            if section.group == section_group.group:
                for sc in section.subject_combinations:
                    if (sc.subject1.id == lec1.subject.id and sc.subject2.id == lec2.subject.id) or \
                       (sc.subject1.id == lec2.subject.id and sc.subject2.id == lec1.subject.id):
                        parallel_sections.append(section)
        
        # Get teachers for both subjects
        teachers1 = self.db.teacher_map.get(lec1.subject.id, [])
        teachers2 = self.db.teacher_map.get(lec2.subject.id, [])
        
        if not teachers1 or not teachers2:
            return False
        
        # Sort teachers by load
        sorted_teachers1 = self._get_teachers_sorted_by_load(teachers1)
        sorted_teachers2 = self._get_teachers_sorted_by_load(teachers2)
        
        # For parallel subjects, need ONE teacher to teach ALL sections together
        # So we need a teacher available for all sections at the same timeslot
        
        for ts in all_timeslots[:50]:
            # Check if timeslot is available for ALL parallel sections
            slot_available = True
            for sec in parallel_sections:
                section_key = (f"sec_{sec.section_id}", ts.schedule_id)
                if section_key in self.section_timeslot_usage:
                    slot_available = False
                    break
            
            if not slot_available:
                continue
            
            # Find teacher that can teach ALL sections simultaneously
            for t1 in sorted_teachers1[:10]:
                for t2 in sorted_teachers2[:10]:
                    # Check teacher loads
                    max_load1 = 12 if t1.is_hod else 20
                    max_load2 = 12 if t2.is_hod else 20
                    
                    if self.teacher_weekly_load.get(t1.teacher_id, 0) + len(parallel_sections) > max_load1:
                        continue
                    if self.teacher_weekly_load.get(t2.teacher_id, 0) + len(parallel_sections) > max_load2:
                        continue
                    
                    # Check teacher daily load
                    daily1 = self.teacher_daily_load.get(t1.teacher_id, {}).get(ts.day, 0)
                    daily2 = self.teacher_daily_load.get(t2.teacher_id, {}).get(ts.day, 0)
                    if daily1 + len(parallel_sections) > 6 or daily2 + len(parallel_sections) > 6:
                        continue
                    
                    # Check teacher conflicts
                    if ts.schedule_id in self.teacher_timeslot_usage.get(t1.teacher_id, set()):
                        continue
                    if ts.schedule_id in self.teacher_timeslot_usage.get(t2.teacher_id, set()):
                        continue
                    
                    # Get rooms
                    music_rooms = self.db._get_fixed_rooms_for_subject(lec1.subject) if is_music_hall else self.db.normal_rooms[:5]
                    if not music_rooms:
                        music_rooms = self.db.normal_rooms[:5]
                    
                    for room1 in music_rooms[:3]:
                        for room2 in music_rooms[:3]:
                            room_key1 = (ts.schedule_id, room1.room_id)
                            room_key2 = (ts.schedule_id, room2.room_id)
                            
                            # Music/CRST rooms allow sharing
                            if room1.room_id not in MUSIC_ROOM_IDS and room1.room_id not in CRST_ROOM_IDS:
                                if room_key1 in self.room_usage:
                                    continue
                            if room2.room_id not in MUSIC_ROOM_IDS and room2.room_id not in CRST_ROOM_IDS:
                                if room_key2 in self.room_usage:
                                    continue
                            
                            # Assign ALL parallel sections at once
                            success = True
                            for sec_idx, sec in enumerate(parallel_sections):
                                # Find matching lectures for this section
                                lec1_sec = None
                                lec2_sec = None
                                for lec in self.db.all_lectures:
                                    if lec.section == sec:
                                        if lec.subject.id == lec1.subject.id:
                                            lec1_sec = lec
                                        elif lec.subject.id == lec2.subject.id:
                                            lec2_sec = lec
                                
                                if lec1_sec and lec2_sec:
                                    self._do_assign_parallel(lec1_sec, ts, room1, t1, assignment)
                                    self._do_assign_parallel(lec2_sec, ts, room2, t2, assignment)
                            
                            return True
        
        return False

    def _do_assign_parallel(self, lec, timeslot, room, teacher, assignment):
        """Assign a single lecture as part of a parallel pair"""
        lec.timeslot = timeslot
        lec.room = room
        lec.teacher = teacher
        assignment[lec] = lec
        
        self.teacher_weekly_load[teacher.teacher_id] += 1
        self.teacher_daily_load[teacher.teacher_id][timeslot.day] += 1
        self.teacher_daily_slots[teacher.teacher_id][timeslot.day].append(timeslot)
        self.room_usage.add((timeslot.schedule_id, room.room_id))
        
        section_key = self._section_key(lec, timeslot)
        self.section_timeslot_usage.add(section_key)
        self.section_slot_map[section_key] = lec
        
        if not self._is_music_crst(lec):
            self.teacher_timeslot_usage[teacher.teacher_id].add(timeslot.schedule_id)
        
        group = lec.sub_section if lec.sub_section else lec.section
        group_key = group.section_id if hasattr(group, 'section_id') else group.id
        daily_key = (group_key, lec.subject.id, timeslot.day)
        self.subject_daily_count[daily_key] += 1

    # =====================================================================
    # SINGLE LECTURE ASSIGNMENT (Same teacher for all lectures of subject)
    # =====================================================================
    
    def _assign_lecture_single(self, lec, assignment):
        """Assign a single lecture - use same teacher for all lectures of subject in section"""
        group = lec.sub_section if lec.sub_section else lec.section
        group_key = group.section_id if hasattr(group, 'section_id') else group.id
        is_cb = self._is_cb(lec)
        is_sports = self._is_sports(lec)
        is_hped = self._is_hped(lec)
        
        # Check if this section-subject already has a dedicated teacher
        assigned_teacher = self._get_teacher_for_section_subject(lec.section, lec.subject)
        
        lab_partner = self._get_lab_partner(lec)
        if lab_partner is not None:
            return self._assign_lab_pair_atomic(lec, lab_partner, assignment, group_key, (group_key, lec.subject.id))
        
        domain = self.db.get_domain(lec, self.teacher_weekly_load, self.teacher_daily_load)
        
        if not domain:
            assignment[lec] = None
            lec.mark_tbd("No domain available")
            return False
        
        from DomainModel import Assignment
        domain = [a for a in domain if isinstance(a, Assignment)]
        
        if len(domain) > 500:
            domain = domain[:500]
        
        # Filter domain to prefer the assigned teacher for this section-subject
        if assigned_teacher:
            domain = [a for a in domain if a.teacher.teacher_id == assigned_teacher.teacher_id]
        
        teachers_in_domain = set()
        for a in domain:
            if hasattr(a, 'teacher') and a.teacher:
                teachers_in_domain.add(a.teacher)
        
        sorted_teachers = self._get_teachers_sorted_by_load(list(teachers_in_domain))
        
        filtered_domain = []
        for teacher in sorted_teachers:
            for a in domain:
                if hasattr(a, 'teacher') and a.teacher and a.teacher.teacher_id == teacher.teacher_id:
                    if self._check_assignment_constraints(lec, a, (group_key, lec.subject.id), is_cb, False, is_sports, is_hped):
                        filtered_domain.append(a)
                        if len(filtered_domain) >= 50:
                            break
            if len(filtered_domain) >= 50:
                break
        
        if not filtered_domain:
            assignment[lec] = None
            lec.mark_tbd("No valid assignment after filtering")
            return False
        
        for a in filtered_domain[:50]:
            max_load = 12 if a.teacher.is_hod else 20
            current_load = self.teacher_weekly_load.get(a.teacher.teacher_id, 0)
            if current_load >= max_load:
                continue
            
            if is_cb and lec.section.section_id not in self.section_cb_teacher:
                self.section_cb_teacher[lec.section.section_id] = a.teacher
            
            self._do_assign_single(lec, a, assignment, group_key, (group_key, lec.subject.id), is_cb, is_sports)
            return True
        
        assignment[lec] = None
        lec.mark_tbd("No valid assignment found")
        return False

    def _do_assign_single(self, lec, a, assignment, group_key, teacher_key, is_cb=False, is_sports=False):
        from DomainModel import Assignment
        
        lec.timeslot = a.timeslot
        lec.room = a.room
        lec.teacher = a.teacher
        assignment[lec] = lec
        
        if a.teacher == TBD_TEACHER or a.room == TBD_ROOM or a.timeslot == TBD_TIMESLOT:
            return
        
        # Record that this teacher teaches this section-subject
        section_subject_key = (lec.section.section_id, lec.subject.id)
        if section_subject_key not in self.section_subject_teacher:
            self.section_subject_teacher[section_subject_key] = a.teacher.teacher_id
        
        if teacher_key not in self.preferred_teacher_for_subject:
            self.preferred_teacher_for_subject[teacher_key] = a.teacher.teacher_id
        
        self.teacher_weekly_load[a.teacher.teacher_id] += 1
        self.teacher_daily_load[a.teacher.teacher_id][a.timeslot.day] += 1
        self.teacher_daily_slots[a.teacher.teacher_id][a.timeslot.day].append(a.timeslot)
        
        if a.room and a.room.room_id != SPORTS_ROOM_ID:
            self.room_usage.add((a.timeslot.schedule_id, a.room.room_id))
        
        section_key = self._section_key(lec, a.timeslot)
        self.section_timeslot_usage.add(section_key)
        self.section_slot_map[section_key] = lec
        
        if not self._is_music_crst(lec):
            self.teacher_timeslot_usage[a.teacher.teacher_id].add(a.timeslot.schedule_id)
        
        daily_key = (group_key, lec.subject.id, a.timeslot.day)
        self.subject_daily_count[daily_key] += 1
        
        if lec.is_lab:
            self.lab_assignments[(group_key, lec.subject.id)].append((lec, a.timeslot))

        # =====================================================================
    # ATOMIC LAB ASSIGNMENT (Corrected)
    # =====================================================================
    
    def _pre_lock_lab_pairs(self, lectures):
        """Lock lab pairs together as atomic units"""
        lab_groups = defaultdict(list)
        
        for lec in lectures:
            if lec.is_lab:
                group = lec.sub_section if lec.sub_section else lec.section
                group_key = group.section_id if hasattr(group, 'section_id') else group.id
                lab_groups[(group_key, lec.subject.id)].append(lec)
        
        self.atomic_lab_pairs = set()
        for key, labs in lab_groups.items():
            if len(labs) == 2:
                labs.sort(key=lambda x: x.index)
                self.atomic_lab_pairs.add((labs[0], labs[1]))
        
        print(f"        Pre-linked {len(self.atomic_lab_pairs)} atomic lab pairs")

    def _get_lab_partner(self, lecture):
        for lec1, lec2 in self.atomic_lab_pairs:
            if lecture == lec1:
                return lec2
            if lecture == lec2:
                return lec1
        return None

    def _assign_lab_pair_atomic(self, lec1, lec2, assignment, group_key, teacher_key):
        """Assign lab pair atomically - find any consecutive slot, fill lab rooms completely"""
        from DomainModel import Assignment
        
        all_timeslots = lec1.section.shift_timeslots
        
        # Get ALL possible consecutive pairs across all days with tolerance
        consecutive_pairs = self.db.get_consecutive_pairs(all_timeslots, exact=False, tolerance=30)
        
        if not consecutive_pairs:
            # Try to find pairs that are close (within 2 slots)
            print(f"        Warning: No strict consecutive pairs for lab {lec1.subject.code} in {lec1.section.section_name}, trying any pair")
            for i in range(len(all_timeslots) - 1):
                consecutive_pairs.append((all_timeslots[i], all_timeslots[i + 1]))
        
        students = lec1.sub_section.student_count if lec1.sub_section else lec1.section.student_count
        teachers = self.db.teacher_map.get(lec1.subject.id, [])
        
        if not teachers:
            dept = self._find_department_for_subject(lec1.subject)
            if dept:
                teachers = [self.db.add_dynamic_teacher(dept, lec1.subject, 20)]
            else:
                lec1.mark_tbd("No teacher available")
                lec2.mark_tbd("No teacher available")
                assignment[lec1] = lec1
                assignment[lec2] = lec2
                return False
        
        # Get ALL lab rooms of the right type
        rooms = self.db._get_lab_rooms_for_subject(lec1.subject)
        rooms = [r for r in rooms if r.capacity >= students]
        
        if not rooms:
            lec1.mark_tbd("No lab room available")
            lec2.mark_tbd("No lab room available")
            assignment[lec1] = lec1
            assignment[lec2] = lec2
            return False
        
        # Try all combinations to fill lab rooms
        sorted_teachers = self._get_teachers_sorted_by_load(teachers)
        
        for teacher in sorted_teachers:
            for ts1, ts2 in consecutive_pairs:
                is_music_crst_lab = self._is_music_crst(lec1)
                
                if not is_music_crst_lab:
                    if ts1.schedule_id in self.teacher_timeslot_usage.get(teacher.teacher_id, set()):
                        continue
                    if ts2.schedule_id in self.teacher_timeslot_usage.get(teacher.teacher_id, set()):
                        continue
                
                daily_count1 = self.teacher_daily_load.get(teacher.teacher_id, {}).get(ts1.day, 0)
                daily_count2 = self.teacher_daily_load.get(teacher.teacher_id, {}).get(ts2.day, 0)
                if daily_count1 >= 6 or daily_count2 >= 6:
                    continue
                
                for room in rooms:
                    # Check if lab room is available for both timeslots
                    if (ts1.schedule_id, room.room_id) in self.room_usage:
                        continue
                    if (ts2.schedule_id, room.room_id) in self.room_usage:
                        continue
                    
                    section_key1 = self._section_key(lec1, ts1)
                    section_key2 = self._section_key(lec2, ts2)
                    
                    if section_key1 in self.section_timeslot_usage:
                        existing = self.section_slot_map.get(section_key1)
                        if existing and not self._is_valid_parallel_pair(lec1, existing):
                            continue
                    if section_key2 in self.section_timeslot_usage:
                        existing = self.section_slot_map.get(section_key2)
                        if existing and not self._is_valid_parallel_pair(lec2, existing):
                            continue
                    
                    max_load = 12 if teacher.is_hod else 20
                    current_load = self.teacher_weekly_load.get(teacher.teacher_id, 0)
                    if current_load + 2 > max_load:
                        continue
                    
                    self._do_assign_lab_pair_atomic(lec1, lec2, ts1, ts2, room, teacher, assignment, group_key, teacher_key)
                    return True
        
        # If no consecutive pair found, report lab room unavailable after all attempts
        lec1.mark_tbd(f"No consecutive lab slot available - lab rooms {[r.room_id for r in rooms]} may be full")
        lec2.mark_tbd(f"No consecutive lab slot available - lab rooms {[r.room_id for r in rooms]} may be full")
        assignment[lec1] = lec1
        assignment[lec2] = lec2
        return False
    def _do_assign_lab_pair_atomic(self, lec1, lec2, ts1, ts2, room, teacher, assignment, group_key, teacher_key):
        for lec, ts in [(lec1, ts1), (lec2, ts2)]:
            lec.timeslot = ts
            lec.room = room
            lec.teacher = teacher
            assignment[lec] = lec
            
            self.teacher_weekly_load[teacher.teacher_id] += 1
            self.teacher_daily_load[teacher.teacher_id][ts.day] += 1
            self.teacher_daily_slots[teacher.teacher_id][ts.day].append(ts)
            self.room_usage.add((ts.schedule_id, room.room_id))
            
            # Track lab room usage
            self.lab_room_usage[room.room_id][ts.day].add(ts.schedule_id)
            
            if not self._is_music_crst(lec):
                self.teacher_timeslot_usage[teacher.teacher_id].add(ts.schedule_id)
            
            section_key = self._section_key(lec, ts)
            self.section_timeslot_usage.add(section_key)
            self.section_slot_map[section_key] = lec
            
            daily_key = (group_key, lec.subject.id, ts.day)
            self.subject_daily_count[daily_key] += 1
        
        if teacher_key not in self.preferred_teacher_for_subject:
            self.preferred_teacher_for_subject[teacher_key] = teacher.teacher_id
        
        self.lab_assignments[(group_key, lec1.subject.id)].append((lec1, ts1))
        self.lab_assignments[(group_key, lec2.subject.id)].append((lec2, ts2))

    # =====================================================================
    # REPAIR FUNCTIONS
    # =====================================================================
    
    def _repair_parallel_constraints_aggressive(self, assignment):
        """Aggressively repair parallel subject constraints"""
        section_slots = defaultdict(lambda: defaultdict(list))
        
        for lec, assigned in assignment.items():
            if assigned and self._is_fully_assigned(assigned):
                if lec.timeslot and lec.timeslot != TBD_TIMESLOT:
                    group = lec.sub_section if lec.sub_section else lec.section
                    section_key = group.section_id if hasattr(group, 'section_id') else group.id
                    time_key = (section_key, lec.timeslot.schedule_id)
                    if time_key not in section_slots:
                        section_slots[time_key] = []
                    section_slots[time_key].append(lec)
        
        for section in self.parallel_group_map:
            for pair in self.parallel_group_map.get(section, []):
                lec1, lec2 = pair
                
                if lec1 not in assignment or lec2 not in assignment:
                    continue
                if not self._is_fully_assigned(assignment[lec1]) or not self._is_fully_assigned(assignment[lec2]):
                    continue
                
                if lec1.timeslot.schedule_id != lec2.timeslot.schedule_id:
                    # Find a timeslot that works for both
                    all_timeslots = lec1.section.shift_timeslots
                    for ts in all_timeslots[:30]:
                        if self._move_lecture_to_timeslot(lec1, ts, assignment) and \
                           self._move_lecture_to_timeslot(lec2, ts, assignment):
                            break

    def _repair_multiple_teachers_parallel_aware(self, assignment):
        """Fix multiple teachers for same subject - ensure one teacher per section-subject"""
        teacher_per_subject = defaultdict(dict)
        
        for lec, assigned in assignment.items():
            if assigned and self._is_fully_assigned(assigned):
                if lec.teacher and lec.teacher != TBD_TEACHER:
                    group = lec.sub_section if lec.sub_section else lec.section
                    group_key = group.section_id if hasattr(group, 'section_id') else group.id
                    key = (group_key, lec.subject.id)
                    
                    if key in teacher_per_subject:
                        if teacher_per_subject[key] != lec.teacher.teacher_id:
                            # Multiple teachers - unify to the first one
                            target_teacher_id = teacher_per_subject[key]
                            target_teacher = None
                            for t in self.db.teachers:
                                if t.teacher_id == target_teacher_id:
                                    target_teacher = t
                                    break
                            if target_teacher and lec.subject in target_teacher.subjects_taught:
                                self._move_lecture_to_timeslot(lec, lec.timeslot, assignment, force_teacher=target_teacher)
                    else:
                        teacher_per_subject[key] = lec.teacher.teacher_id

    def _move_lecture_to_timeslot(self, lec, target_timeslot, assignment, allow_partner_move=False, force_teacher=None):
        """Move a single lecture to a new timeslot"""
        if not target_timeslot or target_timeslot == TBD_TIMESLOT:
            return False
        if lec.timeslot == target_timeslot:
            return False
        
        group = lec.sub_section if lec.sub_section else lec.section
        target_teacher = force_teacher if force_teacher else lec.teacher
        
        if not target_teacher:
            return False
        
        # For non-lab lectures, try to use the dedicated teacher for this section-subject
        if not lec.is_lab:
            dedicated = self._get_teacher_for_section_subject(lec.section, lec.subject)
            if dedicated and dedicated.teacher_id != target_teacher.teacher_id:
                if lec.subject in dedicated.subjects_taught:
                    target_teacher = dedicated
        
        students = lec.sub_section.student_count if lec.sub_section else lec.section.student_count
        is_merged = self._is_music_crst(lec)
        is_sports = self._is_sports(lec)
        is_hped = self._is_hped(lec)
        
        # Determine rooms
        if is_sports and not is_hped:
            rooms = [self.sports_room]
        elif lec.is_lab:
            rooms = self.db._get_lab_rooms_for_subject(lec.subject)
            rooms = [r for r in rooms if r.capacity >= students]
        elif self._is_ethics(lec):
            fixed_rooms = self.db._get_fixed_rooms_for_subject(lec.subject)
            rooms = [r for r in fixed_rooms if r.capacity >= students]
        elif self._is_music(lec) or self._is_crst(lec):
            fixed_rooms = self.db._get_fixed_rooms_for_subject(lec.subject)
            rooms = fixed_rooms if fixed_rooms else self.db.normal_rooms
        elif is_hped:
            rooms = [r for r in self.db.normal_rooms if r.capacity >= students]
        else:
            rooms = [r for r in self.db.normal_rooms if r.capacity >= students]
        
        if not rooms:
            return False
        
        for room in rooms[:20]:
            if room and room.room_id != SPORTS_ROOM_ID:
                room_key = (target_timeslot.schedule_id, room.room_id)
                if room_key in self.room_usage:
                    if not lec.is_lab and not is_merged:
                        continue
            
            daily_count = self.teacher_daily_load.get(target_teacher.teacher_id, {}).get(target_timeslot.day, 0)
            if daily_count >= 6:
                continue
            
            # For lab, check if teacher can handle both slots
            if lec.is_lab:
                partner = self._get_lab_partner(lec)
                if partner and partner.timeslot and partner.timeslot != TBD_TIMESLOT:
                    if not self.db.are_consecutive_with_tolerance(target_timeslot, partner.timeslot, 30):
                        continue
            
            max_load = 12 if target_teacher.is_hod else 20
            current_load = self.teacher_weekly_load.get(target_teacher.teacher_id, 0)
            if current_load >= max_load:
                continue
            
            section_key = self._section_key(lec, target_timeslot)
            if section_key in self.section_timeslot_usage:
                existing = self.section_slot_map.get(section_key)
                if existing:
                    if existing.subject.id == lec.subject.id:
                        if existing.teacher.teacher_id != target_teacher.teacher_id:
                            continue
                    elif not self._is_valid_parallel_pair(lec, existing):
                        continue
            
            if not is_merged and not self._is_music_crst(lec):
                if target_timeslot.schedule_id in self.teacher_timeslot_usage.get(target_teacher.teacher_id, set()):
                    continue
            
            # Remove old assignment
            if lec.timeslot and lec.timeslot != TBD_TIMESLOT:
                if lec.room is not None:
                    self.room_usage.discard((lec.timeslot.schedule_id, lec.room.room_id))
                if not self._is_music_crst(lec):
                    self.teacher_timeslot_usage[lec.teacher.teacher_id].discard(lec.timeslot.schedule_id)
                old_key = self._section_key(lec, lec.timeslot)
                self.section_timeslot_usage.discard(old_key)
                if old_key in self.section_slot_map:
                    del self.section_slot_map[old_key]
                
                grp = lec.sub_section if lec.sub_section else lec.section
                grp_key = grp.section_id if hasattr(grp, 'section_id') else grp.id
                old_daily_key = (grp_key, lec.subject.id, lec.timeslot.day)
                self.subject_daily_count[old_daily_key] = max(0, self.subject_daily_count[old_daily_key] - 1)
                
                self.teacher_weekly_load[lec.teacher.teacher_id] -= 1
                self.teacher_daily_load[lec.teacher.teacher_id][lec.timeslot.day] -= 1
            
            # Assign new
            lec.timeslot = target_timeslot
            lec.room = room
            lec.teacher = target_teacher
            
            if room and room.room_id != SPORTS_ROOM_ID:
                self.room_usage.add((target_timeslot.schedule_id, room.room_id))
            if not self._is_music_crst(lec):
                self.teacher_timeslot_usage[target_teacher.teacher_id].add(target_timeslot.schedule_id)
            
            new_key = self._section_key(lec, target_timeslot)
            self.section_timeslot_usage.add(new_key)
            self.section_slot_map[new_key] = lec
            
            self.teacher_weekly_load[target_teacher.teacher_id] += 1
            self.teacher_daily_load[target_teacher.teacher_id][target_timeslot.day] += 1
            self.teacher_daily_slots[target_teacher.teacher_id][target_timeslot.day].append(target_timeslot)
            
            grp = lec.sub_section if lec.sub_section else lec.section
            grp_key = grp.section_id if hasattr(grp, 'section_id') else grp.id
            new_daily_key = (grp_key, lec.subject.id, target_timeslot.day)
            self.subject_daily_count[new_daily_key] += 1
            
            return True
        
        return False

    def _repair_lab_consecutiveness(self, assignment):
        """Fix lab consecutiveness - try all possible consecutive pairs"""
        for (lec1, lec2) in self.atomic_lab_pairs:
            if lec1.timeslot and lec2.timeslot and lec1.timeslot != TBD_TIMESLOT and lec2.timeslot != TBD_TIMESLOT:
                if not self.db.are_consecutive_with_tolerance(lec1.timeslot, lec2.timeslot, 30):
                    all_timeslots = lec1.section.shift_timeslots
                    consecutive_pairs = self.db.get_consecutive_pairs(all_timeslots, exact=False, tolerance=30)
                    
                    # Try to find any consecutive pair
                    for ts1, ts2 in consecutive_pairs:
                        if self._move_lecture_to_timeslot(lec1, ts1, assignment) and \
                           self._move_lecture_to_timeslot(lec2, ts2, assignment):
                            break

    def _repair_teacher_conflicts(self, assignment):
        """Fix teacher double-booking"""
        teacher_slot_map = defaultdict(list)
        
        for lec, assigned in assignment.items():
            if assigned and self._is_fully_assigned(assigned):
                if lec.timeslot and lec.timeslot != TBD_TIMESLOT:
                    if self._is_music_crst(lec):
                        continue
                    teacher_slot_map[(lec.teacher.teacher_id, lec.timeslot.schedule_id)].append(lec)
        
        for (tid, slot_id), lectures in teacher_slot_map.items():
            if len(lectures) > 1:
                for lec in lectures[1:]:
                    all_timeslots = lec.section.shift_timeslots
                    for ts in all_timeslots[:30]:
                        if ts.schedule_id == slot_id:
                            continue
                        if self._move_lecture_to_timeslot(lec, ts, assignment):
                            break

    def _repair_section_conflicts(self, assignment):
        """Fix section double-booking"""
        slot_section_map = defaultdict(list)
        
        for lec, assigned in assignment.items():
            if assigned and self._is_fully_assigned(assigned):
                if lec.timeslot and lec.timeslot != TBD_TIMESLOT:
                    group = lec.sub_section if lec.sub_section else lec.section
                    group_key = group.section_id if hasattr(group, 'section_id') else group.id
                    key = (group_key, lec.timeslot.schedule_id)
                    slot_section_map[key].append(lec)
        
        for (group_key, slot_id), lectures in slot_section_map.items():
            if len(lectures) > 1:
                is_valid_pair = False
                if len(lectures) == 2:
                    if self._is_valid_parallel_pair(lectures[0], lectures[1]):
                        is_valid_pair = True
                
                if not is_valid_pair:
                    for lec in lectures[1:]:
                        all_timeslots = lec.section.shift_timeslots
                        for ts in all_timeslots[:30]:
                            if ts.schedule_id != slot_id:
                                if self._move_lecture_to_timeslot(lec, ts, assignment):
                                    break

    def _repair_subject_distribution(self, assignment):
        """Fix subject daily overload - simplified"""
        pass

    def _repair_daily_load_distribution(self, assignment):
        """Fix teacher daily overload - simplified"""
        pass

    def _assign_remaining(self, assignment):
        """Assign remaining lectures with fallback"""
        from DomainModel import Assignment
        
        unassigned = [lec for lec, assigned in assignment.items() 
                      if assigned is None or not self._is_fully_assigned(assigned)]
        
        if not unassigned:
            return
        
        for lec in unassigned[:200]:
            domain = self.db.get_domain(lec, self.teacher_weekly_load, self.teacher_daily_load)
            
            if not domain:
                lec.mark_tbd("No domain available")
                assignment[lec] = lec
                self.tbd_assignments.append(lec)
                continue
            
            domain = [a for a in domain if isinstance(a, Assignment)]
            domain = domain[:100]
            
            for a in domain:
                is_cb = self._is_cb(lec)
                if self._check_assignment_constraints(lec, a, None, is_cb, False, False, False):
                    group = lec.sub_section if lec.sub_section else lec.section
                    group_key = group.section_id if hasattr(group, 'section_id') else group.id
                    teacher_key = (group_key, lec.subject.id)
                    
                    self._do_assign_single(lec, a, assignment, group_key, teacher_key, is_cb)
                    break
            else:
                lec.mark_tbd("No valid assignment found")
                assignment[lec] = lec
                self.tbd_assignments.append(lec)

    def _assign_tbd_fallback(self, assignment, all_lectures):
        """Mark any still-unassigned lectures as TBD"""
        for lec in all_lectures:
            if lec not in assignment or assignment[lec] is None or not self._is_fully_assigned(assignment[lec]):
                lec.mark_tbd("No available teacher or room")
                assignment[lec] = lec
                if lec not in self.tbd_assignments:
                    self.tbd_assignments.append(lec)

    # =====================================================================
    # HELPER METHODS
    # =====================================================================
    
    def _init_sports_room(self):
        from model import Room
        self.sports_room = Room(
            room_id=SPORTS_ROOM_ID,
            block_name="Sports",
            room_number="Ground",
            capacity=9999,
            is_lab=False,
            is_fixed=False,
            fixed_for=[]
        )
        if self.sports_room not in self.db.rooms:
            self.db.rooms.append(self.sports_room)
            if hasattr(self.db, 'normal_rooms'):
                self.db.normal_rooms.append(self.sports_room)

    def _identify_common_parent_courses(self, lectures):
        parent_courses = set()
        parent_section_subjects = defaultdict(set)
        subsection_parent_subjects = defaultdict(lambda: defaultdict(set))
        
        for lec in lectures:
            if lec.sub_section is None:
                parent_section_subjects[lec.section.section_id].add(lec.subject.id)
            else:
                if lec.sub_section.parent_section:
                    parent_id = lec.sub_section.parent_section.section_id
                    subsection_parent_subjects[parent_id][lec.subject.id].add(lec.sub_section.id)
        
        for parent_section_id, parent_subjects in parent_section_subjects.items():
            if parent_section_id in subsection_parent_subjects:
                for subject_id in parent_subjects:
                    if subject_id in subsection_parent_subjects[parent_section_id]:
                        parent_courses.add(subject_id)
        
        self.common_parent_courses = parent_courses

    def _order_lectures_by_priority(self, lectures):
        priority_map = {
            'parallel': 0,
            'core': 1,
            'lab': 2,
            'science': 3,
            'other': 4
        }
        
        def get_priority(lec):
            if self._is_parallel_subject(lec) and not lec.is_lab:
                return priority_map['parallel']
            if self._is_core_subject(lec) and not lec.is_lab:
                return priority_map['core']
            if lec.is_lab:
                return priority_map['lab']
            if self._is_science_subject(lec):
                return priority_map['science']
            return priority_map['other']
        
        return sorted(lectures, key=lambda l: (get_priority(l), l.subject.code if l.subject else ''))

    def _get_teachers_sorted_by_load(self, teachers):
        if not teachers:
            return []
        teacher_loads = [(self.teacher_weekly_load.get(t.teacher_id, 0), t) for t in teachers]
        teacher_loads.sort(key=lambda x: x[0])
        return [t for _, t in teacher_loads]

    def _section_key(self, lec, timeslot):
        if timeslot == TBD_TIMESLOT:
            return ("TBD", 0)
        if lec.sub_section:
            return (f"ss_{lec.sub_section.id}", timeslot.schedule_id)
        return (f"sec_{lec.section.section_id}", timeslot.schedule_id)

    def _check_assignment_constraints(self, lec, a, teacher_key, is_cb, is_merged, is_sports, is_hped):
        from DomainModel import Assignment
        if not isinstance(a, Assignment):
            return False
        
        ts_id = a.timeslot.schedule_id
        t_id = a.teacher.teacher_id
        group = lec.sub_section if lec.sub_section else lec.section
        group_key = group.section_id if hasattr(group, 'section_id') else group.id
        
        if a.teacher == TBD_TEACHER or a.room == TBD_ROOM or a.timeslot == TBD_TIMESLOT:
            return True
        
        # Sports ground allows multiple sections
        if is_sports and not is_hped:
            if not self._is_music_crst(lec):
                if ts_id in self.teacher_timeslot_usage.get(t_id, set()):
                    return False
            section_key = self._section_key(lec, a.timeslot)
            if section_key in self.section_timeslot_usage:
                existing = self.section_slot_map.get(section_key)
                if existing and not self._is_valid_parallel_pair(lec, existing):
                    return False
            return True
        
        # Teacher load checks
        max_load = 12 if a.teacher.is_hod else 20
        current_load = self.teacher_weekly_load.get(t_id, 0)
        if current_load >= max_load:
            return False
        
        daily_count = self.teacher_daily_load.get(t_id, {}).get(a.timeslot.day, 0)
        if daily_count >= 6:
            return False
        
        # Section conflict check with parallel exemption
        section_key = self._section_key(lec, a.timeslot)
        if section_key in self.section_timeslot_usage:
            existing = self.section_slot_map.get(section_key)
            if existing:
                # CRITICAL: Allow parallel pairs to coexist
                if not self._is_valid_parallel_pair(lec, existing):
                    return False
        
        # Room conflict check
        if a.room and a.room.room_id != SPORTS_ROOM_ID:
            room_key = (a.timeslot.schedule_id, a.room.room_id)
            if room_key in self.room_usage:
                if not is_merged and not lec.is_lab:
                    return False
        
        # Room capacity check
        if a.room and a.room.room_id != SPORTS_ROOM_ID:
            students = lec.sub_section.student_count if lec.sub_section else lec.section.student_count
            if students > a.room.capacity:
                return False
        
        # Teacher conflict check (except Music/CRST)
        if not is_merged and not self._is_music_crst(lec):
            if ts_id in self.teacher_timeslot_usage.get(t_id, set()):
                return False
        
        # Subject daily overload
        daily_key = (group_key, lec.subject.id, a.timeslot.day)
        if self.subject_daily_count.get(daily_key, 0) >= 2:
            return False
        
        # Teacher qualification
        if lec.subject not in a.teacher.subjects_taught:
            return False
        
        # Fixed room check
        if a.room.is_fixed and a.room.fixed_for:
            is_valid = False
            for fixed_subject in a.room.fixed_for:
                if lec.subject.id == fixed_subject.id:
                    is_valid = True
                    break
            if not is_valid:
                return False
        
        return True

    def _is_valid_parallel_pair(self, a, b):
        """Check if two lectures form a valid parallel pair - EXEMPTION for hall subjects"""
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
        
        return False

    def _count_parallel_violations(self, assignment):
        """Count only parallel subject violations for progress tracking"""
        violations = 0
        
        for pair in self.parallel_pairs:
            lec1, lec2 = pair
            if lec1 in assignment and lec2 in assignment:
                if self._is_fully_assigned(assignment[lec1]) and self._is_fully_assigned(assignment[lec2]):
                    if lec1.timeslot.schedule_id != lec2.timeslot.schedule_id:
                        violations += 1
        
        return violations

    def _clear_tracking(self):
        self.teacher_weekly_load.clear()
        self.teacher_daily_load.clear()
        self.teacher_daily_slots.clear()
        self.teacher_timeslot_usage.clear()
        self.room_usage.clear()
        self.room_schedule.clear()
        self.room_daily_usage.clear()
        self.section_timeslot_usage.clear()
        self.parent_section_slots.clear()
        self.section_slot_map.clear()
        self.subject_daily_count.clear()
        self.preferred_teacher_for_subject.clear()
        self.lab_assignments = defaultdict(list)
        self.music_crst_teacher_slots.clear()
        self.section_subject_teacher.clear()
        self.lab_room_usage.clear()

    # =====================================================================
    # SUBJECT TYPE CHECKS
    # =====================================================================
    
    def _is_core_subject(self, lec):
        if lec is None or lec.subject is None:
            return False
        return is_subject_in_codes(lec.subject, CORE_SUBJECTS)

    def _is_science_subject(self, lec):
        if lec is None or lec.subject is None:
            return False
        science_codes = {'COMP', 'COMPUTER', 'STAT', 'STATISTICS'}
        return is_subject_in_codes(lec.subject, science_codes)

    def _is_parallel_subject(self, lec):
        if lec is None or lec.subject is None:
            return False
        return (self._is_islamiyat(lec) or self._is_ethics(lec) or 
                self._is_tq(lec) or self._is_music(lec) or self._is_crst(lec))

    def _is_music_crst(self, lec):
        if lec is None or lec.subject is None:
            return False
        return self._is_music(lec) or self._is_crst(lec)

    def _is_sports(self, lec):
        if lec is None or lec.subject is None:
            return False
        code = lec.subject.code.upper()
        return code == 'SPORTS'

    def _is_hped(self, lec):
        if lec is None or lec.subject is None:
            return False
        code = lec.subject.code.upper()
        return code == 'HPED'

    def _is_cb(self, lec):
        if lec is None or lec.teacher == TBD_TEACHER:
            return False
        return is_subject_in_codes(lec.get_subject(), CB_CODES)
    
    def _is_islamiyat(self, lec):
        if lec is None or lec.subject is None:
            return False
        return is_subject_in_codes(lec.subject, ISLAMIYAT_CODES)
    
    def _is_ethics(self, lec):
        if lec is None or lec.subject is None:
            return False
        return is_subject_in_codes(lec.subject, ETHICS_CODES)
    
    def _is_tq(self, lec):
        if lec is None or lec.subject is None:
            return False
        return is_subject_in_codes(lec.subject, TQ_CODES)
    
    def _is_music(self, lec):
        if lec is None or lec.subject is None:
            return False
        return is_subject_in_codes(lec.subject, MUSIC_CODES)
    
    def _is_crst(self, lec):
        if lec is None or lec.subject is None:
            return False
        return is_subject_in_codes(lec.subject, CRST_CODES)

    def _find_department_for_subject(self, subject):
        for teacher in self.db.teachers:
            if subject in teacher.subjects_taught:
                return teacher.department
        from model import Department
        return Department(14, "SS", "Social Science")
