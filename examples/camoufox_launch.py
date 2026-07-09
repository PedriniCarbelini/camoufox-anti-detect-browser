# Launch Camoufox with an engine-level Windows fingerprint and read it back.
#   pip install "camoufox[geoip]" && python -m camoufox fetch
#   python examples/camoufox_launch.py
from camoufox.sync_api import Camoufox

with Camoufox(headless=True, os="windows") as browser:
    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto("https://example.com")
    print("platform:", page.evaluate("navigator.platform"))
    print("ua:", page.evaluate("navigator.userAgent")[:75])
    print("webdriver:", page.evaluate("navigator.webdriver"))
