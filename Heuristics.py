# =====================================================================
# FILE: Heuristics.py
# =====================================================================

class Heuristics:

    def __init__(self):
        self._domain_sizes = {}
        self._violation_weights = {
            'parallel': 100,
            'lab': 50,
            'teacher_load': 30,
            'daily_load': 40,
            'consecutive_4': 60,
            'subject_consecutive_3': 50,
            'subject_daily': 30,
        }

    def set_domain_sizes(self, domain_sizes_dict):
        self._domain_sizes = domain_sizes_dict

    def select_variable(self, unassigned, all_lectures):
        if not unassigned:
            return None

        def get_domain_size(lecture):
            return self._domain_sizes.get(lecture.id, float("inf"))

        # MRV: choose variable with smallest domain
        return min(unassigned, key=get_domain_size)

    def order_values(self, domain):
        if not domain:
            return []
        
        # Sort values by heuristic quality
        def value_quality(a):
            score = 0
            # Prefer values that don't create conflicts
            if hasattr(a, 'timeslot') and hasattr(a, 'teacher'):
                # Lower load is better
                if hasattr(a.teacher, 'weekly_work_load'):
                    score += a.teacher.weekly_work_load
            return score
        
        return sorted(domain, key=value_quality)
