"""Tutor has workshop + TLB primary + TLB assistant all in one week."""
from castle_tsv import init, tutor, tlb, workshop, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
d = tutor("Dan Brown", "z4444444")

workshop("W09A", a, b)     # alice: workshop
tlb("T13A", a, c)          # alice: primary
tlb("T15A", d, a)          # alice: assistant
flush()
