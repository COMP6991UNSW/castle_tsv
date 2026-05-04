"""Tutor does two workshops in same week. First gets PREP, second doesn't."""
from castle_tsv import init, tutor, workshop, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
workshop("W09A", a, b)
workshop("W13A", a, c)
flush()
