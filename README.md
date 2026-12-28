# Enterprise Travel & Policy Desk

**Capstone Variant:** Submission Variant 4 (Charcoal Indigo Theme)

## 1. Business Problem
Employees need fast, reliable answers on corporate travel limits, airport ride policies, eligibility, and reimbursement rules without manually searching multiple policy documents.

## 2. Solution
An end-to-end **AI Travel & Policy Assistant** combining RAG over fictional company travel policies, deterministic validation tools, conversational memory, a lightweight MCP tool server, and a Flask web dashboard.

## 3. Architecture
```
User -> Flask Web UI -> Flask API -> TravelAssistantAgent
    -> [ChatMemory | PolicyRAGPipeline | Tools / MCP Server]
    -> Grounded Answer + Policy Source
```

## 4. Quick Start
```bash
pip install -r requirements.txt
pytest -q
python -m flask --app app.app run --port 5002
```

## 5. Flask API Routes
- `GET /` — Renders the web dashboard
- `POST /ask` — Accepts `{"employee_id": "EMP001", "question": "..."}`
- `POST /clear` — Clears conversation history
- `GET /health` — Health check endpoint
