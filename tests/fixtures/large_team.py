"""Realistic scenario: 8 tutors, 6 workshops, meetings, marking, full term."""
from castle_tsv import init, tutor, all_tutors, workshop, meeting, marking, flush

WEEKS = [1, 2, 3, 4, 5, 7, 8, 9]
init("COMP1234", WEEKS)

t1 = tutor("Ada Lovelace", "z1000001")
t2 = tutor("Grace Hopper", "z1000002")
t3 = tutor("Alan Turing", "z1000003")
t4 = tutor("John Backus", "z1000004")
t5 = tutor("Barbara Liskov", "z1000005")
t6 = tutor("Dennis Ritchie", "z1000006")
t7 = tutor("Ken Thompson", "z1000007")
t8 = tutor("Margaret Hamilton", "z1000008")

workshop("M09A", t1, t2)
workshop("M13A", t1, t3)
workshop("T09A", t4, t5)
workshop("T13A", t4, t6)
workshop("W09A", t7, t8)
workshop("W13A", t7, t2)

meeting("Weekly meeting", all_tutors(), hours=1)
marking("Assign1 marking", all_tutors(), weeks=[6, 7], hours=3)
flush()
