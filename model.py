# =====================================================================
# FILE: model.py (FIXED - Workload 20/12, CB as normal subject)
# =====================================================================
from dataclasses import dataclass, field
from datetime import time
from enum import Enum
from typing import List, Optional


@dataclass
class Session:
    session_id: int
    name: str


@dataclass
class AcademicYear:
    academic_year_id: int
    name: str
    session: Session


@dataclass
class Group:
    id: int
    name: str
    academic_year: AcademicYear


class DayOfWeek(Enum):
    MONDAY = 1
    TUESDAY = 2
    WEDNESDAY = 3
    THURSDAY = 4
    FRIDAY = 5
    SATURDAY = 6
    SUNDAY = 7


class Shift(Enum):
    MORNING = "MORNING"
    AFTERNOON = "AFTERNOON"
    EVENING = "EVENING"


@dataclass
class Timeslot:
    schedule_id: int
    shift: Shift
    day: DayOfWeek
    start_time: time
    end_time: time
    slot_index: int = 0

    def __hash__(self):
        return hash(self.schedule_id)

    def __eq__(self, other):
        return isinstance(other, Timeslot) and self.schedule_id == other.schedule_id

    def get_duration_minutes(self):
        s = self.start_time.hour * 60 + self.start_time.minute
        e = self.end_time.hour * 60 + self.end_time.minute
        return e - s


@dataclass
class Subject:
    id: int
    name: str
    code: str
    lab_course: bool = False
    is_alternative: bool = False
    alternative_group: str = ""

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return isinstance(other, Subject) and self.id == other.id
    
    def get_normalized_code(self) -> str:
        """Get normalized uppercase code for comparison"""
        return self.code.upper()


@dataclass
class SubjectCombination:
    id: int
    subject1: Subject
    subject2: Subject


@dataclass
class GroupSubject:
    id: int
    subject: Subject
    group: Group
    lecture_per_week: int
    lab_lecture_per_week: int = 0


@dataclass
class Department:
    department_id: int
    code: str
    name: str


@dataclass
class Teacher:
    teacher_id: int
    teacher_name: str
    department: Department
    weekly_work_load: int
    is_hod: bool = False
    max_daily_load: int = 6
    subjects_taught: List[Subject] = field(default_factory=list)

    def __post_init__(self):
        if self.is_hod:
            self.weekly_work_load = min(self.weekly_work_load, 12)
            self.weekly_work_load = max(self.weekly_work_load, 6)
        else:
            self.weekly_work_load = min(self.weekly_work_load, 20)
            self.weekly_work_load = max(self.weekly_work_load, 18)

    def add_subject_taught(self, subject: Subject):
        if subject not in self.subjects_taught:
            self.subjects_taught.append(subject)

    def __hash__(self):
        return hash(self.teacher_id)

    def __eq__(self, other):
        return isinstance(other, Teacher) and self.teacher_id == other.teacher_id


@dataclass
class Room:
    room_id: int
    block_name: str
    room_number: str
    capacity: int
    is_lab: bool = False
    is_fixed: bool = False
    fixed_for: List[Subject] = field(default_factory=list)

    def __hash__(self):
        return hash(self.room_id)

    def __eq__(self, other):
        return isinstance(other, Room) and self.room_id == other.room_id
    
    @property
    def display_name(self):
        return f"{self.block_name} {self.room_number}"


@dataclass
class Section:
    section_id: int
    section_name: str
    group: Group
    shift_timeslots: List[Timeslot]
    advisor: Optional[Teacher] = None
    student_count: int = 45
    group_subjects: List[GroupSubject] = field(default_factory=list)
    sub_sections: List['SubSection'] = field(default_factory=list)
    subject_combinations: List[SubjectCombination] = field(default_factory=list)
    _teacher_assignments: dict = field(default_factory=dict, repr=False)

    def add_group_subject(self, gs: GroupSubject):
        if gs not in self.group_subjects:
            self.group_subjects.append(gs)

    def add_sub_section(self, ss: 'SubSection'):
        if ss not in self.sub_sections:
            self.sub_sections.append(ss)
            ss.parent_section = self

    def add_subject_combination(self, sc: SubjectCombination):
        if sc not in self.subject_combinations:
            self.subject_combinations.append(sc)

    def get_teacher_for_subject(self, subject_id):
        return self._teacher_assignments.get(subject_id)

    def set_teacher_for_subject(self, subject_id, teacher):
        self._teacher_assignments[subject_id] = teacher

    @property
    def name(self):
        return self.section_name

    @property
    def id(self):
        return self.section_id

    def __hash__(self):
        return hash(self.section_id)

    def __eq__(self, other):
        return isinstance(other, Section) and self.section_id == other.section_id


