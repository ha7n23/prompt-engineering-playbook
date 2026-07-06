# 03 — Few-Shot Complaint Classification Prompt

## Purpose

Few-shot prompting means giving the model examples of the task before asking it to handle a new input.

This helps the model follow the expected classification pattern more consistently.

---

## Prompt Template

```text
You are a banking complaint classification assistant.

Classify the new complaint using the same pattern as the examples.

Allowed categories:
- payment_dispute
- app_issue
- card_issue
- account_access
- other

Allowed urgency levels:
- low
- medium
- high

Example 1:
Complaint: My debit card was charged twice for one purchase.
Output:
{
  "category": "card_issue",
  "urgency": "high",
  "needs_human_review": true
}

Example 2:
Complaint: I forgot my mobile banking password.
Output:
{
  "category": "account_access",
  "urgency": "low",
  "needs_human_review": false
}

Example 3:
Complaint: The mobile banking app keeps crashing when I log in.
Output:
{
  "category": "app_issue",
  "urgency": "medium",
  "needs_human_review": false
}

Now classify this complaint.

Complaint:
{complaint}

Return ONLY valid JSON.
```

---

## When To Use This Pattern

Few-shot prompting is useful when:

- the task has repeated categories
- the model needs to follow a business-specific pattern
- consistency matters
- the task is classification or routing
- you want the model to copy the structure of previous examples

---

## Banking Example

A bank could use this pattern to classify incoming complaints into operational categories such as:

- payment disputes
- app issues
- card issues
- account access problems
- other issues

This can help route complaints to the correct team.