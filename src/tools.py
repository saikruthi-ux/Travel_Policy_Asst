from typing import Dict
import pandas as pd
from src.config import EMPLOYEES_CSV, POLICY_LIMITS


def _read_employee_table() -> pd.DataFrame:
    return pd.read_csv(EMPLOYEES_CSV)


def check_employee_eligibility(employee_id: str) -> Dict:
    """Look up an employee record and return corporate travel eligibility."""
    if not employee_id or not str(employee_id).strip():
        return {"found": False, "status": "Error", "reason": "Employee ID is required."}
    emp_key = str(employee_id).strip().upper()
    df = _read_employee_table()
    rows = df[df["employee_id"].str.upper() == emp_key]
    if rows.empty:
        return {
            "found": False,
            "employee_id": emp_key,
            "status": "Unknown",
            "reason": f"Employee ID '{emp_key}' was not found in the directory.",
        }
    rec = rows.iloc[0]
    return {
        "found": True,
        "employee_id": rec["employee_id"],
        "name": rec["name"],
        "country": rec["country"],
        "employee_type": rec["employee_type"],
        "department": rec["department"],
        "status": rec["eligibility_status"],
    }


def calculate_reimbursement(trip_amount: float, policy_limit: float) -> Dict:
    """Split a trip fare into reimbursable amount and excess requiring review."""
    try:
        fare = float(trip_amount)
        cap = float(policy_limit)
    except (TypeError, ValueError):
        return {"error": "Invalid numeric value for trip amount or policy limit."}
    if fare < 0 or cap < 0:
        return {"error": "Amounts cannot be negative."}

    reimbursable = min(fare, cap)
    excess = max(0.0, fare - cap)
    return {
        "trip_amount": round(fare, 2),
        "policy_limit": round(cap, 2),
        "reimbursable_amount": round(reimbursable, 2),
        "amount_requiring_review": round(excess, 2),
    }


def validate_trip(employee_id: str, trip_type: str, amount: float, time: str = "14:00") -> Dict:
    """Validate eligibility, country limit, and late-night policy for a trip."""
    emp = check_employee_eligibility(employee_id)
    if not emp.get("found"):
        return {
            "status": "Invalid Employee",
            "reason": emp.get("reason", "Unknown employee ID."),
            "source": "employee_eligibility.txt",
        }
    if emp["status"] != "Eligible":
        return {
            "status": emp["status"],
            "employee": emp,
            "reason": f"{emp['employee_id']} ({emp['employee_type']}) has status '{emp['status']}'.",
            "source": "employee_eligibility.txt",
        }

    try:
        fare = float(amount)
    except (TypeError, ValueError):
        return {"status": "Error", "reason": "Trip amount must be a valid number.", "source": "approval_policy.txt"}
    if fare < 0:
        return {"status": "Error", "reason": "Trip amount cannot be negative.", "source": "approval_policy.txt"}

    country = emp["country"]
    cfg = POLICY_LIMITS.get(country, POLICY_LIMITS["India"])
    cap = cfg["limit"]
    currency = cfg["currency"]
    breakdown = calculate_reimbursement(fare, cap)

    hour = 14
    try:
        hour = int(str(time).split(":")[0])
    except (ValueError, IndexError):
        pass
    late_night = hour >= 22 or hour < 6

    source = "travel_policy_india.txt" if country == "India" else "travel_policy_us.txt"
    if str(trip_type).lower() == "airport":
        source = f"airport_policy.txt, {source}"

    if fare > cap:
        reason = f"The trip exceeds the standard {country} policy limit of {currency} {cap:,.0f}."
        if late_night:
            reason += " Late-night rides also require safety sharing and manager sign-off."
        return {
            "status": "Needs Approval",
            "employee": emp,
            "trip_type": trip_type,
            "late_night": late_night,
            "reimbursement": breakdown,
            "currency": currency,
            "reason": reason,
            "source": source,
        }
    return {
        "status": "Approved",
        "employee": emp,
        "trip_type": trip_type,
        "late_night": late_night,
        "reimbursement": breakdown,
        "currency": currency,
        "reason": f"Trip is within the standard {country} policy limit of {currency} {cap:,.0f}.",
        "source": source,
    }
