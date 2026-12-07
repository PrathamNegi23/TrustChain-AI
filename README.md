# TrustChain AI
### A Self-Auditing AI Decision Engine

TrustChain AI is an explainable and auditable decision-support system designed to make vendor evaluation more transparent, traceable, and accountable.

The system evaluates vendor information and supporting evidence, identifies missing information and conflicting evidence, generates decisions with confidence scores, and maintains an audit trail of the decision-making process.

It also supports human review and post-decision feedback to compare AI-generated decisions with actual review outcomes.

---

## Problem Statement

**SNH-AI-05: TrustChain AI — Self-Auditing AI Decision Engine**

Traditional automated decision systems can make decisions without providing sufficient transparency into the evidence, reasoning, uncertainty, or outcomes behind them.

TrustChain AI addresses this challenge by maintaining a structured record of:

- Evidence used in decision-making
- Evidence source provenance
- Missing information and evidence
- Conflicting evidence
- Decision reasoning
- Confidence scoring
- Human review feedback
- Post-decision outcome comparison

---

## Key Features

1. **Vendor Evidence Analysis** – Analyzes vendor information and identifies missing information and evidence.
2. **Conflict Detection** – Detects inconsistencies in submitted vendor information.
3. **Automated Decision Engine** – Generates Approve, Reject, or Manual Review decisions using transparent rule-based logic.
4. **Confidence Scoring** – Calculates a heuristic confidence score and provides scoring explanations.
5. **Evidence Provenance** – Displays the evidence associated with each evaluation.
6. **Decision Trace** – Maintains a six-step trace explaining the decision process.
7. **Unique Audit IDs** – Assigns unique identifiers to audit records.
8. **Audit History** – Stores and displays previous vendor evaluations, including decision details and provenance.
9. **Sidebar Navigation** – Provides separate dashboard sections for Vendor Evaluation, Audit History, Human Review & Feedback, and Predicted vs Actual Outcome.
10. **Audit Search and Filtering** – Allows users to search audit records by vendor name and filter by decision.
11. **Human Review Feedback** – Collects reviewer outcomes and comments linked to an Audit ID.
12. **Outcome Comparison** – Compares AI decisions with human-reported outcomes.
13. **Error Attribution** – Identifies matching decisions, human-review escalations, false approvals, and false rejections.

---

## Dashboard Navigation

The Streamlit dashboard is organized into four sections:

- **Vendor Evaluation:** Enter vendor information and view analysis results.
- **Audit History:** Search, filter, and inspect previous evaluations.
- **Human Review & Feedback:** Submit human review outcomes and inspect feedback history.
- **Predicted vs Actual Outcome:** Compare AI decisions with human-reported outcomes and view error attribution.

The dashboard uses JSON files for local audit and feedback storage.

---

## System Workflow

Vendor Information Input  
↓  
Evidence Analysis  
↓  
Missing Information and Conflict Detection  
↓  
Decision Engine  
↓  
Confidence Score Calculation  
↓  
Decision Trace Generation  
↓  
Audit Record Storage  
↓  
Human Review and Feedback  
↓  
Predicted vs Actual Outcome Comparison  
↓  
Error Attribution

---

## Technology Stack

- **Programming Language:** Python
- **Frontend and Dashboard:** Streamlit
- **Data Storage:** JSON
- **Core Logic:** Rule-based decision engine
- **Version Control:** Git and GitHub

---

## Project Structure

```text
TrustChain/
│
├── engine/
│   ├── __init__.py
│   ├── evidence_engine.py
│   ├── audit_logger.py
│   └── feedback_logger.py
│
├── data/
│   ├── __init__.py
│   ├── test_evidence.py
│   ├── test_decisions.py
│   ├── audit_log.json
│   └── outcome_feedback.json
│
├── dashboard/
│   └── app.py
│
├── .gitignore
├── README.md
└── main.py
```

The JSON audit and feedback files are generated and updated by the application when records are created.

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TrustChain
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

From the project root directory:

```bash
python -m streamlit run dashboard/app.py
```

The Streamlit dashboard will open in your browser.

---

## Testing

Run the decision tests from the project root:

```bash
python -m data.test_decisions
```

Run the evidence tests:

```bash
python -m data.test_evidence
```

---

## Current Implementation and Limitations

TrustChain AI is currently a functional prototype.

- Vendor evidence and provenance are synthetic demonstration data.
- The decision engine uses rule-based logic.
- Confidence scores are heuristic scores, not statistically calibrated probabilities.
- Feedback evaluation and error attribution are rule-based.
- The current prototype uses local JSON files for storage.
- Live external registry verification and production-grade integrations are not implemented.

These limitations are documented to distinguish the current prototype from a production deployment.

---

## Future Enhancements

- Integration with verified external evidence sources.
- LLM-assisted evidence interpretation.
- Evidence graph visualization.
- More advanced confidence calibration using historical outcomes.
- Improved error attribution and feedback analysis.
- Database-backed audit storage.
- Role-based reviewer access and authentication.

---

## Project Objective

TrustChain AI aims to make automated decision systems more transparent, explainable, accountable, and auditable by connecting evidence, decisions, confidence, human review, and post-decision outcomes.

**Built as a prototype for the SpectoV AI Engineer Intern Hackathon.**

---

## AI Assistance and Third-Party Technology Disclosure

### Development Assistance
ChatGPT (OpenAI) was used as an AI-assisted development and learning tool during project planning, implementation guidance, debugging, and documentation preparation. The participant is responsible for reviewing, understanding, testing, and presenting the submitted implementation.

### Technologies Used
- Python
- Streamlit
- Git and GitHub

### AI Models and APIs
The current prototype does not integrate an external LLM or commercial AI inference API. Its decision-making functionality is implemented using transparent rule-based logic.

### Dataset and Evidence Disclosure
The project uses synthetic vendor information and demonstration evidence. It does not currently retrieve or verify live records from government registries or external certification databases.

### Data Storage
Audit records and human review feedback are stored locally in JSON files.

---
