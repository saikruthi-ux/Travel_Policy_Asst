# Prompt Evaluation & Improvement (4 Cs Framework)

## Improvement 1: Hallucination Prevention
- **Initial Prompt:** "Answer employee travel policy questions."
- **Problem:** Model guessed hotel/flight limits when absent from policy files.
- **Improved Prompt (Context, Clarity, Constraints, Customization):** Added explicit constraints restricting answers strictly to retrieved policy documents and requiring a clear fallback message for uncovered items.
- **Result:** Hotel/flight/rental car queries now reliably state that the information is not found.

## Improvement 2: Structured Source Attribution
- **Initial Prompt:** "Give the answer to the user's question."
- **Problem:** Users could not verify which policy document backed the answer.
- **Improved Prompt:** Enforced source filename citation on every rule-based answer and JSON few-shot formatting for policy classification.
- **Result:** Every RAG and tool response includes exact source filenames.
