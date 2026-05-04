"""Calling init() a second time clears all state from the first run."""
from castle_tsv import init, tutor, workshop, marking, flush

# First run — this data should be discarded
init("SHOULD_NOT_APPEAR", [1])
tutor("Ghost Tutor", "z0000000")
workshop("GONE", tutor("Gone Too", "z9999999"), tutor("Ghost Tutor", "z0000000"))

# Second run — only this should appear
init("TEST1000", [5])
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "z2222222")
workshop("W09A", a, b)
flush()
