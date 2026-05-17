# =====================================================================
# FILE: Validator.py (FIXED - Standardized TBD detection)
# =====================================================================

from collections import defaultdict
from model import TBD_TEACHER, TBD_ROOM, TBD_TIMESLOT, is_tbd_assignment


class Validator:

    def validate(self, schedule):
        teacher_map = defaultdict(list)
        room_map = defaultdict(list)
        section_map = defaultdict(list)
        violations = []

        for lec, a in schedule.items():
            if not a:
                continue
            
            # SKIP TBD ASSIGNMENTS using standardized function
            if is_tbd_assignment(a):
                continue
            
            # Skip if timeslot is not a Timeslot object
            if not hasattr(a.timeslot, 'day') or a.timeslot.day is None:
                continue

            ts_key = (a.timeslot.day, a.timeslot.start_time)

            if a.teacher and a.teacher != TBD_TEACHER:
                # EXEMPTION: Music and CRST teachers can teach multiple sections
                code = a.subject.code.upper()
                is_music_crst = code in ('MU', 'MUSIC') or code.startswith('MU') or code in ('CRST', 'CHRISTIAN') or code.startswith('CRS')
                
                if not is_music_crst:
                    teacher_key = (a.teacher.teacher_id, a.teacher.teacher_name, ts_key)
                    teacher_map[teacher_key].append((a, a.section.section_name, a.subject.code))

            if a.room and a.room != TBD_ROOM:
                code = a.subject.code.upper()

                shared_room_subject = (
                    code.startswith("MU")
                    or code.startswith("CRS")
                    or code.startswith("SPORT")
                )

                if not shared_room_subject:
                    room_key = (a.room.room_id, a.room.room_number, ts_key)
                    room_map[room_key].append(
                        (a, a.section.section_name, a.subject.code)
                    )
                

            group = a.sub_section if a.sub_section else a.section
            if hasattr(group, 'section_id'):
                group_id = group.section_id
                group_name = group.section_name
            else:
                group_id = group.id
                group_name = group.name
            section_key = (group_id, group_name, ts_key)
            section_map[section_key].append(
                (a, a.section.section_name, a.subject.code)
            )

        teacher_violations = self._detect_conflicts_with_details(teacher_map, "Teacher clash")
        room_violations = self._detect_conflicts_with_details(room_map, "Room clash")
        section_violations = self._detect_conflicts_with_details(section_map, "Section clash")
        
        violations = teacher_violations + room_violations + section_violations

        print("\nVALIDATION REPORT")
        print("=" * 50)

        if not violations:
            print("✓ No clashes found!")
        else:
            print(f"✖ Violations found: {len(violations)}")
            print("\nDetailed violations:")
            print("-" * 50)
            for v in violations[:20]:
                print(f"  {v}")

        return violations

    def _detect_conflicts_with_details(self, mapping, label):
        violations = []

        for key, items in mapping.items():
            if len(items) <= 1:
                continue

            # Allowed section overlap: Islamiyat/Ethics and TQ/Music/CRST.
            if label == "Section clash" and self._is_valid_parallel_group([item[0] for item in items]):
                continue

            if len(key) == 3:
                id_val, name_val, ts_key = key
                day, start_time = ts_key
                section_info = []
                for item in items:
                    lec, sec_name, subject_code = item
                    section_info.append(f"{sec_name} ({subject_code})")

                violations.append(
                    f"{label}: {name_val} at {day} {start_time} - "
                    f"Conflicting sections: {', '.join(section_info)}"
                )
            else:
                violations.append(f"{label} at {key} (conflict with {len(items)} lectures)")

        return violations

    def _code(self, lecture):
        return lecture.subject.code.upper().replace('.', '').strip() if lecture and lecture.subject else ""

    def _is_valid_parallel_group(self, lectures):
        if len(lectures) <= 1:
            return True
        codes = {self._code(l) for l in lectures}
        # Islamiyat + Ethics only
        if codes <= {'ISL', 'ISLAMIYAT', 'ISLAMIC', 'ETH', 'ETHICS', 'ET', 'ETHIC'}:
            return any(c.startswith('ISL') for c in codes) and any(c.startswith('ETH') for c in codes)
        # TQ may run with Music/CRST. Do not allow Music+CRST without TQ unless intended.
        tq = any(c.startswith('TQ') or 'QURAN' in c for c in codes)
        others_ok = all(c.startswith('TQ') or 'QURAN' in c or c.startswith('MU') or c.startswith('MUS') or c.startswith('CRST') or c.startswith('CRS') for c in codes)
        return tq and others_ok

    def _is_valid_parallel_pair(self, a, b):
        """Check if two lectures form a valid parallel pair"""
        if a is None or b is None:
            return False
        
        code_a = a.subject.code.upper()
        code_b = b.subject.code.upper()
        
        # Islamiyat + Ethics
        islamiyat_codes = {'ISL', 'ISLAMIYAT', 'ISLAMIC'}
        ethics_codes = {'ETH', 'ETHICS', 'ET', 'ETHIC'}
        
        is_islamiyat_a = code_a in islamiyat_codes
        is_islamiyat_b = code_b in islamiyat_codes
        is_ethics_a = code_a in ethics_codes
        is_ethics_b = code_b in ethics_codes
        
        if (is_islamiyat_a and is_ethics_b) or (is_islamiyat_b and is_ethics_a):
            return True
        
        # TQ + Music
        tq_codes = {'TQ', 'TRANSLATION OF QURAN', 'QURAN'}
        music_codes = {'MU', 'MUSIC', 'MUSICAL'}
        
        is_tq_a = code_a in tq_codes
        is_tq_b = code_b in tq_codes
        is_music_a = code_a in music_codes
        is_music_b = code_b in music_codes
        
        if (is_tq_a and is_music_b) or (is_tq_b and is_music_a):
            return True
        
        # TQ + CRST
        crst_codes = {'CRST', 'CHRISTIAN', 'CHRISTIAN STUDIES', 'CRS'}
        is_crst_a = code_a in crst_codes
        is_crst_b = code_b in crst_codes
        
        if (is_tq_a and is_crst_b) or (is_tq_b and is_crst_a):
            return True
        
        return False
