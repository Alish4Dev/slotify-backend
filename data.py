from datetime import time
from model import *


# =====================================================================
# 1. SESSION & ACADEMIC YEARS
# =====================================================================
session = Session(1, "2025-2026")
year1 = AcademicYear(1, "First Year", session)
year2 = AcademicYear(2, "Second Year", session)


# =====================================================================
# 2. GROUPS
# =====================================================================
g1 = Group(1, "Pre-Engineering", year1)
g2 = Group(2, "Pre-Medical", year1)
g3 = Group(3, "ICS", year1)
g4 = Group(4, "ICOM", year1)
g5 = Group(5, "FA", year1)
g6 = Group(6, "Pre-Engineering", year2)
g7 = Group(7, "Pre-Medical", year2)
g8 = Group(8, "ICS", year2)
g9 = Group(9, "ICOM", year2)
g10 = Group(10, "FA", year2)


# =====================================================================
# 3. SHIFTS
# =====================================================================
morning = Shift.MORNING
afternoon = Shift.AFTERNOON


# =====================================================================
# 4. TIMESLOTS
# =====================================================================

morning_1 = [
    Timeslot(1, morning, DayOfWeek.MONDAY, time(8, 0), time(8, 50)),
    Timeslot(2, morning, DayOfWeek.MONDAY, time(8, 55), time(9, 45)),
    Timeslot(3, morning, DayOfWeek.MONDAY, time(9, 50), time(10, 40)),
    Timeslot(4, morning, DayOfWeek.MONDAY, time(10, 45), time(11, 35)),
    Timeslot(5, morning, DayOfWeek.MONDAY, time(11, 40), time(12, 30)),
    Timeslot(6, morning, DayOfWeek.MONDAY, time(12, 35), time(13, 25)),
    Timeslot(7, morning, DayOfWeek.MONDAY, time(13, 30), time(14, 20)),
    Timeslot(8, morning, DayOfWeek.MONDAY, time(14, 25), time(15, 15)),
    Timeslot(9, morning, DayOfWeek.TUESDAY, time(8, 0), time(8, 50)),
    Timeslot(10, morning, DayOfWeek.TUESDAY, time(8, 55), time(9, 45)),
    Timeslot(11, morning, DayOfWeek.TUESDAY, time(9, 50), time(10, 40)),
    Timeslot(12, morning, DayOfWeek.TUESDAY, time(10, 45), time(11, 35)),
    Timeslot(13, morning, DayOfWeek.TUESDAY, time(11, 40), time(12, 30)),
    Timeslot(14, morning, DayOfWeek.TUESDAY, time(12, 35), time(13, 25)),
    Timeslot(15, morning, DayOfWeek.TUESDAY, time(13, 30), time(14, 20)),
    Timeslot(16, morning, DayOfWeek.TUESDAY, time(14, 25), time(15, 15)),
    Timeslot(17, morning, DayOfWeek.WEDNESDAY, time(8, 0), time(8, 50)),
    Timeslot(18, morning, DayOfWeek.WEDNESDAY, time(8, 55), time(9, 45)),
    Timeslot(19, morning, DayOfWeek.WEDNESDAY, time(9, 50), time(10, 40)),
    Timeslot(20, morning, DayOfWeek.WEDNESDAY, time(10, 45), time(11, 35)),
    Timeslot(21, morning, DayOfWeek.WEDNESDAY, time(11, 40), time(12, 30)),
    Timeslot(22, morning, DayOfWeek.WEDNESDAY, time(12, 35), time(13, 25)),
    Timeslot(23, morning, DayOfWeek.WEDNESDAY, time(13, 30), time(14, 20)),
    Timeslot(24, morning, DayOfWeek.WEDNESDAY, time(14, 25), time(15, 15)),
    Timeslot(25, morning, DayOfWeek.THURSDAY, time(8, 0), time(8, 50)),
    Timeslot(26, morning, DayOfWeek.THURSDAY, time(8, 55), time(9, 45)),
    Timeslot(27, morning, DayOfWeek.THURSDAY, time(9, 50), time(10, 40)),
    Timeslot(28, morning, DayOfWeek.THURSDAY, time(10, 45), time(11, 35)),
    Timeslot(29, morning, DayOfWeek.THURSDAY, time(11, 40), time(12, 30)),
    Timeslot(30, morning, DayOfWeek.THURSDAY, time(12, 35), time(13, 25)),
    Timeslot(31, morning, DayOfWeek.THURSDAY, time(13, 30), time(14, 20)),
    Timeslot(32, morning, DayOfWeek.THURSDAY, time(14, 25), time(15, 15)),
    Timeslot(33, morning, DayOfWeek.FRIDAY, time(8, 0), time(8, 50)),
    Timeslot(34, morning, DayOfWeek.FRIDAY, time(8, 55), time(9, 45)),
    Timeslot(35, morning, DayOfWeek.FRIDAY, time(9, 50), time(10, 40)),
    Timeslot(36, morning, DayOfWeek.FRIDAY, time(10, 45), time(11, 35)),
    Timeslot(37, morning, DayOfWeek.FRIDAY, time(11, 40), time(12, 30)),
]

morning_2 = [
    Timeslot(38, morning, DayOfWeek.MONDAY, time(9, 50), time(10, 40)),
    Timeslot(39, morning, DayOfWeek.MONDAY, time(10, 45), time(11, 35)),
    Timeslot(40, morning, DayOfWeek.MONDAY, time(11, 40), time(12, 30)),
    Timeslot(41, morning, DayOfWeek.MONDAY, time(12, 35), time(13, 25)),
    Timeslot(42, morning, DayOfWeek.MONDAY, time(13, 30), time(14, 20)),
    Timeslot(43, morning, DayOfWeek.MONDAY, time(14, 25), time(15, 15)),
    Timeslot(44, morning, DayOfWeek.MONDAY, time(15, 20), time(16, 10)),
    Timeslot(45, morning, DayOfWeek.TUESDAY, time(9, 50), time(10, 40)),
    Timeslot(46, morning, DayOfWeek.TUESDAY, time(10, 45), time(11, 35)),
    Timeslot(47, morning, DayOfWeek.TUESDAY, time(11, 40), time(12, 30)),
    Timeslot(48, morning, DayOfWeek.TUESDAY, time(12, 35), time(13, 25)),
    Timeslot(49, morning, DayOfWeek.TUESDAY, time(13, 30), time(14, 20)),
    Timeslot(50, morning, DayOfWeek.TUESDAY, time(14, 25), time(15, 15)),
    Timeslot(51, morning, DayOfWeek.TUESDAY, time(15, 20), time(16, 10)),
    Timeslot(52, morning, DayOfWeek.WEDNESDAY, time(9, 50), time(10, 40)),
    Timeslot(53, morning, DayOfWeek.WEDNESDAY, time(10, 45), time(11, 35)),
    Timeslot(54, morning, DayOfWeek.WEDNESDAY, time(11, 40), time(12, 30)),
    Timeslot(55, morning, DayOfWeek.WEDNESDAY, time(12, 35), time(13, 25)),
    Timeslot(56, morning, DayOfWeek.WEDNESDAY, time(13, 30), time(14, 20)),
    Timeslot(57, morning, DayOfWeek.WEDNESDAY, time(14, 25), time(15, 15)),
    Timeslot(58, morning, DayOfWeek.WEDNESDAY, time(15, 20), time(16, 10)),
    Timeslot(59, morning, DayOfWeek.THURSDAY, time(9, 50), time(10, 40)),
    Timeslot(60, morning, DayOfWeek.THURSDAY, time(10, 45), time(11, 35)),
    Timeslot(61, morning, DayOfWeek.THURSDAY, time(11, 40), time(12, 30)),
    Timeslot(62, morning, DayOfWeek.THURSDAY, time(12, 35), time(13, 25)),
    Timeslot(63, morning, DayOfWeek.THURSDAY, time(13, 30), time(14, 20)),
    Timeslot(64, morning, DayOfWeek.THURSDAY, time(14, 25), time(15, 15)),
    Timeslot(65, morning, DayOfWeek.THURSDAY, time(15, 20), time(16, 10)),
    Timeslot(66, morning, DayOfWeek.FRIDAY, time(8, 0), time(8, 50)),
    Timeslot(67, morning, DayOfWeek.FRIDAY, time(8, 55), time(9, 45)),
    Timeslot(68, morning, DayOfWeek.FRIDAY, time(9, 50), time(10, 40)),
    Timeslot(69, morning, DayOfWeek.FRIDAY, time(10, 45), time(11, 35)),
    Timeslot(70, morning, DayOfWeek.FRIDAY, time(11, 40), time(12, 30)),
]

afternoon_1 = [
    Timeslot(71, afternoon, DayOfWeek.MONDAY, time(10, 45), time(11, 35)),
    Timeslot(72, afternoon, DayOfWeek.MONDAY, time(11, 40), time(12, 30)),
    Timeslot(73, afternoon, DayOfWeek.MONDAY, time(12, 35), time(13, 25)),
    Timeslot(74, afternoon, DayOfWeek.MONDAY, time(13, 30), time(14, 20)),
    Timeslot(75, afternoon, DayOfWeek.MONDAY, time(14, 55), time(15, 40)),
    Timeslot(76, afternoon, DayOfWeek.MONDAY, time(15, 40), time(16, 25)),
    Timeslot(77, afternoon, DayOfWeek.MONDAY, time(16, 25), time(17, 10)),
    Timeslot(78, afternoon, DayOfWeek.MONDAY, time(17, 10), time(17, 55)),
    Timeslot(79, afternoon, DayOfWeek.TUESDAY, time(10, 45), time(11, 35)),
    Timeslot(80, afternoon, DayOfWeek.TUESDAY, time(11, 40), time(12, 30)),
    Timeslot(81, afternoon, DayOfWeek.TUESDAY, time(12, 35), time(13, 25)),
    Timeslot(82, afternoon, DayOfWeek.TUESDAY, time(13, 30), time(14, 20)),
    Timeslot(83, afternoon, DayOfWeek.TUESDAY, time(14, 55), time(15, 40)),
    Timeslot(84, afternoon, DayOfWeek.TUESDAY, time(15, 40), time(16, 25)),
    Timeslot(85, afternoon, DayOfWeek.TUESDAY, time(16, 25), time(17, 10)),
    Timeslot(86, afternoon, DayOfWeek.TUESDAY, time(17, 10), time(17, 55)),
    Timeslot(87, afternoon, DayOfWeek.WEDNESDAY, time(10, 45), time(11, 35)),
    Timeslot(88, afternoon, DayOfWeek.WEDNESDAY, time(11, 40), time(12, 30)),
    Timeslot(89, afternoon, DayOfWeek.WEDNESDAY, time(12, 35), time(13, 25)),
    Timeslot(90, afternoon, DayOfWeek.WEDNESDAY, time(13, 30), time(14, 20)),
    Timeslot(91, afternoon, DayOfWeek.WEDNESDAY, time(14, 55), time(15, 40)),
    Timeslot(92, afternoon, DayOfWeek.WEDNESDAY, time(15, 40), time(16, 25)),
    Timeslot(93, afternoon, DayOfWeek.WEDNESDAY, time(16, 25), time(17, 10)),
    Timeslot(94, afternoon, DayOfWeek.WEDNESDAY, time(17, 10), time(17, 55)),
    Timeslot(95, afternoon, DayOfWeek.THURSDAY, time(10, 45), time(11, 35)),
    Timeslot(96, afternoon, DayOfWeek.THURSDAY, time(11, 40), time(12, 30)),
    Timeslot(97, afternoon, DayOfWeek.THURSDAY, time(12, 35), time(13, 25)),
    Timeslot(98, afternoon, DayOfWeek.THURSDAY, time(13, 30), time(14, 20)),
    Timeslot(99, afternoon, DayOfWeek.THURSDAY, time(14, 55), time(15, 40)),
    Timeslot(100, afternoon, DayOfWeek.THURSDAY, time(15, 40), time(16, 25)),
    Timeslot(101, afternoon, DayOfWeek.THURSDAY, time(16, 25), time(17, 10)),
    Timeslot(102, afternoon, DayOfWeek.THURSDAY, time(17, 10), time(17, 55)),
    Timeslot(103, afternoon, DayOfWeek.FRIDAY, time(14, 00), time(14, 50)),
    Timeslot(104, afternoon, DayOfWeek.FRIDAY, time(14, 50), time(15, 40)),
    Timeslot(105, afternoon, DayOfWeek.FRIDAY, time(15, 40), time(16, 30)),
    Timeslot(106, afternoon, DayOfWeek.FRIDAY, time(16, 30), time(17, 20)),
    Timeslot(110, afternoon, DayOfWeek.FRIDAY, time(17, 10), time(17, 55)),
    Timeslot(107, afternoon, DayOfWeek.FRIDAY, time(17, 20), time(18, 10)),
]

all_timeslots = morning_1 + morning_2 + afternoon_1

print("=" * 55)
print(f"  TOTAL TIMESLOTS: {len(all_timeslots)}")
print(f"  MORNING SLOTS (early): {len(morning_1)}")
print(f"  MORNING SLOTS (late): {len(morning_2)}")
print(f"  AFTERNOON SLOTS: {len(afternoon_1)}")
print("=" * 55, "\n")


# =====================================================================
# 5. SUBJECTS
# =====================================================================
english = Subject(1, "English", "Eng", False)
urdu = Subject(2, "Urdu", "Urdu", False)
islamiyat = Subject(3, "Islamiyat", "Isl", False)
tq = Subject(4, "Translation of Quran", "TQ", False)
ethics = Subject(5, "Ethics", "Eth", False)
pkst = Subject(6, "Pakistan Studies", "PKST", False)
chemistry = Subject(7, "Chemistry", "Chem", True)
physics = Subject(8, "Physics", "Phy", True)
biology = Subject(9, "Biology", "Bio", True)
math = Subject(10, "Mathematics", "Math", False)
computer = Subject(11, "Computer", "Comp", True)
economics = Subject(12, "Economics", "Econ", False)
acct = Subject(13, "Accounting", "Acct", False)
bmath = Subject(14, "Business Math", "BMath", False)
commerce = Subject(15, "Commerce", "Com", False)
banking = Subject(16, "Banking", "Bank", False)
comm_geo = Subject(17, "Commercial Geography", "ComGeo", False)
stat = Subject(18, "Statistics", "Stat", False)
cb = Subject(19, "Character Building", "CB", False)
music = Subject(20, "Music", "Mus", False)
sports = Subject(21, "Sports", "Sports", False)
crst = Subject(22, "Christian Studies", "CRST", False)
eng_lit = Subject(23, "English Literature", "Eng.Lit", False)
urdu_el = Subject(24, "Urdu Elective", "Urdu El.", False)
geo = Subject(25, "Geography", "Geo", False)
pysc = Subject(26, "Psychology", "Psyc", False)
history = Subject(27, "History", "Hist", False)
civics = Subject(28, "Civics", "Cvs", False)
education = Subject(29, "Education", "Edu", False)
hped = Subject(30, "Physical Education", "HPED", False)
socl = Subject(31, "Sociology", "Socl", False)
persian = Subject(32, "Persian", "Per", False)
comm_prac = Subject(33, "Commercial Practice", "Com.Prac", False)


# =====================================================================
# 6. SUBJECT COMBINATIONS
# =====================================================================
sc1 = SubjectCombination(1, islamiyat, ethics)
sc2 = SubjectCombination(2, tq, music)
sc3 = SubjectCombination(3, tq, crst)
subject_combinations = [sc1, sc2, sc3]


# =====================================================================
# 7. GROUP SUBJECTS - FIRST YEAR PRE ENGINEERING
# =====================================================================
eng1Sub1 = GroupSubject(1, english, g1, 3, 0)
eng1Sub2 = GroupSubject(2, urdu, g1, 3, 0)
eng1Sub3 = GroupSubject(3, math, g1, 4, 0)
eng1Sub4 = GroupSubject(4, chemistry, g1, 4, 2)
eng1Sub5 = GroupSubject(5, physics, g1, 4, 2)
eng1Sub6 = GroupSubject(6, tq, g1, 2, 0)
eng1Sub7 = GroupSubject(7, islamiyat, g1, 2, 0)
eng1Sub8 = GroupSubject(8, ethics, g1, 2, 0)
eng1Sub9 = GroupSubject(9, music, g1, 1, 0)
eng1Sub10 = GroupSubject(10, crst, g1, 1, 0)
eng1Sub11 = GroupSubject(11, sports, g1, 1, 0)
eng1Sub12 = GroupSubject(12, cb, g1, 1, 0)

# SECOND YEAR PRE ENGINEERING
eng2Sub1 = GroupSubject(13, english, g6, 3, 0)
eng2Sub2 = GroupSubject(14, urdu, g6, 3, 0)
eng2Sub3 = GroupSubject(15, math, g6, 4, 0)
eng2Sub4 = GroupSubject(16, chemistry, g6, 4, 2)
eng2Sub5 = GroupSubject(17, physics, g6, 4, 2)
eng2Sub6 = GroupSubject(18, tq, g6, 2, 0)
eng2Sub7 = GroupSubject(19, pkst, g6, 2, 0)
eng2Sub8 = GroupSubject(20, ethics, g6, 2, 0)
eng2Sub9 = GroupSubject(21, music, g6, 1, 0)
eng2Sub10 = GroupSubject(22, crst, g6, 1, 0)
eng2Sub11 = GroupSubject(23, sports, g6, 1, 0)
eng2Sub12 = GroupSubject(24, cb, g6, 1, 0)

# FIRST YEAR PRE MEDICAL
med1Sub1 = GroupSubject(25, english, g2, 3, 0)
med1Sub2 = GroupSubject(26, urdu, g2, 3, 0)
med1Sub3 = GroupSubject(27, biology, g2, 4, 2)
med1Sub4 = GroupSubject(28, chemistry, g2, 4, 2)
med1Sub5 = GroupSubject(29, physics, g2, 4, 2)
med1Sub6 = GroupSubject(30, tq, g2, 2, 0)
med1Sub7 = GroupSubject(31, islamiyat, g2, 2, 0)
med1Sub8 = GroupSubject(32, ethics, g2, 2, 0)
med1Sub9 = GroupSubject(33, music, g2, 1, 0)
med1Sub10 = GroupSubject(34, crst, g2, 1, 0)
med1Sub11 = GroupSubject(35, sports, g2, 1, 0)
med1Sub12 = GroupSubject(36, cb, g2, 1, 0)

