
import streamlit as st
import json

from pathlib import Path
from datetime import date

from engine.evidence_engine import (
    analyze_vendor,
    make_decision,
    calculate_confidence,
    generate_decision_trace
)

from engine.audit_logger import save_audit_record
from engine.feedback_logger import save_feedback


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TrustChain AI",
    page_icon="🔗",
    layout="wide"
)

st.title("🔗 TrustChain AI")
st.subheader("Self-Auditing AI Decision Engine")

st.write(
    "Analyze vendor information, detect conflicts, "
    "evaluate evidence, and generate explainable decisions."
)

# Keep data paths relative to the project root.
PROJECT_DIR = Path(__file__).resolve().parent.parent
AUDIT_FILE = PROJECT_DIR / "data" / "audit_log.json"
FEEDBACK_FILE = PROJECT_DIR / "data" / "outcome_feedback.json"


# ==========================================
# HELPER FUNCTION TO READ JSON
# ==========================================

def load_json_records(file_path):

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        return records if isinstance(records, list) else []

    except (json.JSONDecodeError, OSError):
        st.error(f"Could not read {file_path.name}.")
        return []


# Load records for navigation counts and page displays.
audit_records = load_json_records(AUDIT_FILE)
feedback_records = load_json_records(FEEDBACK_FILE)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🔗 TrustChain AI")
st.sidebar.caption("Dashboard Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Vendor Evaluation",
        "Audit History",
        "Human Review & Feedback",
        "Predicted vs Actual Outcome"
    ],
    key="main_navigation"
)

st.sidebar.divider()

st.sidebar.metric(
    "Total Audit Records",
    len(audit_records)
)

st.sidebar.metric(
    "Feedback Records",
    len(feedback_records)
)

st.sidebar.caption(
    "Self-Auditing AI Decision Engine"
)


# ==========================================
# PAGE 1: VENDOR EVALUATION
# ==========================================

if page == "Vendor Evaluation":

    st.header("📝 Vendor Information")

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

            report = analyze_vendor(vendor)

            decision_report = make_decision(
                report,
                vendor
            )

            confidence_report = calculate_confidence(report)

            trace = generate_decision_trace(
                vendor,
                report,
                decision_report,
                confidence_report
            )

            saved_record = save_audit_record(
                vendor,
                report,
                decision_report,
                confidence_report,
                trace
            )

            st.divider()
            st.header("Analysis Results")

            decision = decision_report["decision"]

            if decision == "Approve":
                st.success(f"Decision: {decision}")

            elif decision == "Reject":
                st.error(f"Decision: {decision}")

            else:
                st.warning(f"Decision: {decision}")

            score = confidence_report["confidence_score"]

            st.metric(
                "Evidence Confidence Score",
                f"{score}/100"
            )

            st.progress(score / 100)

            st.subheader("Decision Explanation")

            for reason in decision_report["reasons"]:
                st.write("•", reason)

            st.subheader("Missing Information")

            if report["missing_information"]:
                for item in report["missing_information"]:
                    st.write("•", item)
            else:
                st.write("No missing information detected.")

            st.subheader("Missing Evidence")

            if report["missing_evidence"]:
                for item in report["missing_evidence"]:
                    st.write("•", item)
            else:
                st.write("No missing evidence detected.")

            st.subheader("Detected Conflicts")

            if report["conflicts"]:
                for item in report["conflicts"]:
                    st.write("•", item)
            else:
                st.write("No conflicts detected.")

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

            if saved_record:
                st.success("Analysis completed and audit record saved.")

                if isinstance(saved_record, dict):
                    new_audit_id = saved_record.get("audit_id")

                    if new_audit_id:
                        st.write("**Audit ID:**")
                        st.code(new_audit_id)

            st.info(
                "You can inspect this evaluation in the Audit History "
                "section using the sidebar."
            )


# ==========================================
# PAGE 2: AUDIT HISTORY
# ==========================================

elif page == "Audit History":

    st.header("📋 TrustChain Audit History")

    audit_records = load_json_records(AUDIT_FILE)

    st.metric(
        "Total Audit Records",
        len(audit_records)
    )

    if audit_records:

        st.write(
            "Search and filter previous vendor evaluations. "
            "Expand any record to inspect its audit details."
        )

        col1, col2 = st.columns(2)

        with col1:
            search_vendor = st.text_input(
                "Search by vendor name",
                placeholder="Enter vendor name..."
            )

        with col2:
            decision_filter = st.selectbox(
                "Filter by decision",
                [
                    "All",
                    "Approve",
                    "Reject",
                    "Manual Review"
                ]
            )

        filtered_records = []

        for record in reversed(audit_records):

            vendor_name = record.get("vendor_name", "Unknown")
            decision = record.get("decision", "Unknown")

            matches_search = (
                search_vendor.strip().lower() in vendor_name.lower()
            )

            matches_decision = (
                decision_filter == "All"
                or decision == decision_filter
            )

            if matches_search and matches_decision:
                filtered_records.append(record)

        st.caption(
            f"Showing {len(filtered_records)} of "
            f"{len(audit_records)} audit records."
        )

        if filtered_records:

            for record in filtered_records:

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
                        st.info(
                            "Audit ID is not available for this older record."
                        )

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

                    provenance = record.get("evidence_provenance", [])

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
                        st.write("No decision trace available.")

                    st.write("### Missing Evidence")

                    for item in record.get("missing_evidence", []):
                        st.write("•", item)

                    st.write("### Detected Conflicts")

                    for item in record.get("conflicts", []):
                        st.write("•", item)

        else:
            st.info("No audit records match your search or filter.")

    else:
        st.info("No audit records available yet.")


