
import streamlit as st

from engine.evidence_engine import (
    analyze_vendor,
    make_decision,
    calculate_confidence,
    generate_decision_trace
)

from engine.audit_logger import save_audit_record

import json
from pathlib import Path

from engine.feedback_logger import save_feedback
from datetime import date

# Page configuration
st.set_page_config(
    page_title="TrustChain AI",
    page_icon="🔗",
    layout="wide"
)

# Dashboard heading
st.title("🔗 TrustChain AI")
st.subheader("Self-Auditing AI Decision Engine")

st.write(
    "Analyze vendor information, detect conflicts, "
    "evaluate evidence, and generate explainable decisions."
)

st.divider()

# Vendor input section
st.header("Vendor Information")

with st.form("vendor_form"):

    vendor_name = st.text_input(
        "Vendor Name",
        value="ABC Technologies"
    )

    registration_status = st.selectbox(
        "Registration Status",
        ["Active", "Inactive"]
    )

    certification_status = st.selectbox(
        "Certification Status",
        ["Valid", "Expired"]
    )

    certification_expiry = st.text_input(
        "Certification Expiry Date",
        value="2026-11-30"
    )

    renewal_claimed = st.selectbox(
        "Has the vendor claimed certification renewal?",
        ["Yes", "No"]
    )

    renewal_document = st.selectbox(
        "Has the vendor provided a renewal document?",
        ["Yes", "No"]
    )

    approval_requested = st.selectbox(
        "Has vendor approval been requested?",
        ["Yes", "No"]
    )

    submit = st.form_submit_button(
        "Analyze Vendor",
        use_container_width=True
    )


# Process vendor information
if submit:

    if not vendor_name.strip():
        st.error("Please enter a vendor name.")

    else:

        vendor = {
            "vendor_name": vendor_name.strip(),
            "registration_status": registration_status,
            "certification_status": certification_status,
            "certification_expiry": certification_expiry,
            "renewal_claimed": renewal_claimed,
            "renewal_document": renewal_document,
            "approval_requested": approval_requested
        }

        # Run TrustChain engine
        report = analyze_vendor(vendor)

        decision_report = make_decision(
            report,
            vendor
        )

        confidence_report = calculate_confidence(
            report
        )

        trace = generate_decision_trace(
            vendor,
            report,
            decision_report,
            confidence_report
        )

        # Save audit record
        saved_record = save_audit_record(
            vendor,
            report,
            decision_report,
            confidence_report,
            trace
        )


        st.divider()
        st.header("Analysis Results")

        # Display decision
        decision = decision_report["decision"]

        if decision == "Approve":
            st.success(f"Decision: {decision}")

        elif decision == "Reject":
            st.error(f"Decision: {decision}")

        else:
            st.warning(f"Decision: {decision}")

        # Display confidence
        score = confidence_report["confidence_score"]

        st.metric(
            label="Evidence Confidence Score",
            value=f"{score}/100"
        )

        st.progress(score / 100)

        # Display decision reasons
        st.subheader("Decision Explanation")

        for reason in decision_report["reasons"]:
            st.write("•", reason)

        # Display missing information
        st.subheader("Missing Information")

        if report["missing_information"]:
            for item in report["missing_information"]:
                st.write("•", item)
        else:
            st.write("No missing information detected.")

        # Display missing evidence
        st.subheader("Missing Evidence")

        if report["missing_evidence"]:
            for item in report["missing_evidence"]:
                st.write("•", item)
        else:
            st.write("No missing evidence detected.")

        # Display conflicts
        st.subheader("Detected Conflicts")

        if report["conflicts"]:
            for item in report["conflicts"]:
                st.write("•", item)
        else:
            st.write("No conflicts detected.")

        # Display scoring explanation
        st.subheader("Confidence Score Explanation")

        if confidence_report["scoring_reasons"]:
            for reason in confidence_report["scoring_reasons"]:
                st.write(reason)
        else:
            st.write("No scoring deductions.")

        st.info(
            "This confidence score is a rule-based prototype "
            "estimate, not a calibrated probability."
        )

        st.success("Analysis completed and audit record saved.")


