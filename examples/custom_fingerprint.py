"""Send a consistent, custom browser fingerprint with the session.

The fingerprint is a JSON object, JSON-encoded then URL-encoded, and passed
as the `fingerprint` query parameter.

    python examples/custom_fingerprint.py
"""

import asyncio
import json
import os
from urllib.parse import quote, urlencode

from dotenv import load_dotenv
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig


def scrapeless_cdp_url() -> str:
    fingerprint = {
        "userAgent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "platform": "Windows",
        "screen": {"width": 1280, "height": 1024},
        "localization": {
            "languages": ["zh-HK", "en-US", "en"],
            "timezone": "Asia/Hong_Kong",
        },
    }
    encoded_fingerprint = quote(json.dumps(fingerprint))

    params = {
        "token": os.environ["SCRAPELESS_TOKEN"],
        "sessionTTL": 1000,
        "sessionName": "Fingerprint Demo",
        "fingerprint": encoded_fingerprint,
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


if __name__ == "__main__":
    asyncio.run(main())
