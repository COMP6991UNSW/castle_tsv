"""Fractional hours format correctly (e.g. 1.5 hours, 2.5 hours)."""
from castle_tsv import init, tutor, meeting, marking, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
meeting("Team sync", [a], weeks=[1], hours=0.5)
meeting("Planning", [a], weeks=[1], hours=1.5)
marking("Essay marking", [a], weeks=[2], hours=2.5)
flush()
