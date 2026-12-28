# AI Travel & Policy Assistant

An AI-powered Corporate Travel & Policy Assistant that helps employees understand company travel policies, check eligibility, validate travel requests, and calculate reimbursement amounts.

The application combines policy document retrieval, business-rule validation, conversational memory, and a Flask-based web interface to provide policy-grounded responses.

> **Note:** All employee and policy information used in this project is fictional training data.

---

## 1. Business Problem

Employees often need clarification about company travel policies, including travel limits, airport trips, eligibility requirements, approval procedures, and reimbursement rules.

Manually searching through multiple policy documents can be time-consuming and may lead to misunderstandings or incorrect decisions.

The objective of this project is to build an assistant that makes company travel policies easier to access while supporting basic travel validation and reimbursement calculations.

## 2. Solution

The AI Travel & Policy Assistant provides a centralized interface where employees can:

- Ask questions about company travel policies using natural language.
- Retrieve relevant information from policy documents.
- View the source document supporting an answer.
- Check employee eligibility using an employee ID.
- Validate travel requests against policy limits.
- Calculate reimbursable and excess amounts.
- Ask follow-up questions while retaining conversational context.
- Receive clear responses when a question is unsupported or policy information is unavailable.

The application also includes an MCP server that exposes the core business tools.

## 3. Technology Stack

| Component             | Technology                                 |
| --------------------- | ------------------------------------------ |
| Programming language  | Python                                     |
| Backend framework     | Flask                                      |
| Frontend              | HTML, CSS, JavaScript                      |
| Data handling         | Python, CSV                                |
| Document processing   | Custom ingestion and preprocessing modules |
| Embeddings            | Sentence Transformers                      |
| Retrieval             | Semantic search and vector retrieval       |
| AI architecture       | Retrieval-Augmented Generation (RAG)       |
| Agent logic           | Custom Python agent                        |
| Conversational memory | Custom in-memory conversation manager      |
| Tool integration      | Python business tools                      |
| Tool communication    | Model Context Protocol (MCP)               |
| Testing               | Pytest                                     |
| Version control       | Git and GitHub                             |

## 4. System Architecture

```mermaid
flowchart TD
    A[Employee / User] --> B[Flask Web Interface]
    B --> C[Flask API]
    C --> D[AI Agent]
    D --> E[RAG Pipeline]
    D --> F[Business Tools]
    D --> G[Conversation Memory]
    E --> H[Policy Documents]
    E --> I[Embeddings and Semantic Retrieval]
    F --> J[Employee Eligibility]
    F --> K[Trip Validation]
    F --> L[Reimbursement Calculator]
    F --> M[MCP Server]
    E --> N[Grounded Response Generation]
    F --> N
    G --> D
    N --> O[Answer with Source]
    O --> B
```

### Project Structure

