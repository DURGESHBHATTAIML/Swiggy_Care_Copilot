# Part E: Agent Evaluation Report

## Agent design

The system uses rule-based tool routing.
It connects the ticket classifier, refund-risk
model and policy retriever.
Memory is stored within the active session.

## Demonstration results

### User: My food delivery is very late

```json
{
  "tool": "ticket_classifier",
  "category": "late_delivery"
}
```

### User: What is the policy for missing food?

```json
{
  "tool": "policy_retriever",
  "answer": "Question: What is the policy for missing food?\n\nRelevant policy: P03 - Missing or Wrong Items\n\nPolicy passage:\nA missing or incorrect item must be reported within 2 hours of delivery. Care will either refund the value of the affected item or arrange a replacement delivery, whichever the customer prefers.\n\nSource: data/raw/policies.md\nStarting line: 9\nSimilarity score: 0.2228"
}
```

### User: I received the wrong item

```json
{
  "tool": "ticket_classifier",
  "category": "wrong_or_missing_item"
}
```

## Conversation memory

Number of remembered interactions: 3

## Limitations

This is a deterministic, rule-based agent, not a generative language model.
Memory is temporary and does not persist after the program exits.
Refund predictions use the saved model and must not be treated as verified refund eligibility.