# SECOND YEAR PRE MEDICAL
med2Sub1 = GroupSubject(37, english, g7, 3, 0)
med2Sub2 = GroupSubject(38, urdu, g7, 3, 0)
med2Sub3 = GroupSubject(39, biology, g7, 4, 2)
med2Sub4 = GroupSubject(40, chemistry, g7, 4, 2)
med2Sub5 = GroupSubject(41, physics, g7, 4, 2)
med2Sub6 = GroupSubject(42, tq, g7, 2, 0)
med2Sub7 = GroupSubject(43, pkst, g7, 2, 0)
med2Sub8 = GroupSubject(44, ethics, g7, 2, 0)
med2Sub9 = GroupSubject(45, music, g7, 1, 0)
med2Sub10 = GroupSubject(46, crst, g7, 1, 0)
med2Sub11 = GroupSubject(47, sports, g7, 1, 0)
med2Sub12 = GroupSubject(48, cb, g7, 1, 0)

# FIRST YEAR ICS
ics1Sub1 = GroupSubject(49, english, g3, 3, 0)
ics1Sub2 = GroupSubject(50, urdu, g3, 3, 0)
ics1Sub3 = GroupSubject(51, math, g3, 4, 0)
ics1Sub4 = GroupSubject(52, computer, g3, 3, 2)
ics1Sub5 = GroupSubject(53, physics, g3, 4, 2)
ics1Sub6 = GroupSubject(54, islamiyat, g3, 2, 0)
ics1Sub7 = GroupSubject(55, tq, g3, 2, 0)
ics1Sub8 = GroupSubject(56, ethics, g3, 2, 0)
ics1Sub9 = GroupSubject(57, music, g3, 1, 0)
ics1Sub10 = GroupSubject(58, crst, g3, 1, 0)
ics1Sub11 = GroupSubject(59, sports, g3, 1, 0)
ics1Sub12 = GroupSubject(60, cb, g3, 1, 0)
ics1Sub13 = GroupSubject(61, economics, g3, 4, 0)

# SECOND YEAR ICS
ics2Sub1 = GroupSubject(62, english, g8, 3, 0)
ics2Sub2 = GroupSubject(63, urdu, g8, 3, 0)
ics2Sub3 = GroupSubject(64, math, g8, 4, 0)
ics2Sub4 = GroupSubject(65, computer, g8, 3, 2)
ics2Sub5 = GroupSubject(66, physics, g8, 4, 2)
ics2Sub6 = GroupSubject(67, pkst, g8, 2, 0)
ics2Sub7 = GroupSubject(68, tq, g8, 2, 0)
ics2Sub8 = GroupSubject(69, ethics, g8, 2, 0)
ics2Sub9 = GroupSubject(70, music, g8, 1, 0)
ics2Sub10 = GroupSubject(71, crst, g8, 1, 0)
ics2Sub11 = GroupSubject(72, sports, g8, 1, 0)
ics2Sub12 = GroupSubject(73, cb, g8, 1, 0)
ics2Sub13 = GroupSubject(74, economics, g8, 4, 0)

# FIRST YEAR ICOM
com1Sub1 = GroupSubject(75, english, g4, 3, 0)
com1Sub2 = GroupSubject(76, urdu, g4, 3, 0)
com1Sub3 = GroupSubject(77, acct, g4, 4, 0)
com1Sub4 = GroupSubject(78, bmath, g4, 2, 0)
com1Sub5 = GroupSubject(79, commerce, g4, 4, 0)
com1Sub6 = GroupSubject(80, tq, g4, 2, 0)
com1Sub7 = GroupSubject(81, ethics, g4, 2, 0)
com1Sub8 = GroupSubject(82, islamiyat, g4, 2, 0)
com1Sub9 = GroupSubject(83, music, g4, 1, 0)
com1Sub10 = GroupSubject(84, crst, g4, 1, 0)
com1Sub11 = GroupSubject(85, sports, g4, 1, 0)
com1Sub12 = GroupSubject(86, cb, g4, 1, 0)
com1Sub13 = GroupSubject(87, economics, g4, 3, 0)

# SECOND YEAR ICOM
com2Sub1 = GroupSubject(88, english, g9, 3, 0)
com2Sub2 = GroupSubject(89, urdu, g9, 3, 0)
com2Sub3 = GroupSubject(90, acct, g9, 4, 0)
com2Sub4 = GroupSubject(91, comm_geo, g9, 2, 0)
com2Sub5 = GroupSubject(92, banking, g9, 4, 0)
com2Sub6 = GroupSubject(93, tq, g9, 2, 0)
com2Sub7 = GroupSubject(94, ethics, g9, 2, 0)
com2Sub8 = GroupSubject(95, pkst, g9, 2, 0)
com2Sub9 = GroupSubject(96, music, g9, 1, 0)
com2Sub10 = GroupSubject(97, crst, g9, 1, 0)
com2Sub11 = GroupSubject(98, sports, g9, 1, 0)
com2Sub12 = GroupSubject(99, cb, g9, 1, 0)
com2Sub13 = GroupSubject(100, stat, g9, 3, 0)

# FIRST YEAR FA
fa1Sub1 = GroupSubject(101, english, g5, 3, 0)
fa1Sub2 = GroupSubject(102, eng_lit, g5, 4, 0)
fa1Sub3 = GroupSubject(103, urdu, g5, 3, 0)
fa1Sub4 = GroupSubject(104, urdu_el, g5, 4, 0)
fa1Sub5 = GroupSubject(105, geo, g5, 5, 0)
fa1Sub6 = GroupSubject(106, pysc, g5, 5, 0)
fa1Sub7 = GroupSubject(107, islamiyat, g5, 2, 0)
fa1Sub8 = GroupSubject(108, tq, g5, 2, 0)
fa1Sub9 = GroupSubject(109, ethics, g5, 2, 0)
fa1Sub10 = GroupSubject(110, music, g5, 1, 0)
fa1Sub11 = GroupSubject(111, crst, g5, 1, 0)
fa1Sub12 = GroupSubject(112, sports, g5, 1, 0)
fa1Sub13 = GroupSubject(113, cb, g5, 1, 0)
fa1Sub14 = GroupSubject(114, civics, g5, 4, 0)
fa1Sub15 = GroupSubject(115, history, g5, 5, 0)
fa1Sub16 = GroupSubject(116, stat, g5, 6, 0)
fa1Sub17 = GroupSubject(117, education, g5, 4, 0)
fa1Sub18 = GroupSubject(118, hped, g5, 4, 0)
fa1Sub19 = GroupSubject(119, socl, g5, 3, 0)
fa1Sub20 = GroupSubject(120, persian, g5, 4, 0)
fa1Sub21 = GroupSubject(121, economics, g5, 3, 0)
fa1Sub22 = GroupSubject(122, comm_prac, g5, 3, 0)
fa1Sub23 = GroupSubject(123, computer, g5, 3, 2)

# SECOND YEAR FA
fa2Sub1 = GroupSubject(124, english, g10, 3, 0)
fa2Sub2 = GroupSubject(125, eng_lit, g10, 4, 0)
fa2Sub3 = GroupSubject(126, urdu, g10, 3, 0)
fa2Sub4 = GroupSubject(127, urdu_el, g10, 4, 0)
fa2Sub5 = GroupSubject(128, geo, g10, 5, 0)
fa2Sub6 = GroupSubject(129, pysc, g10, 5, 0)
fa2Sub7 = GroupSubject(130, pkst, g10, 2, 0)
fa2Sub8 = GroupSubject(131, tq, g10, 2, 0)
fa2Sub9 = GroupSubject(132, ethics, g10, 2, 0)
fa2Sub10 = GroupSubject(133, music, g10, 1, 0)
fa2Sub11 = GroupSubject(134, crst, g10, 1, 0)
fa2Sub12 = GroupSubject(135, sports, g10, 1, 0)
fa2Sub13 = GroupSubject(136, cb, g10, 1, 0)
fa2Sub14 = GroupSubject(137, civics, g10, 4, 0)
fa2Sub15 = GroupSubject(138, history, g10, 5, 0)
fa2Sub16 = GroupSubject(139, stat, g10, 6, 0)
fa2Sub17 = GroupSubject(140, education, g10, 4, 0)
fa2Sub18 = GroupSubject(141, hped, g10, 4, 0)
fa2Sub19 = GroupSubject(142, socl, g10, 3, 0)
fa2Sub20 = GroupSubject(143, persian, g10, 4, 0)
fa2Sub21 = GroupSubject(144, economics, g10, 3, 0)
fa2Sub22 = GroupSubject(145, comm_prac, g10, 3, 0)
fa2Sub23 = GroupSubject(146, computer, g10, 3, 2)


# =====================================================================
# 8. DEPARTMENTS
# =====================================================================
dept_bio = Department(1, "BIO", "Biology")
dept_chem = Department(2, "CHEM", "Chemistry")
dept_crst = Department(3, "CRST", "Christian Studies")
dept_commerce = Department(4, "COM", "Commerce")
dept_comp = Department(5, "COMP", "Computer")
dept_eng = Department(6, "ENG", "English")
dept_eth = Department(7, "ETH", "Ethics")
dept_hps = Department(8, "HPS", "History & Pak Studies")
dept_hped = Department(9, "HPED", "Health & Physical Education")
dept_isl = Department(10, "ISL", "Islamiyat")
dept_math = Department(11, "MATH", "Mathematics")
dept_mus = Department(12, "MUS", "Music")
dept_phy = Department(13, "PHY", "Physics")
dept_ss = Department(14, "SS", "Social Science")
dept_stat = Department(15, "STAT", "Statistics")
dept_tq = Department(16, "TQ", "Translation of Quran")
dept_urd = Department(17, "URD", "Urdu")


# =====================================================================
# 9. TEACHERS - COMPLETE LIST (IDs 1-220)
# =====================================================================

# Biology (IDs 1–9)
BT1 = Teacher(1, "BT1", dept_bio, 20)
BT1.add_subject_taught(biology)
BT2 = Teacher(2, "BT2", dept_bio, 20)
BT2.add_subject_taught(biology)
BT3 = Teacher(3, "BT3", dept_bio, 20)
BT3.add_subject_taught(biology)
BT4 = Teacher(4, "BT4", dept_bio, 12, is_hod=True)
BT4.add_subject_taught(biology)
BT5 = Teacher(5, "BT5", dept_bio, 20)
BT5.add_subject_taught(biology)
BT6 = Teacher(6, "BT6", dept_bio, 20)
BT6.add_subject_taught(biology)
BT7 = Teacher(7, "BT7", dept_bio, 20)
BT7.add_subject_taught(biology)
BT8 = Teacher(8, "BT8", dept_bio, 20)
BT8.add_subject_taught(biology)
BT9 = Teacher(9, "BT9", dept_bio, 20)
BT9.add_subject_taught(biology)

# Chemistry (IDs 10–24)
CH1 = Teacher(10, "CH1", dept_chem, 20)
CH1.add_subject_taught(chemistry)
CH2 = Teacher(11, "CH2", dept_chem, 20)
CH2.add_subject_taught(chemistry)
CH3 = Teacher(12, "CH3", dept_chem, 20)
CH3.add_subject_taught(chemistry)
CH4 = Teacher(13, "CH4", dept_chem, 20)
CH4.add_subject_taught(chemistry)
CH5 = Teacher(14, "CH5", dept_chem, 20)
CH5.add_subject_taught(chemistry)
CH6 = Teacher(15, "CH6", dept_chem, 20)
CH6.add_subject_taught(chemistry)
CH7 = Teacher(16, "CH7", dept_chem, 12, is_hod=True)
CH7.add_subject_taught(chemistry)
CH8 = Teacher(17, "CH8", dept_chem, 20)
CH8.add_subject_taught(chemistry)
CH9 = Teacher(18, "CH9", dept_chem, 20)
CH9.add_subject_taught(chemistry)
CH10 = Teacher(19, "CH10", dept_chem, 20)
CH10.add_subject_taught(chemistry)
CH11 = Teacher(20, "CH11", dept_chem, 20)
CH11.add_subject_taught(chemistry)
CH12 = Teacher(21, "CH12", dept_chem, 20)
CH12.add_subject_taught(chemistry)
CH13 = Teacher(22, "CH13", dept_chem, 20)
CH13.add_subject_taught(chemistry)
CH14 = Teacher(23, "CH14", dept_chem, 20)
CH14.add_subject_taught(chemistry)
CH15 = Teacher(24, "CH15", dept_chem, 20)
CH15.add_subject_taught(chemistry)

# Christian Studies (IDs 25–32)
CrS1 = Teacher(25, "CrS1", dept_crst, 12, is_hod=True)
CrS1.add_subject_taught(crst)
CrS2 = Teacher(26, "CrS2", dept_crst, 20)
CrS2.add_subject_taught(crst)
CrS3 = Teacher(27, "CrS3", dept_crst, 20)
CrS3.add_subject_taught(crst)
CrS4 = Teacher(28, "CrS4", dept_crst, 20)
CrS4.add_subject_taught(crst)
CrS5 = Teacher(29, "CrS5", dept_crst, 20)
CrS5.add_subject_taught(crst)
CrS6 = Teacher(30, "CrS6", dept_crst, 20)
CrS6.add_subject_taught(crst)
CrS7 = Teacher(31, "CrS7", dept_crst, 20)
CrS7.add_subject_taught(crst)
CrS8 = Teacher(32, "CrS8", dept_crst, 20)
CrS8.add_subject_taught(crst)

# Commerce (IDs 33–46)
Com1 = Teacher(33, "Com1", dept_commerce, 15, is_hod=True)
Com1.add_subject_taught(acct)
Com1.add_subject_taught(bmath)
Com1.add_subject_taught(commerce)
Com1.add_subject_taught(comm_geo)
Com1.add_subject_taught(economics)
Com1.add_subject_taught(comm_prac)
Com1.add_subject_taught(banking)

Com2 = Teacher(34, "Com2", dept_commerce, 20)
Com2.add_subject_taught(acct)
Com2.add_subject_taught(bmath)
Com2.add_subject_taught(commerce)
Com2.add_subject_taught(comm_geo)
Com2.add_subject_taught(economics)
Com2.add_subject_taught(comm_prac)
Com2.add_subject_taught(banking)

Com3 = Teacher(35, "Com3", dept_commerce, 20)
Com3.add_subject_taught(acct)
Com3.add_subject_taught(bmath)
Com3.add_subject_taught(commerce)
Com3.add_subject_taught(comm_geo)
Com3.add_subject_taught(economics)
Com3.add_subject_taught(comm_prac)
Com3.add_subject_taught(banking)

Com4 = Teacher(36, "Com4", dept_commerce, 20)
Com4.add_subject_taught(acct)
Com4.add_subject_taught(bmath)
Com4.add_subject_taught(commerce)
Com4.add_subject_taught(comm_geo)
Com4.add_subject_taught(economics)
Com4.add_subject_taught(comm_prac)
Com4.add_subject_taught(banking)

Com5 = Teacher(37, "Com5", dept_commerce, 20)
Com5.add_subject_taught(acct)
Com5.add_subject_taught(bmath)
Com5.add_subject_taught(commerce)
Com5.add_subject_taught(comm_geo)
Com5.add_subject_taught(economics)
Com5.add_subject_taught(comm_prac)
Com5.add_subject_taught(banking)

Com6 = Teacher(38, "Com6", dept_commerce, 20)
Com6.add_subject_taught(acct)
Com6.add_subject_taught(bmath)
Com6.add_subject_taught(commerce)
Com6.add_subject_taught(comm_geo)
Com6.add_subject_taught(economics)
Com6.add_subject_taught(comm_prac)
Com6.add_subject_taught(banking)

Com7 = Teacher(39, "Com7", dept_commerce, 20)
Com7.add_subject_taught(acct)
Com7.add_subject_taught(bmath)
Com7.add_subject_taught(commerce)
Com7.add_subject_taught(comm_geo)
Com7.add_subject_taught(economics)
Com7.add_subject_taught(comm_prac)
Com7.add_subject_taught(banking)

Com8 = Teacher(40, "Com8", dept_commerce, 20)
Com8.add_subject_taught(acct)
Com8.add_subject_taught(bmath)
Com8.add_subject_taught(commerce)
Com8.add_subject_taught(comm_geo)
Com8.add_subject_taught(economics)
Com8.add_subject_taught(comm_prac)
Com8.add_subject_taught(banking)

Com9 = Teacher(41, "Com9", dept_commerce, 20)
Com9.add_subject_taught(acct)
Com9.add_subject_taught(bmath)
Com9.add_subject_taught(commerce)
Com9.add_subject_taught(comm_geo)
Com9.add_subject_taught(economics)
Com9.add_subject_taught(comm_prac)
Com9.add_subject_taught(banking)

Com10 = Teacher(42, "Com10", dept_commerce, 20)
Com10.add_subject_taught(acct)
Com10.add_subject_taught(bmath)
Com10.add_subject_taught(commerce)
Com10.add_subject_taught(comm_geo)
Com10.add_subject_taught(economics)
Com10.add_subject_taught(comm_prac)
Com10.add_subject_taught(banking)

Com11 = Teacher(43, "Com11", dept_commerce, 20)
Com11.add_subject_taught(acct)
Com11.add_subject_taught(bmath)
Com11.add_subject_taught(commerce)
Com11.add_subject_taught(comm_geo)
Com11.add_subject_taught(economics)
Com11.add_subject_taught(comm_prac)
Com11.add_subject_taught(banking)

Com12 = Teacher(44, "Com12", dept_commerce, 20)
Com12.add_subject_taught(acct)
Com12.add_subject_taught(bmath)
Com12.add_subject_taught(commerce)
Com12.add_subject_taught(comm_geo)
Com12.add_subject_taught(economics)
Com12.add_subject_taught(comm_prac)
Com12.add_subject_taught(banking)

Com13 = Teacher(45, "Com13", dept_commerce, 20)
Com13.add_subject_taught(acct)
Com13.add_subject_taught(bmath)
Com13.add_subject_taught(commerce)
Com13.add_subject_taught(comm_geo)
Com13.add_subject_taught(economics)
Com13.add_subject_taught(comm_prac)
Com13.add_subject_taught(banking)

Com14 = Teacher(46, "Com14", dept_commerce, 20)
Com14.add_subject_taught(acct)
Com14.add_subject_taught(bmath)
Com14.add_subject_taught(commerce)
Com14.add_subject_taught(comm_geo)
Com14.add_subject_taught(economics)
Com14.add_subject_taught(comm_prac)
Com14.add_subject_taught(banking)

