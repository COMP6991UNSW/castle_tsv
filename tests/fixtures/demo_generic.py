"""Generic demo() with variable number of tutors."""
from castle_tsv import init, tutor, demo, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
demo("F09A", [a, b, c], hours=3)
flush()
