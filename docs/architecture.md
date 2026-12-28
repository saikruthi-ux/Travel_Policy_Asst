# Application Architecture

```
User (Browser)
  ↓
Flask Web UI (templates/index.html + static/css/style.css + static/js/app.js)
  ↓
Flask API Layer (app/app.py: GET /, POST /ask, POST /clear, GET /health)
  ↓
TravelAssistantAgent (src/agent.py)
  ├── ChatMemory (src/memory.py)
  ├── PolicyRAGPipeline (src/rag.py -> src/retrieval.py -> src/chunking.py -> src/ingestion.py)
  └── Tools (src/tools.py) & MCP Server (mcp/server.py)
        ├── check_employee_eligibility
        ├── validate_trip
        └── calculate_reimbursement
```
