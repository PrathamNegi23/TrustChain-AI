
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

# Location where audit records will be stored
AUDIT_FILE = Path("data/audit_log.json")


def save_audit_record(vendor, report, decision_report, confidence_report, decision_trace):
    """
    Saves a record of the vendor analysis.
    """

    record = {
        "audit_id": str(uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "vendor_name": vendor.get("vendor_name"),
        "vendor_information": vendor,
        "evidence_provenance": [
    {
        "field": "registration_status",
        "value": vendor.get("registration_status"),
        "source": "Synthetic government registry record"
    },
    {
        "field": "certification_status",
        "value": vendor.get("certification_status"),
        "source": "Synthetic certification record"
    },
    {
        "field": "certification_expiry",
        "value": vendor.get("certification_expiry"),
        "source": "Synthetic certification record"
    },
    {
        "field": "renewal_claimed",
        "value": vendor.get("renewal_claimed"),
        "source": "Synthetic vendor declaration"
    },
    {
        "field": "renewal_document",
        "value": vendor.get("renewal_document"),
        "source": "Synthetic document submission record"
    }
],
        "missing_information": report["missing_information"],
        "missing_evidence": report["missing_evidence"],
        "conflicts": report["conflicts"],
        "decision": decision_report["decision"],
        "decision_reasons": decision_report["reasons"],
        "confidence_score": confidence_report["confidence_score"],
        "scoring_reasons": confidence_report["scoring_reasons"],
        "decision_trace": decision_trace
    }

    # Read existing audit records, if the file exists
    if AUDIT_FILE.exists():
        with open(AUDIT_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)
    else:
        records = []

    # Add the new record
    records.append(record)

    # Save all records
    AUDIT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(AUDIT_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

    return record
