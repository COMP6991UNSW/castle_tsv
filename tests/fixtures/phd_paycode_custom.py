"""Using PhD-tier paycodes via custom()."""
from castle_tsv import init, tutor, custom, PAY_DEMO_PHD, PAY_MARK_PHD, PAY_MTG_PHD, flush

init("TEST1000")
a = tutor("Dr Smith", "z1111111")
custom("W09A lab", [a], weeks=[1, 2], hours=2, paycode=PAY_DEMO_PHD)
custom("Assign marking", [a], weeks=[5], hours=4, paycode=PAY_MARK_PHD)
custom("Staff meeting", [a], weeks=[1], hours=1, paycode=PAY_MTG_PHD)
flush()
