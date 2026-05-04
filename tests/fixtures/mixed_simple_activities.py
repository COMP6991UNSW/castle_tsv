"""Multiple simple activity types for one tutor in one week."""
from castle_tsv import init, tutor, meeting, marking, student_consultation, course_dev, training, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
meeting("Team meeting", [a], weeks=[3], hours=1)
marking("Lab marking", [a], weeks=[3], hours=2)
student_consultation("Office hours", [a], weeks=[3], hours=1)
course_dev("Write exercise", [a], weeks=[3], hours=3)
training("Safety training", [a], weeks=[3], hours=0.5)
flush()
