from playwright.sync_api import sync_playwright
from datetime import datetime

OUTPUT_FILE = "live_score.txt"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://www.cricbuzz.com/cricket-match/live-scores", wait_until="networkidle")

    # Wait for score cards to load
    page.wait_for_timeout(5000)

    # Extract visible text from the page
    score_text = ""

    try:
        cards = page.locator("div.cb-mtch-lst").all()

        if cards:
            for card in cards:
                text = card.inner_text().strip()
                score_text += text + "\n\n"
        else:
            score_text = page.locator("body").inner_text()
    except Exception as e:
        score_text = f"Unable to read live scores.\nError: {e}"

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(f"Live Scores ({datetime.now()})\n")
        f.write("=" * 60 + "\n\n")
        f.write(score_text)

    browser.close()

print(f"Live scores saved to {OUTPUT_FILE}")