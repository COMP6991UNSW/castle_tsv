"""Explicit prep() call bypasses automatic tracking."""
from castle_tsv import init, tutor, prep, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
prep("Extra prep", [a], weeks=[5], hours=1.5)
flush()
