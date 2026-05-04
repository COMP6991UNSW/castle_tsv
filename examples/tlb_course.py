#!/usr/bin/env python3
"""Example: a course with TLB (tutorial-laboratory) sessions.

Each TLB has a primary teacher who runs 1hr tutorial + 2hr lab, and an
assistant who helps with the 2hr lab. Paycode logic:

  Primary (first TLB that week):  PAY TUT STD (1hr, includes prep) + PAY DEMO (2hr)
  Primary (second+ TLB):          PAY TUT RPT (1hr, no prep)       + PAY DEMO (2hr)
  Assistant (first activity):     PAY DEMO (2hr) + PAY DMPR STD (1hr prep)
  Assistant (second+ activity):   PAY DEMO (2hr) only

Usage:
    python3 examples/tlb_course.py > output.tsv
"""

from castle_tsv import init, tutor, all_tutors, tlb, meeting, marking, flush

TEACHING_WEEKS = [1, 2, 3, 4, 5, 7, 8, 9]
init("COMP5678", TEACHING_WEEKS)

alice = tutor("Alice Smith", "z1111111")
bob   = tutor("Bob Jones",   "z2222222")
carol = tutor("Carol White", "z3333333")
dan   = tutor("Dan Brown",   "z4444444")

# Alice is primary for M09A and M13A (second one = repeat tutorial)
# Bob assists both of Alice's classes
tlb("M09A", alice, bob)
tlb("M13A", alice, carol)

# Dan is primary for W09A and W13A
tlb("W09A", dan, bob)
tlb("W13A", dan, carol)

meeting("Weekly meeting", all_tutors(), hours=1)
marking("Final exam marking", all_tutors(), weeks=[10, 11], hours=4)

flush()