# Computer (IDs 47–58)
Comp1 = Teacher(47, "Comp1", dept_comp, 20)
Comp1.add_subject_taught(computer)
Comp2 = Teacher(48, "Comp2", dept_comp, 12, is_hod=True)
Comp2.add_subject_taught(computer)
Comp3 = Teacher(49, "Comp3", dept_comp, 20)
Comp3.add_subject_taught(computer)
Comp4 = Teacher(50, "Comp4", dept_comp, 20)
Comp4.add_subject_taught(computer)
Comp5 = Teacher(51, "Comp5", dept_comp, 20)
Comp5.add_subject_taught(computer)
Comp6 = Teacher(52, "Comp6", dept_comp, 20)
Comp6.add_subject_taught(computer)
Comp7 = Teacher(53, "Comp7", dept_comp, 20)
Comp7.add_subject_taught(computer)
Comp8 = Teacher(54, "Comp8", dept_comp, 20)
Comp8.add_subject_taught(computer)
Comp9 = Teacher(55, "Comp9", dept_comp, 20)
Comp9.add_subject_taught(computer)
Comp10 = Teacher(56, "Comp10", dept_comp, 20)
Comp10.add_subject_taught(computer)
Comp11 = Teacher(57, "Comp11", dept_comp, 20)
Comp11.add_subject_taught(computer)
Comp12 = Teacher(58, "Comp12", dept_comp, 20)
Comp12.add_subject_taught(computer)

# English (IDs 59–78)
EN1 = Teacher(59, "EN1", dept_eng, 20)
EN1.add_subject_taught(english)
EN1.add_subject_taught(eng_lit)
EN2 = Teacher(60, "EN2", dept_eng, 20)
EN2.add_subject_taught(english)
EN2.add_subject_taught(eng_lit)
EN3 = Teacher(61, "EN3", dept_eng, 12, is_hod=True)
EN3.add_subject_taught(english)
EN3.add_subject_taught(eng_lit)
EN4 = Teacher(62, "EN4", dept_eng, 20)
EN4.add_subject_taught(english)
EN4.add_subject_taught(eng_lit)
EN5 = Teacher(63, "EN5", dept_eng, 20)
EN5.add_subject_taught(english)
EN5.add_subject_taught(eng_lit)
EN6 = Teacher(64, "EN6", dept_eng, 20)
EN6.add_subject_taught(english)
EN6.add_subject_taught(eng_lit)
EN7 = Teacher(65, "EN7", dept_eng, 20)
EN7.add_subject_taught(english)
EN7.add_subject_taught(eng_lit)
EN8 = Teacher(66, "EN8", dept_eng, 20)
EN8.add_subject_taught(english)
EN8.add_subject_taught(eng_lit)
EN9 = Teacher(67, "EN9", dept_eng, 20)
EN9.add_subject_taught(english)
EN9.add_subject_taught(eng_lit)
EN10 = Teacher(68, "EN10", dept_eng, 20)
EN10.add_subject_taught(english)
EN10.add_subject_taught(eng_lit)
EN11 = Teacher(69, "EN11", dept_eng, 20)
EN11.add_subject_taught(english)
EN11.add_subject_taught(eng_lit)
EN12 = Teacher(70, "EN12", dept_eng, 20)
EN12.add_subject_taught(english)
EN12.add_subject_taught(eng_lit)
EN13 = Teacher(71, "EN13", dept_eng, 20)
EN13.add_subject_taught(english)
EN13.add_subject_taught(eng_lit)
EN14 = Teacher(72, "EN14", dept_eng, 20)
EN14.add_subject_taught(english)
EN14.add_subject_taught(eng_lit)
EN15 = Teacher(73, "EN15", dept_eng, 20)
EN15.add_subject_taught(english)
EN15.add_subject_taught(eng_lit)
EN16 = Teacher(74, "EN16", dept_eng, 20)
EN16.add_subject_taught(english)
EN16.add_subject_taught(eng_lit)
EN17 = Teacher(75, "EN17", dept_eng, 20)
EN17.add_subject_taught(english)
EN17.add_subject_taught(eng_lit)
EN18 = Teacher(76, "EN18", dept_eng, 20)
EN18.add_subject_taught(english)
EN18.add_subject_taught(eng_lit)
EN19 = Teacher(77, "EN19", dept_eng, 20)
EN19.add_subject_taught(english)
EN19.add_subject_taught(eng_lit)
EN20 = Teacher(78, "EN20", dept_eng, 20)
EN20.add_subject_taught(english)
EN20.add_subject_taught(eng_lit)

# Ethics (IDs 79–92)
ET1 = Teacher(79, "ET1", dept_eth, 20)
ET1.add_subject_taught(ethics)
ET2 = Teacher(80, "ET2", dept_eth, 20)
ET2.add_subject_taught(ethics)
ET3 = Teacher(81, "ET3", dept_eth, 20)
ET3.add_subject_taught(ethics)
ET4 = Teacher(82, "ET4", dept_eth, 20)
ET4.add_subject_taught(ethics)
ET5 = Teacher(83, "ET5", dept_eth, 20)
ET5.add_subject_taught(ethics)
ET6 = Teacher(84, "ET6", dept_eth, 20)
ET6.add_subject_taught(ethics)
ET6.add_subject_taught(socl)
ET7 = Teacher(85, "ET7", dept_eth, 20)
ET7.add_subject_taught(ethics)
ET8 = Teacher(86, "ET8", dept_eth, 20)
ET8.add_subject_taught(ethics)
ET9 = Teacher(87, "ET9", dept_eth, 20)
ET9.add_subject_taught(ethics)
ET10 = Teacher(88, "ET10", dept_eth, 20)
ET10.add_subject_taught(ethics)
ET11 = Teacher(89, "ET11", dept_eth, 20)
ET11.add_subject_taught(ethics)
ET12 = Teacher(90, "ET12", dept_eth, 20)
ET12.add_subject_taught(ethics)
ET13 = Teacher(91, "ET13", dept_eth, 20)
ET13.add_subject_taught(ethics)
ET14 = Teacher(92, "ET14", dept_eth, 20)
ET14.add_subject_taught(ethics)

# History & Pak Studies (IDs 93–101)
HP1 = Teacher(93, "HP1", dept_hps, 12, is_hod=True)
HP1.add_subject_taught(pkst)
HP1.add_subject_taught(history)
HP2 = Teacher(94, "HP2", dept_hps, 20)
HP2.add_subject_taught(pkst)
HP2.add_subject_taught(history)
HP3 = Teacher(95, "HP3", dept_hps, 20)
HP3.add_subject_taught(pkst)
HP3.add_subject_taught(history)
HP4 = Teacher(96, "HP4", dept_hps, 20)
HP4.add_subject_taught(pkst)
HP4.add_subject_taught(history)
HP5 = Teacher(97, "HP5", dept_hps, 20)
HP5.add_subject_taught(pkst)
HP5.add_subject_taught(history)
HP6 = Teacher(98, "HP6", dept_hps, 20)
HP6.add_subject_taught(pkst)
HP6.add_subject_taught(history)
HP7 = Teacher(99, "HP7", dept_hps, 20)
HP7.add_subject_taught(pkst)
HP7.add_subject_taught(history)
HP8 = Teacher(100, "HP8", dept_hps, 20)
HP8.add_subject_taught(pkst)
HP8.add_subject_taught(history)
HP9 = Teacher(101, "HP9", dept_hps, 20)
HP9.add_subject_taught(pkst)
HP9.add_subject_taught(history)

# Islamiyat (IDs 102–112)
IS1 = Teacher(102, "IS1", dept_isl, 12, is_hod=True)
IS1.add_subject_taught(islamiyat)
IS2 = Teacher(103, "IS2", dept_isl, 20)
IS2.add_subject_taught(islamiyat)
IS3 = Teacher(104, "IS3", dept_isl, 20)
IS3.add_subject_taught(islamiyat)
IS4 = Teacher(105, "IS4", dept_isl, 20)
IS4.add_subject_taught(islamiyat)
IS5 = Teacher(106, "IS5", dept_isl, 20)
IS5.add_subject_taught(islamiyat)
IS6 = Teacher(107, "IS6", dept_isl, 20)
IS6.add_subject_taught(islamiyat)
IS7 = Teacher(108, "IS7", dept_isl, 20)
IS7.add_subject_taught(islamiyat)
IS8 = Teacher(109, "IS8", dept_isl, 20)
IS8.add_subject_taught(islamiyat)
IS9 = Teacher(110, "IS9", dept_isl, 20)
IS9.add_subject_taught(islamiyat)
IS10 = Teacher(111, "IS10", dept_isl, 20)
IS10.add_subject_taught(islamiyat)
IS11 = Teacher(112, "IS11", dept_isl, 20)
IS11.add_subject_taught(islamiyat)

# Mathematics (IDs 113–124)
MA1 = Teacher(113, "MA1", dept_math, 20)
MA1.add_subject_taught(math)
MA1.add_subject_taught(bmath)
MA2 = Teacher(114, "MA2", dept_math, 12, is_hod=True)
MA2.add_subject_taught(math)
MA2.add_subject_taught(bmath)
MA3 = Teacher(115, "MA3", dept_math, 20)
MA3.add_subject_taught(math)
MA3.add_subject_taught(bmath)
MA4 = Teacher(116, "MA4", dept_math, 20)
MA4.add_subject_taught(math)
MA4.add_subject_taught(bmath)
MA5 = Teacher(117, "MA5", dept_math, 20)
MA5.add_subject_taught(math)
MA5.add_subject_taught(bmath)
MA6 = Teacher(118, "MA6", dept_math, 20)
MA6.add_subject_taught(math)
MA6.add_subject_taught(bmath)
MA7 = Teacher(119, "MA7", dept_math, 20)
MA7.add_subject_taught(math)
MA7.add_subject_taught(bmath)
MA8 = Teacher(120, "MA8", dept_math, 20)
MA8.add_subject_taught(math)
MA8.add_subject_taught(bmath)
MA9 = Teacher(121, "MA9", dept_math, 20)
MA9.add_subject_taught(math)
MA9.add_subject_taught(bmath)
MA10 = Teacher(122, "MA10", dept_math, 20)
MA10.add_subject_taught(math)
MA10.add_subject_taught(bmath)
MA11 = Teacher(123, "MA11", dept_math, 20)
MA11.add_subject_taught(math)
MA11.add_subject_taught(bmath)
MA12 = Teacher(124, "MA12", dept_math, 20)
MA12.add_subject_taught(math)
MA12.add_subject_taught(bmath)

# Music (IDs 125–132)
MU1 = Teacher(125, "MU1", dept_mus, 12, is_hod=True)
MU1.add_subject_taught(music)
MU2 = Teacher(126, "MU2", dept_mus, 20)
MU2.add_subject_taught(music)
MU3 = Teacher(127, "MU3", dept_mus, 20)
MU3.add_subject_taught(music)
MU4 = Teacher(128, "MU4", dept_mus, 20)
MU4.add_subject_taught(music)
MU5 = Teacher(129, "MU5", dept_mus, 20)
MU5.add_subject_taught(music)
MU6 = Teacher(130, "MU6", dept_mus, 20)
MU6.add_subject_taught(music)
MU7 = Teacher(131, "MU7", dept_mus, 20)
MU7.add_subject_taught(music)
MU8 = Teacher(132, "MU8", dept_mus, 20)
MU8.add_subject_taught(music)

# Physics (IDs 133–155)
PH1 = Teacher(133, "PH1", dept_phy, 20)
PH1.add_subject_taught(physics)
PH2 = Teacher(134, "PH2", dept_phy, 20)
PH2.add_subject_taught(physics)
PH3 = Teacher(135, "PH3", dept_phy, 20)
PH3.add_subject_taught(physics)
PH4 = Teacher(136, "PH4", dept_phy, 20)
PH4.add_subject_taught(physics)
PH5 = Teacher(137, "PH5", dept_phy, 12, is_hod=True)
PH5.add_subject_taught(physics)
PH6 = Teacher(138, "PH6", dept_phy, 20)
PH6.add_subject_taught(physics)
PH7 = Teacher(139, "PH7", dept_phy, 20)
PH7.add_subject_taught(physics)
PH8 = Teacher(140, "PH8", dept_phy, 20)
PH8.add_subject_taught(physics)
PH9 = Teacher(141, "PH9", dept_phy, 20)
PH9.add_subject_taught(physics)
PH10 = Teacher(142, "PH10", dept_phy, 20)
PH10.add_subject_taught(physics)
PH11 = Teacher(143, "PH11", dept_phy, 20)
PH11.add_subject_taught(physics)
PH12 = Teacher(144, "PH12", dept_phy, 20)
PH12.add_subject_taught(physics)
PH13 = Teacher(145, "PH13", dept_phy, 20)
PH13.add_subject_taught(physics)
PH14 = Teacher(146, "PH14", dept_phy, 20)
PH14.add_subject_taught(physics)
PH15 = Teacher(147, "PH15", dept_phy, 20)
PH15.add_subject_taught(physics)
PH16 = Teacher(148, "PH16", dept_phy, 20)
PH16.add_subject_taught(physics)
PH17 = Teacher(149, "PH17", dept_phy, 20)
PH17.add_subject_taught(physics)
PH18 = Teacher(150, "PH18", dept_phy, 20)
PH18.add_subject_taught(physics)
PH19 = Teacher(151, "PH19", dept_phy, 20)
PH19.add_subject_taught(physics)
PH20 = Teacher(152, "PH20", dept_phy, 20)
PH20.add_subject_taught(physics)
PH21 = Teacher(153, "PH21", dept_phy, 20)
PH21.add_subject_taught(physics)
PH22 = Teacher(154, "PH22", dept_phy, 20)
PH22.add_subject_taught(physics)
PH23 = Teacher(155, "PH23", dept_phy, 20)
PH23.add_subject_taught(physics)

# Social Sciences (IDs 156–165)
SS1 = Teacher(156, "SS1", dept_ss, 12, is_hod=True)
SS1.add_subject_taught(pysc)
SS2 = Teacher(157, "SS2", dept_ss, 20)
SS2.add_subject_taught(civics)
SS3 = Teacher(158, "SS3", dept_ss, 20)
SS3.add_subject_taught(education)
SS4 = Teacher(159, "SS4", dept_ss, 20)
SS4.add_subject_taught(civics)
SS5 = Teacher(160, "SS5", dept_ss, 20)
SS5.add_subject_taught(geo)
SS6 = Teacher(161, "SS6", dept_ss, 20)
SS6.add_subject_taught(pysc)
SS6.add_subject_taught(civics)
SS7 = Teacher(162, "SS7", dept_ss, 20)
SS7.add_subject_taught(education)
SS7.add_subject_taught(geo)
SS8 = Teacher(163, "SS8", dept_ss, 20)
SS8.add_subject_taught(socl)
SS8.add_subject_taught(pysc)
SS9 = Teacher(164, "SS9", dept_ss, 20)
SS9.add_subject_taught(history)
SS9.add_subject_taught(civics)
SS10 = Teacher(165, "SS10", dept_ss, 20)
SS10.add_subject_taught(geo)
SS10.add_subject_taught(education)

# Statistics (IDs 166–170)
STAT1 = Teacher(166, "STAT1", dept_stat, 12, is_hod=True)
STAT1.add_subject_taught(stat)
STAT2 = Teacher(167, "STAT2", dept_stat, 20)
STAT2.add_subject_taught(stat)
STAT3 = Teacher(168, "STAT3", dept_stat, 20)
STAT3.add_subject_taught(stat)
STAT4 = Teacher(169, "STAT4", dept_stat, 20)
STAT4.add_subject_taught(stat)
STAT5 = Teacher(170, "STAT5", dept_stat, 20)
STAT5.add_subject_taught(stat)

# TQ (IDs 171–182)
TQ1 = Teacher(171, "TQ1", dept_tq, 20)
TQ1.add_subject_taught(tq)
TQ2 = Teacher(172, "TQ2", dept_tq, 20)
TQ2.add_subject_taught(tq)
TQ3 = Teacher(173, "TQ3", dept_tq, 20)
TQ3.add_subject_taught(tq)
TQ4 = Teacher(174, "TQ4", dept_tq, 20)
TQ4.add_subject_taught(tq)
TQ5 = Teacher(175, "TQ5", dept_tq, 20)
TQ5.add_subject_taught(tq)
TQ6 = Teacher(176, "TQ6", dept_tq, 20)
TQ6.add_subject_taught(tq)
TQ7 = Teacher(177, "TQ7", dept_tq, 20)
TQ7.add_subject_taught(tq)
TQ8 = Teacher(178, "TQ8", dept_tq, 20)
TQ8.add_subject_taught(tq)
TQ9 = Teacher(179, "TQ9", dept_tq, 20)
TQ9.add_subject_taught(tq)
TQ10 = Teacher(180, "TQ10", dept_tq, 20)
TQ10.add_subject_taught(tq)
TQ11 = Teacher(181, "TQ11", dept_tq, 20)
TQ11.add_subject_taught(tq)
TQ12 = Teacher(182, "TQ12", dept_tq, 20)
TQ12.add_subject_taught(tq)

