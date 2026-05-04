"""Student consultation hours."""
from castle_tsv import init, tutor, student_consultation, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
student_consultation("Help session", [a], weeks=[3, 4], hours=2)
flush()
