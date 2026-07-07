"""Reuse a persistent Scrapeless profile across runs via `profileId`.

A profile keeps cookies, local storage, and login state between sessions,
so you don't re-authenticate on every crawl.

    python examples/profile_reuse.py
"""

import asyncio
import os
from urllib.parse import urlencode

from dotenv import load_dotenv
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig


def scrapeless_cdp_url() -> str:
    params = {
        "token": os.environ["SCRAPELESS_TOKEN"],
        "sessionTTL": 1000,
        "sessionName": "Profile Demo",
        "profileId": os.environ.get("SCRAPELESS_PROFILE_ID", "your profileId"),
    }
    return f"wss://browser.scrapeless.com/api/v2/browser?{urlencode(params)}"


async def main() -> None:
    load_dotenv()
    async with AsyncWebCrawler(
        config=BrowserConfig(
            headless=False,
            browser_mode="cdp",
            cdp_url=scrapeless_cdp_url(),
        )
    ) as crawler:
        result = await crawler.arun(
            url="https://www.scrapeless.com",
            config=CrawlerRunConfig(wait_for="css:.content", scan_full_page=True),
        )
        print(f"Status Code: {result.status_code}")


if __name__ == "__main__":
    asyncio.run(main())
