
from engine.evidence_engine import (
    analyze_vendor,
    make_decision,
    calculate_confidence,
    generate_decision_trace
)
from engine.audit_logger import save_audit_record


vendors = [
    {
        "vendor_name": "ABC Technologies",
        "registration_status": "Active",
        "certification_status": "Expired",
        "certification_expiry": "2026-11-30",
        "renewal_claimed": "Yes",
        "renewal_document": "No",
        "approval_requested": "Yes"
    },
    {
        "vendor_name": "Secure Systems",
        "registration_status": "Inactive",
        "certification_status": "Valid",
        "certification_expiry": "2027-12-31",
        "renewal_claimed": "No",
        "renewal_document": "Yes",
        "approval_requested": "Yes"
    },
    {
        "vendor_name": "Nova Solutions",
        "registration_status": "Active",
        "certification_status": "Valid",
        "certification_expiry": "2027-12-31",
        "renewal_claimed": "No",
        "renewal_document": "Yes",
        "approval_requested": "Yes"
    }
]


for vendor in vendors:

    report = analyze_vendor(vendor)

    decision_report = make_decision(report, vendor)

    confidence_report = calculate_confidence(report)

    trace = generate_decision_trace(
    vendor,
    report,
    decision_report,
    confidence_report
    )

    print("\nDecision Trace:")

    for step in trace:
        print(
            f"{step['step']} | "
            f"{step['status']} | "
            f"{step['details']}"
    )
    save_audit_record(vendor, report, decision_report, confidence_report, trace)

    print("\n====================================")
    print("Vendor:", vendor["vendor_name"])
    print("Decision:", decision_report["decision"])
    print(
        "Confidence Score:",
        str(confidence_report["confidence_score"]) + "/100"
    )

    print("\nScoring Explanation:")
    for reason in confidence_report["scoring_reasons"]:
        print(reason)

    if not confidence_report["scoring_reasons"]:
        print("No deductions. All required checks passed.")

    print("\nReasons:")
    for reason in decision_report["reasons"]:
        print("-", reason)

    print("====================================")
