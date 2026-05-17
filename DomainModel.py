# =====================================================================
# FILE: DomainModel.py (FIXED - Add tolerance parameter to get_consecutive_pairs)
# =====================================================================

from collections import defaultdict
from model import Teacher, Department, Timeslot, SubSection, Section, TBD_TIMESLOT, TBD_ROOM, TBD_TEACHER, is_tbd_assignment

SPORTS_ROOM_ID = 999

# Subject code normalization
CHEMISTRY_CODES = {'CHEM', 'CH', 'CHEMISTRY'}
PHYSICS_CODES = {'PHY', 'PHYSICS'}
BIOLOGY_CODES = {'BIO', 'BIOLOGY'}
COMPUTER_CODES = {'COMP', 'COMPUTER', 'CS'}
MATH_CODES = {'MATH', 'MATHEMATICS', 'MATHS'}
ETHICS_CODES = {'ETH', 'ETHICS', 'ET'}
MUSIC_CODES = {'MU', 'MUSIC'}
CRST_CODES = {'CRST', 'CHRISTIAN', 'CHRISTIAN STUDIES'}


class Assignment:
    def __init__(self, lecture, timeslot, room, teacher):
        self.lecture = lecture
        self.timeslot = timeslot
        self.room = room
        self.teacher = teacher
    
    def __repr__(self):
        return f"Assignment(lec={self.lecture.id}, ts={self.timeslot.schedule_id if self.timeslot else 'None'}, room={self.room.room_id if self.room else 'None'})"


class LabPairAssignment:
    def __init__(self, lecture1, lecture2, timeslot1, timeslot2, room, teacher):
        self.lecture1 = lecture1
        self.lecture2 = lecture2
        self.timeslot1 = timeslot1
        self.timeslot2 = timeslot2
        self.room = room
        self.teacher = teacher
    
    def __repr__(self):
        return f"LabPair(lec1={self.lecture1.id}, lec2={self.lecture2.id}, ts1={self.timeslot1.schedule_id}, ts2={self.timeslot2.schedule_id})"


