"""Course using TLB format: 4 classes, 4 tutors, 2 are primary for 2 TLBs each."""
from castle_tsv import init, tutor, all_tutors, tlb, meeting, marking, flush

WEEKS = [1, 2, 3, 4, 5, 7, 8, 9]
init("COMP2345", WEEKS)

a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
c = tutor("Carol White", "z3333333")
d = tutor("Dan Brown", "z4444444")

tlb("M09A", a, b)   # alice primary, bob assistant
tlb("M13A", a, c)   # alice primary (repeat TUT), carol assistant
tlb("W09A", d, b)   # dan primary, bob assistant
tlb("W13A", d, c)   # dan primary (repeat TUT), carol assistant

meeting("Weekly meeting", all_tutors(), hours=1)
marking("Assign1", all_tutors(), weeks=[7, 8], hours=2.5)
flush()
