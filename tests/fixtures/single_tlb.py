"""One TLB, one week. Primary gets TUT_STD + DEMO, assistant gets DEMO + PREP."""
from castle_tsv import init, tutor, tlb, flush

init("TEST1000", [1])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
tlb("T09A", a, b)
flush()