# Urdu (IDs 183–202)
UR1 = Teacher(183, "UR1", dept_urd, 20)
UR1.add_subject_taught(urdu)
UR1.add_subject_taught(urdu_el)
UR1.add_subject_taught(persian)
UR2 = Teacher(184, "UR2", dept_urd, 20)
UR2.add_subject_taught(urdu)
UR2.add_subject_taught(urdu_el)
UR2.add_subject_taught(persian)
UR3 = Teacher(185, "UR3", dept_urd, 20)
UR3.add_subject_taught(urdu)
UR3.add_subject_taught(urdu_el)
UR3.add_subject_taught(persian)
UR4 = Teacher(186, "UR4", dept_urd, 20)
UR4.add_subject_taught(urdu)
UR4.add_subject_taught(urdu_el)
UR4.add_subject_taught(persian)
UR5 = Teacher(187, "UR5", dept_urd, 20)
UR5.add_subject_taught(urdu)
UR5.add_subject_taught(urdu_el)
UR5.add_subject_taught(persian)
UR6 = Teacher(188, "UR6", dept_urd, 20)
UR6.add_subject_taught(urdu)
UR6.add_subject_taught(urdu_el)
UR6.add_subject_taught(persian)
UR7 = Teacher(189, "UR7", dept_urd, 20)
UR7.add_subject_taught(urdu)
UR7.add_subject_taught(urdu_el)
UR7.add_subject_taught(persian)
UR8 = Teacher(190, "UR8", dept_urd, 12, is_hod=True)
UR8.add_subject_taught(urdu)
UR8.add_subject_taught(urdu_el)
UR8.add_subject_taught(persian)
UR9 = Teacher(191, "UR9", dept_urd, 20)
UR9.add_subject_taught(urdu)
UR9.add_subject_taught(urdu_el)
UR9.add_subject_taught(persian)
UR10 = Teacher(192, "UR10", dept_urd, 20)
UR10.add_subject_taught(urdu)
UR10.add_subject_taught(urdu_el)
UR10.add_subject_taught(persian)
UR11 = Teacher(193, "UR11", dept_urd, 20)
UR11.add_subject_taught(urdu)
UR11.add_subject_taught(urdu_el)
UR11.add_subject_taught(persian)
UR12 = Teacher(194, "UR12", dept_urd, 20)
UR12.add_subject_taught(urdu)
UR12.add_subject_taught(urdu_el)
UR12.add_subject_taught(persian)
UR13 = Teacher(195, "UR13", dept_urd, 20)
UR13.add_subject_taught(urdu)
UR13.add_subject_taught(urdu_el)
UR13.add_subject_taught(persian)
UR14 = Teacher(196, "UR14", dept_urd, 20)
UR14.add_subject_taught(urdu)
UR14.add_subject_taught(urdu_el)
UR14.add_subject_taught(persian)
UR15 = Teacher(197, "UR15", dept_urd, 20)
UR15.add_subject_taught(urdu)
UR15.add_subject_taught(urdu_el)
UR15.add_subject_taught(persian)
UR16 = Teacher(198, "UR16", dept_urd, 20)
UR16.add_subject_taught(urdu)
UR16.add_subject_taught(urdu_el)
UR16.add_subject_taught(persian)
UR17 = Teacher(199, "UR17", dept_urd, 20)
UR17.add_subject_taught(urdu)
UR17.add_subject_taught(urdu_el)
UR17.add_subject_taught(persian)
UR18 = Teacher(200, "UR18", dept_urd, 20)
UR18.add_subject_taught(urdu)
UR18.add_subject_taught(urdu_el)
UR18.add_subject_taught(persian)
UR19 = Teacher(201, "UR19", dept_urd, 20)
UR19.add_subject_taught(urdu)
UR19.add_subject_taught(urdu_el)
UR19.add_subject_taught(persian)
UR20 = Teacher(202, "UR20", dept_urd, 20)
UR20.add_subject_taught(urdu)
UR20.add_subject_taught(urdu_el)
UR20.add_subject_taught(persian)

# Sports / HPED (IDs 203–211)
SP1 = Teacher(203, "SP1", dept_hped, 12, is_hod=True)
SP1.add_subject_taught(hped)
SP1.add_subject_taught(sports)
SP2 = Teacher(204, "SP2", dept_hped, 20)
SP2.add_subject_taught(hped)
SP2.add_subject_taught(sports)
SP3 = Teacher(205, "SP3", dept_hped, 20)
SP3.add_subject_taught(sports)
SP3.add_subject_taught(hped)
SP4 = Teacher(206, "SP4", dept_hped, 20)
SP4.add_subject_taught(sports)
SP4.add_subject_taught(hped)
SP5 = Teacher(207, "SP5", dept_hped, 20)
SP5.add_subject_taught(sports)
SP5.add_subject_taught(hped)
SP6 = Teacher(208, "SP6", dept_hped, 20)
SP6.add_subject_taught(sports)
SP6.add_subject_taught(hped)
SP7 = Teacher(209, "SP7", dept_hped, 20)
SP7.add_subject_taught(sports)
SP7.add_subject_taught(hped)
SP8 = Teacher(210, "SP8", dept_hped, 20)
SP8.add_subject_taught(sports)
SP8.add_subject_taught(hped)
SP9 = Teacher(211, "SP9", dept_hped, 20)
SP9.add_subject_taught(sports)
SP9.add_subject_taught(hped)



# =====================================================================
# 10. ROOMS (UPDATED WITH PROPER LABS)
# =====================================================================
all_rooms = [
    # NORMAL ROOMS
    Room(1, "Block-AA", "Room 1", 45, False, False),
    Room(2, "Block-AA", "Room 2", 45, False, False),
    Room(3, "Block-AA", "Room 3", 45, False, False),
    Room(4, "Block-AA", "Room 4", 45, False, False),
    Room(5, "Block-AA", "Room 5", 45, False, False),
    Room(6, "Block-AA", "Room 6", 45, False, False),
    Room(7, "Block-AA", "Room 7", 45, False, False),
    Room(8, "Block-AA", "Room 8", 45, False, False),
    Room(14, "Block-AA", "Room 14", 45, False, False),
    Room(15, "Block-AA", "Room 15", 45, False, False),
    Room(16, "Block-AA", "Room 16", 45, False, False),
    Room(19, "Block-AB", "Room 1", 25, False, False),
    Room(20, "Block-AB", "Room 2", 45, False, False),
    Room(21, "Block-AB", "Room 3", 45, False, False),
    Room(22, "Block-AB", "Room 4", 45, False, False),
    Room(26, "Block-AC", "Room 1", 45, False, False),
    Room(27, "Block-AC", "Room 2", 45, False, False),
    Room(28, "Block-AC", "Room 3", 45, False, False),
    Room(29, "Block-AC", "Room 4", 45, False, False),
    Room(35, "Block-AD", "Room 1", 45, False, False),
    Room(36, "Block-AD", "Room 2", 45, False, False),
    Room(37, "Block-AD", "Room 3", 45, False, False),
    Room(38, "Block-AD", "Room 4", 45, False, False),
    Room(39, "Block-AD", "Room 5", 45, False, False),
    Room(40, "Block-AD", "Room 6", 45, False, False),
    Room(41, "Block-AD", "Room 7", 45, False, False),
    Room(42, "Block-AD", "Room 8", 45, False, False),
    Room(43, "Block-AD", "Room 9", 45, False, False),
    Room(44, "Block-AD", "Room 10", 45, False, False),
    Room(45, "Block-AD", "Room 11", 45, False, False),
    Room(46, "Block-AD", "Room 12", 45, False, False),
    Room(47, "Block-AD", "Room 13", 45, False, False),
    Room(48, "Block-AD", "Room 14", 45, False, False),
    Room(49, "Block-AD", "Room 15", 45, False, False),
    Room(50, "Block-AD", "Room 16", 45, False, False),
    Room(51, "Block-AD", "Room 17", 45, False, False),
    Room(52, "Block-AE", "Room 1", 45, False, False),
    Room(53, "Block-AE", "Room 2", 45, False, False),
    Room(54, "Block-AE", "Room 3", 45, False, False),
    Room(55, "Block-AE", "Room 4", 45, False, False),
    Room(56, "Block-AE", "Room 5", 45, False, False),
    Room(57, "Block-AE", "Room 6", 45, False, False),
    Room(58, "Block-AE", "Room 7", 45, False, False),
    Room(59, "Block-AE", "Room 8", 45, False, False),
    Room(60, "Block-AE", "Room 9", 45, False, False),
    Room(61, "Block-AE", "Room 10", 45, False, False),
    Room(62, "Block-AE", "Room 11", 45, False, False),
    Room(63, "Block-AE", "Room 12", 45, False, False),
    Room(64, "Block-AE", "Room 13", 45, False, False),
    Room(65, "Block-AE", "Room 14", 45, False, False),
    Room(66, "Block-AE", "Room 15", 45, False, False),
    Room(67, "Block-AE", "Room 16", 45, False, False),
    Room(68, "Block-AE", "Room 17", 45, False, False),
    Room(69, "Block-AE", "Room 18", 45, False, False),
    Room(70, "Block-AE", "Room 19", 45, False, False),
    Room(71, "Block-AE", "Room 20", 45, False, False),
    Room(72, "Block-AE", "Room 21", 45, False, False),
    Room(73, "Block-AE", "Room 22", 45, False, False),
    Room(74, "Block-AE", "Room 23", 45, False, False),
    Room(75, "Block-AE", "Room 24", 45, False, False),
    Room(76, "Block-AE", "Room 25", 45, False, False),
    Room(77, "Block-AE", "Room 26", 45, False, False),
    Room(78, "Block-AE", "Room 27", 45, False, False),
    Room(79, "Block-AE", "Room 28", 45, False, False),
    Room(80, "Block-AE", "Room 29", 45, False, False),
    Room(81, "Block-AE", "Room 30", 45, False, False),
    Room(82, "Block-AE", "Room 31", 45, False, False),
    Room(83, "Block-AE", "Room 32", 45, False, False),
    Room(84, "Block-AE", "Room 33", 45, False, False),
    Room(85, "Block-AE", "Room 34", 45, False, False),
    
    # FIXED ROOMS - Ethics
    Room(9, "Block-AA", "Room 9", 45, False, True, [ethics]),
    Room(10, "Block-AA", "Room 10", 45, False, True, [ethics]),
    Room(11, "Block-AA", "Room 11", 45, False, True, [ethics]),
    Room(12, "Block-AA", "Room 12", 45, False, True, [ethics]),
    Room(13, "Block-AA", "Room 13", 45, False, True, [ethics]),
    
    # FIXED ROOMS - Music & CRST (Large capacity for multiple sections)
    Room(30, "Block-AC", "Room 5", 300, False, True, [music]),
    Room(31, "Block-AC", "Room 6", 300, False, True, [crst]),
    
    # CHEMISTRY LABS
    Room(23, "Block-AB", "Chem Lab 1", 50, True, True, [chemistry]),
    Room(24, "Block-AB", "Chem Lab 2", 50, True, True, [chemistry]),
    Room(25, "Block-AB", "Chem Lab 3", 50, True, True, [chemistry]),
    
    # PHYSICS LABS
    Room(86, "Block-AE", "Physics Lab 1", 50, True, True, [physics]),
    Room(87, "Block-AE", "Physics Lab 2", 50, True, True, [physics]),
    Room(88, "Block-AE", "Physics Lab 3", 50, True, True, [physics]),
    
    # BIOLOGY LABS
    Room(32, "Block-AC", "Bio Lab 1", 50, True, True, [biology]),
    Room(100, "Block-AC", "Bio Lab 2", 50, True, True, [biology]),
    
    # COMPUTER LABS (3 labs - will be reused across timeslots)
    Room(17, "Block-AA", "Computer Lab 1", 50, True, True, [computer]),
    Room(18, "Block-AA", "Computer Lab 2", 50, True, True, [computer]),
    Room(103, "Block-AA", "Computer Lab 3", 50, True, True, [computer]),
]
# =====================================================================
# 11. SECTIONS - All sections properly configured
# =====================================================================

# First Year Engineering
sec1 = Section(1, "1E1", g1, morning_1, CH1, 45)
sec1.add_group_subject(eng1Sub1)
sec1.add_group_subject(eng1Sub2)
sec1.add_group_subject(eng1Sub3)
sec1.add_group_subject(eng1Sub4)
sec1.add_group_subject(eng1Sub5)
sec1.add_group_subject(eng1Sub6)
sec1.add_group_subject(eng1Sub7)
sec1.add_group_subject(eng1Sub8)
sec1.add_group_subject(eng1Sub9)
sec1.add_group_subject(eng1Sub10)
sec1.add_group_subject(eng1Sub11)
sec1.add_group_subject(eng1Sub12)

sec2 = Section(2, "1E2", g1, morning_1, CH2, 45)
sec2.add_group_subject(eng1Sub1)
sec2.add_group_subject(eng1Sub2)
sec2.add_group_subject(eng1Sub3)
sec2.add_group_subject(eng1Sub4)
sec2.add_group_subject(eng1Sub5)
sec2.add_group_subject(eng1Sub6)
sec2.add_group_subject(eng1Sub7)
sec2.add_group_subject(eng1Sub8)
sec2.add_group_subject(eng1Sub9)
sec2.add_group_subject(eng1Sub10)
sec2.add_group_subject(eng1Sub11)
sec2.add_group_subject(eng1Sub12)

sec3 = Section(3, "1E3", g1, morning_1, CH3, 45)
sec3.add_group_subject(eng1Sub1)
sec3.add_group_subject(eng1Sub2)
sec3.add_group_subject(eng1Sub3)
sec3.add_group_subject(eng1Sub4)
sec3.add_group_subject(eng1Sub5)
sec3.add_group_subject(eng1Sub6)
sec3.add_group_subject(eng1Sub7)
sec3.add_group_subject(eng1Sub8)
sec3.add_group_subject(eng1Sub9)
sec3.add_group_subject(eng1Sub10)
sec3.add_group_subject(eng1Sub11)
sec3.add_group_subject(eng1Sub12)

sec4 = Section(4, "1E4", g1, morning_1, CH4, 45)
sec4.add_group_subject(eng1Sub1)
sec4.add_group_subject(eng1Sub2)
sec4.add_group_subject(eng1Sub3)
sec4.add_group_subject(eng1Sub4)
sec4.add_group_subject(eng1Sub5)
sec4.add_group_subject(eng1Sub6)
sec4.add_group_subject(eng1Sub7)
sec4.add_group_subject(eng1Sub8)
sec4.add_group_subject(eng1Sub9)
sec4.add_group_subject(eng1Sub10)
sec4.add_group_subject(eng1Sub11)
sec4.add_group_subject(eng1Sub12)

sec5 = Section(5, "1E5", g1, morning_1, CH5, 45)
sec5.add_group_subject(eng1Sub1)
sec5.add_group_subject(eng1Sub2)
sec5.add_group_subject(eng1Sub3)
sec5.add_group_subject(eng1Sub4)
sec5.add_group_subject(eng1Sub5)
sec5.add_group_subject(eng1Sub6)
sec5.add_group_subject(eng1Sub7)
sec5.add_group_subject(eng1Sub8)
sec5.add_group_subject(eng1Sub9)
sec5.add_group_subject(eng1Sub10)
sec5.add_group_subject(eng1Sub11)
sec5.add_group_subject(eng1Sub12)

sec6 = Section(6, "1E6", g1, morning_1, CH6, 45)
sec6.add_group_subject(eng1Sub1)
sec6.add_group_subject(eng1Sub2)
sec6.add_group_subject(eng1Sub3)
sec6.add_group_subject(eng1Sub4)
sec6.add_group_subject(eng1Sub5)
sec6.add_group_subject(eng1Sub6)
sec6.add_group_subject(eng1Sub7)
sec6.add_group_subject(eng1Sub8)
sec6.add_group_subject(eng1Sub9)
sec6.add_group_subject(eng1Sub10)
sec6.add_group_subject(eng1Sub11)
sec6.add_group_subject(eng1Sub12)

sec7 = Section(7, "1E7", g1, morning_1, CH7, 45)
sec7.add_group_subject(eng1Sub1)
sec7.add_group_subject(eng1Sub2)
sec7.add_group_subject(eng1Sub3)
sec7.add_group_subject(eng1Sub4)
sec7.add_group_subject(eng1Sub5)
sec7.add_group_subject(eng1Sub6)
sec7.add_group_subject(eng1Sub7)
sec7.add_group_subject(eng1Sub8)
sec7.add_group_subject(eng1Sub9)
sec7.add_group_subject(eng1Sub10)
sec7.add_group_subject(eng1Sub11)
sec7.add_group_subject(eng1Sub12)

sec8 = Section(8, "1E8", g1, morning_1, CH8, 45)
sec8.add_group_subject(eng1Sub1)
sec8.add_group_subject(eng1Sub2)
sec8.add_group_subject(eng1Sub3)
sec8.add_group_subject(eng1Sub4)
sec8.add_group_subject(eng1Sub5)
sec8.add_group_subject(eng1Sub6)
sec8.add_group_subject(eng1Sub7)
sec8.add_group_subject(eng1Sub8)
sec8.add_group_subject(eng1Sub9)
sec8.add_group_subject(eng1Sub10)
sec8.add_group_subject(eng1Sub11)
sec8.add_group_subject(eng1Sub12)

sec9 = Section(9, "1E11", g1, afternoon_1, CH9, 45)
sec9.add_group_subject(eng1Sub1)
sec9.add_group_subject(eng1Sub2)
sec9.add_group_subject(eng1Sub3)
sec9.add_group_subject(eng1Sub4)
sec9.add_group_subject(eng1Sub5)
sec9.add_group_subject(eng1Sub6)
sec9.add_group_subject(eng1Sub7)
sec9.add_group_subject(eng1Sub8)
sec9.add_group_subject(eng1Sub9)
sec9.add_group_subject(eng1Sub10)
sec9.add_group_subject(eng1Sub11)
sec9.add_group_subject(eng1Sub12)

# Second Year Engineering
sec10 = Section(10, "2E1", g6, morning_1, CH10, 45)
sec10.add_group_subject(eng2Sub1)
sec10.add_group_subject(eng2Sub2)
sec10.add_group_subject(eng2Sub3)
sec10.add_group_subject(eng2Sub4)
sec10.add_group_subject(eng2Sub5)
sec10.add_group_subject(eng2Sub6)
sec10.add_group_subject(eng2Sub7)
sec10.add_group_subject(eng2Sub8)
sec10.add_group_subject(eng2Sub9)
sec10.add_group_subject(eng2Sub10)
sec10.add_group_subject(eng2Sub11)
sec10.add_group_subject(eng2Sub12)

sec11 = Section(11, "2E2", g6, morning_1, CH11, 45)
sec11.add_group_subject(eng2Sub1)
sec11.add_group_subject(eng2Sub2)
sec11.add_group_subject(eng2Sub3)
sec11.add_group_subject(eng2Sub4)
sec11.add_group_subject(eng2Sub5)
sec11.add_group_subject(eng2Sub6)
sec11.add_group_subject(eng2Sub7)
sec11.add_group_subject(eng2Sub8)
sec11.add_group_subject(eng2Sub9)
sec11.add_group_subject(eng2Sub10)
sec11.add_group_subject(eng2Sub11)
sec11.add_group_subject(eng2Sub12)

