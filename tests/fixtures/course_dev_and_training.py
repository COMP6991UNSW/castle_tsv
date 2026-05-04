"""Course development and training rows."""
from castle_tsv import init, tutor, course_dev, training, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
course_dev("Content refresh", [a, b], weeks=[1, 2], hours=4)
training("Onboarding", [a, b], weeks=[0], hours=2)
flush()
