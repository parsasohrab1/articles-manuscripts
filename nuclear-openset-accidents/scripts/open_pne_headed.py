"""Headed PNE Editorial Manager login (pnucene); screenshot at password wall; optional hold."""
import os
import sys
import time

from playwright.sync_api import sync_playwright

PORTAL = "https://www.editorialmanager.com/pnucene/Default.aspx?pg=login.asp"
SHOT = os.environ.get(
    "PNE_SHOT",
    "/cursor/stores/bc-e09a7ff0-2ccf-452f-8813-dc21cad06c08/media/pne-em-login-dec21.png",
)


def dismiss_cookies(page):
    for sel in (
        "#onetrust-accept-btn-handler",
        "button:has-text('Accept all cookies')",
        "button:has-text('Accept All Cookies')",
    ):
        try:
            page.locator(sel).click(timeout=3000, force=True)
            time.sleep(0.5)
            return
        except Exception:
            continue
    page.evaluate(
        """() => {
          const el = document.getElementById('onetrust-consent-sdk');
          if (el) el.remove();
        }"""
    )


def main():
    os.makedirs(os.path.dirname(SHOT), exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel="chrome",
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
        )
        page = browser.new_page(viewport={"width": 1400, "height": 900})
        page.goto(PORTAL, wait_until="domcontentloaded", timeout=120000)
        page.wait_for_timeout(4000)
        dismiss_cookies(page)
        page.wait_for_timeout(500)
        iframe = page.frame_locator("iframe").first
        iframe.locator("details#traditionalLoginCollapsible").evaluate(
            "el => { el.open = true; }"
        )
        page.wait_for_timeout(800)
        pwd = iframe.locator("#passwordTextbox")
        body = page.inner_text("body")
        if "Progress in Nuclear Energy" not in body:
            raise RuntimeError("journal name not visible on page")
        page.screenshot(path=SHOT, full_page=True)
        print("screenshot", SHOT, flush=True)
        print("final_url", page.url, flush=True)
        print("password_visible", pwd.is_visible(), flush=True)
        print("password_value", repr(pwd.input_value()), flush=True)
        if "--hold" in sys.argv:
            print("Holding headed browser open.", flush=True)
            while True:
                time.sleep(3600)
        else:
            browser.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())