sec12 = Section(12, "2E3", g6, morning_1, CH12, 45)
sec12.add_group_subject(eng2Sub1)
sec12.add_group_subject(eng2Sub2)
sec12.add_group_subject(eng2Sub3)
sec12.add_group_subject(eng2Sub4)
sec12.add_group_subject(eng2Sub5)
sec12.add_group_subject(eng2Sub6)
sec12.add_group_subject(eng2Sub7)
sec12.add_group_subject(eng2Sub8)
sec12.add_group_subject(eng2Sub9)
sec12.add_group_subject(eng2Sub10)
sec12.add_group_subject(eng2Sub11)
sec12.add_group_subject(eng2Sub12)

sec13 = Section(13, "2E4", g6, morning_1, CH13, 45)
sec13.add_group_subject(eng2Sub1)
sec13.add_group_subject(eng2Sub2)
sec13.add_group_subject(eng2Sub3)
sec13.add_group_subject(eng2Sub4)
sec13.add_group_subject(eng2Sub5)
sec13.add_group_subject(eng2Sub6)
sec13.add_group_subject(eng2Sub7)
sec13.add_group_subject(eng2Sub8)
sec13.add_group_subject(eng2Sub9)
sec13.add_group_subject(eng2Sub10)
sec13.add_group_subject(eng2Sub11)
sec13.add_group_subject(eng2Sub12)

sec14 = Section(14, "2E5", g6, morning_1, CH14, 45)
sec14.add_group_subject(eng2Sub1)
sec14.add_group_subject(eng2Sub2)
sec14.add_group_subject(eng2Sub3)
sec14.add_group_subject(eng2Sub4)
sec14.add_group_subject(eng2Sub5)
sec14.add_group_subject(eng2Sub6)
sec14.add_group_subject(eng2Sub7)
sec14.add_group_subject(eng2Sub8)
sec14.add_group_subject(eng2Sub9)
sec14.add_group_subject(eng2Sub10)
sec14.add_group_subject(eng2Sub11)
sec14.add_group_subject(eng2Sub12)

sec15 = Section(15, "2E6", g6, morning_1, MA1, 45)
sec15.add_group_subject(eng2Sub1)
sec15.add_group_subject(eng2Sub2)
sec15.add_group_subject(eng2Sub3)
sec15.add_group_subject(eng2Sub4)
sec15.add_group_subject(eng2Sub5)
sec15.add_group_subject(eng2Sub6)
sec15.add_group_subject(eng2Sub7)
sec15.add_group_subject(eng2Sub8)
sec15.add_group_subject(eng2Sub9)
sec15.add_group_subject(eng2Sub10)
sec15.add_group_subject(eng2Sub11)
sec15.add_group_subject(eng2Sub12)

sec16 = Section(16, "2E7", g6, morning_1, MA2, 45)
sec16.add_group_subject(eng2Sub1)
sec16.add_group_subject(eng2Sub2)
sec16.add_group_subject(eng2Sub3)
sec16.add_group_subject(eng2Sub4)
sec16.add_group_subject(eng2Sub5)
sec16.add_group_subject(eng2Sub6)
sec16.add_group_subject(eng2Sub7)
sec16.add_group_subject(eng2Sub8)
sec16.add_group_subject(eng2Sub9)
sec16.add_group_subject(eng2Sub10)
sec16.add_group_subject(eng2Sub11)
sec16.add_group_subject(eng2Sub12)

sec17 = Section(17, "2E8", g6, morning_1, MA3, 45)
sec17.add_group_subject(eng2Sub1)
sec17.add_group_subject(eng2Sub2)
sec17.add_group_subject(eng2Sub3)
sec17.add_group_subject(eng2Sub4)
sec17.add_group_subject(eng2Sub5)
sec17.add_group_subject(eng2Sub6)
sec17.add_group_subject(eng2Sub7)
sec17.add_group_subject(eng2Sub8)
sec17.add_group_subject(eng2Sub9)
sec17.add_group_subject(eng2Sub10)
sec17.add_group_subject(eng2Sub11)
sec17.add_group_subject(eng2Sub12)

sec18 = Section(18, "2E9", g6, afternoon_1, MA4, 45)
sec18.add_group_subject(eng2Sub1)
sec18.add_group_subject(eng2Sub2)
sec18.add_group_subject(eng2Sub3)
sec18.add_group_subject(eng2Sub4)
sec18.add_group_subject(eng2Sub5)
sec18.add_group_subject(eng2Sub6)
sec18.add_group_subject(eng2Sub7)
sec18.add_group_subject(eng2Sub8)
sec18.add_group_subject(eng2Sub9)
sec18.add_group_subject(eng2Sub10)
sec18.add_group_subject(eng2Sub11)
sec18.add_group_subject(eng2Sub12)

sec19 = Section(19, "2E10", g6, afternoon_1, MA5, 45)
sec19.add_group_subject(eng2Sub1)
sec19.add_group_subject(eng2Sub2)
sec19.add_group_subject(eng2Sub3)
sec19.add_group_subject(eng2Sub4)
sec19.add_group_subject(eng2Sub5)
sec19.add_group_subject(eng2Sub6)
sec19.add_group_subject(eng2Sub7)
sec19.add_group_subject(eng2Sub8)
sec19.add_group_subject(eng2Sub9)
sec19.add_group_subject(eng2Sub10)
sec19.add_group_subject(eng2Sub11)
sec19.add_group_subject(eng2Sub12)

# First Year Medical
sec20 = Section(20, "1M1", g2, morning_1, BT1, 45)
sec20.add_group_subject(med1Sub1)
sec20.add_group_subject(med1Sub2)
sec20.add_group_subject(med1Sub3)
sec20.add_group_subject(med1Sub4)
sec20.add_group_subject(med1Sub5)
sec20.add_group_subject(med1Sub6)
sec20.add_group_subject(med1Sub7)
sec20.add_group_subject(med1Sub8)
sec20.add_group_subject(med1Sub9)
sec20.add_group_subject(med1Sub10)
sec20.add_group_subject(med1Sub11)
sec20.add_group_subject(med1Sub12)

sec21 = Section(21, "1M2", g2, morning_1, BT2, 45)
sec21.add_group_subject(med1Sub1)
sec21.add_group_subject(med1Sub2)
sec21.add_group_subject(med1Sub3)
sec21.add_group_subject(med1Sub4)
sec21.add_group_subject(med1Sub5)
sec21.add_group_subject(med1Sub6)
sec21.add_group_subject(med1Sub7)
sec21.add_group_subject(med1Sub8)
sec21.add_group_subject(med1Sub9)
sec21.add_group_subject(med1Sub10)
sec21.add_group_subject(med1Sub11)
sec21.add_group_subject(med1Sub12)

sec22 = Section(22, "1M3", g2, morning_1, BT3, 45)
sec22.add_group_subject(med1Sub1)
sec22.add_group_subject(med1Sub2)
sec22.add_group_subject(med1Sub3)
sec22.add_group_subject(med1Sub4)
sec22.add_group_subject(med1Sub5)
sec22.add_group_subject(med1Sub6)
sec22.add_group_subject(med1Sub7)
sec22.add_group_subject(med1Sub8)
sec22.add_group_subject(med1Sub9)
sec22.add_group_subject(med1Sub10)
sec22.add_group_subject(med1Sub11)
sec22.add_group_subject(med1Sub12)

sec23 = Section(23, "1M4", g2, morning_1, BT4, 45)
sec23.add_group_subject(med1Sub1)
sec23.add_group_subject(med1Sub2)
sec23.add_group_subject(med1Sub3)
sec23.add_group_subject(med1Sub4)
sec23.add_group_subject(med1Sub5)
sec23.add_group_subject(med1Sub6)
sec23.add_group_subject(med1Sub7)
sec23.add_group_subject(med1Sub8)
sec23.add_group_subject(med1Sub9)
sec23.add_group_subject(med1Sub10)
sec23.add_group_subject(med1Sub11)
sec23.add_group_subject(med1Sub12)

sec24 = Section(24, "1M5", g2, morning_1, BT5, 45)
sec24.add_group_subject(med1Sub1)
sec24.add_group_subject(med1Sub2)
sec24.add_group_subject(med1Sub3)
sec24.add_group_subject(med1Sub4)
sec24.add_group_subject(med1Sub5)
sec24.add_group_subject(med1Sub6)
sec24.add_group_subject(med1Sub7)
sec24.add_group_subject(med1Sub8)
sec24.add_group_subject(med1Sub9)
sec24.add_group_subject(med1Sub10)
sec24.add_group_subject(med1Sub11)
sec24.add_group_subject(med1Sub12)

sec25 = Section(25, "1M6", g2, morning_1, BT6, 45)
sec25.add_group_subject(med1Sub1)
sec25.add_group_subject(med1Sub2)
sec25.add_group_subject(med1Sub3)
sec25.add_group_subject(med1Sub4)
sec25.add_group_subject(med1Sub5)
sec25.add_group_subject(med1Sub6)
sec25.add_group_subject(med1Sub7)
sec25.add_group_subject(med1Sub8)
sec25.add_group_subject(med1Sub9)
sec25.add_group_subject(med1Sub10)
sec25.add_group_subject(med1Sub11)
sec25.add_group_subject(med1Sub12)

sec26 = Section(26, "1M7", g2, morning_1, BT7, 45)
sec26.add_group_subject(med1Sub1)
sec26.add_group_subject(med1Sub2)
sec26.add_group_subject(med1Sub3)
sec26.add_group_subject(med1Sub4)
sec26.add_group_subject(med1Sub5)
sec26.add_group_subject(med1Sub6)
sec26.add_group_subject(med1Sub7)
sec26.add_group_subject(med1Sub8)
sec26.add_group_subject(med1Sub9)
sec26.add_group_subject(med1Sub10)
sec26.add_group_subject(med1Sub11)
sec26.add_group_subject(med1Sub12)

sec27 = Section(27, "1M10", g2, afternoon_1, BT8, 45)
sec27.add_group_subject(med1Sub1)
sec27.add_group_subject(med1Sub2)
sec27.add_group_subject(med1Sub3)
sec27.add_group_subject(med1Sub4)
sec27.add_group_subject(med1Sub5)
sec27.add_group_subject(med1Sub6)
sec27.add_group_subject(med1Sub7)
sec27.add_group_subject(med1Sub8)
sec27.add_group_subject(med1Sub9)
sec27.add_group_subject(med1Sub10)
sec27.add_group_subject(med1Sub11)
sec27.add_group_subject(med1Sub12)

# Second Year Medical
sec28 = Section(28, "2M1", g7, morning_1, PH1, 45)
sec28.add_group_subject(med2Sub1)
sec28.add_group_subject(med2Sub2)
sec28.add_group_subject(med2Sub3)
sec28.add_group_subject(med2Sub4)
sec28.add_group_subject(med2Sub5)
sec28.add_group_subject(med2Sub6)
sec28.add_group_subject(med2Sub7)
sec28.add_group_subject(med2Sub8)
sec28.add_group_subject(med2Sub9)
sec28.add_group_subject(med2Sub10)
sec28.add_group_subject(med2Sub11)
sec28.add_group_subject(med2Sub12)

sec29 = Section(29, "2M2", g7, morning_1, PH2, 45)
sec29.add_group_subject(med2Sub1)
sec29.add_group_subject(med2Sub2)
sec29.add_group_subject(med2Sub3)
sec29.add_group_subject(med2Sub4)
sec29.add_group_subject(med2Sub5)
sec29.add_group_subject(med2Sub6)
sec29.add_group_subject(med2Sub7)
sec29.add_group_subject(med2Sub8)
sec29.add_group_subject(med2Sub9)
sec29.add_group_subject(med2Sub10)
sec29.add_group_subject(med2Sub11)
sec29.add_group_subject(med2Sub12)

sec30 = Section(30, "2M3", g7, morning_1, PH3, 45)
sec30.add_group_subject(med2Sub1)
sec30.add_group_subject(med2Sub2)
sec30.add_group_subject(med2Sub3)
sec30.add_group_subject(med2Sub4)
sec30.add_group_subject(med2Sub5)
sec30.add_group_subject(med2Sub6)
sec30.add_group_subject(med2Sub7)
sec30.add_group_subject(med2Sub8)
sec30.add_group_subject(med2Sub9)
sec30.add_group_subject(med2Sub10)
sec30.add_group_subject(med2Sub11)
sec30.add_group_subject(med2Sub12)

sec31 = Section(31, "2M4", g7, morning_1, PH4, 45)
sec31.add_group_subject(med2Sub1)
sec31.add_group_subject(med2Sub2)
sec31.add_group_subject(med2Sub3)
sec31.add_group_subject(med2Sub4)
sec31.add_group_subject(med2Sub5)
sec31.add_group_subject(med2Sub6)
sec31.add_group_subject(med2Sub7)
sec31.add_group_subject(med2Sub8)
sec31.add_group_subject(med2Sub9)
sec31.add_group_subject(med2Sub10)
sec31.add_group_subject(med2Sub11)
sec31.add_group_subject(med2Sub12)

sec32 = Section(32, "2M5", g7, morning_1, PH5, 45)
sec32.add_group_subject(med2Sub1)
sec32.add_group_subject(med2Sub2)
sec32.add_group_subject(med2Sub3)
sec32.add_group_subject(med2Sub4)
sec32.add_group_subject(med2Sub5)
sec32.add_group_subject(med2Sub6)
sec32.add_group_subject(med2Sub7)
sec32.add_group_subject(med2Sub8)
sec32.add_group_subject(med2Sub9)
sec32.add_group_subject(med2Sub10)
sec32.add_group_subject(med2Sub11)
sec32.add_group_subject(med2Sub12)

sec33 = Section(33, "2M6", g7, morning_1, PH6, 45)
sec33.add_group_subject(med2Sub1)
sec33.add_group_subject(med2Sub2)
sec33.add_group_subject(med2Sub3)
sec33.add_group_subject(med2Sub4)
sec33.add_group_subject(med2Sub5)
sec33.add_group_subject(med2Sub6)
sec33.add_group_subject(med2Sub7)
sec33.add_group_subject(med2Sub8)
sec33.add_group_subject(med2Sub9)
sec33.add_group_subject(med2Sub10)
sec33.add_group_subject(med2Sub11)
sec33.add_group_subject(med2Sub12)

sec34 = Section(34, "2M7", g7, morning_1, PH7, 45)
sec34.add_group_subject(med2Sub1)
sec34.add_group_subject(med2Sub2)
sec34.add_group_subject(med2Sub3)
sec34.add_group_subject(med2Sub4)
sec34.add_group_subject(med2Sub5)
sec34.add_group_subject(med2Sub6)
sec34.add_group_subject(med2Sub7)
sec34.add_group_subject(med2Sub8)
sec34.add_group_subject(med2Sub9)
sec34.add_group_subject(med2Sub10)
sec34.add_group_subject(med2Sub11)
sec34.add_group_subject(med2Sub12)

sec35 = Section(35, "2M8", g7, morning_1, PH8, 45)
sec35.add_group_subject(med2Sub1)
sec35.add_group_subject(med2Sub2)
sec35.add_group_subject(med2Sub3)
sec35.add_group_subject(med2Sub4)
sec35.add_group_subject(med2Sub5)
sec35.add_group_subject(med2Sub6)
sec35.add_group_subject(med2Sub7)
sec35.add_group_subject(med2Sub8)
sec35.add_group_subject(med2Sub9)
sec35.add_group_subject(med2Sub10)
sec35.add_group_subject(med2Sub11)
sec35.add_group_subject(med2Sub12)

# First Year ICS
sec36 = Section(36, "1C1", g3, morning_1, Comp1, 45)
sec36.add_group_subject(ics1Sub1)
sec36.add_group_subject(ics1Sub2)
sec36.add_group_subject(ics1Sub3)
sec36.add_group_subject(ics1Sub4)
sec36.add_group_subject(ics1Sub5)
sec36.add_group_subject(ics1Sub6)
sec36.add_group_subject(ics1Sub7)
sec36.add_group_subject(ics1Sub8)
sec36.add_group_subject(ics1Sub9)
sec36.add_group_subject(ics1Sub10)
sec36.add_group_subject(ics1Sub11)
sec36.add_group_subject(ics1Sub12)

sec37 = Section(37, "1C2", g3, morning_1, Comp2, 45)
sec37.add_group_subject(ics1Sub1)
sec37.add_group_subject(ics1Sub2)
sec37.add_group_subject(ics1Sub3)
sec37.add_group_subject(ics1Sub4)
sec37.add_group_subject(ics1Sub5)
sec37.add_group_subject(ics1Sub6)
sec37.add_group_subject(ics1Sub7)
sec37.add_group_subject(ics1Sub8)
sec37.add_group_subject(ics1Sub9)
sec37.add_group_subject(ics1Sub10)
sec37.add_group_subject(ics1Sub11)
sec37.add_group_subject(ics1Sub12)

sec38 = Section(38, "1C3", g3, morning_1, Comp3, 45)
sec38.add_group_subject(ics1Sub1)
sec38.add_group_subject(ics1Sub2)
sec38.add_group_subject(ics1Sub3)
sec38.add_group_subject(ics1Sub4)
sec38.add_group_subject(ics1Sub5)
sec38.add_group_subject(ics1Sub6)
sec38.add_group_subject(ics1Sub7)
sec38.add_group_subject(ics1Sub8)
sec38.add_group_subject(ics1Sub9)
sec38.add_group_subject(ics1Sub10)
sec38.add_group_subject(ics1Sub11)
sec38.add_group_subject(ics1Sub12)

sec39 = Section(39, "1C4", g3, morning_1, Comp4, 45)
sec39.add_group_subject(ics1Sub1)
sec39.add_group_subject(ics1Sub2)
sec39.add_group_subject(ics1Sub3)
sec39.add_group_subject(ics1Sub4)
sec39.add_group_subject(ics1Sub5)
sec39.add_group_subject(ics1Sub6)
sec39.add_group_subject(ics1Sub7)
sec39.add_group_subject(ics1Sub8)
sec39.add_group_subject(ics1Sub9)
sec39.add_group_subject(ics1Sub10)
sec39.add_group_subject(ics1Sub11)
sec39.add_group_subject(ics1Sub12)

sec40 = Section(40, "1C5", g3, morning_1, Comp5, 45)
sec40.add_group_subject(ics1Sub1)
sec40.add_group_subject(ics1Sub2)
sec40.add_group_subject(ics1Sub3)
sec40.add_group_subject(ics1Sub4)
sec40.add_group_subject(ics1Sub5)
sec40.add_group_subject(ics1Sub6)
sec40.add_group_subject(ics1Sub7)
sec40.add_group_subject(ics1Sub8)
sec40.add_group_subject(ics1Sub9)
sec40.add_group_subject(ics1Sub10)
sec40.add_group_subject(ics1Sub11)
sec40.add_group_subject(ics1Sub12)

