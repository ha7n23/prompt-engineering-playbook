import json
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = ROOT_DIR / "examples"


def load_json_file(filename: str):
    with open(EXAMPLES_DIR / filename, "r", encoding="utf-8") as file:
        return json.load(file)


def test_banking_complaints_json_is_valid() -> None:
    complaints = load_json_file("banking_complaints.json")

    assert isinstance(complaints, list)
    assert len(complaints) > 0

    for item in complaints:
        assert "id" in item
        assert "complaint" in item
        assert "notes" in item


def test_expected_outputs_json_is_valid() -> None:
    outputs = load_json_file("expected_structured_outputs.json")

    assert isinstance(outputs, list)
    assert len(outputs) > 0

    required_fields = {
        "id",
        "summary",
        "category",
        "urgency",
        "needs_human_review",
        "recommended_action",
    }

    for item in outputs:
        assert required_fields.issubset(item.keys())


def test_complaint_ids_match_expected_output_ids() -> None:
    complaints = load_json_file("banking_complaints.json")
    outputs = load_json_file("expected_structured_outputs.json")

    complaint_ids = {item["id"] for item in complaints}
    output_ids = {item["id"] for item in outputs}

    assert complaint_ids == output_ids