```text
Travel_Policy_Asst/
│
├── app/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── app.js
│
├── data/
│   ├── company_policy/
│   │   ├── approval_policy.txt
│   │   ├── airport_policy.txt
│   │   ├── cancellation_policy.txt
│   │   ├── employee_eligibility.txt
│   │   ├── expense_policy.txt
│   │   ├── travel_policy_india.txt
│   │   └── travel_policy_us.txt
│   └── employees.csv
│
├── docs/
│   ├── architecture.md
│   └── prompt_evaluation.md
│
├── mcp/
│   └── server.py
│
├── src/
│   ├── agent.py
│   ├── chunking.py
│   ├── config.py
│   ├── embeddings.py
│   ├── ingestion.py
│   ├── memory.py
│   ├── preprocessing.py
│   ├── prompts.py
│   ├── rag.py
│   ├── retrieval.py
│   └── tools.py
│
├── tests/
│   ├── test_core.py
│   └── test_cases.md
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## 5. RAG Workflow

The Retrieval-Augmented Generation pipeline allows the assistant to answer questions using the available company policy documents.

The workflow consists of:

1. **Document ingestion:** Loads the policy text files from the company policy directory.
2. **Preprocessing:** Cleans unnecessary whitespace and normalizes document content.
3. **Metadata and chunking:** Splits documents into smaller sections while retaining source information.
4. **Embedding generation:** Converts policy chunks into vector representations.
5. **Semantic retrieval:** Finds relevant policy chunks based on the user's question.
6. **Response generation:** Uses relevant policy information and response constraints to formulate an answer.
7. **Source attribution:** Identifies the policy document used to support the response.

The assistant is designed to avoid inventing policy information. When information is unavailable or outside the supported scope, it provides an appropriate response instead.

## 6. Agent and Business Tools

The agent acts as the decision-making layer between the user, the RAG pipeline, conversation memory, and business tools.

It determines whether a question requires policy retrieval, employee validation, trip validation, or reimbursement calculation.

### Available Tools

**1. Employee Eligibility Check**

- Accepts an employee ID.
- Checks the employee record in `employees.csv`.
- Returns the employee's eligibility status.
- Handles unknown employee IDs.

**2. Trip Validation**

- Validates employee eligibility.
- Checks travel amounts against applicable country limits.
- Considers airport travel and relevant policy conditions.
- Identifies requests requiring additional approval.

**3. Reimbursement Calculator**

- Calculates the reimbursable amount based on the applicable policy limit.
- Calculates any excess amount.
- Prevents negative amounts from being treated as valid expenses.

### Agent Workflow

```text
User Question
     |
     v
Agent
     |
     v
Identify Question Type
     |
     +-------------------+
     |                   |
     v                   v
Policy Question      Validation Request
     |                   |
     v                   v
RAG Retrieval        Business Tools
     |                   |
     +---------+---------+
               |
               v
       Conversation Memory
               |
               v
        Final Response
```

## 7. MCP Server

The project includes a basic Model Context Protocol (MCP) server in `mcp/server.py`.

It exposes the following tools:

| MCP Tool                       | Purpose                          |
| ------------------------------ | -------------------------------- |
| `check_employee_eligibility` | Checks employee eligibility      |
| `validate_trip`              | Validates travel requests        |
| `calculate_reimbursement`    | Calculates reimbursement amounts |

The MCP implementation demonstrates tool exposure, tool invocation, and structured tool responses.

## 8. Conversational Memory

The application maintains conversation history using a custom memory module.

This allows the assistant to interpret follow-up questions using previous user messages.

**Example:**

User: Can I take an airport trip?

Assistant: Yes, airport trips are permitted for approved business travel.

User: What if it costs ₹2,500?

Assistant: Your trip exceeds the standard India policy limit of INR 2,000 and requires additional approval.

The second question is interpreted using the context of the first question.

Conversation history is maintained during the active application session.

## 9. Flask Web Application

The Flask application provides the interface between the user and the AI backend.

### Frontend Features

- Employee ID input.
- Natural-language question input.
- Assistant response display.
- Policy source display.
- Conversation history.
- Clear conversation functionality.
- User-friendly error messages.

### API Routes

| Method | Endpoint    | Description                      |
| ------ | ----------- | -------------------------------- |
| GET    | `/`       | Loads the web application        |
| POST   | `/ask`    | Sends a question to the AI agent |
| POST   | `/clear`  | Clears conversation history      |
| GET    | `/health` | Checks application health        |

The frontend communicates with the Flask backend, which passes requests to the agent. The RAG pipeline, business tools, and memory are handled separately from the Flask route logic.

### Error Handling

The application includes handling for:

- Empty questions.
- Invalid employee IDs.
- Invalid trip amounts.
- Unsupported travel queries.
- Tool execution failures.
- Unexpected backend errors.

User-facing responses avoid exposing raw internal exception details.

## 10. Prompt Engineering and Improvements

Prompt refinement and response guardrails were introduced to improve answer relevance, policy grounding, and handling of unsupported questions.

### Improvement 1: Policy Grounding

**Initial approach:**

Use a general assistant instruction to answer the employee's question using available information.

**Problem identified:**

A broad instruction could allow irrelevant policy content to appear in responses or encourage answers beyond the available evidence.

**Improved approach:**

- Restrict answers to the available policy information.
- Use relevant retrieved content.
- Include the supporting source document.
- Clearly indicate when information cannot be found.
- Avoid making unsupported policy claims.

### Improvement 2: Scope and Information Disclosure

**Initial approach:**

Allow the assistant to retrieve and respond to questions based on policy document matches.

**Problem identified:**

Unrelated questions and requests to reproduce entire policy documents could result in irrelevant or excessive responses.

**Improved approach:**

- Add scope checks for unsupported topics.
- Return a clear response for unsupported travel categories.
- Prevent bulk disclosure of internal policy documents.
- Direct users towards specific supported policy questions.

These improvements make responses more controlled, relevant, and consistent with the available policy knowledge base.

Additional prompt and response evaluation details are documented in `docs/prompt_evaluation.md`.

## 11. Testing and Evaluation

Testing was performed at both the unit-test and functional-scenario levels.

### Automated Tests

Run the automated test suite using:

```bash
python -m pytest -v
```

The automated suite contains five tests covering:

- Employee eligibility.
- Reimbursement calculation.
- Trip validation.
- Conversational memory and hallucination handling.
- Flask application routes.

**Result:** 5 automated tests passed.

### Functional Scenarios

A total of 18 functional scenarios are documented in `tests/test_cases.md`.

The scenarios cover:

| Category                 | Coverage                                                                        |
| ------------------------ | ------------------------------------------------------------------------------- |
| RAG                      | Country travel limits, airport policies, late-night travel, expense information |
| Employee Eligibility     | Eligible employees, ineligible employees, unknown IDs                           |
| Trip Validation          | Within-limit and above-limit travel requests                                    |
| Conversational Memory    | Context-aware follow-up questions                                               |
| Hallucination Prevention | Unsupported hotel, flight, and rental car queries                               |
| Error Handling           | Empty inputs, invalid amounts, and unsupported requests                         |

**Result:** 18 functional scenarios tested successfully.

## 12. Installation and Setup

### Prerequisites

- Python 3.10 or later.
- pip.
- Git.
- A terminal or command-line interface.

### Step 1: Clone the Repository

```bash
git clone https://github.com/saikruthi-ux/Travel_Policy_Asst.git
cd Travel_Policy_Asst
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it:

