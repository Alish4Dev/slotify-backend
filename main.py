#!/usr/bin/env python3

import sys
import csv
from collections import defaultdict
from TimetableGenerator import TimetableGenerator
from data import get_all_data
from Validator import Validator
from model import TBD_TEACHER, TBD_ROOM, TBD_TIMESLOT, is_fully_assigned


def export_to_csv(result, output_prefix="timetable"):
    """Export timetable and violation reports to CSV files."""
    
    print("\n📁 Exporting to CSV files...")
    
    # CSV 1: Complete Timetable - FILTER OUT TBD ASSIGNMENTS
    timetable_rows = []
    for lec, assigned in result['schedule'].items():
        if assigned and is_fully_assigned(assigned):
            group = assigned.sub_section if assigned.sub_section else assigned.section
            group_name = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
            
            ts = assigned.timeslot
            day_time = f"{ts.day.name[:3]} {ts.start_time.strftime('%H:%M')}-{ts.end_time.strftime('%H:%M')}"
            
            timetable_rows.append({
                'Section': group_name,
                'Subject': assigned.subject.name,
                'Subject_Code': assigned.subject.code,
                'Is_Lab': 'Yes' if assigned.is_lab else 'No',
                'Day': ts.day.name,
                'Start_Time': ts.start_time.strftime('%H:%M'),
                'End_Time': ts.end_time.strftime('%H:%M'),
                'Day_Time': day_time,
                'Room': f"{assigned.room.block_name} {assigned.room.room_number}",
                'Room_Capacity': assigned.room.capacity,
                'Teacher': assigned.teacher.teacher_name,
                'Teacher_Dept': assigned.teacher.department.name,
                'Teacher_HOD': 'Yes' if assigned.teacher.is_hod else 'No'
            })
    
    with open(f'{output_prefix}_timetable.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['Section', 'Subject', 'Subject_Code', 'Is_Lab', 'Day', 'Start_Time', 'End_Time', 'Day_Time', 'Room', 'Room_Capacity', 'Teacher', 'Teacher_Dept', 'Teacher_HOD'])
        writer.writeheader()
        writer.writerows(timetable_rows)
    print(f"  ✓ Exported {len(timetable_rows)} scheduled lectures to {output_prefix}_timetable.csv")
    
    # CSV 2: Unscheduled Lectures
    unscheduled_rows = []
    for lec, assigned in result['schedule'].items():
        if assigned and not is_fully_assigned(assigned):
            missing = []
            if assigned.timeslot is None or assigned.timeslot == TBD_TIMESLOT:
                missing.append('Timeslot')
            if assigned.room is None or assigned.room == TBD_ROOM:
                missing.append('Room')
            if assigned.teacher is None or assigned.teacher == TBD_TEACHER:
                missing.append('Teacher')
            
            group = assigned.sub_section if assigned.sub_section else assigned.section
            group_name = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
            
            unscheduled_rows.append({
                'Section': group_name,
                'Subject': assigned.subject.name,
                'Subject_Code': assigned.subject.code,
                'Is_Lab': 'Yes' if assigned.is_lab else 'No',
                'Assigned_Day': assigned.timeslot.day.name if assigned.timeslot and assigned.timeslot != TBD_TIMESLOT and hasattr(assigned.timeslot, 'day') else '',
                'Assigned_Start': assigned.timeslot.start_time.strftime('%H:%M') if assigned.timeslot and assigned.timeslot != TBD_TIMESLOT and hasattr(assigned.timeslot, 'start_time') else '',
                'Assigned_End': assigned.timeslot.end_time.strftime('%H:%M') if assigned.timeslot and assigned.timeslot != TBD_TIMESLOT and hasattr(assigned.timeslot, 'end_time') else '',
                'Assigned_Teacher': assigned.teacher.teacher_name if assigned.teacher and assigned.teacher != TBD_TEACHER and hasattr(assigned.teacher, 'teacher_name') else '',
                'Missing_Resources': ', '.join(missing),
                'Weekly_Lectures': assigned.group_subject.lecture_per_week,
                'Weekly_Labs': assigned.group_subject.lab_lecture_per_week
            })
    
    with open(f'{output_prefix}_unscheduled.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['Section', 'Subject', 'Subject_Code', 'Is_Lab', 'Assigned_Day', 'Assigned_Start', 'Assigned_End', 'Assigned_Teacher', 'Missing_Resources', 'Weekly_Lectures', 'Weekly_Labs'])
        writer.writeheader()
        writer.writerows(unscheduled_rows)
    print(f"  ✓ Exported {len(unscheduled_rows)} unscheduled lectures to {output_prefix}_unscheduled.csv")
    
    # CSV 3: Hard Violations
    violations = result.get('detailed_violations', {'hard_violations': [], 'soft_penalties': []})
    hard_violations = violations.get('hard_violations', [])
    
    violation_rows = []
    for v in hard_violations:
        violation_type = v[0] if len(v) > 0 else "UNKNOWN"
        description = str(v)
        
        violation_rows.append({
            'Violation_Type': violation_type,
            'Severity': 'HARD',
            'Description': description
        })
    
    with open(f'{output_prefix}_hard_violations.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['Violation_Type', 'Severity', 'Description'])
        writer.writeheader()
        writer.writerows(violation_rows)
    print(f"  ✓ Exported {len(violation_rows)} hard violations to {output_prefix}_hard_violations.csv")
    
    # CSV 4: Soft Penalties
    soft_penalties = violations.get('soft_penalties', [])
    
    penalty_rows = []
    for p in soft_penalties:
        penalty_type = p[0] if len(p) > 0 else "UNKNOWN"
        description = str(p)
        
        penalty_rows.append({
            'Penalty_Type': penalty_type,
            'Description': description
        })
    
    with open(f'{output_prefix}_soft_penalties.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['Penalty_Type', 'Description'])
        writer.writeheader()
        writer.writerows(penalty_rows)
    print(f"  ✓ Exported {len(penalty_rows)} soft penalties to {output_prefix}_soft_penalties.csv")
    
    # CSV 5: Teacher Workload Report
    teacher_load = defaultdict(lambda: {'count': 0, 'dept': '', 'name': '', 'is_hod': False, 'max_load': 0})
    for lec, assigned in result['schedule'].items():
        if assigned and assigned.teacher and assigned.timeslot and is_fully_assigned(assigned):
            tid = assigned.teacher.teacher_id
            teacher_load[tid]['count'] += 1
            teacher_load[tid]['dept'] = assigned.teacher.department.name
            teacher_load[tid]['name'] = assigned.teacher.teacher_name
            teacher_load[tid]['is_hod'] = assigned.teacher.is_hod
            teacher_load[tid]['max_load'] = 12 if assigned.teacher.is_hod else 20
    
    teacher_rows = []
    for tid, data in teacher_load.items():
        load = data['count']
        max_load = data['max_load']
        status = 'OVERLOAD' if load > max_load else ('UNDERLOAD' if load < (6 if data['is_hod'] else 16) else 'OK')
        teacher_rows.append({
            'Teacher_ID': tid,
            'Teacher_Name': data['name'],
            'Department': data['dept'],
            'Is_HOD': 'Yes' if data['is_hod'] else 'No',
            'Assigned_Lectures': load,
            'Max_Load': max_load,
            'Min_Expected': 6 if data['is_hod'] else 16,
            'Status': status
        })
    
    if teacher_rows:
        with open(f'{output_prefix}_teacher_workload.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['Teacher_ID', 'Teacher_Name', 'Department', 'Is_HOD', 'Assigned_Lectures', 'Max_Load', 'Min_Expected', 'Status'])
            writer.writeheader()
            writer.writerows(teacher_rows)
        print(f"  ✓ Exported {len(teacher_rows)} teacher records to {output_prefix}_teacher_workload.csv")
    
    # CSV 6: Section Summary Report
    section_stats = defaultdict(lambda: {'total': 0, 'assigned': 0, 'labs': 0, 'labs_assigned': 0})
    for lec, assigned in result['schedule'].items():
        if assigned:
            group = assigned.sub_section if assigned.sub_section else assigned.section
            group_name = group.section_name if hasattr(group, 'section_name') else (group.name if hasattr(group, 'name') else str(group))
            section_stats[group_name]['total'] += 1
            if assigned.is_lab:
                section_stats[group_name]['labs'] += 1
            if is_fully_assigned(assigned):
                section_stats[group_name]['assigned'] += 1
                if assigned.is_lab:
                    section_stats[group_name]['labs_assigned'] += 1
    
    section_rows = []
    for sec_name, stats in sorted(section_stats.items()):
        rate = (stats['assigned'] / stats['total'] * 100) if stats['total'] > 0 else 0
        lab_rate = (stats['labs_assigned'] / stats['labs'] * 100) if stats['labs'] > 0 else 100
        section_rows.append({
            'Section': sec_name,
            'Total_Lectures': stats['total'],
            'Scheduled': stats['assigned'],
            'Unscheduled': stats['total'] - stats['assigned'],
            'Success_Rate': f"{rate:.1f}%",
            'Total_Labs': stats['labs'],
            'Labs_Scheduled': stats['labs_assigned'],
            'Lab_Success_Rate': f"{lab_rate:.1f}%"
        })
    
    if section_rows:
        with open(f'{output_prefix}_section_summary.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['Section', 'Total_Lectures', 'Scheduled', 'Unscheduled', 'Success_Rate', 'Total_Labs', 'Labs_Scheduled', 'Lab_Success_Rate'])
            writer.writeheader()
            writer.writerows(section_rows)
        print(f"  ✓ Exported {len(section_rows)} section summaries to {output_prefix}_section_summary.csv")
    
    # CSV 7: Dynamic Teachers Created
    dynamic_teachers = result.get('teacher_shortages', {})
    dynamic_rows = []
    for dept, subjects in dynamic_teachers.items():
        for code, count in subjects.items():
            dynamic_rows.append({
                'Department': dept,
                'Subject_Code': code,
                'Teachers_Created': count
            })
    
    if dynamic_rows:
        with open(f'{output_prefix}_dynamic_teachers.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['Department', 'Subject_Code', 'Teachers_Created'])
            writer.writeheader()
            writer.writerows(dynamic_rows)
        print(f"  ✓ Exported {len(dynamic_rows)} dynamic teacher entries to {output_prefix}_dynamic_teachers.csv")
    
    return {
        'timetable': len(timetable_rows),
        'unscheduled': len(unscheduled_rows),
        'hard_violations': len(violation_rows),
        'soft_penalties': len(penalty_rows),
        'teachers': len(teacher_rows),
        'sections': len(section_rows),
        'dynamic_teachers': len(dynamic_rows)
    }


def main():
    print("\n" + "=" * 70)
    print("COLLEGE TIMETABLE GENERATION SYSTEM")
    print("WITH DYNAMIC TEACHER ALLOCATION & FULL CONSTRAINTS")
    print("=" * 70)

    try:
        print("\n[Step 1] Loading data...")
        data = get_all_data()

        sections  = data['sections']
        teachers  = data['teachers']
        rooms     = data['rooms']
        timeslots = data['timeslots']

        print(f"  ✓ Loaded {len(sections)} sections")
        print(f"  ✓ Loaded {len(teachers)} teachers (initial)")
        print(f"  ✓ Loaded {len(rooms)} rooms")
        print(f"  ✓ Loaded {len(timeslots)} timeslots")

        total_demand = 0
        for sec in sections:
            for gs in sec.group_subjects:
                total_demand += gs.lecture_per_week + gs.lab_lecture_per_week
            for ss in sec.sub_sections:
                for gs in ss.group_subjects:
                    total_demand += gs.lecture_per_week + gs.lab_lecture_per_week

        total_cap   = sum(t.weekly_work_load for t in teachers)
        hod_count   = sum(1 for t in teachers if t.is_hod)
        reg_count   = len(teachers) - hod_count

        print(f"\n  📊 Resource Analysis:")
        print(f"    Total lecture demand:          {total_demand} lectures/week")
        print(f"    Total teacher capacity:        {total_cap} lectures/week")
        print(f"    HODs (6–12 hrs/week):          {hod_count}")
        print(f"    Regular teachers (18–20 hrs):  {reg_count}")
        shortage = max(0, total_demand - total_cap)
        print(f"    Teacher shortage:              {shortage} lectures/week")
        print(f"    Estimated extra teachers:      {(shortage + 19) // 20}")

        print("\n[Step 2] Initializing timetable generator...")
        generator = TimetableGenerator(sections, teachers, rooms, timeslots)

        print("\n[Step 3] Generating timetable...")
        result = generator.generate()

        print("\n[Step 4] Validating schedule...")
        validator = Validator()
        valid_schedule = {k: v for k, v in result['schedule'].items()
                          if v is not None and is_fully_assigned(v)}
        validator.validate(valid_schedule)

        # Export to CSV
        csv_stats = export_to_csv(result, "timetable")

        print("\n" + "=" * 70)
        print("FINAL RESULTS")
        print("=" * 70)
        print(f"Success Rate:              {result['success_rate']:.2f}%")
        print(f"Total Lectures:            {result['total_lectures']}")
        print(f"Scheduled:                 {result['scheduled']}")
        print(f"Unscheduled (TBD):         {result['unscheduled']}")
        print(f"Hard Violations:           {result['violations_hard']}")
        print(f"Soft Penalties:            {result['violations_soft']}")
        print(f"Dynamic Teachers Created:  {result['dynamic_teachers_created']}")

        if result.get('teacher_shortages'):
            print("\n📋 TEACHER SHORTAGES BY DEPARTMENT:")
            print("-" * 50)
            for dept, subjects in result['teacher_shortages'].items():
                for code, count in subjects.items():
                    print(f"  {dept} - {code}: Created {count} additional teacher(s)")

        print("\n📁 CSV FILES GENERATED:")
        print("  - timetable_timetable.csv      (Complete schedule)")
        print("  - timetable_unscheduled.csv    (Unscheduled lectures)")
        print("  - timetable_hard_violations.csv (Hard constraint violations)")
        print("  - timetable_soft_penalties.csv  (Soft constraint penalties)")
        print("  - timetable_teacher_workload.csv (Teacher workload report)")
        print("  - timetable_section_summary.csv  (Section success rates)")
        if result.get('teacher_shortages'):
            print("  - timetable_dynamic_teachers.csv (Dynamic teachers created)")

        print("\n[Step 5] Schedule Summary by Section:")
        summary = generator.get_schedule_summary()
        if 'error' not in summary:
            worst = sorted(summary['section_stats'].items(),
                           key=lambda x: x[1]['assigned'] / max(x[1]['total'], 1))[:10]
            print("\n  Sections needing attention (lowest assignment rates):")
            for sec_name, stats in worst:
                rate = (stats['assigned'] / stats['total'] * 100) if stats['total'] > 0 else 0
                bar = "█" * int(rate / 10) + "░" * (10 - int(rate / 10))
                print(f"    {sec_name}: {stats['assigned']}/{stats['total']} ({rate:5.1f}%) {bar}")

        print("\n[Step 6] Sample Timetable (First 10 sections):")
        generator.print_timetable()

        return result

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return None


def test_small_dataset():
    print("\n" + "=" * 70)
    print("QUICK TEST WITH SMALL DATASET")
    print("=" * 70)
    try:
        data = get_all_data()
        test_sections = data['sections'][:5]
        print(f"  Testing with {len(test_sections)} sections: {[s.section_name for s in test_sections]}")
        generator = TimetableGenerator(
            test_sections,
            data['teachers'],
            data['rooms'],
            data['timeslots']
        )
        result = generator.generate()
        
        print(f"\n  Quick Test Results:")
        print(f"    Success Rate:  {result['success_rate']:.2f}%")
        print(f"    Scheduled:     {result['scheduled']}/{result['total_lectures']}")
        print(f"    Dynamic Teachers: {result['dynamic_teachers_created']}")
        print(f"    Hard Violations:  {result['violations_hard']}")
        
        export_to_csv(result, "test_timetable")
        
        return result
    except Exception as e:
        print(f"\n❌ Test Error: {e}")
        import traceback
        traceback.print_exc()
        return None


def run_with_custom_params(section_names=None):
    try:
        data = get_all_data()
        sections = data['sections']
        if section_names:
            sections = [s for s in sections if s.section_name in section_names]
            print(f"  Filtered to {len(sections)} sections")
        generator = TimetableGenerator(sections, data['teachers'], data['rooms'], data['timeslots'])
        result = generator.generate()
        export_to_csv(result, "custom_timetable")
        return result
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description='Timetable Generator with Full Constraints')
    parser.add_argument('--test', action='store_true', help='Run with small test dataset')
    parser.add_argument('--sections', nargs='+', help='Specific sections to generate')
    parser.add_argument('--output', default='timetable', help='Output CSV file prefix')
    args = parser.parse_args()

    if args.test:
        test_small_dataset()
    elif args.sections:
        run_with_custom_params(section_names=args.sections)
    else:
        main()