sec41 = Section(41, "1C6", g3, morning_1, Comp6, 45)
sec41.add_group_subject(ics1Sub1)
sec41.add_group_subject(ics1Sub2)
sec41.add_group_subject(ics1Sub3)
sec41.add_group_subject(ics1Sub4)
sec41.add_group_subject(ics1Sub5)
sec41.add_group_subject(ics1Sub6)
sec41.add_group_subject(ics1Sub7)
sec41.add_group_subject(ics1Sub8)
sec41.add_group_subject(ics1Sub9)
sec41.add_group_subject(ics1Sub10)
sec41.add_group_subject(ics1Sub11)
sec41.add_group_subject(ics1Sub12)

sec42 = Section(42, "1C7", g3, morning_1, Comp7, 45)
sec42.add_group_subject(ics1Sub1)
sec42.add_group_subject(ics1Sub2)
sec42.add_group_subject(ics1Sub3)
sec42.add_group_subject(ics1Sub4)
sec42.add_group_subject(ics1Sub5)
sec42.add_group_subject(ics1Sub6)
sec42.add_group_subject(ics1Sub7)
sec42.add_group_subject(ics1Sub8)
sec42.add_group_subject(ics1Sub9)
sec42.add_group_subject(ics1Sub10)
sec42.add_group_subject(ics1Sub11)
sec42.add_group_subject(ics1Sub12)

sec43 = Section(43, "1C8", g3, morning_1, EN1, 45)
sec43.add_group_subject(ics1Sub1)
sec43.add_group_subject(ics1Sub2)
sec43.add_group_subject(ics1Sub3)
sec43.add_group_subject(ics1Sub4)
sec43.add_group_subject(ics1Sub5)
sec43.add_group_subject(ics1Sub6)
sec43.add_group_subject(ics1Sub7)
sec43.add_group_subject(ics1Sub8)
sec43.add_group_subject(ics1Sub9)
sec43.add_group_subject(ics1Sub10)
sec43.add_group_subject(ics1Sub11)
sec43.add_group_subject(ics1Sub12)

sec44 = Section(44, "1C9", g3, morning_1, EN2, 45)
sec44.add_group_subject(ics1Sub1)
sec44.add_group_subject(ics1Sub2)
sec44.add_group_subject(ics1Sub3)
sec44.add_group_subject(ics1Sub4)
sec44.add_group_subject(ics1Sub5)
sec44.add_group_subject(ics1Sub6)
sec44.add_group_subject(ics1Sub7)
sec44.add_group_subject(ics1Sub8)
sec44.add_group_subject(ics1Sub9)
sec44.add_group_subject(ics1Sub10)
sec44.add_group_subject(ics1Sub11)
sec44.add_group_subject(ics1Sub12)

sec45 = Section(45, "1C10", g3, morning_1, EN3, 45)
sec45.add_group_subject(ics1Sub1)
sec45.add_group_subject(ics1Sub2)
sec45.add_group_subject(ics1Sub3)
sec45.add_group_subject(ics1Sub4)
sec45.add_group_subject(ics1Sub5)
sec45.add_group_subject(ics1Sub6)
sec45.add_group_subject(ics1Sub7)
sec45.add_group_subject(ics1Sub8)
sec45.add_group_subject(ics1Sub9)
sec45.add_group_subject(ics1Sub10)
sec45.add_group_subject(ics1Sub11)
sec45.add_group_subject(ics1Sub12)

sec46 = Section(46, "1C11", g3, morning_1, EN4, 45)
sec46.add_group_subject(ics1Sub1)
sec46.add_group_subject(ics1Sub2)
sec46.add_group_subject(ics1Sub3)
sec46.add_group_subject(ics1Sub4)
sec46.add_group_subject(ics1Sub5)
sec46.add_group_subject(ics1Sub6)
sec46.add_group_subject(ics1Sub7)
sec46.add_group_subject(ics1Sub8)
sec46.add_group_subject(ics1Sub9)
sec46.add_group_subject(ics1Sub10)
sec46.add_group_subject(ics1Sub11)
sec46.add_group_subject(ics1Sub12)

sec47 = Section(47, "1C12", g3, morning_1, EN5, 45)
sec47.add_group_subject(ics1Sub1)
sec47.add_group_subject(ics1Sub2)
sec47.add_group_subject(ics1Sub3)
sec47.add_group_subject(ics1Sub4)
sec47.add_group_subject(ics1Sub5)
sec47.add_group_subject(ics1Sub6)
sec47.add_group_subject(ics1Sub7)
sec47.add_group_subject(ics1Sub8)
sec47.add_group_subject(ics1Sub9)
sec47.add_group_subject(ics1Sub10)
sec47.add_group_subject(ics1Sub11)
sec47.add_group_subject(ics1Sub12)

sec48 = Section(48, "1C13", g3, morning_1, EN6, 45)
sec48.add_group_subject(ics1Sub1)
sec48.add_group_subject(ics1Sub2)
sec48.add_group_subject(ics1Sub3)
sec48.add_group_subject(ics1Sub4)
sec48.add_group_subject(ics1Sub5)
sec48.add_group_subject(ics1Sub6)
sec48.add_group_subject(ics1Sub7)
sec48.add_group_subject(ics1Sub8)
sec48.add_group_subject(ics1Sub9)
sec48.add_group_subject(ics1Sub10)
sec48.add_group_subject(ics1Sub11)
sec48.add_group_subject(ics1Sub12)

sec49 = Section(49, "1C14", g3, morning_1, EN7, 45)
sec49.add_group_subject(ics1Sub1)
sec49.add_group_subject(ics1Sub2)
sec49.add_group_subject(ics1Sub3)
sec49.add_group_subject(ics1Sub4)
sec49.add_group_subject(ics1Sub5)
sec49.add_group_subject(ics1Sub6)
sec49.add_group_subject(ics1Sub7)
sec49.add_group_subject(ics1Sub8)
sec49.add_group_subject(ics1Sub9)
sec49.add_group_subject(ics1Sub10)
sec49.add_group_subject(ics1Sub11)
sec49.add_group_subject(ics1Sub12)

# First Year ICS Afternoon
sec50 = Section(50, "1C15", g3, afternoon_1, EN8, 45)
sec50.add_group_subject(ics1Sub1)
sec50.add_group_subject(ics1Sub2)
sec50.add_group_subject(ics1Sub3)
sec50.add_group_subject(ics1Sub4)
sec50.add_group_subject(ics1Sub6)
sec50.add_group_subject(ics1Sub7)
sec50.add_group_subject(ics1Sub8)
sec50.add_group_subject(ics1Sub9)
sec50.add_group_subject(ics1Sub10)
sec50.add_group_subject(ics1Sub11)
sec50.add_group_subject(ics1Sub12)
sec50.add_group_subject(ics1Sub13)

sec51 = Section(51, "1C16", g3, afternoon_1, EN9, 45)
sec51.add_group_subject(ics1Sub1)
sec51.add_group_subject(ics1Sub2)
sec51.add_group_subject(ics1Sub3)
sec51.add_group_subject(ics1Sub4)
sec51.add_group_subject(ics1Sub6)
sec51.add_group_subject(ics1Sub7)
sec51.add_group_subject(ics1Sub8)
sec51.add_group_subject(ics1Sub9)
sec51.add_group_subject(ics1Sub10)
sec51.add_group_subject(ics1Sub11)
sec51.add_group_subject(ics1Sub12)
sec51.add_group_subject(ics1Sub13)

sec52 = Section(52, "1C17", g3, afternoon_1, EN10, 45)
sec52.add_group_subject(ics1Sub1)
sec52.add_group_subject(ics1Sub2)
sec52.add_group_subject(ics1Sub3)
sec52.add_group_subject(ics1Sub4)
sec52.add_group_subject(ics1Sub6)
sec52.add_group_subject(ics1Sub7)
sec52.add_group_subject(ics1Sub8)
sec52.add_group_subject(ics1Sub9)
sec52.add_group_subject(ics1Sub10)
sec52.add_group_subject(ics1Sub11)
sec52.add_group_subject(ics1Sub12)
sec52.add_group_subject(ics1Sub13)

sec53 = Section(53, "1C18", g3, afternoon_1, EN11, 45)
sec53.add_group_subject(ics1Sub1)
sec53.add_group_subject(ics1Sub2)
sec53.add_group_subject(ics1Sub3)
sec53.add_group_subject(ics1Sub4)
sec53.add_group_subject(ics1Sub6)
sec53.add_group_subject(ics1Sub7)
sec53.add_group_subject(ics1Sub8)
sec53.add_group_subject(ics1Sub9)
sec53.add_group_subject(ics1Sub10)
sec53.add_group_subject(ics1Sub11)
sec53.add_group_subject(ics1Sub12)
sec53.add_group_subject(ics1Sub13)

sec54 = Section(54, "1C19", g3, afternoon_1, EN12, 45)
sec54.add_group_subject(ics1Sub1)
sec54.add_group_subject(ics1Sub2)
sec54.add_group_subject(ics1Sub3)
sec54.add_group_subject(ics1Sub4)
sec54.add_group_subject(ics1Sub6)
sec54.add_group_subject(ics1Sub7)
sec54.add_group_subject(ics1Sub8)
sec54.add_group_subject(ics1Sub9)
sec54.add_group_subject(ics1Sub10)
sec54.add_group_subject(ics1Sub11)
sec54.add_group_subject(ics1Sub12)
sec54.add_group_subject(ics1Sub13)

sec55 = Section(55, "1C20", g3, afternoon_1, EN13, 45)
sec55.add_group_subject(ics1Sub1)
sec55.add_group_subject(ics1Sub2)
sec55.add_group_subject(ics1Sub3)
sec55.add_group_subject(ics1Sub4)
sec55.add_group_subject(ics1Sub6)
sec55.add_group_subject(ics1Sub7)
sec55.add_group_subject(ics1Sub8)
sec55.add_group_subject(ics1Sub9)
sec55.add_group_subject(ics1Sub10)
sec55.add_group_subject(ics1Sub11)
sec55.add_group_subject(ics1Sub12)
sec55.add_group_subject(ics1Sub13)

# Second Year ICS
sec56 = Section(56, "2C1", g8, morning_1, UR1, 45)
sec56.add_group_subject(ics2Sub1)
sec56.add_group_subject(ics2Sub2)
sec56.add_group_subject(ics2Sub3)
sec56.add_group_subject(ics2Sub4)
sec56.add_group_subject(ics2Sub5)
sec56.add_group_subject(ics2Sub6)
sec56.add_group_subject(ics2Sub7)
sec56.add_group_subject(ics2Sub8)
sec56.add_group_subject(ics2Sub9)
sec56.add_group_subject(ics2Sub10)
sec56.add_group_subject(ics2Sub11)
sec56.add_group_subject(ics2Sub12)

sec57 = Section(57, "2C2", g8, morning_1, UR2, 45)
sec57.add_group_subject(ics2Sub1)
sec57.add_group_subject(ics2Sub2)
sec57.add_group_subject(ics2Sub3)
sec57.add_group_subject(ics2Sub4)
sec57.add_group_subject(ics2Sub5)
sec57.add_group_subject(ics2Sub6)
sec57.add_group_subject(ics2Sub7)
sec57.add_group_subject(ics2Sub8)
sec57.add_group_subject(ics2Sub9)
sec57.add_group_subject(ics2Sub10)
sec57.add_group_subject(ics2Sub11)
sec57.add_group_subject(ics2Sub12)

sec58 = Section(58, "2C3", g8, morning_1, UR3, 45)
sec58.add_group_subject(ics2Sub1)
sec58.add_group_subject(ics2Sub2)
sec58.add_group_subject(ics2Sub3)
sec58.add_group_subject(ics2Sub4)
sec58.add_group_subject(ics2Sub5)
sec58.add_group_subject(ics2Sub6)
sec58.add_group_subject(ics2Sub7)
sec58.add_group_subject(ics2Sub8)
sec58.add_group_subject(ics2Sub9)
sec58.add_group_subject(ics2Sub10)
sec58.add_group_subject(ics2Sub11)
sec58.add_group_subject(ics2Sub12)

sec59 = Section(59, "2C4", g8, morning_1, UR4, 45)
sec59.add_group_subject(ics2Sub1)
sec59.add_group_subject(ics2Sub2)
sec59.add_group_subject(ics2Sub3)
sec59.add_group_subject(ics2Sub4)
sec59.add_group_subject(ics2Sub5)
sec59.add_group_subject(ics2Sub6)
sec59.add_group_subject(ics2Sub7)
sec59.add_group_subject(ics2Sub8)
sec59.add_group_subject(ics2Sub9)
sec59.add_group_subject(ics2Sub10)
sec59.add_group_subject(ics2Sub11)
sec59.add_group_subject(ics2Sub12)

sec60 = Section(60, "2C5", g8, morning_1, UR5, 45)
sec60.add_group_subject(ics2Sub1)
sec60.add_group_subject(ics2Sub2)
sec60.add_group_subject(ics2Sub3)
sec60.add_group_subject(ics2Sub4)
sec60.add_group_subject(ics2Sub5)
sec60.add_group_subject(ics2Sub6)
sec60.add_group_subject(ics2Sub7)
sec60.add_group_subject(ics2Sub8)
sec60.add_group_subject(ics2Sub9)
sec60.add_group_subject(ics2Sub10)
sec60.add_group_subject(ics2Sub11)
sec60.add_group_subject(ics2Sub12)

sec61 = Section(61, "2C6", g8, morning_1, UR6, 45)
sec61.add_group_subject(ics2Sub1)
sec61.add_group_subject(ics2Sub2)
sec61.add_group_subject(ics2Sub3)
sec61.add_group_subject(ics2Sub4)
sec61.add_group_subject(ics2Sub5)
sec61.add_group_subject(ics2Sub6)
sec61.add_group_subject(ics2Sub7)
sec61.add_group_subject(ics2Sub8)
sec61.add_group_subject(ics2Sub9)
sec61.add_group_subject(ics2Sub10)
sec61.add_group_subject(ics2Sub11)
sec61.add_group_subject(ics2Sub12)

sec62 = Section(62, "2C7", g8, morning_1, UR7, 45)
sec62.add_group_subject(ics2Sub1)
sec62.add_group_subject(ics2Sub2)
sec62.add_group_subject(ics2Sub3)
sec62.add_group_subject(ics2Sub4)
sec62.add_group_subject(ics2Sub5)
sec62.add_group_subject(ics2Sub6)
sec62.add_group_subject(ics2Sub7)
sec62.add_group_subject(ics2Sub8)
sec62.add_group_subject(ics2Sub9)
sec62.add_group_subject(ics2Sub10)
sec62.add_group_subject(ics2Sub11)
sec62.add_group_subject(ics2Sub12)

sec63 = Section(63, "2C8", g8, morning_1, UR8, 45)
sec63.add_group_subject(ics2Sub1)
sec63.add_group_subject(ics2Sub2)
sec63.add_group_subject(ics2Sub3)
sec63.add_group_subject(ics2Sub4)
sec63.add_group_subject(ics2Sub5)
sec63.add_group_subject(ics2Sub6)
sec63.add_group_subject(ics2Sub7)
sec63.add_group_subject(ics2Sub8)
sec63.add_group_subject(ics2Sub9)
sec63.add_group_subject(ics2Sub10)
sec63.add_group_subject(ics2Sub11)
sec63.add_group_subject(ics2Sub12)

# Second Year ICS Afternoon
sec64 = Section(64, "2C9", g8, afternoon_1, UR9, 45)
sec64.add_group_subject(ics2Sub1)
sec64.add_group_subject(ics2Sub2)
sec64.add_group_subject(ics2Sub3)
sec64.add_group_subject(ics2Sub4)
sec64.add_group_subject(ics2Sub6)
sec64.add_group_subject(ics2Sub7)
sec64.add_group_subject(ics2Sub8)
sec64.add_group_subject(ics2Sub9)
sec64.add_group_subject(ics2Sub10)
sec64.add_group_subject(ics2Sub11)
sec64.add_group_subject(ics2Sub12)
sec64.add_group_subject(ics2Sub13)

sec65 = Section(65, "2C10", g8, afternoon_1, UR10, 45)
sec65.add_group_subject(ics2Sub1)
sec65.add_group_subject(ics2Sub2)
sec65.add_group_subject(ics2Sub3)
sec65.add_group_subject(ics2Sub4)
sec65.add_group_subject(ics2Sub6)
sec65.add_group_subject(ics2Sub7)
sec65.add_group_subject(ics2Sub8)
sec65.add_group_subject(ics2Sub9)
sec65.add_group_subject(ics2Sub10)
sec65.add_group_subject(ics2Sub11)
sec65.add_group_subject(ics2Sub12)
sec65.add_group_subject(ics2Sub13)

sec66 = Section(66, "2C11", g8, afternoon_1, UR11, 45)
sec66.add_group_subject(ics2Sub1)
sec66.add_group_subject(ics2Sub2)
sec66.add_group_subject(ics2Sub3)
sec66.add_group_subject(ics2Sub4)
sec66.add_group_subject(ics2Sub6)
sec66.add_group_subject(ics2Sub7)
sec66.add_group_subject(ics2Sub8)
sec66.add_group_subject(ics2Sub9)
sec66.add_group_subject(ics2Sub10)
sec66.add_group_subject(ics2Sub11)
sec66.add_group_subject(ics2Sub12)
sec66.add_group_subject(ics2Sub13)

sec67 = Section(67, "2C12", g8, afternoon_1, UR12, 45)
sec67.add_group_subject(ics2Sub1)
sec67.add_group_subject(ics2Sub2)
sec67.add_group_subject(ics2Sub3)
sec67.add_group_subject(ics2Sub4)
sec67.add_group_subject(ics2Sub6)
sec67.add_group_subject(ics2Sub7)
sec67.add_group_subject(ics2Sub8)
sec67.add_group_subject(ics2Sub9)
sec67.add_group_subject(ics2Sub10)
sec67.add_group_subject(ics2Sub11)
sec67.add_group_subject(ics2Sub12)
sec67.add_group_subject(ics2Sub13)

