
import asyncio

import httpx
import pytest

from async_client import fetch_task


@pytest.mark.asyncio
async def test_fetch_task():
    def handler(request):
        return httpx.Response(
            200,
            json={"id": 1, "completed": True}
        )

    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport
    ) as client:
        result = await fetch_task(client, 1)

    assert result["id"] == 1
    assert result["completed"] is True


@pytest.mark.asyncio
async def test_http_error():
    def handler(request):
        return httpx.Response(404)

    transport = httpx.MockTransport(handler)

    async with httpx.AsyncClient(
        transport=transport
    ) as client:
        with pytest.raises(httpx.HTTPStatusError):
            await fetch_task(client, 999999)


@pytest.mark.asyncio
async def test_concurrent_execution():
    async def task():
        await asyncio.sleep(0.05)
        return 1

    results = await asyncio.gather(
        task(), task(), task()
    )

    assert results == [1, 1, 1]

