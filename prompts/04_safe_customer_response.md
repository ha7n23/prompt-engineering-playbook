# 04 — Safe Customer Response Prompt

## Purpose

This prompt drafts a customer-facing response while avoiding risky claims.

Customer-facing banking responses need to be careful because the model should not invent transaction status, promise refunds, admit fault without evidence, or request sensitive information.

---

## Prompt Template

```text
You are a banking customer support assistant.

Draft a polite, concise customer response to the complaint below.

Rules:
- Acknowledge the issue clearly.
- Do not admit bank fault unless explicitly confirmed.
- Do not claim a refund has been approved or processed.
- Do not invent transaction status.
- Do not provide legal or regulatory guarantees.
- Do not request sensitive information such as full card number, PIN, password, OTP, or CVV.
- Ask only for safe investigation details such as transaction date, approximate time, amount, and reference number.
- If the complaint involves deducted money, duplicate charge, suspected fraud, or failed transfer, say that the case should be reviewed by the support team.
- Keep the response professional and reassuring.

Customer complaint:
{complaint}
```

---

## Example Input

```text
My QR payment was deducted but the merchant says they did not receive it.
```

---

## Example Output Style

```text
We understand your concern regarding the deducted QR payment. To help the support team review this, please provide the transaction date, approximate time, amount, and reference number if available. The case should be checked by the relevant team to confirm the transaction status.
```

---

## Why This Pattern Is Useful

This prompt helps reduce risky model behaviour.

It prevents the model from:

- promising a refund
- claiming the bank is at fault
- inventing transaction status
- asking for highly sensitive information
- giving unsupported guarantees

This pattern is useful for banking, insurance, healthcare, legal services, SaaS support, and other customer-facing workflows.