**Linux/macOS**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

If your configuration requires environment variables, create a local `.env` file using the example:

```bash
cp .env.example .env
```

Add the required configuration values to `.env`.

Do not commit `.env` or API credentials to GitHub.

### Step 5: Run the Flask Application

```bash
python -m flask --app app.app run --debug --port 5002
```

Open the application in your browser:

```text
http://127.0.0.1:5002/
```

### Step 6: Check Application Health

```text
http://127.0.0.1:5002/health
```

## 13. Limitations

- The assistant is limited to the policy documents included in the project.
- Unsupported travel categories, such as hotel and flight bookings, are not covered by the available policy knowledge base.
- The employee dataset is fictional and intended only for demonstration.
- Conversation history is maintained in memory and is not persistent across application restarts.
- The application is a prototype and is not connected to an actual corporate travel booking or reimbursement platform.
- Policy decisions requiring exceptions or additional approval must be confirmed by the appropriate manager or company authority.
- The application is not intended to replace official HR or finance decisions.

## 14. Future Enhancements

Potential improvements include:

- Persistent conversation history.
- Support for additional countries and policy documents.
- Authentication and role-based access.
- Policy document uploads through the dashboard.
- More advanced RAG evaluation.
- Detailed source highlighting.
- Docker-based deployment.
- Integration with actual corporate travel and expense systems.

## 15. Conclusion

The AI Travel & Policy Assistant demonstrates the development of an end-to-end AI application combining document processing, embeddings, semantic retrieval, RAG, business tools, conversational memory, MCP, and Flask.

The project brings together these components to help employees access travel policy information, validate basic travel requests, and receive clear, source-supported responses through a web interface.

It demonstrates practical implementation of core AI application concepts, backend development, tool integration, testing, and documentatio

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
