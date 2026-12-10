
import asyncio
import json

import httpx
import pytest

from automation_tool.config import AutomationConfig
from automation_tool.reporter import save_json_report
from automation_tool.runner import run_automation


def test_default_config():
    config = AutomationConfig()
    config.validate()

    assert config.max_concurrent == 3
    assert config.max_attempts == 3
    assert config.timeout == 10.0


@pytest.mark.parametrize(
    "settings",
    [
        {"max_concurrent": 0},
        {"max_attempts": 0},
        {"timeout": 0},
        {"base_url": "invalid-url"},
    ],
)
def test_invalid_config(settings):
    config = AutomationConfig(**settings)

    with pytest.raises(ValueError):
        config.validate()


def test_json_report(tmp_path):
    result = {
        "total": 2,
        "successful": [{"task_id": 1}],
        "failed": [{"task_id": 2, "error": "HTTP 404"}],
        "success_count": 1,
        "failure_count": 1,
    }

    output = tmp_path / "reports" / "test.json"

    save_json_report(result, str(output))

    assert output.exists()

    saved = json.loads(output.read_text(encoding="utf-8"))

    assert saved == result


def test_runner_handles_partial_failure(monkeypatch):
    from automation_tool import runner

    async def fake_fetch_many(self, urls):
        request = httpx.Request("GET", urls[1])
        response = httpx.Response(404, request=request)

        return [
            {"id": 1, "completed": False},
            httpx.HTTPStatusError(
                "Not Found",
                request=request,
                response=response,
            ),
        ]

    monkeypatch.setattr(
        runner.ReliableAPIClient,
        "fetch_many",
        fake_fetch_many,
    )

    result = asyncio.run(
        run_automation(
            AutomationConfig(),
            task_ids=[1, 999999],
        )
    )

    assert result["total"] == 2
    assert result["success_count"] == 1
    assert result["failure_count"] == 1
    assert result["successful"][0]["task_id"] == 1
    assert result["failed"][0]["task_id"] == 999999


def test_runner_rejects_invalid_ids():
    with pytest.raises(ValueError, match="positive task IDs"):
        asyncio.run(
            run_automation(
                AutomationConfig(),
                task_ids=[0, -1],
            )
        )
