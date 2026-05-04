"""TLB with non-default hours (2hr tut, 1hr lab)."""
from castle_tsv import init, tutor, tlb, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
tlb("T09A", a, b, tut_hours=2, demo_hours=1)
flush()
