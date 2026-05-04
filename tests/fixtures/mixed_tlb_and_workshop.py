"""Course with a mix of TLBs and workshops. Tests cross-type prep absorption."""
from castle_tsv import init, tutor, tlb, workshop, flush

init("TEST1000", [1, 2])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")

# Alice is TLB primary for one, workshop tutor for another
tlb("T09A", a, b)
workshop("W13A", a, c)

# Bob is TLB assistant for one, workshop tutor for another
workshop("W09A", b, c)
flush()