# ==========================================
# AUDIT HISTORY
# ==========================================

st.divider()

st.header("📋 TrustChain Audit History")

AUDIT_FILE = Path("data/audit_log.json")

if AUDIT_FILE.exists():

    with open(AUDIT_FILE, "r", encoding="utf-8") as file:
        audit_records = json.load(file)

    st.metric(
        "Total Audit Records",
        len(audit_records)
    )

    if audit_records:

        # Display newest records first
        for index, record in enumerate(reversed(audit_records)):

            vendor_name = record.get("vendor_name", "Unknown")
            decision = record.get("decision", "Unknown")
            timestamp = record.get("timestamp", "Not available")

            with st.expander(
                f"{vendor_name} | {decision} | {timestamp}"
            ):
                audit_id = record.get("audit_id")

                if audit_id:
                    st.write("**Audit ID:**")
                    st.code(audit_id)
                else:
                    st.info("Audit ID is not available for this older record.")
                
                st.write("### Decision")
                st.write(decision)

                st.write("### Confidence Score")
                st.write(
                    f"{record.get('confidence_score', 'Not available')}/100"
                )

                st.write("### Decision Reasons")

                for reason in record.get("decision_reasons", []):
                    st.write("•", reason)

                st.write("### Evidence Provenance")

                provenance = record.get(
                    "evidence_provenance", []
                )

                if provenance:

                    st.dataframe(
                        provenance,
                        use_container_width=True
                    )

                else:
                    st.write("No provenance information available.")

                st.write("### Decision Trace")

                saved_trace = record.get("decision_trace", [])

                if saved_trace:
                    for step in saved_trace:
                        st.write(
                            f"**{step['step']}** — {step['status']}"
                        )
                        st.caption(step["details"])
                else:
                    st.write("No decision trace available for this record.")   

                st.write("### Missing Evidence")

                for item in record.get("missing_evidence", []):
                    st.write("•", item)

                st.write("### Detected Conflicts")

                for item in record.get("conflicts", []):
                    st.write("•", item)

                
                # ==========================================
                # HUMAN REVIEW AND OUTCOME FEEDBACK
                # ==========================================

                st.write("### Human Review & Outcome Feedback")

                audit_id = record.get("audit_id")

                if audit_id:

                    with st.form(key=f"feedback_form_{audit_id}"):

                        actual_outcome = st.selectbox(
                            "Verified Outcome",
                            [
                                "Renewal document verified",
                                "Renewal document rejected",
                                "Vendor approval granted",
                                "Vendor approval rejected",
                                "Additional evidence requested",
                                "Unable to verify"
                            ],
                            key=f"outcome_{audit_id}"
                        )

                        reviewer_comments = st.text_area(
                            "Reviewer Comments",
                            placeholder="Explain what you verified and why...",
                            key=f"comments_{audit_id}"
                        )

                        review_date = st.date_input(
                            "Review Date",
                            value=date.today(),
                            key=f"date_{audit_id}"
                        )

                        feedback_submit = st.form_submit_button(
                        "Submit Review Feedback",
                        use_container_width=True
                        )

                        if feedback_submit:

                            if not reviewer_comments.strip():
                                st.error(
                                    "Please enter reviewer comments before submitting."
                                )
 
                            else:

                                save_feedback(
                                    audit_id=audit_id,
                                    vendor_name=record.get("vendor_name"),
                                    actual_outcome=actual_outcome,
                                    reviewer_comments=reviewer_comments,
                                    review_date=review_date.isoformat()
                                )

                                st.success(
                                    "Human review feedback saved successfully!"
                                )

                else:
                    st.info(
                        "This is an older audit record without a unique audit ID. "
                        "Run a new vendor analysis to enable feedback."
                    )


    else:
        st.info("No audit records available yet.")

