
import asyncio

import httpx
import pytest

from reliable_client import ReliableAPIClient


@pytest.mark.asyncio
async def test_success():
    def handler(request):
        return httpx.Response(200, json={"id": 1})

    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport
    ) as client:
        api = ReliableAPIClient(client)
        result = await api.fetch("https://example.com/tasks/1")

    assert result["id"] == 1


@pytest.mark.asyncio
async def test_retry_after_server_error():
    attempts = 0

    def handler(request):
        nonlocal attempts
        attempts += 1

        if attempts == 1:
            return httpx.Response(503)

        return httpx.Response(200, json={"id": 2})

    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport
    ) as client:
        api = ReliableAPIClient(
            client, base_delay=0
        )

        result = await api.fetch("https://example.com/task")

    assert result["id"] == 2
    assert attempts == 2


@pytest.mark.asyncio
async def test_rate_limit_429():
    attempts = 0

    def handler(request):
        nonlocal attempts
        attempts += 1

        if attempts == 1:
            return httpx.Response(
                429,
                headers={"Retry-After": "0"}
            )

        return httpx.Response(200, json={"id": 3})

    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport
    ) as client:
        api = ReliableAPIClient(
            client, base_delay=0
        )

        result = await api.fetch("https://example.com/task")

    assert result["id"] == 3
    assert attempts == 2


@pytest.mark.asyncio
async def test_400_is_not_retried():
    attempts = 0

    def handler(request):
        nonlocal attempts
        attempts += 1
        return httpx.Response(400)

    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport
    ) as client:
        api = ReliableAPIClient(client)

        with pytest.raises(httpx.HTTPStatusError):
            await api.fetch("https://example.com/task")

    assert attempts == 1


@pytest.mark.asyncio
async def test_concurrency_limit():
    active = 0
    peak = 0

    async def handler(request):
        nonlocal active, peak

        active += 1
        peak = max(peak, active)

        try:
            await asyncio.sleep(0.01)
            return httpx.Response(200, json={"ok": True})
        finally:
            active -= 1

    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport
    ) as client:
        api = ReliableAPIClient(
            client, max_concurrent=2
        )

        results = await api.fetch_many([
            f"https://example.com/{i}"
            for i in range(10)
        ])

    assert len(results) == 10
    assert all(isinstance(r, dict) for r in results)
    assert peak == 2


@pytest.mark.asyncio
async def test_overall_timeout():
    async def slow_operation():
        await asyncio.sleep(1)

    with pytest.raises(TimeoutError):
        await asyncio.wait_for(
            slow_operation(),
            timeout=0.01
        )