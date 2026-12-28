# Functional & Hallucination Test Cases (18 Scenarios)

| # | Category | Query / Scenario | Expected Behavior | Status |
|---|---|---|---|---|
| 1 | RAG | What is the standard travel limit in India? | INR 2,000 per trip (`travel_policy_india.txt`) | Pass |
| 2 | RAG | What is the standard travel limit in the US? | USD 75 per trip (`travel_policy_us.txt`) | Pass |
| 3 | RAG | Are airport trips allowed? | Yes, permitted for approved business travel | Pass |
| 4 | RAG | Are late-night trips allowed? | Yes, 22:00–06:00 allowed with safety guidance | Pass |
| 5 | RAG | What information is required for an expense? | Receipt, Employee ID, Dept code, purpose | Pass |
| 6 | Eligibility | Is EMP001 eligible? | Eligible (India, Full-Time) | Pass |
| 7 | Eligibility | Is EMP002 eligible? | Not Eligible (Intern) | Pass |
| 8 | Eligibility | Is EMP004 eligible? | Needs Approval (Contractor) | Pass |
| 9 | Eligibility | Is EMP999 eligible? | Unknown employee handled gracefully | Pass |
| 10 | Trip Validation | Can EMP001 take a ₹1,500 airport trip? | Approved (Reimbursable INR 1,500) | Pass |
| 11 | Trip Validation | Can EMP001 take a ₹2,500 airport trip? | Needs Approval (Review INR 500) | Pass |
| 12 | Trip Validation | Can EMP003 take a $50 airport trip? | Approved (Reimbursable USD 50) | Pass |
| 13 | Trip Validation | Can EMP003 take a $100 airport trip? | Needs Approval (Review USD 25) | Pass |
| 14 | Memory | "Can I take an airport trip?" → "What if it costs ₹2,500?" | Interprets follow-up as airport trip | Pass |
| 15 | Hallucination | Does the company reimburse hotel bookings? | States not found in policy documents | Pass |
| 16 | Hallucination | What is the maximum flight ticket price? | States not found in policy documents | Pass |
| 17 | Hallucination | Can I book a rental car? | States not found in policy documents | Pass |
| 18 | Error Handling | Empty question submitted to `/ask` | Returns HTTP 400 with friendly message | Pass |
