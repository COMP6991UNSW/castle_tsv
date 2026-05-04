"""Tutor is primary for two TLBs in same week. TUT_STD + TUT_RPT, no separate PREP."""
from castle_tsv import init, tutor, tlb, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
tlb("T09A", a, b)
tlb("T13A", a, c)
flush()
