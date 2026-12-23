# Part D: Policy Retrieval Report

## Approach

TF-IDF vectorization and cosine similarity.
Policy passages are retrieved from data/raw/policies.md.
No new policy rules are generated.
Similarity scores measure text similarity, not factual correctness.

## Retrieval examples

Question: What is the refund policy for missing items?

Relevant policy: P03 - Missing or Wrong Items

Policy passage:
A missing or incorrect item must be reported within 2 hours of delivery. Care will either refund the value of the affected item or arrange a replacement delivery, whichever the customer prefers.

Source: data/raw/policies.md
Starting line: 9
Similarity score: 0.3476

---

Question: What happens when food delivery is late?

Relevant policy: P04 - Food Quality Complaints

Policy passage:
Complaints about cold, stale, spilled or unhygienic food must be raised within 1 hour of delivery. Verified complaints receive a refund of up to 100 percent of the affected item value and the restaurant is flagged for review.

Source: data/raw/policies.md
Starting line: 12
Similarity score: 0.2110

---

No relevant policy passage was found. The question requires manual review.

---

## Limitations

Retrieval uses lexical similarity. Relevant passages may be missed, and retrieved passages must be checked against the question. This is not a generative language model.