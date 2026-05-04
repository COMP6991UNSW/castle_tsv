"""No default weeks — everything must specify weeks explicitly."""
from castle_tsv import init, tutor, workshop, marking, flush

init("TEST1000")  # no default weeks
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
workshop("W09A", a, b, weeks=[4, 5])
marking("Midterm", [a], weeks=[6], hours=2)
flush()
