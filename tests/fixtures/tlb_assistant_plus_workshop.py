"""Tutor is TLB assistant + workshop. No TUT_STD to absorb prep, so gets DMPR."""
from castle_tsv import init, tutor, tlb, workshop, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
tlb("T09A", b, a)   # alice is assistant
workshop("W13A", a, c)
flush()
