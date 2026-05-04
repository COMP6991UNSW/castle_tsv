"""Workshop across multiple weeks including a gap (no week 6)."""
from castle_tsv import init, tutor, workshop, flush

init("TEST1000", [1, 2, 3, 4, 5, 7, 8])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
workshop("W09A", a, b)
flush()