# ==========================================
# PAGE 3: HUMAN REVIEW AND FEEDBACK
# ==========================================

elif page == "Human Review & Feedback":

    st.header("🧑‍⚖️ Human Review & Outcome Feedback")

    audit_records = load_json_records(AUDIT_FILE)
    feedback_records = load_json_records(FEEDBACK_FILE)

    eligible_records = [
        record for record in audit_records
        if record.get("audit_id")
    ]

    if eligible_records:

        st.write(
            "Select an existing audit record and submit the "
            "verified human review outcome."
        )

        audit_lookup = {
            record["audit_id"]: record
            for record in eligible_records
        }

        audit_ids = list(reversed(list(audit_lookup.keys())))

        selected_audit_id = st.selectbox(
            "Select Vendor Audit Record",
            options=audit_ids,
            format_func=lambda audit_id: (
                f"{audit_lookup[audit_id].get('vendor_name', 'Unknown')} "
                f"| {audit_lookup[audit_id].get('decision', 'Unknown')} "
                f"| {audit_id}"
            )
        )

        selected_record = audit_lookup[selected_audit_id]

        st.info(
            f"Selected vendor: "
            f"{selected_record.get('vendor_name', 'Unknown')} "
            f"| AI decision: {selected_record.get('decision', 'Unknown')}"
        )

        with st.form("human_feedback_form"):

            actual_outcome = st.selectbox(
                "Verified Outcome",
                [
                    "Renewal document verified",
                    "Renewal document rejected",
                    "Vendor approval granted",
                    "Vendor approval rejected",
                    "Additional evidence requested",
                    "Unable to verify"
                ]
            )

            reviewer_comments = st.text_area(
                "Reviewer Comments",
                placeholder="Explain what you verified and why..."
            )

            review_date = st.date_input(
                "Review Date",
                value=date.today()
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
                        audit_id=selected_audit_id,
                        vendor_name=selected_record.get("vendor_name"),
                        actual_outcome=actual_outcome,
                        reviewer_comments=reviewer_comments,
                        review_date=review_date.isoformat()
                    )

                    st.success(
                        "Human review feedback saved successfully!"
                    )

                    st.rerun()

    else:
        st.info(
            "No eligible audit records found. "
            "Run a new vendor analysis first."
        )

    st.divider()

    st.subheader("📚 Human Review Feedback History")

    feedback_records = load_json_records(FEEDBACK_FILE)

    if feedback_records:

        st.metric(
            "Total Feedback Records",
            len(feedback_records)
        )

        for feedback in reversed(feedback_records):

            with st.expander(
                f"{feedback.get('vendor_name', 'Unknown')} "
                f"— {feedback.get('actual_outcome', 'Unknown')}"
            ):

                st.write("**Audit ID:**")
                st.code(feedback.get("audit_id", "Not available"))

                st.write(
                    "**Actual Outcome:**",
                    feedback.get("actual_outcome", "Not available")
                )

                st.write(
                    "**Reviewer Comments:**",
                    feedback.get("reviewer_comments", "Not available")
                )

                st.write(
                    "**Review Date:**",
                    feedback.get("review_date", "Not available")
                )

                st.write(
                    "**Feedback Submitted At:**",
                    feedback.get("feedback_submitted_at", "Not available")
                )

    else:
        st.info("No human review feedback has been submitted yet.")


# ==========================================
# PAGE 4: PREDICTED VS ACTUAL OUTCOME
# ==========================================

elif page == "Predicted vs Actual Outcome":

    st.header("📊 Predicted vs Actual Outcome")

    audit_records = load_json_records(AUDIT_FILE)
    feedback_records = load_json_records(FEEDBACK_FILE)

    outcome_mapping = {
        "Vendor approval granted": "Approve",
        "Vendor approval rejected": "Reject",
        "Additional evidence requested": "Manual Review"
    }

    audit_lookup = {
        record.get("audit_id"): record
        for record in audit_records
        if record.get("audit_id")
    }

    if feedback_records:

        comparable_count = 0

        for feedback in reversed(feedback_records):

            audit = audit_lookup.get(feedback.get("audit_id"))

            if audit is None:
                continue

            predicted = audit.get("decision")
            actual = feedback.get("actual_outcome")
            expected_decision = outcome_mapping.get(actual)

            if expected_decision is not None:
                comparable_count += 1

            with st.expander(
                f"{feedback.get('vendor_name', 'Unknown')} "
                f"— Outcome Comparison"
            ):

                st.write(
                    "**Predicted AI Decision:**",
                    predicted
                )

                st.write(
                    "**Actual Human Review Outcome:**",
                    actual
                )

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

                    st.success(
                        "AI prediction matches the actual outcome."
                    )

                else:

                    st.error(
                        "AI prediction differs from the actual outcome."
                    )

                if expected_decision is not None:

                    st.write("**Error Attribution:**")

                    if predicted == "Manual Review":

                        st.info(
                            "Human-review escalation: The AI requested "
                            "manual review, and the human reviewer "
                            "reached a final decision."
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
                st.code(feedback.get("audit_id", "Not available"))

        st.divider()

        st.metric(
            "Comparable Decision Outcomes",
            comparable_count
        )

    else:
        st.info(
            "Submit human review feedback to compare predicted "
            "and actual outcomes."
        )
