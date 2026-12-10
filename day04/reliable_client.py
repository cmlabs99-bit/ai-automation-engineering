
import asyncio
import logging

import httpx


logger = logging.getLogger(__name__)

RETRYABLE_STATUS = {429, 500, 502, 503, 504}


class ReliableAPIClient:
    def __init__(
        self,
        client: httpx.AsyncClient,
        max_concurrent: int = 3,
        max_attempts: int = 3,
        base_delay: float = 0.5,
        max_delay: float = 10.0,
    ):
        if max_concurrent < 1 or max_attempts < 1:
            raise ValueError("Limits must be positive")

        self.client = client
        self.semaphore = asyncio.Semaphore(max_concurrent)
        self.max_attempts = max_attempts
        self.base_delay = base_delay
        self.max_delay = max_delay

    async def fetch(self, url: str) -> dict:
        for attempt in range(self.max_attempts):
            try:
                async with self.semaphore:
                    response = await self.client.get(url)

                if (
                    response.status_code in RETRYABLE_STATUS
                    and attempt < self.max_attempts - 1
                ):
                    delay = min(
                        self.base_delay * (2 ** attempt),
                        self.max_delay
                    )

                    if response.status_code == 429:
                        retry_after = response.headers.get(
                            "Retry-After"
                        )
                        if retry_after:
                            try:
                                delay = max(
                                    0.0, float(retry_after)
                                )
                            except ValueError:
                                logger.warning(
                                    "Unsupported Retry-After: %s",
                                    retry_after
                                )

                    logger.warning(
                        "HTTP %s; retrying in %.2fs",
                        response.status_code,
                        delay
                    )
                    await asyncio.sleep(delay)
                    continue

                response.raise_for_status()

                data = response.json()
                if not isinstance(data, dict):
                    raise ValueError("Expected a JSON object")

                return data

            except httpx.TransportError as error:
                if attempt == self.max_attempts - 1:
                    raise

                delay = min(
                    self.base_delay * (2 ** attempt),
                    self.max_delay
                )

                logger.warning(
                    "Network error: %s; retrying in %.2fs",
                    error, delay
                )
                await asyncio.sleep(delay)

        raise RuntimeError("Unexpected retry loop exit")

    async def fetch_many(
        self,
        urls: list[str],
    ) -> list:
        return await asyncio.gather(
            *(self.fetch(url) for url in urls),
            return_exceptions=True
        )