sec68 = Section(68, "2C13", g8, afternoon_1, UR13, 45)
sec68.add_group_subject(ics2Sub1)
sec68.add_group_subject(ics2Sub2)
sec68.add_group_subject(ics2Sub3)
sec68.add_group_subject(ics2Sub4)
sec68.add_group_subject(ics2Sub6)
sec68.add_group_subject(ics2Sub7)
sec68.add_group_subject(ics2Sub8)
sec68.add_group_subject(ics2Sub9)
sec68.add_group_subject(ics2Sub10)
sec68.add_group_subject(ics2Sub11)
sec68.add_group_subject(ics2Sub12)
sec68.add_group_subject(ics2Sub13)

sec69 = Section(69, "2C14", g8, afternoon_1, UR14, 45)
sec69.add_group_subject(ics2Sub1)
sec69.add_group_subject(ics2Sub2)
sec69.add_group_subject(ics2Sub3)
sec69.add_group_subject(ics2Sub4)
sec69.add_group_subject(ics2Sub6)
sec69.add_group_subject(ics2Sub7)
sec69.add_group_subject(ics2Sub8)
sec69.add_group_subject(ics2Sub9)
sec69.add_group_subject(ics2Sub10)
sec69.add_group_subject(ics2Sub11)
sec69.add_group_subject(ics2Sub12)
sec69.add_group_subject(ics2Sub13)

sec70 = Section(70, "2C15", g8, afternoon_1, UR15, 45)
sec70.add_group_subject(ics2Sub1)
sec70.add_group_subject(ics2Sub2)
sec70.add_group_subject(ics2Sub3)
sec70.add_group_subject(ics2Sub4)
sec70.add_group_subject(ics2Sub6)
sec70.add_group_subject(ics2Sub7)
sec70.add_group_subject(ics2Sub8)
sec70.add_group_subject(ics2Sub9)
sec70.add_group_subject(ics2Sub10)
sec70.add_group_subject(ics2Sub11)
sec70.add_group_subject(ics2Sub12)
sec70.add_group_subject(ics2Sub13)

sec71 = Section(71, "2C16", g8, afternoon_1, Comp6, 45)
sec71.add_group_subject(ics2Sub1)
sec71.add_group_subject(ics2Sub2)
sec71.add_group_subject(ics2Sub3)
sec71.add_group_subject(ics2Sub4)
sec71.add_group_subject(ics2Sub6)
sec71.add_group_subject(ics2Sub7)
sec71.add_group_subject(ics2Sub8)
sec71.add_group_subject(ics2Sub9)
sec71.add_group_subject(ics2Sub10)
sec71.add_group_subject(ics2Sub11)
sec71.add_group_subject(ics2Sub12)
sec71.add_group_subject(ics2Sub13)

# First Year Commerce
sec72 = Section(72, "1B1", g4, morning_2, Com1, 45)
sec72.add_group_subject(com1Sub1)
sec72.add_group_subject(com1Sub2)
sec72.add_group_subject(com1Sub3)
sec72.add_group_subject(com1Sub4)
sec72.add_group_subject(com1Sub5)
sec72.add_group_subject(com1Sub6)
sec72.add_group_subject(com1Sub7)
sec72.add_group_subject(com1Sub8)
sec72.add_group_subject(com1Sub9)
sec72.add_group_subject(com1Sub10)
sec72.add_group_subject(com1Sub11)
sec72.add_group_subject(com1Sub12)
sec72.add_group_subject(com1Sub13)

sec73 = Section(73, "1B2", g4, morning_2, Com2, 45)
sec73.add_group_subject(com1Sub1)
sec73.add_group_subject(com1Sub2)
sec73.add_group_subject(com1Sub3)
sec73.add_group_subject(com1Sub4)
sec73.add_group_subject(com1Sub5)
sec73.add_group_subject(com1Sub6)
sec73.add_group_subject(com1Sub7)
sec73.add_group_subject(com1Sub8)
sec73.add_group_subject(com1Sub9)
sec73.add_group_subject(com1Sub10)
sec73.add_group_subject(com1Sub11)
sec73.add_group_subject(com1Sub12)
sec73.add_group_subject(com1Sub13)

sec74 = Section(74, "1B3", g4, morning_2, Com3, 45)
sec74.add_group_subject(com1Sub1)
sec74.add_group_subject(com1Sub2)
sec74.add_group_subject(com1Sub3)
sec74.add_group_subject(com1Sub4)
sec74.add_group_subject(com1Sub5)
sec74.add_group_subject(com1Sub6)
sec74.add_group_subject(com1Sub7)
sec74.add_group_subject(com1Sub8)
sec74.add_group_subject(com1Sub9)
sec74.add_group_subject(com1Sub10)
sec74.add_group_subject(com1Sub11)
sec74.add_group_subject(com1Sub12)
sec74.add_group_subject(com1Sub13)

sec75 = Section(75, "1B4", g4, morning_2, Com4, 45)
sec75.add_group_subject(com1Sub1)
sec75.add_group_subject(com1Sub2)
sec75.add_group_subject(com1Sub3)
sec75.add_group_subject(com1Sub4)
sec75.add_group_subject(com1Sub5)
sec75.add_group_subject(com1Sub6)
sec75.add_group_subject(com1Sub7)
sec75.add_group_subject(com1Sub8)
sec75.add_group_subject(com1Sub9)
sec75.add_group_subject(com1Sub10)
sec75.add_group_subject(com1Sub11)
sec75.add_group_subject(com1Sub12)
sec75.add_group_subject(com1Sub13)

sec76 = Section(76, "1B5", g4, morning_2, Com5, 45)
sec76.add_group_subject(com1Sub1)
sec76.add_group_subject(com1Sub2)
sec76.add_group_subject(com1Sub3)
sec76.add_group_subject(com1Sub4)
sec76.add_group_subject(com1Sub5)
sec76.add_group_subject(com1Sub6)
sec76.add_group_subject(com1Sub7)
sec76.add_group_subject(com1Sub8)
sec76.add_group_subject(com1Sub9)
sec76.add_group_subject(com1Sub10)
sec76.add_group_subject(com1Sub11)
sec76.add_group_subject(com1Sub12)
sec76.add_group_subject(com1Sub13)

sec77 = Section(77, "1B6", g4, afternoon_1, Com6, 45)
sec77.add_group_subject(com1Sub1)
sec77.add_group_subject(com1Sub2)
sec77.add_group_subject(com1Sub3)
sec77.add_group_subject(com1Sub4)
sec77.add_group_subject(com1Sub5)
sec77.add_group_subject(com1Sub6)
sec77.add_group_subject(com1Sub7)
sec77.add_group_subject(com1Sub8)
sec77.add_group_subject(com1Sub9)
sec77.add_group_subject(com1Sub10)
sec77.add_group_subject(com1Sub11)
sec77.add_group_subject(com1Sub12)
sec77.add_group_subject(com1Sub13)

# Second Year Commerce
sec78 = Section(78, "2B1", g9, morning_2, TQ1, 45)
sec78.add_group_subject(com2Sub1)
sec78.add_group_subject(com2Sub2)
sec78.add_group_subject(com2Sub3)
sec78.add_group_subject(com2Sub4)
sec78.add_group_subject(com2Sub5)
sec78.add_group_subject(com2Sub6)
sec78.add_group_subject(com2Sub7)
sec78.add_group_subject(com2Sub8)
sec78.add_group_subject(com2Sub9)
sec78.add_group_subject(com2Sub10)
sec78.add_group_subject(com2Sub11)
sec78.add_group_subject(com2Sub12)
sec78.add_group_subject(com2Sub13)

sec79 = Section(79, "2B2", g9, morning_2, TQ2, 45)
sec79.add_group_subject(com2Sub1)
sec79.add_group_subject(com2Sub2)
sec79.add_group_subject(com2Sub3)
sec79.add_group_subject(com2Sub4)
sec79.add_group_subject(com2Sub5)
sec79.add_group_subject(com2Sub6)
sec79.add_group_subject(com2Sub7)
sec79.add_group_subject(com2Sub8)
sec79.add_group_subject(com2Sub9)
sec79.add_group_subject(com2Sub10)
sec79.add_group_subject(com2Sub11)
sec79.add_group_subject(com2Sub12)
sec79.add_group_subject(com2Sub13)

sec80 = Section(80, "2B3", g9, morning_2, TQ3, 45)
sec80.add_group_subject(com2Sub1)
sec80.add_group_subject(com2Sub2)
sec80.add_group_subject(com2Sub3)
sec80.add_group_subject(com2Sub4)
sec80.add_group_subject(com2Sub5)
sec80.add_group_subject(com2Sub6)
sec80.add_group_subject(com2Sub7)
sec80.add_group_subject(com2Sub8)
sec80.add_group_subject(com2Sub9)
sec80.add_group_subject(com2Sub10)
sec80.add_group_subject(com2Sub11)
sec80.add_group_subject(com2Sub12)
sec80.add_group_subject(com2Sub13)

sec81 = Section(81, "2B4", g9, morning_2, TQ4, 45)
sec81.add_group_subject(com2Sub1)
sec81.add_group_subject(com2Sub2)
sec81.add_group_subject(com2Sub3)
sec81.add_group_subject(com2Sub4)
sec81.add_group_subject(com2Sub5)
sec81.add_group_subject(com2Sub6)
sec81.add_group_subject(com2Sub7)
sec81.add_group_subject(com2Sub8)
sec81.add_group_subject(com2Sub9)
sec81.add_group_subject(com2Sub10)
sec81.add_group_subject(com2Sub11)
sec81.add_group_subject(com2Sub12)
sec81.add_group_subject(com2Sub13)

sec82 = Section(82, "2B5", g9, morning_2, TQ5, 45)
sec82.add_group_subject(com2Sub1)
sec82.add_group_subject(com2Sub2)
sec82.add_group_subject(com2Sub3)
sec82.add_group_subject(com2Sub4)
sec82.add_group_subject(com2Sub5)
sec82.add_group_subject(com2Sub6)
sec82.add_group_subject(com2Sub7)
sec82.add_group_subject(com2Sub8)
sec82.add_group_subject(com2Sub9)
sec82.add_group_subject(com2Sub10)
sec82.add_group_subject(com2Sub11)
sec82.add_group_subject(com2Sub12)
sec82.add_group_subject(com2Sub13)

sec83 = Section(83, "2B6", g9, afternoon_1, TQ6, 45)
sec83.add_group_subject(com2Sub1)
sec83.add_group_subject(com2Sub2)
sec83.add_group_subject(com2Sub3)
sec83.add_group_subject(com2Sub4)
sec83.add_group_subject(com2Sub5)
sec83.add_group_subject(com2Sub6)
sec83.add_group_subject(com2Sub7)
sec83.add_group_subject(com2Sub8)
sec83.add_group_subject(com2Sub9)
sec83.add_group_subject(com2Sub10)
sec83.add_group_subject(com2Sub11)
sec83.add_group_subject(com2Sub12)
sec83.add_group_subject(com2Sub13)

# First Year FA
sec84 = Section(84, "1H1", g5, morning_2, SS1, 45)
sec84.add_group_subject(fa1Sub1)
sec84.add_group_subject(fa1Sub3)
sec84.add_group_subject(fa1Sub7)
sec84.add_group_subject(fa1Sub8)
sec84.add_group_subject(fa1Sub9)
sec84.add_group_subject(fa1Sub10)
sec84.add_group_subject(fa1Sub11)
sec84.add_group_subject(fa1Sub12)
sec84.add_group_subject(fa1Sub13)

subSection1 = SubSection(1, "1H1A", sec84, 20)
subSection1.add_group_subject(fa1Sub14)
subSection1.add_group_subject(fa1Sub6)
subSection1.add_group_subject(fa1Sub15)

subSection2 = SubSection(2, "1H1B", sec84, 25)
subSection2.add_group_subject(fa1Sub14)
subSection2.add_group_subject(fa1Sub5)
subSection2.add_group_subject(fa1Sub15)

sec84.add_sub_section(subSection1)
sec84.add_sub_section(subSection2)

sec85 = Section(85, "1H2", g5, morning_2, SS2, 45)
sec85.add_group_subject(fa1Sub1)
sec85.add_group_subject(fa1Sub3)
sec85.add_group_subject(fa1Sub7)
sec85.add_group_subject(fa1Sub8)
sec85.add_group_subject(fa1Sub9)
sec85.add_group_subject(fa1Sub10)
sec85.add_group_subject(fa1Sub11)
sec85.add_group_subject(fa1Sub12)
sec85.add_group_subject(fa1Sub13)
sec85.add_group_subject(fa1Sub16)
sec85.add_group_subject(fa1Sub17)
sec85.add_group_subject(fa1Sub5)

sec86 = Section(86, "1H3", g5, morning_2, SS3, 45)
sec86.add_group_subject(fa1Sub1)
sec86.add_group_subject(fa1Sub3)
sec86.add_group_subject(fa1Sub7)
sec86.add_group_subject(fa1Sub8)
sec86.add_group_subject(fa1Sub9)
sec86.add_group_subject(fa1Sub10)
sec86.add_group_subject(fa1Sub11)
sec86.add_group_subject(fa1Sub12)
sec86.add_group_subject(fa1Sub13)

subSection3 = SubSection(3, "1H3A", sec86, 20)
subSection3.add_group_subject(fa1Sub4)
subSection3.add_group_subject(fa1Sub17)
subSection3.add_group_subject(fa1Sub14)

subSection4 = SubSection(4, "1H3B", sec86, 25)
subSection4.add_group_subject(fa1Sub16)
subSection4.add_group_subject(fa1Sub17)
subSection4.add_group_subject(fa1Sub6)

sec86.add_sub_section(subSection3)
sec86.add_sub_section(subSection4)

sec87 = Section(87, "1H4", g5, morning_2, SS4, 45)
sec87.add_group_subject(fa1Sub1)
sec87.add_group_subject(fa1Sub3)
sec87.add_group_subject(fa1Sub7)
sec87.add_group_subject(fa1Sub8)
sec87.add_group_subject(fa1Sub9)
sec87.add_group_subject(fa1Sub10)
sec87.add_group_subject(fa1Sub11)
sec87.add_group_subject(fa1Sub12)
sec87.add_group_subject(fa1Sub13)

subSection5 = SubSection(5, "1H4A", sec87, 20)
subSection5.add_group_subject(fa1Sub14)
subSection5.add_group_subject(fa1Sub18)
subSection5.add_group_subject(fa1Sub15)

subSection6 = SubSection(6, "1H4B", sec87, 25)
subSection6.add_group_subject(fa1Sub4)
subSection6.add_group_subject(fa1Sub18)
subSection6.add_group_subject(fa1Sub15)

sec87.add_sub_section(subSection5)
sec87.add_sub_section(subSection6)

sec88 = Section(88, "1H5", g5, morning_2, SS5, 45)
sec88.add_group_subject(fa1Sub1)
sec88.add_group_subject(fa1Sub3)
sec88.add_group_subject(fa1Sub7)
sec88.add_group_subject(fa1Sub8)
sec88.add_group_subject(fa1Sub9)
sec88.add_group_subject(fa1Sub10)
sec88.add_group_subject(fa1Sub11)
sec88.add_group_subject(fa1Sub12)
sec88.add_group_subject(fa1Sub13)
sec88.add_group_subject(fa1Sub14)
sec88.add_group_subject(fa1Sub18)
sec88.add_group_subject(fa1Sub15)

sec89 = Section(89, "1H7", g5, morning_2, SS1, 45)
sec89.add_group_subject(fa1Sub1)
sec89.add_group_subject(fa1Sub3)
sec89.add_group_subject(fa1Sub7)
sec89.add_group_subject(fa1Sub8)
sec89.add_group_subject(fa1Sub9)
sec89.add_group_subject(fa1Sub10)
sec89.add_group_subject(fa1Sub11)
sec89.add_group_subject(fa1Sub12)
sec89.add_group_subject(fa1Sub13)

subSection7 = SubSection(7, "1H7A", sec89, 20)
subSection7.add_group_subject(fa1Sub19)
subSection7.add_group_subject(fa1Sub20)
subSection7.add_group_subject(fa1Sub21)

subSection8 = SubSection(8, "1H7B", sec89, 25)
subSection8.add_group_subject(fa1Sub2)
subSection8.add_group_subject(fa1Sub19)
subSection8.add_group_subject(fa1Sub18)

sec89.add_sub_section(subSection7)
sec89.add_sub_section(subSection8)

sec90 = Section(90, "1H9", g5, morning_2, SS2, 45)
sec90.add_group_subject(fa1Sub1)
sec90.add_group_subject(fa1Sub3)
sec90.add_group_subject(fa1Sub7)
sec90.add_group_subject(fa1Sub8)
sec90.add_group_subject(fa1Sub9)
sec90.add_group_subject(fa1Sub10)
sec90.add_group_subject(fa1Sub11)
sec90.add_group_subject(fa1Sub12)
sec90.add_group_subject(fa1Sub13)
sec90.add_group_subject(fa1Sub21)
sec90.add_group_subject(fa1Sub22)
sec90.add_group_subject(fa1Sub23)

# Second Year FA
sec91 = Section(91, "2H1", g10, morning_2, SS1, 45)
sec91.add_group_subject(fa2Sub1)
sec91.add_group_subject(fa2Sub3)
sec91.add_group_subject(fa2Sub7)
sec91.add_group_subject(fa2Sub8)
sec91.add_group_subject(fa2Sub9)
sec91.add_group_subject(fa2Sub10)
sec91.add_group_subject(fa2Sub11)
sec91.add_group_subject(fa2Sub12)
sec91.add_group_subject(fa2Sub13)

subSection9 = SubSection(9, "2H1A", sec91, 20)
subSection9.add_group_subject(fa2Sub14)
subSection9.add_group_subject(fa2Sub6)
subSection9.add_group_subject(fa2Sub15)

subSection10 = SubSection(10, "2H1B", sec91, 25)
subSection10.add_group_subject(fa2Sub14)
subSection10.add_group_subject(fa2Sub5)
subSection10.add_group_subject(fa2Sub15)

sec91.add_sub_section(subSection9)
sec91.add_sub_section(subSection10)

sec92 = Section(92, "2H2", g10, morning_2, SS2, 45)
sec92.add_group_subject(fa2Sub1)
sec92.add_group_subject(fa2Sub3)
sec92.add_group_subject(fa2Sub7)
sec92.add_group_subject(fa2Sub8)
sec92.add_group_subject(fa2Sub9)
sec92.add_group_subject(fa2Sub10)
sec92.add_group_subject(fa2Sub11)
sec92.add_group_subject(fa2Sub12)
sec92.add_group_subject(fa2Sub13)
sec92.add_group_subject(fa2Sub16)
sec92.add_group_subject(fa2Sub17)
sec92.add_group_subject(fa2Sub5)

