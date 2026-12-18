import json

import pytest
from pydantic import ValidationError

from ai_automation.analyzer import CustomerMessageAnalyzer
from ai_automation.models import MessageAnalysis
from ai_automation.reporter import save_analysis


def test_valid_message_analysis():
    result = MessageAnalysis(
        category="billing",
        priority="high",
        sentiment="negative",
        summary="Customer reports a duplicate charge.",
    )

    assert result.category == "billing"
    assert result.priority == "high"


@pytest.mark.parametrize(
    "field,value",
    [
        ("category", "unknown"),
        ("priority", "urgent"),
        ("sentiment", "angry"),
    ],
)
def test_invalid_analysis_values(field, value):
    data = {
        "category": "billing",
        "priority": "medium",
        "sentiment": "neutral",
        "summary": "Customer reports a payment issue.",
    }

    data[field] = value

    with pytest.raises(ValidationError):
        MessageAnalysis(**data)


def test_empty_customer_message():
    class FakeLLM:
        def analyze_message(self, message):
            raise AssertionError("LLM should not be called")

    analyzer = CustomerMessageAnalyzer(FakeLLM())

    with pytest.raises(
        ValueError,
        match="Customer message cannot be empty",
    ):
        analyzer.analyze("")


def test_analyzer_with_mock_llm():
    class FakeLLM:
        def analyze_message(self, message):
            return MessageAnalysis(
                category="technical",
                priority="high",
                sentiment="negative",
                summary="Application crashes during upload.",
            )

    analyzer = CustomerMessageAnalyzer(FakeLLM())

    result = analyzer.analyze(
        "The application crashes when uploading files."
    )

    assert result.category == "technical"
    assert result.priority == "high"
    assert result.sentiment == "negative"


def test_json_report(tmp_path):
    result = MessageAnalysis(
        category="account",
        priority="medium",
        sentiment="negative",
        summary="Customer cannot access their account.",
    )

    output = tmp_path / "reports" / "analysis.json"

    save_analysis(result, str(output))

    assert output.exists()

    saved = json.loads(
        output.read_text(encoding="utf-8")
    )

    assert saved["category"] == "account"
    assert saved["priority"] == "medium"
    assert saved["sentiment"] == "negative"