else:
    st.info("Audit log has not been created yet.")



st.divider()

st.header("Human Review Feedback History")

FEEDBACK_FILE = Path("data/outcome_feedback.json")

if FEEDBACK_FILE.exists():
    with open(FEEDBACK_FILE, "r", encoding="utf-8") as file:
        feedback_records = json.load(file)

    if feedback_records:
        for feedback in reversed(feedback_records):
            with st.expander(
                f"{feedback['vendor_name']} — {feedback['actual_outcome']}"
            ):
                st.write("**Audit ID:**")
                st.code(feedback["audit_id"])

                st.write("**Actual Outcome:**", feedback["actual_outcome"])
                st.write("**Reviewer Comments:**", feedback["reviewer_comments"])
                st.write("**Review Date:**", feedback["review_date"])
                st.write(
                    "**Feedback Submitted At:**",
                    feedback["feedback_submitted_at"]
                )
    else:
        st.info("No human review feedback has been submitted yet.")
else:
    st.info("No feedback records found yet.")



st.divider()

st.header("Predicted vs Actual Outcome")

AUDIT_FILE = Path("data/audit_log.json")
FEEDBACK_FILE = Path("data/outcome_feedback.json")

if AUDIT_FILE.exists() and FEEDBACK_FILE.exists():

    with open(AUDIT_FILE, "r", encoding="utf-8") as file:
        audit_records = json.load(file)

    with open(FEEDBACK_FILE, "r", encoding="utf-8") as file:
        feedback_records = json.load(file)

    audit_lookup = {
        record.get("audit_id"): record
        for record in audit_records
        if record.get("audit_id")
    }

    outcome_mapping = {
        "Vendor approval granted": "Approve",
        "Vendor approval rejected": "Reject",
        "Additional evidence requested": "Manual Review"
    }

    if feedback_records:
        for feedback in reversed(feedback_records):

            audit = audit_lookup.get(feedback.get("audit_id"))

            if audit is None:
                continue

            predicted = audit.get("decision")
            actual = feedback.get("actual_outcome")
            expected_decision = outcome_mapping.get(actual)

            with st.expander(
                f"{feedback.get('vendor_name')} — Outcome Comparison"
            ):
                st.write("**Predicted AI Decision:**", predicted)
                st.write("**Actual Human Review Outcome:**", actual)

                if expected_decision is None:
                    st.info(
                        "This outcome describes evidence verification, "
                        "not the final vendor decision. A direct decision "
                        "comparison is not applicable."
                    )

                elif predicted == "Manual Review":
                    st.info(
                        "AI escalated this case for human review. "
                        "The human reviewer reached a final decision: "
                        f"{expected_decision}."
                    )

                elif predicted == expected_decision:
                    st.success("AI prediction matches the actual outcome.")
                
                else:
                    st.error("AI prediction differs from the actual outcome.")


                if expected_decision is not None:

                    st.write("**Error Attribution:**")

                    if predicted == "Manual Review":
                        st.info(
                            "Human-review escalation: The AI "
                            "requested manual review, and the "
                            "human reviewer reached a final decision."
                        )

                    elif predicted == expected_decision:
                        st.success(
                            "No decision-level error identified."
                        )

                    elif (
                        predicted == "Approve"
                        and expected_decision == "Reject"
                    ):
                        st.error(
                            "False Approval: AI approved a vendor "
                            "that the human reviewer rejected."
                        )

                    elif (
                        predicted == "Reject"
                        and expected_decision == "Approve"
                    ):
                        st.error(
                            "False Rejection: AI rejected a vendor "
                            "that the human reviewer approved."
                        )

                st.write("**Audit ID:**")
                st.code(feedback.get("audit_id"))

    else:
        st.info("Submit human review feedback to compare outcomes.")

else:
    st.info("Audit or feedback records are not available yet.")