sec93 = Section(93, "2H3", g10, morning_2, SS3, 45)
sec93.add_group_subject(fa2Sub1)
sec93.add_group_subject(fa2Sub3)
sec93.add_group_subject(fa2Sub7)
sec93.add_group_subject(fa2Sub8)
sec93.add_group_subject(fa2Sub9)
sec93.add_group_subject(fa2Sub10)
sec93.add_group_subject(fa2Sub11)
sec93.add_group_subject(fa2Sub12)
sec93.add_group_subject(fa2Sub13)

subSection11 = SubSection(11, "2H3A", sec93, 20)
subSection11.add_group_subject(fa2Sub4)
subSection11.add_group_subject(fa2Sub17)
subSection11.add_group_subject(fa2Sub14)

subSection12 = SubSection(12, "2H3B", sec93, 25)
subSection12.add_group_subject(fa2Sub16)
subSection12.add_group_subject(fa2Sub17)
subSection12.add_group_subject(fa2Sub6)

sec93.add_sub_section(subSection11)
sec93.add_sub_section(subSection12)

sec94 = Section(94, "2H4", g10, morning_2, SS4, 45)
sec94.add_group_subject(fa2Sub1)
sec94.add_group_subject(fa2Sub3)
sec94.add_group_subject(fa2Sub7)
sec94.add_group_subject(fa2Sub8)
sec94.add_group_subject(fa2Sub9)
sec94.add_group_subject(fa2Sub10)
sec94.add_group_subject(fa2Sub11)
sec94.add_group_subject(fa2Sub12)
sec94.add_group_subject(fa2Sub13)

subSection13 = SubSection(13, "2H4A", sec94, 20)
subSection13.add_group_subject(fa2Sub14)
subSection13.add_group_subject(fa2Sub18)
subSection13.add_group_subject(fa2Sub15)

subSection14 = SubSection(14, "2H4B", sec94, 25)
subSection14.add_group_subject(fa2Sub4)
subSection14.add_group_subject(fa2Sub18)
subSection14.add_group_subject(fa2Sub15)

sec94.add_sub_section(subSection13)
sec94.add_sub_section(subSection14)

sec95 = Section(95, "2H5", g10, morning_2, SS3, 45)
sec95.add_group_subject(fa2Sub1)
sec95.add_group_subject(fa2Sub3)
sec95.add_group_subject(fa2Sub7)
sec95.add_group_subject(fa2Sub8)
sec95.add_group_subject(fa2Sub9)
sec95.add_group_subject(fa2Sub10)
sec95.add_group_subject(fa2Sub11)
sec95.add_group_subject(fa2Sub12)
sec95.add_group_subject(fa2Sub13)
sec95.add_group_subject(fa2Sub14)
sec95.add_group_subject(fa2Sub18)
sec95.add_group_subject(fa2Sub15)

sec96 = Section(96, "2H7", g10, morning_2, SS3, 45)
sec96.add_group_subject(fa2Sub1)
sec96.add_group_subject(fa2Sub3)
sec96.add_group_subject(fa2Sub7)
sec96.add_group_subject(fa2Sub8)
sec96.add_group_subject(fa2Sub9)
sec96.add_group_subject(fa2Sub10)
sec96.add_group_subject(fa2Sub11)
sec96.add_group_subject(fa2Sub12)
sec96.add_group_subject(fa2Sub13)

subSection15 = SubSection(15, "2H7A", sec96, 20)
subSection15.add_group_subject(fa2Sub19)
subSection15.add_group_subject(fa2Sub20)
subSection15.add_group_subject(fa2Sub21)

subSection16 = SubSection(16, "2H7B", sec96, 25)
subSection16.add_group_subject(fa2Sub2)
subSection16.add_group_subject(fa2Sub19)
subSection16.add_group_subject(fa2Sub18)

sec96.add_sub_section(subSection15)
sec96.add_sub_section(subSection16)

sec97 = Section(97, "2H9", g10, morning_2, SS3, 45)
sec97.add_group_subject(fa2Sub1)
sec97.add_group_subject(fa2Sub3)
sec97.add_group_subject(fa2Sub7)
sec97.add_group_subject(fa2Sub8)
sec97.add_group_subject(fa2Sub9)
sec97.add_group_subject(fa2Sub10)
sec97.add_group_subject(fa2Sub11)
sec97.add_group_subject(fa2Sub12)
sec97.add_group_subject(fa2Sub13)
sec97.add_group_subject(fa2Sub21)
sec97.add_group_subject(fa2Sub22)
sec97.add_group_subject(fa2Sub23)


# Create all_sections list
all_sections = [
    sec1, sec2, sec3, sec4, sec5, sec6, sec7, sec8, sec9,
    sec10, sec11, sec12, sec13, sec14, sec15, sec16, sec17, sec18, sec19,
    sec20, sec21, sec22, sec23, sec24, sec25, sec26, sec27,
    sec28, sec29, sec30, sec31, sec32, sec33, sec34, sec35,
    sec36, sec37, sec38, sec39, sec40, sec41, sec42, sec43, sec44, sec45,
    sec46, sec47, sec48, sec49, sec50, sec51, sec52, sec53, sec54, sec55,
    sec56, sec57, sec58, sec59, sec60, sec61, sec62, sec63,
    sec64, sec65, sec66, sec67, sec68, sec69, sec70, sec71,
    sec72, sec73, sec74, sec75, sec76, sec77,
    sec78, sec79, sec80, sec81, sec82, sec83,
    sec84, sec85, sec86, sec87, sec88, sec89, sec90,
    sec91, sec92, sec93, sec94, sec95, sec96, sec97
]


# =====================================================================
# 12. FINAL VALIDATION & SUBJECT COMBINATIONS
# =====================================================================

# Helper function to detect if a section is 2nd year
def is_second_year_section(section):
    """Return True if section is 2nd year (has PKST instead of Islamiyat)"""
    for gs in section.group_subjects:
        if gs.subject.code.upper() == 'PKST':
            return True
    return False

# Helper function to detect if a section is 1st year (has Islamiyat)
def is_first_year_section(section):
    """Return True if section is 1st year (has Islamiyat)"""
    for gs in section.group_subjects:
        if gs.subject.code.upper() == 'ISLAMIYAT' or gs.subject.code.upper() == 'ISL':
            return True
    return False

# Add subject combinations to all sections with year-based logic
print("\n" + "=" * 60)
print("ADDING SUBJECT COMBINATIONS WITH YEAR DETECTION")
print("=" * 60)

first_year_count = 0
second_year_count = 0
unknown_year_count = 0

for sec in all_sections:
    # Check if this is a 2nd year section (has PKST instead of Islamiyat)
    if is_second_year_section(sec):
        # 2nd Year sections: Ethics only (no Islamiyat)
        # Only add TQ-Music and TQ-CRST combinations
        sec.add_subject_combination(sc2)  # TQ + Music
        sec.add_subject_combination(sc3)  # TQ + CRST
        second_year_count += 1
        # print(f"  {sec.section_name}: 2nd Year - Added TQ+Music, TQ+CRST (No Islamiyat-Ethics)")
        
    elif is_first_year_section(sec):
        # 1st Year sections: Has Islamiyat and Ethics
        sec.add_subject_combination(sc1)  # Islamiyat + Ethics
        sec.add_subject_combination(sc2)  # TQ + Music
        sec.add_subject_combination(sc3)  # TQ + CRST
        first_year_count += 1
        # print(f"  {sec.section_name}: 1st Year - Added Islamiyat+Ethics, TQ+Music, TQ+CRST")
        
    else:
        # Fallback for any section that doesn't fit (should not happen)
        sec.add_subject_combination(sc1)
        sec.add_subject_combination(sc2)
        sec.add_subject_combination(sc3)
        unknown_year_count += 1
        print(f"  {sec.section_name}: UNKNOWN YEAR - Added all combinations (fallback)")

print("-" * 60)
print(f"✓ 1st Year sections (with Islamiyat+Ethics): {first_year_count}")
print(f"✓ 2nd Year sections (Ethics only, no Islamiyat): {second_year_count}")
if unknown_year_count > 0:
    print(f"⚠️ Unknown year sections (fallback used): {unknown_year_count}")
print("=" * 60)

# =====================================================================
# 13. COMPLETE TEACHERS LIST (IDs 1-220) WITH CB ADDED TO ALL
# =====================================================================

# First, define all teacher objects (already defined above)
# Now add CB to EVERY teacher

print("\n" + "=" * 60)
print("ADDING CB QUALIFICATION TO ALL TEACHERS")
print("=" * 60)

# Collect all teacher objects into a list
all_teacher_objects = []

# Biology (9 teachers)
all_teacher_objects.extend([BT1, BT2, BT3, BT4, BT5, BT6, BT7, BT8, BT9])

# Chemistry (15 teachers)
all_teacher_objects.extend([CH1, CH2, CH3, CH4, CH5, CH6, CH7, CH8, CH9, CH10, CH11, CH12, CH13, CH14, CH15])

# Christian Studies (8 teachers)
all_teacher_objects.extend([CrS1, CrS2, CrS3, CrS4, CrS5, CrS6, CrS7, CrS8])

# Commerce (14 teachers)
all_teacher_objects.extend([Com1, Com2, Com3, Com4, Com5, Com6, Com7, Com8, Com9, Com10, Com11, Com12, Com13, Com14])

# Computer (12 teachers)
all_teacher_objects.extend([Comp1, Comp2, Comp3, Comp4, Comp5, Comp6, Comp7, Comp8, Comp9, Comp10, Comp11, Comp12])

# English (20 teachers)
all_teacher_objects.extend([EN1, EN2, EN3, EN4, EN5, EN6, EN7, EN8, EN9, EN10, EN11, EN12, EN13, EN14, EN15, EN16, EN17, EN18, EN19, EN20])

# Ethics (14 teachers)
all_teacher_objects.extend([ET1, ET2, ET3, ET4, ET5, ET6, ET7, ET8, ET9, ET10, ET11, ET12, ET13, ET14])

# History & Pak Studies (9 teachers)
all_teacher_objects.extend([HP1, HP2, HP3, HP4, HP5, HP6, HP7, HP8, HP9])

# Islamiyat (11 teachers)
all_teacher_objects.extend([IS1, IS2, IS3, IS4, IS5, IS6, IS7, IS8, IS9, IS10, IS11])

# Mathematics (12 teachers)
all_teacher_objects.extend([MA1, MA2, MA3, MA4, MA5, MA6, MA7, MA8, MA9, MA10, MA11, MA12])

# Music (8 teachers)
all_teacher_objects.extend([MU1, MU2, MU3, MU4, MU5, MU6, MU7, MU8])

# Physics (23 teachers)
all_teacher_objects.extend([PH1, PH2, PH3, PH4, PH5, PH6, PH7, PH8, PH9, PH10, PH11, PH12, PH13, PH14, PH15, PH16, PH17, PH18, PH19, PH20, PH21, PH22, PH23])

# Social Sciences (10 teachers)
all_teacher_objects.extend([SS1, SS2, SS3, SS4, SS5, SS6, SS7, SS8, SS9, SS10])

# Statistics (5 teachers)
all_teacher_objects.extend([STAT1, STAT2, STAT3, STAT4, STAT5])

# TQ (12 teachers)
all_teacher_objects.extend([TQ1, TQ2, TQ3, TQ4, TQ5, TQ6, TQ7, TQ8, TQ9, TQ10, TQ11, TQ12])

# Urdu (20 teachers)
all_teacher_objects.extend([UR1, UR2, UR3, UR4, UR5, UR6, UR7, UR8, UR9, UR10, UR11, UR12, UR13, UR14, UR15, UR16, UR17, UR18, UR19, UR20])

# Sports / HPED (9 teachers)
all_teacher_objects.extend([SP1, SP2, SP3, SP4, SP5, SP6, SP7, SP8, SP9])

# Add CB to EVERY teacher
cb_added_count = 0
for teacher in all_teacher_objects:
    if cb not in teacher.subjects_taught:
        teacher.add_subject_taught(cb)
        cb_added_count += 1

print(f"✓ Added CB qualification to {cb_added_count} teachers")
print(f"✓ Total teachers with CB: {len([t for t in all_teacher_objects if cb in t.subjects_taught])}")
print("=" * 60)

# =====================================================================
# 14. COMPLETE TEACHERS LIST FOR OUTPUT
# =====================================================================

# Complete teachers list - ALL 220 TEACHERS with CB added
all_teachers = all_teacher_objects.copy()

# Add remaining teachers up to 220 (IDs 218-220 as additional if needed)
extra_teacher_1 = Teacher(218, "XTRA1", dept_eng, 18)
extra_teacher_1.add_subject_taught(english)
extra_teacher_1.add_subject_taught(cb)  # Add CB to extra teacher
extra_teacher_2 = Teacher(219, "XTRA2", dept_math, 18)
extra_teacher_2.add_subject_taught(math)
extra_teacher_2.add_subject_taught(cb)  # Add CB to extra teacher
extra_teacher_3 = Teacher(220, "XTRA3", dept_phy, 18)
extra_teacher_3.add_subject_taught(physics)
extra_teacher_3.add_subject_taught(cb)  # Add CB to extra teacher

all_teachers.extend([extra_teacher_1, extra_teacher_2, extra_teacher_3])

# Update teacher workload limits based on HOD status
for teacher in all_teachers:
    if teacher.is_hod:
        teacher.weekly_work_load = min(teacher.weekly_work_load, 12)
        teacher.weekly_work_load = max(teacher.weekly_work_load, 6)
    else:
        teacher.weekly_work_load = min(teacher.weekly_work_load, 18)
        teacher.weekly_work_load = max(teacher.weekly_work_load, 16)

# =====================================================================
# 15. FINAL VALIDATION REPORT
# =====================================================================

print("\n" + "=" * 60)
print("DATA VALIDATION REPORT")
print("=" * 60)

# Calculate total lecture demand
total_lecture_demand = 0
for sec in all_sections:
    for gs in sec.group_subjects:
        total_lecture_demand += gs.lecture_per_week + gs.lab_lecture_per_week
    for ss in sec.sub_sections:
        for gs in ss.group_subjects:
            total_lecture_demand += gs.lecture_per_week + gs.lab_lecture_per_week

# Calculate total teacher capacity
total_teacher_capacity = sum(t.weekly_work_load for t in all_teachers)
hod_count = len([t for t in all_teachers if t.is_hod])
regular_count = len([t for t in all_teachers if not t.is_hod])
cb_teachers = len([t for t in all_teachers if cb in t.subjects_taught])

print(f"✓ Total sections: {len(all_sections)}")
print(f"  - 1st Year sections: {first_year_count}")
print(f"  - 2nd Year sections: {second_year_count}")
print(f"✓ Total teachers: {len(all_teachers)}")
print(f"  - HODs: {hod_count} (max 12 lectures/week)")
print(f"  - Regular teachers: {regular_count} (max 18 lectures/week)")
print(f"✓ Teachers qualified for CB: {cb_teachers} (ALL TEACHERS!)")
print(f"✓ Total lecture demand: {total_lecture_demand} lectures/week")
print(f"✓ Total teacher capacity: {total_teacher_capacity} lectures/week")
print(f"✓ Capacity ratio: {total_teacher_capacity/total_lecture_demand*100:.1f}%")

# Check CB capacity
cb_lectures = 0
for sec in all_sections:
    for gs in sec.group_subjects:
        if gs.subject.code.upper() == 'CB':
            cb_lectures += gs.lecture_per_week
    for ss in sec.sub_sections:
        for gs in ss.group_subjects:
            if gs.subject.code.upper() == 'CB':
                cb_lectures += gs.lecture_per_week

print(f"\n✓ CB Lectures: {cb_lectures}")
print(f"✓ CB Teachers available: {cb_teachers}")
print(f"✓ Max CB capacity (1 per teacher): {cb_teachers}")
if cb_lectures <= cb_teachers:
    print(f"✓ CB capacity is SUFFICIENT ({cb_lectures} ≤ {cb_teachers})")
else:
    print(f"⚠️ CB capacity is INSUFFICIENT ({cb_lectures} > {cb_teachers})")

# Warning if capacity is insufficient
if total_teacher_capacity < total_lecture_demand:
    shortage = total_lecture_demand - total_teacher_capacity
    additional_teachers_needed = (shortage + 17) // 18
    print(f"\n⚠️ WARNING: Teacher capacity shortage of {shortage} lectures/week")
    print(f"   Recommended: Add {additional_teachers_needed} additional teachers")
else:
    print(f"\n✓ Teacher capacity is sufficient")

# Check lab rooms
chem_labs = len([r for r in all_rooms if r.is_lab and chemistry in r.fixed_for])
physics_labs = len([r for r in all_rooms if r.is_lab and physics in r.fixed_for])
bio_labs = len([r for r in all_rooms if r.is_lab and biology in r.fixed_for])
computer_labs = len([r for r in all_rooms if r.is_lab and computer in r.fixed_for])

print(f"\n📊 LAB ROOMS AVAILABLE:")
print(f"  - Chemistry Labs: {chem_labs}")
print(f"  - Physics Labs: {physics_labs}")
print(f"  - Biology Labs: {bio_labs}")
print(f"  - Computer Labs: {computer_labs}")

print("=" * 60)

# Verify subject combinations are correctly assigned
print("\n" + "=" * 60)
print("SUBJECT COMBINATIONS VERIFICATION")
print("=" * 60)

sample_sections = all_sections[:5] + all_sections[-5:]
for sec in sample_sections:
    sc_codes = []
    for sc in sec.subject_combinations:
        sc_codes.append(f"{sc.subject1.code}/{sc.subject2.code}")
    
    year_type = "1st Year" if is_first_year_section(sec) else ("2nd Year" if is_second_year_section(sec) else "Unknown")
    print(f"{sec.section_name} ({year_type}): {sc_codes}")

print("=" * 60)

# =====================================================================
# 16. GET ALL DATA FUNCTION
# =====================================================================

def get_all_data():
    """Return all created objects for the timetable generator"""
    return {
        'sections': all_sections,
        'timeslots': all_timeslots,
        'rooms': all_rooms,
        'teachers': all_teachers
}
