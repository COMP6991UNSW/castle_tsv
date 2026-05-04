"""Typical COMP6991-like: 2 tutors, 2 workshops each, meetings, full term."""
from castle_tsv import init, tutor, all_tutors, workshop, meeting, flush

WEEKS = [1, 2, 3, 4, 5, 7, 8, 9, 10]
init("COMP9999", WEEKS)

a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
d = tutor("Dan Brown", "z4444444")

workshop("T16A", a, b)
workshop("W13A", a, c)
workshop("T16B", d, b)
workshop("W13B", d, c)

meeting("Weekly meeting", all_tutors(), hours=1)
flush()
