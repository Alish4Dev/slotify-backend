# =====================================================================
# FILE: lesson.py (FIXED - TBD as flag objects)
# =====================================================================

from model import TBD_TIMESLOT, TBD_ROOM, TBD_TEACHER, is_tbd_assignment, is_fully_assigned


class Lesson:
    def __init__(self, lesson_id, section, subject, group_subject, index, is_lab):
        self.id = lesson_id
        self.section = section
        self.subject = subject
        self.group_subject = group_subject
        self.index = index
        self.is_lab = is_lab
        self.timeslot = None
        self.room = None
        self.teacher = None
        self.sub_section = None
        self.subject_combinations = []
        self._tbd_reason = None

    def get_subject(self):
        return self.subject
    
    def is_subsection_lesson(self):
        return self.sub_section is not None
    
    def get_subject_combinations(self):
        if self.sub_section and self.sub_section.subject_combinations:
            return self.sub_section.subject_combinations
        return self.section.subject_combinations
    
    def mark_tbd(self, reason):
        """Mark this lesson as TBD (To Be Determined)"""
        self._tbd_reason = reason
        self.timeslot = TBD_TIMESLOT
        self.room = TBD_ROOM
        self.teacher = TBD_TEACHER
    
    @property
    def is_tbd(self):
        """Check if lesson is marked as TBD"""
        return is_tbd_assignment(self)
    
    def is_fully_assigned(self):
        """Check if lecture has real assignments (not TBD)"""
        return is_fully_assigned(self)
