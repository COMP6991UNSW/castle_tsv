"""
castle_tsv — Generate CASTLE timesheet TSVs for casual tutor payments.

Reusable across terms and courses. The term-specific script imports this
module, declares tutors and activities, then calls flush() to emit the TSV.

Emission is deferred: all activity calls accumulate records, and flush()
resolves prep-hour / repeat semantics optimally before printing.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from collections import defaultdict
from typing import TextIO

# ── Paycodes ─────────────────────────────────────────────────────────────────
# Complete set from CASTLE, organised by duty type.
# Source: paycodes.json (UNSW CASTLE system export).

# Lectures
PAY_LECT_STD   = "PAY LECT STD"    # Lecture Standard (Std)
PAY_LECT3AWT   = "PAY LECT3AWT"    # Lecture - 3 hours AWT (Std)
PAY_LECT4AWT   = "PAY LECT4AWT"    # Lecture - 4 hours AWT (Std)
PAY_LECTSPEX   = "PAY LECTSPEX"    # Lecture - Special expertise (Std)
PAY_LECT_SIG   = "PAY LECT SIG"    # Lecture with Planning+Development (Std)
PAY_LECT_DIS   = "PAY LECT DIS"    # Lecture Distinguished (Std)
PAY_LECT_RPT   = "PAY LECT RPT"    # Repeat Lecture within 7 days (Std)

# Seminars
PAY_SEM_STD    = "PAY SEM STD"     # Seminar Primary (Std)
PAY_SEM3AWT    = "PAY SEM3AWT"     # Seminar - 3 hours AWT (Std)
PAY_SEM4AWT    = "PAY SEM4AWT"     # Seminar - 4 hours AWT (Std)
PAY_SEMSPEX    = "PAY SEMSPEX"     # Seminar - Special expertise (Std)
PAY_SEM_SIG    = "PAY SEM SIG"     # Seminar with Planning+Development (Std)
PAY_SEM_DIS    = "PAY SEM DIS"     # Seminar Distinguished (Std)
PAY_SEM_RPT    = "PAY SEM RPT"     # Repeat Seminar Primary within 7 days (Std)

# Seminars — Supplementary
PAYSEMSU_STD   = "PAYSEMSU STD"    # Seminar Supplementary (Std)
PAYSEMSUPHD    = "PAYSEMSUPHD"     # Seminar Supplementary (PhD)
PAY_SEMSUCCO   = "PAY SEMSUCCO"    # Seminar Supplementary - Course CC (CCO)
PAYSEMSURPT    = "PAYSEMSURPT"     # Repeat Seminar Supplementary (Std)
PAYSEMSPHDRP   = "PAYSEMSPHDRP"    # Repeat Seminar Supplementary (PhD)
PAYSEMSUCRP    = "PAYSEMSUCRP"     # Repeat Seminar Supplementary (CCO)

# Clinical
PAY_CLSESS     = "PAY CLSESS"      # Clinical Sessions - Medicine (Std)

# Tutorials
PAY_TUT_STD    = "PAY TUT STD"     # Tutorial Standard (Std)
PAY_TUTPHD     = "PAY TUTPHD"      # Tutorial (PhD)
PAY_TUT_CCO    = "PAY TUT CCO"     # Tutorial - Course Coordinator (CCO)
PAY_TUT_RPT    = "PAY TUT RPT"     # Repeat Tutorial within 7 days (Std)
PAY_TUTPHDRP   = "PAY TUTPHDRP"    # Repeat Tutorial (PhD)
PAY_TUTCCORP   = "PAY TUTCCORP"    # Repeat Tutorial - Course Coordinator (CCO)

# Marking
PAY_MARK_STD   = "PAY MARK STD"    # Marking Routine (Std)
PAY_MARK_PHD   = "PAY MARK PHD"    # Marking Routine (PhD)
PAY_MARK_SUP   = "PAY MARK SUP"    # Marking - Significant Academic Judgement (Std)

# Music
PAY_MUSACC1    = "PAY MUSACC1"     # Music Accompanying (Std)
PAY_MUSACC2    = "PAY MUSACC2"     # Music Accompanying (PhD/CCO)

# Practical Class (Demo)
PAY_DEMO       = "PAY DEMO"        # Practical Class Delivery (Std)
PAY_DEMO_PHD   = "PAY DEMO PHD"    # Practical Class Delivery (PhD)
PAY_DEMO_CCO   = "PAY DEMO CCO"    # Practical Class Delivery (CCO)
PAYPRCLSDELD   = "PAYPRCLSDELD"    # Practical Class Delivery Lead (Std)
PAYPRCLSLDPD   = "PAYPRCLSLDPD"    # Practical Class Delivery Lead (PhD)
PAYPRCLSLDCC   = "PAYPRCLSLDCC"    # Practical Class Delivery Lead (CCO)

# Practical Class Preparation
PAY_DMPR_STD   = "PAY DMPR STD"    # Practical Class Preparation (Std)
PAY_DMPR_PHD   = "PAY DMPR PHD"    # Practical Class Preparation (PhD)
PAY_DMPR_CCO   = "PAY DMPR CCO"    # Practical Class Preparation (CCO)

# Lecture Attendance
PAY_LATT_STD   = "PAY LATT STD"    # Lecture Attendance (Std)
PAY_LATT_PHD   = "PAY LATT PHD"    # Lecture Attendance (PhD)
PAY_LATT_CCO   = "PAY LATT CCO"    # Lecture Attendance (CCO)

# Student Consultation
PAY_SCO_STD    = "PAY SCO STD"     # Student Consultation (Std)
PAY_SCO_PHD    = "PAY SCO PHD"     # Student Consultation (PhD)
PAY_SCO_CCO    = "PAY SCO CCO"     # Student Consultation (CCO)

# Student Supervision
PAY_SSUP_STD   = "PAY SSUP STD"    # Student Supervision (Std)
PAY_SSUP_PHD   = "PAY SSUP PHD"    # Student Supervision (PhD)
PAY_SSUP_CCO   = "PAY SSUP CCO"    # Student Supervision (CCO)

# Meetings
PAY_MTG_STD    = "PAY MTG STD"     # Meeting Attendance (Std)
PAY_MTG_PHD    = "PAY MTG PHD"     # Meeting Attendance (PhD)
PAY_MTG_CCO    = "PAY MTG CCO"     # Meeting Attendance (CCO)

# Teaching Assistance
PAYTCHASSSTD   = "PAYTCHASSSTD"    # Assistance Lect/Tutor/Seminar (Std)
PAYTCHASSPHD   = "PAYTCHASSPHD"    # Assistance Lect/Tutor/Seminar (PhD)
PAYTCHASSCCO   = "PAYTCHASSCCO"    # Assistance Lect/Tutor/Seminar (CCO)

# Training
PAY_TRN_STD    = "PAY TRN STD"     # Training (Std)
PAY_TRN_PHD    = "PAY TRN PHD"     # Training (PhD)
PAY_TRN_CCO    = "PAY TRN CCO"     # Training (CCO)

# Student Field Excursion
PAYSTUFLDSTD   = "PAYSTUFLDSTD"    # Student Field Excursion (Std)
PAYSTUFLDPHD   = "PAYSTUFLDPHD"    # Student Field Excursion (PhD)
PAYSTUFLDCCO   = "PAYSTUFLDCCO"    # Student Field Excursion (CCO)

# Non-MED Clinical
PAYNONMEDSTD   = "PAYNONMEDSTD"    # Non-MED Clinical Sessions (Std)
PAYNONMEDPHD   = "PAYNONMEDPHD"    # Non-MED Clinical Sessions (PhD)
PAYNONMEDCCO   = "PAYNONMEDCCO"    # Non-MED Clinical Sessions (CCO)

# Performing & Visual Arts
PAYPRFVASSTD   = "PAYPRFVASSTD"    # Performing & Visual Art Studio (Std)
PAYPRFVASPHD   = "PAYPRFVASPHD"    # Performing & Visual Art Studio (PhD)
PAYPRFVASCCO   = "PAYPRFVASCCO"    # Performing & Visual Art Studio (CCO)

# Course Coordination
PAY_CCO_CCO    = "PAY CCO CCO"     # Course Coordination Duties (CCO)

# Music Coach
PAY_MSC_STD    = "PAY MSC STD"     # Music Coach/Repetiteur/Accompanist (Std)
PAY_MSC_PHD    = "PAY MSC PHD"     # Music Coach/Repetiteur/Accompanist (PhD)
PAY_MSC_CCO    = "PAY MSC CCO"     # Music Coach/Repetiteur/Accompanist (CCO)

# Course Development
PAY_CRDV_STD   = "PAY CRDV STD"    # Course Development (Std)
PAY_CRDV_PHD   = "PAY CRDV PHD"    # Course Development (PhD)
PAY_CRDV_CCO   = "PAY CRDV CCO"    # Course Development (CCO)

# Course Operations Support
PAY_COPSUP     = "PAY COPSUP"      # Course Operations Support (Std)
PAYCOPSUPPHD   = "PAYCOPSUPPHD"    # Course Operations Support (PhD)
PAYCOPSUPCCO   = "PAYCOPSUPCCO"    # Course Operations Support (CCO)

# Other
PAY_OTH_DUTY   = "PAY OTH DUTY"    # Other Duties (not in CASTLE export, common fallback)

# ── Global state ─────────────────────────────────────────────────────────────

_course_code: str = ""
_default_weeks: list[int] = []

_activities: dict[tuple[str, int], list[_Activity]] = defaultdict(list)
_simple_rows: list[_Row] = []
_all_tutors: list[Tutor] = []


@dataclass(frozen=True)
class Tutor:
    name: str
    zid: str

    @property
    def zid_numeric(self) -> str:
        """zID without the 'z' prefix, for the TSV."""
        return self.zid.lstrip("zZ")


@dataclass
class _Activity:
    """An accumulated teaching activity before prep/repeat resolution."""
    tutor: Tutor
    class_id: str
    week: int
    kind: str          # "tlb_primary" | "tlb_assistant" | "workshop"
    demo_hours: float
    tut_hours: float   # only >0 for tlb_primary


@dataclass
class _Row:
    """A resolved TSV row ready for emission."""
    tutor: Tutor
    description: str
    week: int
    hours: float
    paycode: str
    sort_key: tuple = field(default_factory=tuple)


# ── Public API ───────────────────────────────────────────────────────────────

def init(course_code: str, default_weeks: list[int] | None = None) -> None:
    """Initialise (or reset) the module for a new TSV generation run."""
    global _course_code, _default_weeks, _activities, _simple_rows, _all_tutors
    _course_code = course_code
    _default_weeks = default_weeks or []
    _activities = defaultdict(list)
    _simple_rows = []
    _all_tutors = []


def tutor(name: str, zid: str) -> Tutor:
    """Register a tutor. Returns a Tutor that can be passed to activity functions."""
    t = Tutor(name=name, zid=zid)
    _all_tutors.append(t)
    return t


def all_tutors() -> list[Tutor]:
    """Return a copy of all tutors registered so far."""
    return list(_all_tutors)


def tlb(
    class_id: str,
    primary: Tutor,
    assistant: Tutor,
    *,
    weeks: list[int] | None = None,
    tut_hours: float = 1,
    demo_hours: float = 2,
) -> None:
    """Register a TLB (tutorial-laboratory) session.

    primary:   gets TUT_STD (or TUT_RPT if repeat) + DEMO
    assistant: gets DEMO (+ PREP if first demo-type activity that week)
    """
    for week in (weeks or _default_weeks):
        _activities[(primary.zid, week)].append(_Activity(
            tutor=primary,
            class_id=class_id,
            week=week,
            kind="tlb_primary",
            demo_hours=demo_hours,
            tut_hours=tut_hours,
        ))
        _activities[(assistant.zid, week)].append(_Activity(
            tutor=assistant,
            class_id=class_id,
            week=week,
            kind="tlb_assistant",
            demo_hours=demo_hours,
            tut_hours=0,
        ))


def workshop(
    class_id: str,
    tutor_a: Tutor,
    tutor_b: Tutor,
    *,
    weeks: list[int] | None = None,
    hours: float = 2,
) -> None:
    """Register a workshop session (2 tutors, both demo role)."""
    for week in (weeks or _default_weeks):
        for t in (tutor_a, tutor_b):
            _activities[(t.zid, week)].append(_Activity(
                tutor=t,
                class_id=class_id,
                week=week,
                kind="workshop",
                demo_hours=hours,
                tut_hours=0,
            ))


def demo(
    class_id: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float = 2,
) -> None:
    """Generic demo — practical class delivery for arbitrary tutors/hours."""
    for week in (weeks or _default_weeks):
        for t in tutors:
            _activities[(t.zid, week)].append(_Activity(
                tutor=t,
                class_id=class_id,
                week=week,
                kind="workshop",
                demo_hours=hours,
                tut_hours=0,
            ))


def marking(
    description: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float,
) -> None:
    for week in (weeks or _default_weeks):
        for t in tutors:
            _simple_rows.append(_Row(
                tutor=t, description=description, week=week,
                hours=hours, paycode=PAY_MARK_STD,
            ))


def meeting(
    description: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float,
) -> None:
    for week in (weeks or _default_weeks):
        for t in tutors:
            _simple_rows.append(_Row(
                tutor=t, description=description, week=week,
                hours=hours, paycode=PAY_MTG_STD,
            ))


def student_consultation(
    description: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float,
) -> None:
    for week in (weeks or _default_weeks):
        for t in tutors:
            _simple_rows.append(_Row(
                tutor=t, description=description, week=week,
                hours=hours, paycode=PAY_SCO_STD,
            ))


def course_dev(
    description: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float,
) -> None:
    for week in (weeks or _default_weeks):
        for t in tutors:
            _simple_rows.append(_Row(
                tutor=t, description=description, week=week,
                hours=hours, paycode=PAY_CRDV_STD,
            ))


def training(
    description: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float,
) -> None:
    for week in (weeks or _default_weeks):
        for t in tutors:
            _simple_rows.append(_Row(
                tutor=t, description=description, week=week,
                hours=hours, paycode=PAY_TRN_STD,
            ))


def prep(
    description: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float,
) -> None:
    """Explicit prep row (bypasses automatic prep tracking)."""
    for week in (weeks or _default_weeks):
        for t in tutors:
            _simple_rows.append(_Row(
                tutor=t, description=description, week=week,
                hours=hours, paycode=PAY_DMPR_STD,
            ))


def custom(
    description: str,
    tutors: list[Tutor],
    *,
    weeks: list[int] | None = None,
    hours: float,
    paycode: str,
) -> None:
    """Escape hatch for any paycode not covered by the convenience functions."""
    for week in (weeks or _default_weeks):
        for t in tutors:
            _simple_rows.append(_Row(
                tutor=t, description=description, week=week,
                hours=hours, paycode=paycode,
            ))


# ── Resolution & emission ───────────────────────────────────────────────────

def _format_hours(h: float) -> str:
    if h == int(h):
        return f"{int(h)} hours"
    return f"{h} hours"


def _resolve_activities() -> list[_Row]:
    """Resolve prep/repeat semantics across all accumulated activities.

    Per tutor per week, the rules are:

    1. If the tutor has ANY tlb_primary activity, exactly one gets TUT_STD
       (which absorbs 1hr prep). The rest get TUT_RPT (no prep). All demo
       hours are PAY_DEMO with NO separate prep row.
    2. If the tutor has only non-primary activities (tlb_assistant and/or
       workshop), all get PAY_DEMO. The first gets a DMPR_STD prep row.
    3. If the tutor has both tlb_primary AND workshop/assistant activities,
       the TUT_STD prep covers everything — no separate DMPR_STD.

    This means the system correctly handles "1 workshop then 1 TLB": it
    sees both, uses TUT_STD for the TLB (absorbing prep), so the workshop
    needs no separate prep.
    """
    rows: list[_Row] = []

    tutor_weeks = defaultdict(list)
    for key, acts in _activities.items():
        tutor_weeks[key].extend(acts)

    for (zid, week), acts in sorted(tutor_weeks.items()):
        primaries = [a for a in acts if a.kind == "tlb_primary"]
        non_primaries = [a for a in acts if a.kind != "tlb_primary"]

        if primaries:
            for i, a in enumerate(primaries):
                paycode = PAY_TUT_STD if i == 0 else PAY_TUT_RPT
                rows.append(_Row(
                    tutor=a.tutor,
                    description=f"{a.class_id} tut",
                    week=week,
                    hours=a.tut_hours,
                    paycode=paycode,
                ))
                rows.append(_Row(
                    tutor=a.tutor,
                    description=f"{a.class_id} lab",
                    week=week,
                    hours=a.demo_hours,
                    paycode=PAY_DEMO,
                ))

            for a in non_primaries:
                label = "lab" if a.kind == "tlb_assistant" else "workshop"
                rows.append(_Row(
                    tutor=a.tutor,
                    description=f"{a.class_id} {label}",
                    week=week,
                    hours=a.demo_hours,
                    paycode=PAY_DEMO,
                ))
        else:
            for a in non_primaries:
                label = "lab" if a.kind == "tlb_assistant" else "workshop"
                rows.append(_Row(
                    tutor=a.tutor,
                    description=f"{a.class_id} {label}",
                    week=week,
                    hours=a.demo_hours,
                    paycode=PAY_DEMO,
                ))

            if non_primaries:
                rows.append(_Row(
                    tutor=non_primaries[0].tutor,
                    description="Prep",
                    week=week,
                    hours=1,
                    paycode=PAY_DMPR_STD,
                ))

    return rows


def flush(out: TextIO | None = None) -> None:
    """Resolve all activities and emit the TSV to stdout (or given stream)."""
    out = out or sys.stdout

    resolved = _resolve_activities()
    all_rows = resolved + _simple_rows

    all_rows.sort(key=lambda r: (r.tutor.name, r.week, r.paycode, r.description))

    out.write("\t".join([
        "COURSE_CODE", "CASUAL_ZID", "CASUAL_NAME",
        "ACTIVITY_DESCRIPTION", "WEEKS", "VARIATION_HOURS", "PAYCODE",
    ]) + "\n")

    for r in all_rows:
        out.write("\t".join([
            _course_code,
            r.tutor.zid_numeric,
            r.tutor.name,
            r.description,
            str(r.week),
            _format_hours(r.hours),
            r.paycode,
        ]) + "\n")
