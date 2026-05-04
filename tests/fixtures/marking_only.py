"""Marking rows for multiple tutors across a few weeks."""
from castle_tsv import init, tutor, marking, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
marking("Assign1 marking", [a, b], weeks=[7, 8], hours=3)
flush()
