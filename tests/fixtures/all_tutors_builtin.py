"""all_tutors() returns every registered tutor, used for marking."""
from castle_tsv import init, tutor, all_tutors, marking, flush

init("TEST1000")
tutor("Alice Smith", "z1111111")
tutor("Bob Jones", "z2222222")
tutor("Carol White", "z3333333")
tutor("Dan Brown", "z4444444")
marking("Final exam marking", all_tutors(), weeks=[11], hours=5)
flush()
