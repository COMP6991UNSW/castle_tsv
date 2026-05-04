"""Meeting rows for a team."""
from castle_tsv import init, tutor, all_tutors, meeting, flush

init("TEST1000", [1, 2, 3])
tutor("Alice Smith", "z1111111")
tutor("Bob Jones", "z2222222")
tutor("Carol White", "z3333333")
meeting("Weekly standup", all_tutors(), hours=1)
flush()
