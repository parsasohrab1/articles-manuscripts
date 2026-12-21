"""Navigate to PNE Editorial Manager login; stop before password entry."""
from playwright.sync_api import sync_playwright

URL = "https://www.editorialmanager.com/prone/"
SHOT = "/opt/cursor/artifacts/pne-em-login-wall.png"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        page.goto(URL, wait_until="networkidle", timeout=120000)
        for text in ("Accept", "Accept All", "I Accept", "Agree"):
            try:
                page.get_by_role("button", name=text).click(timeout=3000)
            except Exception:
                pass
        for sel in (
            "text=Login",
            "text=Log In",
            "text=Submit a Manuscript",
            "a:has-text('Login')",
        ):
            try:
                page.locator(sel).first.click(timeout=5000)
                page.wait_for_load_state("networkidle", timeout=60000)
                break
            except Exception:
                continue
        page.screenshot(path=SHOT, full_page=True)
        pwd = page.locator("input[type='password']")
        print("final_url", page.url)
        print("password_visible", pwd.count() > 0 and pwd.first.is_visible())
        if pwd.count():
            print("password_value", repr(pwd.first.input_value()))
        browser.close()


if __name__ == "__main__":
    main()