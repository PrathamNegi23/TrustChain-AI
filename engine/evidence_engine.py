
def check_missing_information(vendor):
    """
    Checks whether required vendor information is missing.
    """
    required_fields = [
        "vendor_name",
        "registration_status",
        "certification_status",
        "certification_expiry",
        "renewal_claimed",
        "renewal_document"
    ]

    missing_fields = []

    for field in required_fields:
        value = vendor.get(field)

        if value is None or value == "":
            missing_fields.append(field)

    return missing_fields


def check_missing_evidence(vendor):
    """
    Checks whether supporting evidence is unavailable.
    """
    missing_evidence = []

    if vendor.get("renewal_document") == "No":
        missing_evidence.append(
            "Certification renewal document has not been provided."
        )

    return missing_evidence


def detect_conflicts(vendor):
    """
    Detects contradictory or unsupported vendor claims.
    """
    conflicts = []

    if (
        vendor.get("certification_status") == "Expired"
        and vendor.get("renewal_claimed") == "Yes"
        and vendor.get("renewal_document") == "No"
    ):
        conflicts.append(
            "Vendor claims certification renewal, "
            "but the renewal document is missing."
        )

    if (
        vendor.get("registration_status") == "Inactive"
        and vendor.get("approval_requested") == "Yes"
    ):
        conflicts.append(
            "Vendor registration is inactive, "
            "but approval has been requested."
        )

    return conflicts


def analyze_vendor(vendor):
    """
    Runs all evidence checks and generates a report.
    """
    missing_information = check_missing_information(vendor)
    missing_evidence = check_missing_evidence(vendor)
    conflicts = detect_conflicts(vendor)

    report = {
        "vendor_name": vendor.get("vendor_name"),
        "missing_information": missing_information,
        "missing_evidence": missing_evidence,
        "conflicts": conflicts
    }

    return report


def make_decision(report, vendor):
    """
    Recommends an action based on evidence checks.
    """

    reasons = []

    # Rule 1: Inactive registration is a critical issue.
    if vendor.get("registration_status") == "Inactive":
        decision = "Reject"
        reasons.append(
            "Vendor registration is inactive."
        )

    # Rule 2: Conflicts or missing evidence require human review.
    elif report["conflicts"] or report["missing_evidence"]:
        decision = "Manual Review"

        if report["conflicts"]:
            reasons.append(
                "Conflicting information was detected."
            )

        if report["missing_evidence"]:
            reasons.append(
                "Supporting evidence is missing."
            )

    # Rule 3: Incomplete information also requires review.
    elif report["missing_information"]:
        decision = "Manual Review"
        reasons.append(
            "Some required vendor information is missing."
        )

    # Rule 4: No identified issues.
    else:
        decision = "Approve"
        reasons.append(
            "All required information is present "
            "and no conflicts were detected."
        )

    return {
        "decision": decision,
        "reasons": reasons
    }


def calculate_confidence(report):
    """
    Calculates a transparent prototype confidence score.

    This is a rule-based estimate, NOT a calibrated probability.
    """

    score = 100
    reasons = []

    # Missing required information reduces confidence.
    for field in report["missing_information"]:
        score -= 10
        reasons.append(
            f"-10: Missing information: {field}"
        )

    # Missing supporting evidence reduces confidence.
    for item in report["missing_evidence"]:
        score -= 20
        reasons.append(
            f"-20: Missing evidence: {item}"
        )

    # Conflicting claims reduce confidence.
    for item in report["conflicts"]:
        score -= 25
        reasons.append(
            f"-25: Conflict detected: {item}"
        )

    # Keep the score between 0 and 100.
    score = max(0, min(100, score))

    return {
        "confidence_score": score,
        "scoring_reasons": reasons
    }


def generate_decision_trace(
    vendor,
    report,
    decision_report,
    confidence_report
):
    """
    Creates a structured record of the checks
    performed by TrustChain.
    """

    trace = []

    # 1. Input received
    trace.append({
        "step": "Vendor information received",
        "status": "Complete",
        "details": f"Analysing {vendor.get('vendor_name')}"
    })

    # 2. Required information check
    trace.append({
        "step": "Required information check",
        "status": (
            "Issues found"
            if report["missing_information"]
            else "Passed"
        ),
        "details": (
            ", ".join(report["missing_information"])
            if report["missing_information"]
            else "All required fields are present."
        )
    })

    # 3. Evidence check
    trace.append({
        "step": "Supporting evidence check",
        "status": (
            "Issues found"
            if report["missing_evidence"]
            else "Passed"
        ),
        "details": (
            "; ".join(report["missing_evidence"])
            if report["missing_evidence"]
            else "No missing supporting evidence detected."
        )
    })

    # 4. Conflict detection
    trace.append({
        "step": "Conflict detection",
        "status": (
            "Conflicts found"
            if report["conflicts"]
            else "Passed"
        ),
        "details": (
            "; ".join(report["conflicts"])
            if report["conflicts"]
            else "No conflicts detected."
        )
    })

    # 5. Decision evaluation
    trace.append({
        "step": "Decision rules evaluated",
        "status": decision_report["decision"],
        "details": "; ".join(decision_report["reasons"])
    })

    # 6. Confidence calculation
    trace.append({
        "step": "Confidence score calculated",
        "status": (
            f"{confidence_report['confidence_score']}/100"
        ),
        "details": (
            "; ".join(confidence_report["scoring_reasons"])
            if confidence_report["scoring_reasons"]
            else "No scoring deductions."
        )
    })

    return trace
