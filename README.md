# Crawl4AI + Scrapeless — Undetected Fingerprint Browser

**Run [Crawl4AI](https://github.com/unclecode/crawl4ai) against an anti-detection cloud browser instead of local Chromium: real Chromium, a consistent per-session fingerprint, residential egress in 195+ countries, and built-in challenge handling — over Crawl4AI's native CDP mode.**

Crawl4AI already speaks Chrome DevTools Protocol. Set `browser_mode="cdp"` and point `cdp_url` at Scrapeless, and every `arun()` crawl runs server-side on a clean IP with no `webdriver` tell — no extra installs, no stealth patches to maintain.

[![Docs](https://img.shields.io/badge/docs-scrapeless.com-2FE0CE)](https://docs.scrapeless.com/en/scraping-browser/integrations/craw4ai/)
[![Free plan](https://img.shields.io/badge/free%20plan-app.scrapeless.com-34DDB8)](https://app.scrapeless.com)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

---

## 30 seconds: what and why

| | Local Chromium for Crawl4AI | Scrapeless cloud browser |
|---|---|---|
| Browser engine | real, but patched by you | self-developed Chromium |
| Fingerprint | you maintain the patches | consistent, per-session, no `webdriver` tell |
| Exit IP | your own | residential in 195+ countries |
| Cloudflare challenge | stalls on datacenter IPs | clears with bundled residential egress |
| Your crawler code | works | works, unchanged — just set `cdp_url` |

No additional installation beyond Crawl4AI — the integration reuses its native Playwright/CDP support.

---

## Prerequisites

- Python with `asyncio`
- Crawl4AI installed
- A Scrapeless API token — free at [app.scrapeless.com](https://app.scrapeless.com)

---

## Quickstart

```bash
pip install -r requirements.txt        # crawl4ai + python-dotenv
cp .env.example .env                    # then add your token
python examples/quickstart.py
```

`.env`:

```
SCRAPELESS_TOKEN=your_token_here
```

The whole integration is the `cdp_url` you hand to `BrowserConfig`:

```python
from urllib.parse import urlencode
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig

params = {
    "token": "your token",
    "sessionName": "Scrapeless browser",
    "sessionTTL": 1000,
}
cdp_url = f"wss://browser.scrapeless.com/api/v2/browser?{urlencode(params)}"

crawler = AsyncWebCrawler(
    config=BrowserConfig(headless=False, browser_mode="cdp", cdp_url=cdp_url)
)
```

---

## Connection parameters

Everything is a query parameter on `wss://browser.scrapeless.com/api/v2/browser`:

| Parameter | Meaning |
|---|---|
| `token` | your Scrapeless API token (required) |
| `sessionName` | a label for the session |
| `sessionTTL` | session time-to-live in **milliseconds** |
| `proxyCountry` | ISO country code or `ANY` (195+ countries) |
| `fingerprint` | URL-encoded JSON fingerprint object |
| `profileId` | reuse a persistent profile across runs |

On the Crawl4AI side, always set `browser_mode="cdp"` so it connects out instead of launching a local browser.

---

## Examples

Runnable scripts in [`examples/`](examples/), one per capability from the integration guide:

| File | What it shows |
|---|---|
| [`quickstart.py`](examples/quickstart.py) | connect Crawl4AI over CDP and crawl a page |
| [`proxy_rotation.py`](examples/proxy_rotation.py) | route egress through a residential proxy (`proxyCountry`) |
| [`custom_fingerprint.py`](examples/custom_fingerprint.py) | send a consistent, custom browser fingerprint |
| [`profile_reuse.py`](examples/profile_reuse.py) | reuse a persistent profile (`profileId`) across sessions |

```bash
python examples/proxy_rotation.py
```

---

## FAQ

**Do I install anything extra?**
No. The integration uses Crawl4AI's built-in CDP support — you only set `browser_mode="cdp"` and `cdp_url`.

**Is `sessionTTL` seconds or milliseconds?**
Milliseconds, in this Crawl4AI integration.

**Does it clear Cloudflare / CAPTCHAs?**
It handles common challenge types (Cloudflare interstitial, Turnstile, reCAPTCHA v2) as part of rendering, on a clean residential IP.

**Where are the full docs?**
[docs.scrapeless.com/en/scraping-browser/integrations/craw4ai](https://docs.scrapeless.com/en/scraping-browser/integrations/craw4ai/)

---

## License

MIT — see [LICENSE](LICENSE). Examples call the Scrapeless Scraping Browser, which requires a free API key from [app.scrapeless.com](https://app.scrapeless.com).
