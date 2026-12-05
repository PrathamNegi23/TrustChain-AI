
import json
from pathlib import Path
from datetime import datetime, timezone


FEEDBACK_FILE = Path("data/outcome_feedback.json")


def save_feedback(
    audit_id,
    vendor_name,
    actual_outcome,
    reviewer_comments,
    review_date
):
    """
    Saves human reviewer feedback linked
    to the original audit record.
    """

    feedback_record = {
        "audit_id": audit_id,
        "vendor_name": vendor_name,
        "actual_outcome": actual_outcome,
        "reviewer_comments": reviewer_comments,
        "review_date": review_date,
        "feedback_submitted_at": datetime.now(
            timezone.utc
        ).isoformat()
    }

    if FEEDBACK_FILE.exists():
        with open(
            FEEDBACK_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            records = json.load(file)
    else:
        records = []

    records.append(feedback_record)

    FEEDBACK_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        FEEDBACK_FILE,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(records, file, indent=4)

    return feedback_record
