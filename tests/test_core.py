from src.agent import TravelAssistantAgent
from src.tools import check_employee_eligibility, validate_trip, calculate_reimbursement
from app.app import app


def test_eligibility():
    assert check_employee_eligibility("EMP001")["status"] == "Eligible"
    assert check_employee_eligibility("EMP002")["status"] == "Not Eligible"
    assert check_employee_eligibility("EMP999")["found"] is False


def test_reimbursement():
    res = calculate_reimbursement(2500, 2000)
    assert res["reimbursable_amount"] == 2000.0
    assert res["amount_requiring_review"] == 500.0


def test_trip_validation():
    assert validate_trip("EMP001", "airport", 1500)["status"] == "Approved"
    assert validate_trip("EMP001", "airport", 2500)["status"] == "Needs Approval"
    assert validate_trip("EMP003", "airport", 50)["status"] == "Approved"
    assert validate_trip("EMP003", "airport", 100)["status"] == "Needs Approval"


def test_memory_and_hallucination():
    agent = TravelAssistantAgent()
    agent.ask("Can I take an airport trip?", employee_id="EMP001")
    res = agent.ask("What if it costs ₹2,500?", employee_id="EMP001")
    assert "Needs Approval" in res["answer"]
    hall = agent.ask("Does the company reimburse hotel bookings?", employee_id="EMP001")
    assert "could not find" in hall["answer"].lower()


def test_flask_routes():
    client = app.test_client()
    assert client.get("/health").status_code == 200
    assert client.post("/ask", json={"question": ""}).status_code == 400
    r = client.post("/ask", json={"employee_id": "EMP001", "question": "What is the standard travel limit in India?"})
    assert r.status_code == 200
    assert "2,000" in r.get_json()["answer"]
