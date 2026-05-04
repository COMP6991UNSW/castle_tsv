"""Per-call weeks override the default_weeks from init()."""
from castle_tsv import init, tutor, workshop, meeting, flush

init("TEST1000", [1, 2, 3, 4, 5])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")

workshop("W09A", a, b)  # uses default weeks [1-5]
meeting("Special meeting", [a, b], weeks=[3], hours=1)  # override: week 3 only
flush()
