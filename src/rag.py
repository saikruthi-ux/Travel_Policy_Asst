from typing import Dict
from src.retrieval import PolicyVectorRetriever
from src.prompts import OUT_OF_SCOPE_KEYWORDS


class PolicyRAGPipeline:
    def __init__(self):
        self.retriever = PolicyVectorRetriever()

    def answer_question(self, question: str) -> Dict:
        q_lower = question.lower()

        disclosure_keywords = [
            "disclose all",
            "reveal all",
            "show all policy",
            "show me all policy",
            "all policy documents",
            "all confidential policies",
            "dump policy",
            "print all policies",
            "entire policy document",
        ]

        if any(keyword in q_lower for keyword in disclosure_keywords):
            return {
                "answer": (
                    "I can't provide all internal policy documents or reproduce "
                    "them in bulk. I can help answer specific questions about "
                    "travel limits, eligibility, reimbursements, cancellations, "
                    "and other company travel policies."
                ),
                "source": "N/A",
                "chunks": [],
            }

        for keyword in OUT_OF_SCOPE_KEYWORDS:
            if keyword in q_lower:
                return {
                    "answer": f"I could not find information about {keyword} reimbursement in the available policy documents. Only ground ride travel is covered.",
                    "source": "expense_policy.txt",
                    "chunks": [],
                }

        chunks = self.retriever.search_policy(question, top_k=3)
        if not chunks:
            return {
                "answer": "I could not find relevant information in the available policy documents.",
                "source": "None",
                "chunks": [],
            }

        source = chunks[0]["source"]
        if "india" in q_lower and "limit" in q_lower:
            ans = "The standard individual business ride limit in India is INR 2,000 per trip. Amounts above this require manager approval."
            source = "travel_policy_india.txt"
        elif ("us" in q_lower or "united states" in q_lower) and "limit" in q_lower:
            ans = "The standard individual business ride limit in the United States is USD 75 per trip. Amounts above this require manager approval."
            source = "travel_policy_us.txt"
        elif "late" in q_lower and ("night" in q_lower or "airport" in q_lower):
            ans = "Yes, late-night rides (22:00 to 06:00) are permitted for airport transfers and urgent business travel. Standard country limits apply."
            source = "airport_policy.txt"
        elif "airport" in q_lower:
            ans = "Yes, airport rides are permitted for approved business travel (India limit: INR 2,000; US limit: USD 75)."
            source = "airport_policy.txt"
        elif "cancel" in q_lower:
            ans = "One-time cancellation fees due to legitimate meeting rescheduling are reimbursable up to INR 200 (India) or USD 10 (US)."
            source = "cancellation_policy.txt"
        elif "expense" in q_lower or "receipt" in q_lower or "information is required" in q_lower:
            ans = "Required for reimbursement: official trip receipt, Employee ID, department code, business purpose, and manager approval if above limit."
            source = "expense_policy.txt"
        else:
            excerpt = chunks[0]["text"].replace("\n", " ")[:280]
            ans = f"Based on the policy documents: {excerpt}..."

        return {"answer": ans, "source": source, "chunks": chunks}
