import os
import time
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright
from ai_optimizer import optimize_headline

load_dotenv()

EMAIL = os.getenv("NAUKRI_EMAIL")
PASSWORD = os.getenv("NAUKRI_PASSWORD")

def update_naukri():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        print("Opening Naukri login page...")
        page.goto("https://www.naukri.com/nlogin/login")

        page.fill('input[type="text"]', EMAIL)
        page.fill('input[type="password"]', PASSWORD)
        page.click('button[type="submit"]')

        page.wait_for_timeout(5000)

        print("Navigating to profile...")
        page.goto("https://www.naukri.com/mnjuser/profile")
        page.wait_for_timeout(5000)

        print("Editing resume headline...")
        page.click("text=Resume headline")
        page.wait_for_timeout(2000)

        current_headline = page.locator("textarea").input_value()
        print("Current headline:", current_headline)

        new_headline = optimize_headline(current_headline)
        print("New headline:", new_headline)

        page.fill("textarea", new_headline)
        page.click("text=Save")

        print("Profile updated successfully!")

        time.sleep(5)
        browser.close()

if __name__ == "__main__":
    update_naukri()
