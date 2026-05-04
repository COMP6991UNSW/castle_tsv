"""Using custom() with an uncommon paycode."""
from castle_tsv import init, tutor, custom, PAY_LATT_STD, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
custom("Lecture attendance", [a], weeks=[1, 2, 3], hours=2, paycode=PAY_LATT_STD)
flush()
