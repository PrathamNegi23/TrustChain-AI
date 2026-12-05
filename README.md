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

## Key Features

### 1. Evidence Analysis
- Evaluates vendor information.
- Identifies missing required information.
- Checks supporting evidence.
- Detects conflicting information.

### 2. Explainable Decision Engine
- Generates three possible decisions:
  - Approve
  - Reject
  - Manual Review
- Displays reasons supporting the decision.

### 3. Confidence Scoring
- Calculates a transparent rule-based confidence score.
- Explains the factors affecting confidence.
- Reflects missing information, missing evidence, and conflicts.

### 4. Evidence Provenance
- Maintains source information associated with evaluated evidence.
- Displays evidence provenance in the audit history.

### 5. Decision Trace
Records a six-step decision trace:
1. Vendor information received
2. Required information check
3. Supporting evidence check
4. Conflict detection
5. Decision rules evaluated
6. Confidence score calculated

### 6. Audit Trail
- Generates a unique Audit ID for new records.
- Stores vendor information, decisions, confidence scores, provenance, and decision traces.
- Maintains audit history in JSON format.

### 7. Human Review and Feedback
- Allows reviewers to submit actual outcomes.
- Stores reviewer comments and review dates.
- Links feedback to the original audit record using its Audit ID.

### 8. Outcome Comparison and Error Attribution
- Compares predicted decisions with human-reviewed outcomes.
- Identifies matching decisions.
- Distinguishes human-review escalations from decision discrepancies.
- Provides basic rule-based error attribution, including false approvals and false rejections.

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