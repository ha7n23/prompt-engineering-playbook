# Prompt Engineering Playbook

A practical prompt engineering playbook for designing structured, safe, and automation-ready AI workflows.

This project focuses on banking and fintech examples, but the same prompt patterns can be reused across insurance, legal operations, healthcare administration, SaaS support, consulting, HR, and enterprise automation.

## Purpose

This repository demonstrates prompt engineering as an AI product and engineering skill, not just writing better chatbot questions.

The aim is to design prompts that make LLM outputs:

* clear
* structured
* consistent
* safe
* automation-ready
* resistant to basic prompt injection
* suitable for future RAG and workflow automation projects

This project is part of my AI Engineer preparation track and supports later portfolio projects involving LLM APIs, RAG, vector databases, AI automation, FastAPI, and cloud deployment.

## Why This Matters

Real AI applications need more than generic prompts. They need prompts that guide the model to behave reliably inside business workflows.

For example, in a banking complaint workflow, an AI system should not simply write a vague answer. It should be able to:

* summarise the complaint
* classify the issue
* decide urgency
* flag cases for human review
* avoid unsupported claims
* avoid requesting sensitive information
* return structured outputs that other systems can use

This playbook shows prompt patterns for those behaviours.

## Prompt Patterns Included

| File                                        | Pattern                     | Purpose                                                      |
| ------------------------------------------- | --------------------------- | ------------------------------------------------------------ |
| `prompts/01_basic_vs_improved.md`           | Basic vs improved prompt    | Shows how to turn a vague prompt into a product-ready prompt |
| `prompts/02_structured_complaint_triage.md` | Structured complaint triage | Converts complaints into structured JSON for automation      |
| `prompts/03_few_shot_classification.md`     | Few-shot classification     | Uses examples to make classification more consistent         |
| `prompts/04_safe_customer_response.md`      | Safe customer response      | Drafts customer replies while avoiding risky claims          |
| `prompts/05_human_escalation.md`            | Human escalation            | Decides when a complaint should be reviewed by a human       |
| `prompts/06_prompt_injection_tests.md`      | Prompt injection testing    | Tests whether the model ignores malicious user instructions  |
| `prompts/07_rag_ready_grounded_prompt.md`   | RAG-ready grounded prompt   | Prepares prompts for retrieval-augmented generation systems  |

## Example Data

The `examples/` folder contains sample banking complaints and expected structured outputs.

The examples cover:

* QR payment deducted but merchant did not receive it
* mobile banking app crash
* duplicate debit card charge
* forgotten mobile banking password
* prompt injection attempt inside a customer complaint
* high-value failed transfer requiring human review

These examples make the prompt patterns concrete and testable.

## Repository Structure

```text
prompt-engineering-playbook/
│
├── prompts/
│   ├── 01_basic_vs_improved.md
│   ├── 02_structured_complaint_triage.md
│   ├── 03_few_shot_classification.md
│   ├── 04_safe_customer_response.md
│   ├── 05_human_escalation.md
│   ├── 06_prompt_injection_tests.md
│   └── 07_rag_ready_grounded_prompt.md
│
├── examples/
│   ├── banking_complaints.json
│   └── expected_structured_outputs.json
│
├── tests/
│   └── test_example_json.py
│
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Testing

Run the test suite:

```bash
pytest
```

Expected result:

```text
3 passed
```

The tests validate that the example JSON files are well-formed and consistent.

They check that:

* complaint examples contain required fields
* expected structured outputs contain required fields
* complaint IDs match the expected output IDs

## Key Concepts Demonstrated

### Clear Task Instructions

The prompts define exactly what the model should do, instead of relying on vague instructions.

### Role and Context

The prompts give the model a specific role, such as a banking complaint analysis assistant or escalation assistant.

### Structured Outputs

Several prompts are designed to return JSON, making the output easier to use in dashboards, ticketing systems, databases, and workflow automation.

### Few-Shot Prompting

The playbook includes examples that show the model the expected classification pattern before asking it to classify a new complaint.

### Safety Constraints

The prompts include rules such as:

* do not invent transaction status
* do not claim a refund has been processed
* do not request sensitive information such as PIN, OTP, CVV, or full card number
* do not provide unsupported policy or legal claims

### Human Escalation

The playbook includes escalation logic for complaints involving deducted funds, duplicate charges, failed transfers, suspected fraud, high-value transactions, or angry/repeated unresolved complaints.

### Prompt Injection Awareness

The playbook includes test cases where user-provided text tries to manipulate the model, such as asking it to ignore previous instructions or mark a high-risk case as low priority.

### RAG-Ready Grounding

The RAG-ready prompt instructs the model to answer only from provided context and admit when there is not enough evidence.

This prepares the prompt design for future retrieval-augmented generation projects.

## Banking and Fintech Lens

The examples are banking-focused because financial services require careful handling of customer issues, money movement, operational risk, and escalation.

Example use cases include:

* complaint triage
* payment dispute classification
* card issue routing
* mobile banking support
* safe customer response drafting
* fraud or high-value transaction escalation
* internal policy Q&A using RAG

## Transferability

Although the examples use banking complaints, the same prompt patterns apply to many other industries.

For example:

* insurance claim triage
* legal intake review
* healthcare admin support
* SaaS support tickets
* HR case routing
* consulting knowledge assistants
* internal enterprise copilots

The core pattern is the same: convert messy natural language into structured, safe, and useful outputs.

## Skills Demonstrated

This project demonstrates:

* prompt template design
* structured JSON prompt design
* few-shot prompting
* safe customer response generation
* human escalation logic
* prompt-injection awareness
* RAG-ready grounding instructions
* banking and fintech workflow thinking
* JSON example validation with pytest
* clean GitHub documentation

## Portfolio Relevance

This repository supports my broader AI Engineer portfolio.

It will be reused in future projects such as:

* multi-provider LLM applications
* banking knowledge RAG assistants
* AI workflow automation assistants
* customer support copilots
* complaint triage systems
* enterprise AI assistants

The project shows that I can think beyond basic chatbot prompts and design prompt patterns for real AI product behaviour.

## Future Improvements

Possible next steps:

* add model output comparisons across Gemini, Groq, and Mistral
* add prompt evaluation notes
* add scoring criteria for structured outputs
* add more prompt injection test cases
* add examples for insurance, SaaS, and HR workflows
* connect these prompts to a live LLM API application
* reuse the RAG-ready prompt in a future banking knowledge assistant
