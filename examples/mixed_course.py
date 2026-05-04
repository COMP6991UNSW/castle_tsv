#!/usr/bin/env python3
"""Example: a course mixing TLBs, workshops, and various other activity types.

Demonstrates the full API including custom paycodes, course development,
student consultation, training, and per-call week overrides.

Usage:
    python3 examples/mixed_course.py > output.tsv
"""

from castle_tsv import (
    init, tutor, all_tutors,
    tlb, workshop, meeting, marking,
    student_consultation, course_dev, training, custom,
    PAY_LATT_STD,
    flush,
)

TEACHING_WEEKS = [1, 2, 3, 4, 5, 7, 8, 9, 10]
PUB_HOL_WEEKS = [1, 2, 3, 4, 5, 7, 8, 10]  # public holiday in week 9

init("COMP3456", TEACHING_WEEKS)

alice = tutor("Alice Smith", "z1111111")
bob   = tutor("Bob Jones",   "z2222222")
carol = tutor("Carol White", "z3333333")

# TLB session (alice primary, bob assistant)
tlb("M09A", alice, bob)

# Workshop session (alice + carol both demo)
# Falls on the public holiday week, so uses different weeks
workshop("F13A", alice, carol, weeks=PUB_HOL_WEEKS)

# Bob also does a workshop with carol
workshop("F15A", bob, carol)

# Everyone does weekly meetings
meeting("Weekly meeting", all_tutors(), hours=1)

# Marking in specific weeks
marking("Assign1 marking", all_tutors(), weeks=[7, 8], hours=2.5)

# Only senior tutors do student consultation
student_consultation("Help desk", [alice, bob], weeks=[2, 3, 4, 5], hours=1)

# Course development for one tutor
course_dev("New exercise", [alice], weeks=[1, 2], hours=3)

# Pre-term training for everyone
training("Onboarding", all_tutors(), weeks=[0], hours=2)

# Custom: lecture attendance using a paycode not covered by convenience functions
custom("Lecture attendance", [bob], weeks=TEACHING_WEEKS, hours=2, paycode=PAY_LATT_STD)

flush()
