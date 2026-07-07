"""Route the crawl through Scrapeless residential egress via `proxyCountry`.

    python examples/proxy_rotation.py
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
        "sessionName": "Proxy Demo",
        "proxyCountry": "ANY",  # or an ISO code like "US", "DE", "JP"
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
            url="https://www.scrapeless.com/en",
            config=CrawlerRunConfig(wait_for="css:.content", scan_full_page=True),
        )
        print(f"Status Code: {result.status_code}")
        print(f"Title: {result.metadata['title']}")


if __name__ == "__main__":
    asyncio.run(main())
