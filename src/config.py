from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
POLICY_DIR = DATA_DIR / "company_policy"
EMPLOYEES_CSV = DATA_DIR / "employees.csv"
DOCS_DIR = BASE_DIR / "docs"

CHUNK_SIZE = 480
CHUNK_OVERLAP = 75
TOP_K = 3

POLICY_LIMITS = {
    "India": {"limit": 2000.0, "currency": "INR", "symbol": "₹"},
    "US": {"limit": 75.0, "currency": "USD", "symbol": "$"},
}

POLICY_METADATA_MAP = {
    "travel_policy_india.txt": {"policy_type": "travel", "country": "India"},
    "travel_policy_us.txt": {"policy_type": "travel", "country": "US"},
    "airport_policy.txt": {"policy_type": "airport", "country": "All"},
    "employee_eligibility.txt": {"policy_type": "eligibility", "country": "All"},
    "expense_policy.txt": {"policy_type": "expense", "country": "All"},
    "cancellation_policy.txt": {"policy_type": "cancellation", "country": "All"},
    "approval_policy.txt": {"policy_type": "approval", "country": "All"},
}
