"""Workshop with non-default hours (3 hour workshop)."""
from castle_tsv import init, tutor, workshop, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
workshop("W09A", a, b, hours=3)
flush()
