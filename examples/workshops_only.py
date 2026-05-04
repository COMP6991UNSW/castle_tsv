#!/usr/bin/env python3
"""Example: a course with workshop-style classes only (no tutorials).

Each workshop is 2 hours with 2 tutors. Both tutors get PAY DEMO for the
delivery hours, and the first workshop per tutor per week automatically
includes a 1-hour preparation row (PAY DMPR STD).

Usage:
    python3 examples/workshops_only.py > output.tsv
"""

from castle_tsv import init, tutor, all_tutors, workshop, meeting, marking, flush

TEACHING_WEEKS = [1, 2, 3, 4, 5, 7, 8, 9, 10]
init("COMP1234", TEACHING_WEEKS)

# Register tutors
alice  = tutor("Alice Smith",  "z1111111")
bob    = tutor("Bob Jones",    "z2222222")
carol  = tutor("Carol White",  "z3333333")
dan    = tutor("Dan Brown",    "z4444444")

# 4 workshop classes, 2 tutors each
# Each tutor teaches 2 workshops per week
workshop("T16A", alice, bob)
workshop("W13A", alice, carol)
workshop("T16B", dan,   bob)
workshop("W13B", dan,   carol)

# Everyone attends a weekly 1hr meeting
meeting("Weekly meeting", all_tutors(), hours=1)

# Assignment marking in weeks 7-8
marking("Assign1 marking", all_tutors(), weeks=[7, 8], hours=3)

flush()
