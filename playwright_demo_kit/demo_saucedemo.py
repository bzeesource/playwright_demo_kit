from pathlib import Path
from playwright.sync_api import sync_playwright, expect

BASE_URL = "https://www.saucedemo.com/"
ARTIFACTS_DIR = Path("artifacts")
ARTIFACTS_DIR.mkdir(exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=600)
    context = browser.new_context(
        record_video_dir=ARTIFACTS_DIR,
        record_video_size={"width": 1280, "height": 720},
    )

    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()

    try:
        # 1. Negative test: locked-out user is blocked with a clear error
        page.goto(BASE_URL)
        page.get_by_placeholder("Username").fill("locked_out_user")
        page.get_by_placeholder("Password").fill("secret_sauce")
        page.get_by_role("button", name="Login").click()
        expect(page.locator("[data-test='error']")).to_contain_text("locked out")
        page.screenshot(path=ARTIFACTS_DIR / "01_locked_out_error.png")

        # 2. Happy path: standard user logs in, adds an item, and checks out
        page.get_by_placeholder("Username").fill("standard_user")
        page.get_by_placeholder("Password").fill("secret_sauce")
        page.get_by_role("button", name="Login").click()
        expect(page.locator("[data-test='title']")).to_have_text("Products")
        page.screenshot(path=ARTIFACTS_DIR / "02_products_page.png")

        page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
        page.locator(".shopping_cart_link").click()
        page.get_by_role("button", name="Checkout").click()
        page.screenshot(path=ARTIFACTS_DIR / "03_checkout_step_one.png")

        # 3. Form validation check: empty first name triggers validation error
        page.get_by_role("button", name="Continue").click()
        expect(page.locator("[data-test='error']")).to_contain_text("First Name is required")
        page.screenshot(path=ARTIFACTS_DIR / "04_checkout_validation_error.png")

        # Complete checkout info
        page.get_by_placeholder("First Name").fill("Alex")
        page.get_by_placeholder("Last Name").fill("Tester")
        page.get_by_placeholder("Zip/Postal Code").fill("8001")
        page.get_by_role("button", name="Continue").click()
        page.get_by_role("button", name="Finish").click()
        expect(page.get_by_text("Thank you for your order!")).to_be_visible()
        page.screenshot(path=ARTIFACTS_DIR / "05_order_complete.png", full_page=True)

        page.wait_for_timeout(2000)
    finally:
        context.tracing.stop(path=ARTIFACTS_DIR / "trace.zip")
        context.close()  # Finalizes and writes the .webm video file
        browser.close()

print("Demo completed successfully.")
