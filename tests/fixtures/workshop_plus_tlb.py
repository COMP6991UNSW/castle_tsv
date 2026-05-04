"""Workshop registered before TLB — order shouldn't matter. TUT_STD still absorbs prep."""
from castle_tsv import init, tutor, tlb, workshop, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
workshop("W13A", a, b)
tlb("T09A", a, c)
flush()
