"""Verify output sorts by tutor name, then week, then paycode, then description."""
from castle_tsv import init, tutor, workshop, meeting, marking, flush

init("TEST1000", [2, 1])  # weeks deliberately out of order
b = tutor("Zara Young", "z9999999")    # registered first but sorts last
a = tutor("Alice Smith", "z1111111")   # registered second but sorts first
workshop("W09A", a, b)
meeting("Sync", [a, b], hours=1)
marking("Quiz", [a], weeks=[1], hours=0.5)
flush()
