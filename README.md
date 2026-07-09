# Camoufox + Scrapeless — Engine-Level Stealth, Cloud-Scale Egress

**Spoof fingerprints at the engine level with [Camoufox](https://github.com/daijro/camoufox) — the Firefox-based anti-detect browser — then send hard targets to the [Scrapeless](https://www.scrapeless.com/en/product/scraping-browser) cloud browser with the same Playwright API.**

Camoufox patches Firefox's Gecko engine so fingerprint values are native, not injected — nothing for a detector to read back. It's the strongest self-hosted fingerprint approach, but it's pre-production and brings no proxies of its own. This repo pairs it with a managed cloud browser that bundles residential egress and challenge handling.

[![Docs](https://img.shields.io/badge/docs-scrapeless.com-2FE0CE)](https://docs.scrapeless.com)
[![Free plan](https://img.shields.io/badge/free%20plan-app.scrapeless.com-34DDB8)](https://app.scrapeless.com)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

---

## 30 seconds: what and why

| | Camoufox (self-hosted) | Scrapeless cloud browser |
|---|---|---|
| Stealth | engine-level fingerprint spoofing (Firefox) | anti-detection Chromium |
| Status | Beta — pin versions, test per target | managed service |
| Exit IP | your own (geoip aligns to it) | residential in 195+ countries |
| Anti-bot challenge | your problem | cleared with bundled residential egress |
| Your code | Playwright (Python wrapper) | Playwright over CDP |

## Quickstart

```bash
pip install -r requirements.txt
python -m camoufox fetch

# Local engine-level fingerprint
python examples/camoufox_launch.py

# Hard targets on the cloud browser
export SCRAPELESS_API_KEY=sk_...   # free key at https://app.scrapeless.com
python examples/scrapeless_connect.py
```

## Examples

| File | What it shows |
|---|---|
| [`examples/camoufox_launch.py`](examples/camoufox_launch.py) | Camoufox spoofing a Windows platform (`navigator.platform` → `Win32`, `webdriver` → `False`) |
| [`examples/scrapeless_connect.py`](examples/scrapeless_connect.py) | same task on the Scrapeless cloud browser, residential egress |

## How it connects

Camoufox drives a patched Firefox through the Playwright Python API. The Scrapeless cloud browser is a Chromium CDP endpoint on `wss://browser.scrapeless.com/api/v2/browser` (`token`, `session_ttl`, `proxy_country`) reached with Playwright's `connect_over_cdp`. Local for fingerprint control you host; cloud for the targets that also weigh IP and issue challenges.

## License

MIT — see [LICENSE](LICENSE). The cloud examples call the Scrapeless Scraping Browser, which needs a free API key from [app.scrapeless.com](https://app.scrapeless.com).
