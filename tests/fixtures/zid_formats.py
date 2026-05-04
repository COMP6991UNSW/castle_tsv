"""Various zID formats: with z, with Z, longer IDs."""
from castle_tsv import init, tutor, meeting, flush

init("TEST1000")
a = tutor("Alice Smith", "z1111111")
b = tutor("Bob Jones", "Z2222222")
c = tutor("Carol White", "z12345678")
meeting("Sync", [a, b, c], weeks=[1], hours=1)
flush()
