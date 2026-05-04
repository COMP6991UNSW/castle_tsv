"""castle_tsv — Generate CASTLE timesheet TSVs for UNSW casual tutor payments."""

from castle_tsv._core import (
    # Core API
    init,
    tutor,
    all_tutors,
    Tutor,
    tlb,
    workshop,
    demo,
    marking,
    meeting,
    student_consultation,
    course_dev,
    training,
    prep,
    custom,
    flush,
    # Paycodes — Lectures
    PAY_LECT_STD,
    PAY_LECT3AWT,
    PAY_LECT4AWT,
    PAY_LECTSPEX,
    PAY_LECT_SIG,
    PAY_LECT_DIS,
    PAY_LECT_RPT,
    # Paycodes — Seminars
    PAY_SEM_STD,
    PAY_SEM3AWT,
    PAY_SEM4AWT,
    PAY_SEMSPEX,
    PAY_SEM_SIG,
    PAY_SEM_DIS,
    PAY_SEM_RPT,
    # Paycodes — Seminars Supplementary
    PAYSEMSU_STD,
    PAYSEMSUPHD,
    PAY_SEMSUCCO,
    PAYSEMSURPT,
    PAYSEMSPHDRP,
    PAYSEMSUCRP,
    # Paycodes — Clinical
    PAY_CLSESS,
    # Paycodes — Tutorials
    PAY_TUT_STD,
    PAY_TUTPHD,
    PAY_TUT_CCO,
    PAY_TUT_RPT,
    PAY_TUTPHDRP,
    PAY_TUTCCORP,
    # Paycodes — Marking
    PAY_MARK_STD,
    PAY_MARK_PHD,
    PAY_MARK_SUP,
    # Paycodes — Music
    PAY_MUSACC1,
    PAY_MUSACC2,
    # Paycodes — Practical Class (Demo)
    PAY_DEMO,
    PAY_DEMO_PHD,
    PAY_DEMO_CCO,
    PAYPRCLSDELD,
    PAYPRCLSLDPD,
    PAYPRCLSLDCC,
    # Paycodes — Practical Class Preparation
    PAY_DMPR_STD,
    PAY_DMPR_PHD,
    PAY_DMPR_CCO,
    # Paycodes — Lecture Attendance
    PAY_LATT_STD,
    PAY_LATT_PHD,
    PAY_LATT_CCO,
    # Paycodes — Student Consultation
    PAY_SCO_STD,
    PAY_SCO_PHD,
    PAY_SCO_CCO,
    # Paycodes — Student Supervision
    PAY_SSUP_STD,
    PAY_SSUP_PHD,
    PAY_SSUP_CCO,
    # Paycodes — Meetings
    PAY_MTG_STD,
    PAY_MTG_PHD,
    PAY_MTG_CCO,
    # Paycodes — Teaching Assistance
    PAYTCHASSSTD,
    PAYTCHASSPHD,
    PAYTCHASSCCO,
    # Paycodes — Training
    PAY_TRN_STD,
    PAY_TRN_PHD,
    PAY_TRN_CCO,
    # Paycodes — Field Excursion
    PAYSTUFLDSTD,
    PAYSTUFLDPHD,
    PAYSTUFLDCCO,
    # Paycodes — Non-MED Clinical
    PAYNONMEDSTD,
    PAYNONMEDPHD,
    PAYNONMEDCCO,
    # Paycodes — Performing & Visual Arts
    PAYPRFVASSTD,
    PAYPRFVASPHD,
    PAYPRFVASCCO,
    # Paycodes — Course Coordination
    PAY_CCO_CCO,
    # Paycodes — Music Coach
    PAY_MSC_STD,
    PAY_MSC_PHD,
    PAY_MSC_CCO,
    # Paycodes — Course Development
    PAY_CRDV_STD,
    PAY_CRDV_PHD,
    PAY_CRDV_CCO,
    # Paycodes — Course Operations Support
    PAY_COPSUP,
    PAYCOPSUPPHD,
    PAYCOPSUPCCO,
    # Paycodes — Other
    PAY_OTH_DUTY,
)

__all__ = [
    "init", "tutor", "all_tutors", "Tutor",
    "tlb", "workshop", "demo",
    "marking", "meeting", "student_consultation",
    "course_dev", "training", "prep", "custom",
    "flush",
    # All paycodes
    "PAY_LECT_STD", "PAY_LECT3AWT", "PAY_LECT4AWT", "PAY_LECTSPEX",
    "PAY_LECT_SIG", "PAY_LECT_DIS", "PAY_LECT_RPT",
    "PAY_SEM_STD", "PAY_SEM3AWT", "PAY_SEM4AWT", "PAY_SEMSPEX",
    "PAY_SEM_SIG", "PAY_SEM_DIS", "PAY_SEM_RPT",
    "PAYSEMSU_STD", "PAYSEMSUPHD", "PAY_SEMSUCCO",
    "PAYSEMSURPT", "PAYSEMSPHDRP", "PAYSEMSUCRP",
    "PAY_CLSESS",
    "PAY_TUT_STD", "PAY_TUTPHD", "PAY_TUT_CCO",
    "PAY_TUT_RPT", "PAY_TUTPHDRP", "PAY_TUTCCORP",
    "PAY_MARK_STD", "PAY_MARK_PHD", "PAY_MARK_SUP",
    "PAY_MUSACC1", "PAY_MUSACC2",
    "PAY_DEMO", "PAY_DEMO_PHD", "PAY_DEMO_CCO",
    "PAYPRCLSDELD", "PAYPRCLSLDPD", "PAYPRCLSLDCC",
    "PAY_DMPR_STD", "PAY_DMPR_PHD", "PAY_DMPR_CCO",
    "PAY_LATT_STD", "PAY_LATT_PHD", "PAY_LATT_CCO",
    "PAY_SCO_STD", "PAY_SCO_PHD", "PAY_SCO_CCO",
    "PAY_SSUP_STD", "PAY_SSUP_PHD", "PAY_SSUP_CCO",
    "PAY_MTG_STD", "PAY_MTG_PHD", "PAY_MTG_CCO",
    "PAYTCHASSSTD", "PAYTCHASSPHD", "PAYTCHASSCCO",
    "PAY_TRN_STD", "PAY_TRN_PHD", "PAY_TRN_CCO",
    "PAYSTUFLDSTD", "PAYSTUFLDPHD", "PAYSTUFLDCCO",
    "PAYNONMEDSTD", "PAYNONMEDPHD", "PAYNONMEDCCO",
    "PAYPRFVASSTD", "PAYPRFVASPHD", "PAYPRFVASCCO",
    "PAY_CCO_CCO",
    "PAY_MSC_STD", "PAY_MSC_PHD", "PAY_MSC_CCO",
    "PAY_CRDV_STD", "PAY_CRDV_PHD", "PAY_CRDV_CCO",
    "PAY_COPSUP", "PAYCOPSUPPHD", "PAYCOPSUPCCO",
    "PAY_OTH_DUTY",
]
