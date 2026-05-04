"""Tutor is assistant in two TLBs. Gets 2x DEMO + 1 PREP (no TUT)."""
from castle_tsv import init, tutor, tlb, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
tlb("T09A", b, a)   # alice assistant
tlb("T13A", c, a)   # alice assistant
flush()
