from playwright.sync_api import Page, expect

def test_input_form(page: Page):

    # Step 1: Open Selenium Playground
    page.goto("https://www.testmuai.com/selenium-playground/")

    # Step 2: Open Input Form Submit
    page.get_by_text(
        "Input Form Submit",
        exact=True
    ).click()

    # Step 3: Click Submit without filling the form
    page.get_by_role(
        "button",
        name="Submit"
    ).click()

    # Step 4: Verify required field validation
    name = page.locator("#name")
    expect(name).to_be_focused()

    # Step 5: Fill the form
    name.fill("Prawin Krishnan")

    page.locator("#inputEmail4").fill("prawin@example.com")
    page.locator("#inputPassword4").fill("Test@12345")
    page.locator("#company").fill("Sona College of Technology")
    page.locator("[name='website']").fill("https://example.com")

    # Step 6: Select country
    page.locator("select").select_option(label="United States")

    # Step 7: Fill remaining fields
    page.get_by_placeholder("City").fill("Salem")
    page.locator("#inputAddress1").fill("123 Main Street")
    page.locator("#inputAddress2").fill("Apartment 5")
    page.locator("#inputState").fill("Tamil Nadu")
    page.locator("#inputZip").fill("636005")

    # Step 8: Submit form
    page.get_by_role(
        "button",
        name="Submit"
    ).click()

    # Step 9: Verify success message
    success_message = (
        "Thanks for contacting us, we will get back to you shortly."
    )

    expect(
        page.get_by_text(success_message, exact=True)
    ).to_be_visible()

    # Step 10: Take screenshot
    page.screenshot(
        path="../screenshots/input_form.png",
        full_page=True
    )

    print("SCENARIO 3 PASSED!")