from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, List

@dataclass
class TeacherRequirement:
    department: str
    subject: str
    current_teachers: int
    required_teachers: int
    shortage: int
    total_lectures: int
    max_workload: int

class TeacherRequirementAnalyzer:
    def __init__(self, sections, teachers):
        self.sections = sections
        self.teachers = teachers
        self.WEEKLY_MAX_LOAD = 20
        
    def analyze(self) -> Dict[str, List[TeacherRequirement]]:
        lectures_needed = defaultdict(int)
        for section in self.sections:
            for gs in section.group_subjects:
                lectures_needed[(gs.subject.id, gs.subject.code, gs.subject.name)] += gs.lecture_per_week
                lectures_needed[(gs.subject.id, gs.subject.code, gs.subject.name)] += gs.lab_lecture_per_week
            
            for ss in section.sub_sections:
                for gs in ss.group_subjects:
                    lectures_needed[(gs.subject.id, gs.subject.code, gs.subject.name)] += gs.lecture_per_week
                    lectures_needed[(gs.subject.id, gs.subject.code, gs.subject.name)] += gs.lab_lecture_per_week
        
        teacher_capacity = defaultdict(lambda: {'count': 0, 'total_load': 0})
        for teacher in self.teachers:
            dept = teacher.department.name
            teacher_capacity[dept]['count'] += 1
            teacher_capacity[dept]['total_load'] += teacher.weekly_work_load
            
            for subject in teacher.subjects_taught:
                key = (dept, subject.code, subject.name)
                teacher_capacity[key]['count'] += 1
                teacher_capacity[key]['total_load'] += teacher.weekly_work_load
        
        requirements = defaultdict(list)
        
        for (subject_id, subject_code, subject_name), needed in lectures_needed.items():
            depts_teaching = set()
            for teacher in self.teachers:
                if teacher.subjects_taught and any(s.id == subject_id for s in teacher.subjects_taught):
                    depts_teaching.add(teacher.department.name)
            
            for dept in depts_teaching:
                key = (dept, subject_code, subject_name)
                current_teachers = teacher_capacity[key]['count']
                required_teachers = max(1, (needed + self.WEEKLY_MAX_LOAD - 1) // self.WEEKLY_MAX_LOAD)
                shortage = max(0, required_teachers - current_teachers)
                
                req = TeacherRequirement(
                    department=dept,
                    subject=f"{subject_code} - {subject_name}",
                    current_teachers=current_teachers,
                    required_teachers=required_teachers,
                    shortage=shortage,
                    total_lectures=needed,
                    max_workload=self.WEEKLY_MAX_LOAD
                )
                requirements[dept].append(req)
        
        return requirements
    
    def print_report(self, requirements: Dict[str, List[TeacherRequirement]]):
        print("\n" + "=" * 80)
        print("TEACHER REQUIREMENT ANALYSIS REPORT")
        print("=" * 80)
        
        total_shortage = 0
        total_needed = 0
        
        for dept, reqs in sorted(requirements.items()):
            dept_shortage = sum(r.shortage for r in reqs)
            dept_needed = sum(r.required_teachers for r in reqs)
            total_shortage += dept_shortage
            total_needed += dept_needed
            
            print(f"\n📚 DEPARTMENT: {dept}")
            print("-" * 70)
            print(f"{'Subject':<35} {'Current':<10} {'Required':<10} {'Shortage':<10} {'Lectures'}")
            print("-" * 70)
            
            for req in sorted(reqs, key=lambda x: x.shortage, reverse=True):
                if req.shortage > 0:
                    print(f"⚠️  {req.subject:<35} {req.current_teachers:<10} {req.required_teachers:<10} {req.shortage:<10} {req.total_lectures}")
                else:
                    print(f"✓  {req.subject:<35} {req.current_teachers:<10} {req.required_teachers:<10} {req.shortage:<10} {req.total_lectures}")
        
        print("\n" + "=" * 80)
        print(f"SUMMARY: Total additional teachers needed: {total_shortage}")
        print(f"Total teacher positions required: {total_needed}")
        print("=" * 80)
        
        return total_shortage
