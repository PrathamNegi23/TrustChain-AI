
from engine.evidence_engine import analyze_vendor, make_decision


# Sample vendor information
vendor = {
    "vendor_name": "ABC Technologies",
    "registration_status": "Active",
    "certification_status": "Expired",
    "certification_expiry": "2026-11-30",
    "renewal_claimed": "Yes",
    "renewal_document": "No",
    "approval_requested": "Yes"
}


# Analyze vendor information
report = analyze_vendor(vendor)
decision_report = make_decision(report, vendor)

# Display results
print("\n========== TRUSTCHAIN REPORT ==========")

print("\nVendor:", report["vendor_name"])

print("\nMissing Information:")

if report["missing_information"]:
    for item in report["missing_information"]:
        print("-", item)
else:
    print("No missing information.")

print("\nMissing Evidence:")
if report["missing_evidence"]:
    for item in report["missing_evidence"]:
        print("-", item)
else:
    print("No missing evidence.")

print("\nDetected Conflicts:")

if report["conflicts"]:
    for conflict in report["conflicts"]:
        print("-", conflict)
else:
    print("No conflicts detected.")

print("\n=======================================")

print("\n========== FINAL DECISION ==========")
print("Decision:", decision_report["decision"])

print("\nReasons:")
for reason in decision_report["reasons"]:
    print("-", reason)

print("\n====================================")