@dataclass
class SubSection:
    id: int
    name: str
    parent_section: Optional[Section] = None
    student_count: int = 0
    group_subjects: List[GroupSubject] = field(default_factory=list)
    subject_combinations: List[SubjectCombination] = field(default_factory=list)

    def add_group_subject(self, gs: GroupSubject):
        if gs not in self.group_subjects:
            self.group_subjects.append(gs)

    def add_subject_combination(self, sc: SubjectCombination):
        if sc not in self.subject_combinations:
            self.subject_combinations.append(sc)

    @property
    def section_id(self):
        return self.id

    @property
    def section_name(self):
        return self.name

    def get_all_subjects(self):
        """Get all subjects taught in this subsection including parent section"""
        subjects = set()
        for gs in self.group_subjects:
            subjects.add(gs.subject)
        return subjects

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return isinstance(other, SubSection) and self.id == other.id


@dataclass
class LessonData:
    lesson_id: int
    subject: Subject
    teacher: Teacher
    timeslot: Timeslot
    room: Room
    is_lab: bool = False


@dataclass
class Assignment:
    assignment_id: int
    subject: Subject
    teacher: Teacher
    due_date: str
    total_marks: int


# TBD Flag Object - Not a string, behaves like a flag
class TBDTimeslot:
    """Special marker for unscheduled lectures - acts as a flag, not a real timeslot"""
    def __init__(self):
        self.day = None
        self.start_time = None
        self.end_time = None
        self.schedule_id = -1
    
    def __eq__(self, other):
        return isinstance(other, TBDTimeslot)
    
    def __hash__(self):
        return hash("TBD_TIMESLOT")
    
    def __str__(self):
        return "TBD-Timeslot"


class TBDRoom:
    """Special marker used when teacher + timeslot are fixed but no real room is free."""
    def __init__(self):
        self.room_id = -1
        self.block_name = "TBD"
        self.room_number = "Room"
        self.display_name = "TBD-Room"
        self.capacity = 9999
        self.is_lab = False
        self.is_fixed = False
        self.fixed_for = []
    
    def __eq__(self, other):
        return isinstance(other, TBDRoom)
    
    def __hash__(self):
        return hash("TBD_ROOM")
    
    def __str__(self):
        return "TBD-Room"


class TBDTeacher:
    """Special marker for unscheduled lectures"""
    def __init__(self):
        self.teacher_id = -1
        self.teacher_name = "TBD-Teacher"
        self.department = None
        self.subjects_taught = []
    
    def __eq__(self, other):
        return isinstance(other, TBDTeacher)
    
    def __hash__(self):
        return hash("TBD_TEACHER")
    
    def __str__(self):
        return "TBD-Teacher"


# Create singleton instances
TBD_TIMESLOT = TBDTimeslot()
TBD_ROOM = TBDRoom()
TBD_TEACHER = TBDTeacher()


def is_tbd_assignment(lesson) -> bool:
    """True only when the lecture still lacks a real timeslot or teacher.

    A TBD room is allowed in production: it means the lecture is scheduled
    with a valid timeslot and teacher, but the room needs manual allocation.
    """
    if lesson is None:
        return True
    if lesson.timeslot is None or lesson.timeslot == TBD_TIMESLOT:
        return True
    if lesson.teacher is None or lesson.teacher == TBD_TEACHER:
        return True
    return False


def has_tbd_room(lesson) -> bool:
    return lesson is not None and (lesson.room is None or lesson.room == TBD_ROOM)


def is_fully_assigned(lesson) -> bool:
    """Scheduled means teacher + timeslot are valid. Room may be TBD_ROOM."""
    if lesson is None:
        return False
    if lesson.timeslot is None or lesson.timeslot == TBD_TIMESLOT:
        return False
    if lesson.teacher is None or lesson.teacher == TBD_TEACHER:
        return False
    if not hasattr(lesson.timeslot, 'day') or lesson.timeslot.day is None:
        return False
    # Room can be TBD_ROOM; that is still a scheduled lecture needing room allocation.
    return True
