# =====================================================================
# FILE: RepairEngine.py (OPTIMIZED - No infinite loops)
# =====================================================================

import random
from collections import defaultdict
from model import is_tbd_assignment, is_fully_assigned


class RepairEngine:

    def __init__(self, domain_builder, constraint_checker):
        self.db = domain_builder
        self.cc = constraint_checker

    def repair(self, schedule, room_usage, section_timeslot_usage, teacher_timeslot_usage, 
               teacher_weekly_load, teacher_daily_load, iterations=5000):
        """Repair the schedule by reassigning conflicting lectures - OPTIMIZED"""
        print("Running integrated repair...")

        # Collect lectures that need repair
        lectures_to_repair = [
            lec for lec in schedule.values()
            if lec is not None and not is_fully_assigned(lec)
        ]

        if not lectures_to_repair:
            print("  No lectures need repair")
            return schedule

        print(f"  Repairing {len(lectures_to_repair)} lectures...")

        # Build mapping from lecture to its assignment for quick lookup
        assignment_map = {lec: lec for lec in schedule.values() if lec is not None}

        # Track progress
        previous_repaired = 0
        
        for iteration in range(iterations):
            # Count currently repaired
            currently_repaired = sum(1 for lec in lectures_to_repair if is_fully_assigned(lec))
            
            if iteration % 500 == 0:
                print(f"    Repair iteration {iteration}: {currently_repaired}/{len(lectures_to_repair)} repaired")
            
            # Find currently unassigned lectures
            unassigned = [lec for lec in lectures_to_repair if not is_fully_assigned(lec)]
            
            if not unassigned:
                print(f"  ✓ All lectures repaired after {iteration} iterations!")
                break
            
            # Limit to 50 per batch for performance
            batch = unassigned[:50]
            repaired_this_batch = 0
            
            # Shuffle for randomness
            random.shuffle(batch)
            
            for lec in batch:
                # Get fresh domain for this lecture
                domain = self.db.get_domain(lec, teacher_weekly_load, teacher_daily_load)
                if not domain:
                    continue
                
                # Limit domain size for performance
                if len(domain) > 200:
                    domain = domain[:200]
                
                # Shuffle for variety
                random.shuffle(domain)
                
                for candidate in domain[:100]:
                    from DomainModel import Assignment
                    if not isinstance(candidate, Assignment):
                        continue
                    
                    # Fast constraint checks
                    # 1. Room conflict
                    room_key = (candidate.timeslot.schedule_id, candidate.room.room_id)
                    if room_key in room_usage:
                        continue
                    
                    # 2. Section conflict
                    sec_key = self._section_key(lec, candidate.timeslot)
                    if sec_key in section_timeslot_usage:
                        # Check if existing lecture is a valid parallel pair
                        existing_lec = None
                        for other in schedule.values():
                            if other and other.timeslot and other.timeslot.schedule_id == candidate.timeslot.schedule_id:
                                other_group = other.sub_section if other.sub_section else other.section
                                lec_group = lec.sub_section if lec.sub_section else lec.section
                                if other_group == lec_group:
                                    existing_lec = other
                                    break
                        if existing_lec and not self._is_valid_parallel_pair(lec, existing_lec):
                            continue
                        elif existing_lec:
                            # Valid parallel pair - allow
                            pass
                        else:
                            continue
                    
                    # 3. Teacher conflict (except Music/CRST)
                    if not self.db.is_music_or_crst(lec.subject):
                        if candidate.timeslot.schedule_id in teacher_timeslot_usage.get(candidate.teacher.teacher_id, set()):
                            continue
                    
                    # 4. Daily load check
                    daily_count = teacher_daily_load.get(candidate.teacher.teacher_id, {}).get(candidate.timeslot.day, 0)
                    if daily_count >= 6:
                        continue
                    
                    # 5. Weekly load check
                    max_load = 12 if candidate.teacher.is_hod else 20
                    current_load = teacher_weekly_load.get(candidate.teacher.teacher_id, 0)
                    if current_load >= max_load:
                        continue
                    
                    # Store old values for rollback
                    old_ts, old_room, old_teacher = lec.timeslot, lec.room, lec.teacher
                    old_room_key = None
                    if old_ts and old_room:
                        old_room_key = (old_ts.schedule_id, old_room.room_id)
                    old_sec_key = None
                    if old_ts:
                        old_sec_key = self._section_key(lec, old_ts)
                    
                    # Apply new assignment
                    lec.timeslot = candidate.timeslot
                    lec.room = candidate.room
                    lec.teacher = candidate.teacher
                    
                    # Quick global check (limited scope)
                    conflict_found = False
                    for other in schedule.values():
                        if other is None or other == lec or other.timeslot is None:
                            continue
                        if other.timeslot.schedule_id == candidate.timeslot.schedule_id:
                            other_group = other.sub_section if other.sub_section else other.section
                            lec_group = lec.sub_section if lec.sub_section else lec.section
                            if other_group == lec_group:
                                if not self._is_valid_parallel_pair(lec, other):
                                    conflict_found = True
                                    break
                            # Check teacher conflict (already checked above but double-check)
                            if other.teacher == candidate.teacher and not self.db.is_music_or_crst(lec.subject):
                                conflict_found = True
                                break
                            # Check room conflict (already checked above)
                            if other.room == candidate.room:
                                conflict_found = True
                                break
                    
                    if not conflict_found:
                        # Update tracking structures
                        if old_room_key:
                            room_usage.discard(old_room_key)
                        if old_sec_key and old_sec_key in section_timeslot_usage:
                            section_timeslot_usage.discard(old_sec_key)
                        
                        room_usage.add(room_key)
                        section_timeslot_usage.add(sec_key)
                        
                        # Update teacher tracking
                        if old_teacher:
                            teacher_weekly_load[old_teacher.teacher_id] = max(0, teacher_weekly_load.get(old_teacher.teacher_id, 0) - 1)
                            if old_ts:
                                old_daily = teacher_daily_load.get(old_teacher.teacher_id, {})
                                if old_ts.day in old_daily:
                                    old_daily[old_ts.day] = max(0, old_daily[old_ts.day] - 1)
                                if not self.db.is_music_or_crst(lec.subject) and old_ts:
                                    teacher_timeslot_usage.get(old_teacher.teacher_id, set()).discard(old_ts.schedule_id)
                        
                        teacher_weekly_load[candidate.teacher.teacher_id] = teacher_weekly_load.get(candidate.teacher.teacher_id, 0) + 1
                        teacher_daily_load[candidate.teacher.teacher_id][candidate.timeslot.day] = teacher_daily_load[candidate.teacher.teacher_id].get(candidate.timeslot.day, 0) + 1
                        if not self.db.is_music_or_crst(lec.subject):
                            teacher_timeslot_usage[candidate.teacher.teacher_id].add(candidate.timeslot.schedule_id)
                        
                        assignment_map[lec] = lec
                        repaired_this_batch += 1
                        break
                    else:
                        # Rollback
                        lec.timeslot = old_ts
                        lec.room = old_room
                        lec.teacher = old_teacher
            
            # Check if we're making progress
            if repaired_this_batch == 0 and iteration > 1000:
                print(f"  ⚠️ No progress in repair after {iteration} iterations. Stopping.")
                break
            
            # Early exit if we've repaired most
            if currently_repaired > len(lectures_to_repair) * 0.9:
                print(f"  ✓ Reached 90% repair rate. Stopping early.")
                break

        final_repaired = sum(1 for lec in lectures_to_repair if is_fully_assigned(lec))
        print(f"  Successfully repaired: {final_repaired}/{len(lectures_to_repair)}")
        return assignment_map

    def _section_key(self, lec, timeslot):
        if timeslot is None:
            return ("none", 0)
        if lec.sub_section:
            return (f"ss_{lec.sub_section.id}", timeslot.schedule_id)
        return (f"sec_{lec.section.section_id}", timeslot.schedule_id)

    def _is_valid_parallel_pair(self, a, b):
        """Check if two lectures form a valid parallel pair"""
        if a is None or b is None:
            return False
        
        # Use the same logic as constraint checker
        code_a = a.subject.code.upper()
        code_b = b.subject.code.upper()
        
        islamiyat_codes = {'ISL', 'ISLAMIYAT', 'ISLAMIC'}
        ethics_codes = {'ETH', 'ETHICS', 'ET', 'ETHIC'}
        tq_codes = {'TQ', 'TRANSLATION OF QURAN', 'QURAN'}
        music_codes = {'MU', 'MUSIC', 'MUSICAL'}
        crst_codes = {'CRST', 'CHRISTIAN', 'CHRISTIAN STUDIES', 'CRS'}
        
        is_islamiyat_a = code_a in islamiyat_codes
        is_islamiyat_b = code_b in islamiyat_codes
        is_ethics_a = code_a in ethics_codes
        is_ethics_b = code_b in ethics_codes
        
        if (is_islamiyat_a and is_ethics_b) or (is_islamiyat_b and is_ethics_a):
            return True
        
        is_tq_a = code_a in tq_codes
        is_tq_b = code_b in tq_codes
        is_music_a = code_a in music_codes
        is_music_b = code_b in music_codes
        is_crst_a = code_a in crst_codes
        is_crst_b = code_b in crst_codes
        
        if (is_tq_a and is_music_b) or (is_tq_b and is_music_a):
            return True
        
        if (is_tq_a and is_crst_b) or (is_tq_b and is_crst_a):
            return True
        
        return False
