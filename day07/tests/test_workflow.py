import json

from support_workflow.workflow import SupportWorkflow
from support_workflow.reporter import save_workflow_report


class FakeAnalysis:
    def __init__(
        self,
        category="billing",
        priority="high",
        sentiment="negative",
        summary="Customer reports a billing issue.",
    ):
        self.category = category
        self.priority = priority
        self.sentiment = sentiment
        self.summary = summary

    def model_dump(self):
        return {
            "category": self.category,
            "priority": self.priority,
            "sentiment": self.sentiment,
            "summary": self.summary,
        }


class FakeAnalyzer:
    def analyze(self, message):
        return FakeAnalysis()


class FailingAnalyzer:
    def analyze(self, message):
        raise RuntimeError("Simulated AI failure")


def test_successful_workflow():
    workflow = SupportWorkflow(FakeAnalyzer())

    result = workflow.process("I was charged twice.")

    assert result.status == "completed"
    assert result.error is None

    assert result.analysis["category"] == "billing"

    assert result.routing.department == "Billing Team"
    assert result.routing.queue == "urgent"
    assert result.routing.requires_escalation is True


def test_failed_workflow():
    workflow = SupportWorkflow(FailingAnalyzer())

    result = workflow.process("My payment failed.")

    assert result.status == "failed"
    assert result.error == "Simulated AI failure"
    assert result.routing is None


def test_empty_message():
    workflow = SupportWorkflow(FakeAnalyzer())

    result = workflow.process("")

    assert result.status == "failed"
    assert result.error == "Customer message cannot be empty"


def test_batch_processing():
    workflow = SupportWorkflow(FakeAnalyzer())

    messages = [
        "My payment failed.",
        "I was charged twice.",
        "",
    ]

    results = workflow.process_batch(messages)

    assert len(results) == 3

    assert results[0].status == "completed"
    assert results[1].status == "completed"
    assert results[2].status == "failed"


def test_json_reporting(tmp_path):
    workflow = SupportWorkflow(FakeAnalyzer())

    results = workflow.process_batch([
        "My payment failed.",
        "",
    ])

    output = tmp_path / "reports" / "workflow.json"

    save_workflow_report(results, str(output))

    assert output.exists()

    with output.open("r", encoding="utf-8") as file:
        report = json.load(file)

    assert report["total"] == 2
    assert report["completed"] == 1
    assert report["failed"] == 1

    assert len(report["results"]) == 2

    assert (
        report["results"][0]["routing"]["department"]
        == "Billing Team"
    )
