import re
from typing import Dict
from src.rag import PolicyRAGPipeline
from src.tools import check_employee_eligibility, validate_trip
from src.memory import ChatMemory


class TravelAssistantAgent:
    """Coordinates RAG search, policy tools, and multi-turn memory."""

    def __init__(self):
        self.rag = PolicyRAGPipeline()
        self.memory = ChatMemory()

    def _parse_amount(self, text: str):
        # Remove employee IDs so their digits aren't mistaken for trip amounts
        cleaned = re.sub(r"\bEMP\d+\b", " ", text, flags=re.IGNORECASE)

        # Remove times such as 22:30
        cleaned = re.sub(r"\b\d{1,2}:\d{2}\b", " ", cleaned)

        match = re.search(
            r"(?:₹|\$|inr|usd)?\s*(-?[\d,]+(?:\.\d+)?)",
            cleaned,
            re.IGNORECASE
        )

        if not match:
            return None

        try:
            return float(match.group(1).replace(",", ""))
        except ValueError:
            return None

    def _parse_employee_id(self, text: str, fallback: str = "") -> str:
        match = re.search(r"\bEMP\d+\b", text, re.IGNORECASE)
        if match:
            return match.group(0).upper()
        return fallback.strip().upper() if fallback else ""

    def ask(self, question: str, employee_id: str = "") -> Dict:
        if not question or not question.strip():
            return {
                "answer": "Please enter a travel policy question or trip request.",
                "source": "N/A",
                "action": "validation_error",
                "tool_used": None,
            }

        
        q = question.strip()
        q_low = q.lower()

        # Handle simple greetings
        greetings = [
            "hi", "hello", "hey", "good morning",
            "good afternoon", "good evening", "good night"
        ]

        if q_low.strip("!.,? ") in greetings:
            answer = (
                "Hello! Welcome to the Corporate Travel & Policy Assistant. "
                "I can help you with company travel policies, employee eligibility, "
                "trip validation, approvals, and reimbursements. "
                "How can I help you today?"
            )

            self.memory.add("user", q)
            self.memory.add("assistant", answer, source="N/A")

            return {
                "answer": answer,
                "source": "N/A",
                "action": "greeting",
                "tool_used": None,
                "history": self.memory.get_history(),
            }

        emp_id = self._parse_employee_id(q, employee_id)
        prev_q = self.memory.last_user_message().lower()

        is_followup = any(
            p in q_low for p in ["what if it costs", "exceed it", "what about"]
        )

        # Reject unrelated questions, but allow genuine travel follow-ups.
        travel_keywords = [
            "travel", "policy", "trip", "ride", "airport",
            "employee", "eligible", "reimbursement", "reimburse",
            "expense", "fare", "booking", "business",
            "cancellation", "cancel", "receipt", "approval",
            "manager", "hotel", "flight", "airfare",
            "rental car", "train", "uber", "limit"
        ]

        previous_travel_context = any(
            keyword in prev_q for keyword in travel_keywords
        )

        if (
            not any(keyword in q_low for keyword in travel_keywords)
            and not (is_followup and previous_travel_context)
        ):
            return {
                "answer": (
                    "This question is outside the scope of the Corporate "
                    "Travel & Policy Assistant. I can only help with company "
                    "travel policies, employee eligibility, trip validation, "
                    "and travel reimbursements."
                ),
                "source": "N/A",
                "action": "out_of_scope",
                "tool_used": None,
                "history": self.memory.get_history(),
            }

        # Validate the employee before processing any policy question
        if emp_id:
            emp_check = check_employee_eligibility(emp_id)

            if not emp_check.get("found"):
                return {
                    "answer": emp_check["reason"],
                    "source": "employee_eligibility.txt",
                    "action": "validation_error",
                    "tool_used": "check_employee_eligibility",
                    "history": self.memory.get_history(),
                }

        trip_type = "airport" if ("airport" in q_low or (is_followup and "airport" in prev_q)) else "business"
        amount = self._parse_amount(q)

        invalid_amount = bool(
            re.search(r"(?:₹|\$|INR|USD)\s*[A-Za-z]+", q, re.IGNORECASE)
        )

        if invalid_amount:
            ans = "I couldn't understand the trip amount. Please provide a valid numerical amount."
            source, action, tool_used = "N/A", "validation_error", None

        elif "eligible" in q_low and amount is None:
            res = check_employee_eligibility(emp_id or "EMP001")
            if not res.get("found"):
                ans = res["reason"]
            else:
                ans = (
                    f"{res['employee_id']} ({res['name']}) — Status: {res['status']}, "
                    f"Country: {res['country']}, Type: {res['employee_type']}, Department: {res['department']}."
                )
            source, action, tool_used = "employee_eligibility.txt", "tool_eligibility", "check_employee_eligibility"

        elif amount is not None and (
            any(word in q_low for word in ["trip", "ride", "airport", "fare"])
            or is_followup
        ):
            target = emp_id or "EMP001"
            t_match = re.search(r"\b(\d{1,2}:\d{2})\b", q)
            trip_time = t_match.group(1) if t_match else ("22:30" if "late" in q_low else "14:00")
            val = validate_trip(target, trip_type, amount, trip_time)
            if val.get("reimbursement"):
                r = val["reimbursement"]
                cur = val["currency"]
                ans = (
                    f"Status: {val['status']}. {val['reason']} "
                    f"Reimbursable Amount: {cur} {r['reimbursable_amount']:,.0f}. "
                    f"Amount Requiring Review: {cur} {r['amount_requiring_review']:,.0f}."
                )
            else:
                ans = f"Status: {val['status']}. {val['reason']}"
            source, action, tool_used = val["source"], "tool_validate_trip", "validate_trip"

        elif "exceed it" in q_low:
            ans = "Trips exceeding the standard limit (INR 2,000 in India; USD 75 in the US) require manager approval and a valid business justification."
            source, action, tool_used = "approval_policy.txt", "memory_rag", None

        else:
            rag_res = self.rag.answer_question(q)
            ans, source, action, tool_used = rag_res["answer"], rag_res["source"], "rag", None

        self.memory.add("user", q)
        self.memory.add("assistant", ans, source=source)
        return {
            "answer": ans,
            "source": source,
            "action": action,
            "tool_used": tool_used,
            "history": self.memory.get_history(),
        }