class DomainModel:
    def __init__(self, sections, teachers, rooms, timeslots):
        self.sections = sections
        self.teachers = teachers
        self.rooms = rooms
        self.timeslots = timeslots

        self.teacher_map = defaultdict(list)
        for teacher in teachers:
            for subject in teacher.subjects_taught:
                self.teacher_map[subject.id].append(teacher)

        # Lab rooms - Don't restrict capacity artificially
        self.lab_rooms = [r for r in rooms if r.is_lab]
        self.normal_rooms = [r for r in rooms if not r.is_lab and not r.is_fixed and r.room_id != SPORTS_ROOM_ID]
        
        # Fixed rooms
        self.fixed_ethics_rooms = []
        self.fixed_music_rooms = []
        self.fixed_crst_rooms = []
        
        for room in rooms:
            for subject in room.fixed_for:
                code = subject.code.upper()
                if code in ETHICS_CODES:
                    self.fixed_ethics_rooms.append(room)
                elif code in MUSIC_CODES:
                    self.fixed_music_rooms.append(room)
                elif code in CRST_CODES:
                    self.fixed_crst_rooms.append(room)
        
        # Pre-categorize lab rooms by subject
        self.chem_labs = []
        self.physics_labs = []
        self.bio_labs = []
        self.computer_labs = []
        
        for r in self.lab_rooms:
            if r.fixed_for:
                for s in r.fixed_for:
                    code = s.code.upper()
                    if any(c in code for c in CHEMISTRY_CODES):
                        self.chem_labs.append(r)
                    elif any(c in code for c in PHYSICS_CODES):
                        self.physics_labs.append(r)
                    elif any(c in code for c in BIOLOGY_CODES):
                        self.bio_labs.append(r)
                    elif any(c in code for c in COMPUTER_CODES):
                        self.computer_labs.append(r)
        
        # If no labs found by fixed_for, use all labs as fallback
        if not self.chem_labs and self.lab_rooms:
            self.chem_labs = self.lab_rooms.copy()
        if not self.physics_labs and self.lab_rooms:
            self.physics_labs = self.lab_rooms.copy()
        if not self.bio_labs and self.lab_rooms:
            self.bio_labs = self.lab_rooms.copy()
        if not self.computer_labs and self.lab_rooms:
            self.computer_labs = self.lab_rooms.copy()
        
        print(f"\n📊 LAB ROOMS DETECTED:")
        print(f"  - Chemistry Labs: {len(self.chem_labs)}")
        print(f"  - Physics Labs: {len(self.physics_labs)}")
        print(f"  - Biology Labs: {len(self.bio_labs)}")
        print(f"  - Computer Labs: {len(self.computer_labs)}")
        print(f"  - Total Lab Rooms: {len(self.lab_rooms)}")
        
        self.counter = 0
        self.room_assignments = defaultdict(set)

        self.dynamic_teachers = []
        self.teacher_counter = max((t.teacher_id for t in teachers), default=0) + 1
        self.teacher_shortage_report = defaultdict(lambda: defaultdict(int))
        
        self.all_lectures = []

    def _get_lab_rooms_for_subject(self, subject):
        """Get lab rooms for subject - ALLOW ALL LABS FOR FLEXIBILITY"""
        code = subject.code.upper()
        
        # For lab scheduling, allow any lab room of the right type
        # But don't restrict - labs can be scheduled in any lab room
        if any(c in code for c in CHEMISTRY_CODES):
            return self.chem_labs.copy() if self.chem_labs else self.lab_rooms.copy()
        elif any(c in code for c in PHYSICS_CODES):
            return self.physics_labs.copy() if self.physics_labs else self.lab_rooms.copy()
        elif any(c in code for c in BIOLOGY_CODES):
            return self.bio_labs.copy() if self.bio_labs else self.lab_rooms.copy()
        elif any(c in code for c in COMPUTER_CODES):
            return self.computer_labs.copy() if self.computer_labs else self.lab_rooms.copy()
        
        # Fallback to all lab rooms
        return self.lab_rooms.copy()

    def _get_fixed_rooms_for_subject(self, subject):
        code = subject.code.upper()
        
        if code in ETHICS_CODES:
            return self.fixed_ethics_rooms.copy()
        elif code in MUSIC_CODES:
            return self.fixed_music_rooms.copy()
        elif code in CRST_CODES:
            return self.fixed_crst_rooms.copy()
        
        return []

    def build_lectures(self):
        from lesson import Lesson
        lectures = []
        for sec in self.sections:
            for gs in sec.group_subjects:
                for i in range(gs.lecture_per_week):
                    lesson = Lesson(self.counter, sec, gs.subject, gs, i, False)
                    lesson.subject_combinations = sec.subject_combinations.copy()
                    lectures.append(lesson)
                    self.counter += 1
                for i in range(gs.lab_lecture_per_week):
                    lesson = Lesson(self.counter, sec, gs.subject, gs, i, True)
                    lesson.subject_combinations = sec.subject_combinations.copy()
                    lectures.append(lesson)
                    self.counter += 1
            for ss in sec.sub_sections:
                for gs in ss.group_subjects:
                    for i in range(gs.lecture_per_week):
                        lesson = Lesson(self.counter, sec, gs.subject, gs, i, False)
                        lesson.sub_section = ss
                        all_combos = sec.subject_combinations.copy()
                        for sc in ss.subject_combinations:
                            if sc not in all_combos:
                                all_combos.append(sc)
                        lesson.subject_combinations = all_combos
                        lectures.append(lesson)
                        self.counter += 1
                    for i in range(gs.lab_lecture_per_week):
                        lesson = Lesson(self.counter, sec, gs.subject, gs, i, True)
                        lesson.sub_section = ss
                        all_combos = sec.subject_combinations.copy()
                        for sc in ss.subject_combinations:
                            if sc not in all_combos:
                                all_combos.append(sc)
                        lesson.subject_combinations = all_combos
                        lectures.append(lesson)
                        self.counter += 1
        return lectures

    def add_dynamic_teacher(self, department, subject, workload=20):
        new_id = self.teacher_counter
        self.teacher_counter += 1
        name = f"DYNAMIC_{department.code}_{subject.code}_{new_id}"
        new_teacher = Teacher(new_id, name, department, workload)
        new_teacher.add_subject_taught(subject)
        try:
            from data import cb
            new_teacher.add_subject_taught(cb)
        except ImportError:
            from model import Subject
            cb_subject = Subject(19, "Character Building", "CB", False)
            new_teacher.add_subject_taught(cb_subject)
        self.dynamic_teachers.append(new_teacher)
        self.teachers.append(new_teacher)
        self.teacher_map[subject.id].append(new_teacher)
        self.teacher_shortage_report[department.name][subject.code] += 1
        return new_teacher

    def _find_department_for_subject(self, subject):
        for teacher in self.teachers:
            if subject in teacher.subjects_taught:
                return teacher.department
        code = subject.code.upper()
        mapping = {
            tuple(CHEMISTRY_CODES): (2, "CHEM", "Chemistry"),
            tuple(PHYSICS_CODES): (13, "PHY", "Physics"),
            tuple(BIOLOGY_CODES): (1, "BIO", "Biology"),
            tuple(MATH_CODES): (11, "MATH", "Mathematics"),
            tuple(COMPUTER_CODES): (5, "COMP", "Computer"),
            ('ENGLISH', 'ENG'): (6, "ENG", "English"),
        }
        for codes, dept_info in mapping.items():
            if code in codes:
                from model import Department
                return Department(*dept_info)
        from model import Department
        return Department(14, "SS", "Social Science")

    def are_consecutive_exact(self, a: Timeslot, b: Timeslot) -> bool:
        """Check if timeslots are exactly consecutive"""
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

    def get_consecutive_pairs(self, timeslots, exact=True, tolerance=5):
        """Get consecutive pairs with optional tolerance"""
        pairs = []
        if len(timeslots) < 2:
            return []
        
        # Get all possible consecutive pairs for lab scheduling
        for i in range(len(timeslots) - 1):
            if exact:
                if self.are_consecutive_exact(timeslots[i], timeslots[i + 1]):
                    pairs.append((timeslots[i], timeslots[i + 1]))
            else:
                if self.are_consecutive_with_tolerance(timeslots[i], timeslots[i + 1], tolerance):
                    pairs.append((timeslots[i], timeslots[i + 1]))
        
        return pairs

    def _get_lab_pair_domain(self, lecture, current_teacher_loads=None, current_teacher_daily=None):
        """Get possible lab pair assignments - FIXED to be more flexible"""
        counterpart = None
        group = lecture.sub_section if lecture.sub_section else lecture.section
        
        for other in self.all_lectures:
            if other is lecture:
                continue
            if other.is_lab and other.subject.id == lecture.subject.id:
                other_group = other.sub_section if other.sub_section else other.section
                if other_group == group:
                    counterpart = other
                    break
        
        if not counterpart:
            return []
        
        if lecture.index > counterpart.index:
            lecture, counterpart = counterpart, lecture
        
        students = lecture.sub_section.student_count if lecture.sub_section else lecture.section.student_count
        
        teachers = self.teacher_map.get(lecture.subject.id, [])
        
        if not teachers:
            dept = self._find_department_for_subject(lecture.subject)
            if dept:
                new_teacher = self.add_dynamic_teacher(dept, lecture.subject, 20)
                teachers = [new_teacher]
            else:
                return []
        
        # Get lab rooms - allow any lab room of the right type
        rooms = self._get_lab_rooms_for_subject(lecture.subject)
        rooms = [r for r in rooms if r.capacity >= students]
        
        if not teachers or not rooms:
            return []
        
        # Get ALL possible consecutive pairs across ALL days
        all_timeslots = lecture.section.shift_timeslots
        consecutive_pairs = self.get_consecutive_pairs(all_timeslots, exact=False, tolerance=30)  # Use tolerance for flexibility
        
        assignments = []
        for ts1, ts2 in consecutive_pairs:
            for teacher in teachers:
                for room in rooms:
                    assignments.append(LabPairAssignment(
                        lecture, counterpart, ts1, ts2, room, teacher
                    ))
        
        return assignments

    def is_music_or_crst(self, subject):
        if subject is None:
            return False
        code = subject.code.upper()
        return code in MUSIC_CODES or code in CRST_CODES

    def get_domain(self, lecture, current_teacher_loads=None, current_teacher_daily=None):
        all_timeslots = lecture.section.shift_timeslots.copy()
        
        # LAB LECTURES
        if lecture.is_lab:
            consecutive_pairs = self.get_consecutive_pairs(all_timeslots, exact=False, tolerance=30)
            if consecutive_pairs:
                return self._get_lab_pair_domain(lecture, current_teacher_loads, current_teacher_daily)
            else:
                # If no consecutive pairs, still allow lab scheduling (not ideal but better than TBD)
                pass
        
        # NON-LAB LECTURES
        timeslots = all_timeslots
        
        subject_code = lecture.subject.code.upper()
        is_cb = subject_code in ('CB', 'CHARACTER BUILDING')
        is_ethics = subject_code in ETHICS_CODES
        is_music = subject_code in MUSIC_CODES
        is_crst = subject_code in CRST_CODES
        is_sports = subject_code == 'SPORTS'
        is_hped = subject_code == 'HPED'
        
        # TEACHER SELECTION
        teachers = self.teacher_map.get(lecture.subject.id, [])
        
        if not teachers:
            for teacher in self.teachers:
                if lecture.subject in teacher.subjects_taught:
                    teachers.append(teacher)
            
            if not teachers:
                dept = self._find_department_for_subject(lecture.subject)
                if dept:
                    new_teacher = self.add_dynamic_teacher(dept, lecture.subject, 20)
                    teachers = [new_teacher]
                else:
                    return []
        
        # ROOM SELECTION
        rooms = []
        students = (lecture.sub_section.student_count 
                    if lecture.sub_section else lecture.section.student_count)
        
        if is_sports:
            from model import Room
            sports_room = Room(SPORTS_ROOM_ID, "Sports", "Ground", 9999, False, False, [])
            rooms = [sports_room]
        elif is_hped:
            rooms = [r for r in self.normal_rooms if r.capacity >= students]
        elif lecture.is_lab:
            rooms = self._get_lab_rooms_for_subject(lecture.subject)
            if not rooms:
                return []
        elif is_ethics:
            fixed_rooms = self._get_fixed_rooms_for_subject(lecture.subject)
            if not fixed_rooms:
                return []
            rooms = [r for r in fixed_rooms if r.capacity >= students]
        elif is_music or is_crst:
            fixed_rooms = self._get_fixed_rooms_for_subject(lecture.subject)
            if not fixed_rooms:
                return []
            rooms = [r for r in fixed_rooms if r.capacity >= students]
        else:
            rooms = [r for r in self.normal_rooms if r.capacity >= students]
        
        if not timeslots:
            return []
        if not teachers:
            return []
        if not rooms:
            return []
        
        return [Assignment(lecture, ts, r, t)
                for ts in timeslots
                for t in teachers
                for r in rooms]

    def generate_all_domains(self, lectures, current_teacher_loads=None, current_teacher_daily=None):
        self.all_lectures = lectures
        return {lec: self.get_domain(lec, current_teacher_loads, current_teacher_daily)
                for lec in lectures}

    def mark_room_used(self, timeslot, room):
        if room:
            self.room_assignments[(timeslot.schedule_id, room.room_id)].add(True)

    def is_room_available(self, timeslot, room):
        if not room:
            return True
        return (timeslot.schedule_id, room.room_id) not in self.room_assignments

    def get_teacher_shortage_report(self):
        return dict(self.teacher_shortage_report)
