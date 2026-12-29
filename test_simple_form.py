from playwright.sync_api import Page

def test_simple_form(page: Page):

    page.goto("https://www.testmuai.com/selenium-playground/")

    page.get_by_text("Simple Form Demo", exact=True).click()

    message = "Welcome to TestMu AI"

    page.get_by_role(
        "textbox",
        name="Please enter your Message"
    ).fill(message)

    page.get_by_role(
        "button",
        name="Get Checked Value"
    ).click()

    page.wait_for_timeout(1000)

    # Print all paragraphs in the form
    paragraphs = page.locator("main p").all_text_contents()
    print("PARAGRAPH OUTPUT:", paragraphs)

    # Print the output element's HTML
    print("MESSAGE HTML:", page.locator("#message").evaluate(
        "(element) => element.outerHTML"
    ))


