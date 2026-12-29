from playwright.sync_api import Page, expect

def test_drag_drop_slider(page: Page):

    # Step 1: Open Selenium Playground
    page.goto("https://www.testmuai.com/selenium-playground/")

    # Step 2: Open Drag & Drop Sliders
    page.get_by_text(
        "Drag & Drop Sliders",
        exact=True
    ).click()

    # Step 3: Select slider with default value 15
    slider = page.locator("input[type='range']").nth(1)

    # Step 4: Get slider dimensions
    slider_box = slider.bounding_box()
    assert slider_box is not None

    # Step 5: Read minimum and maximum values
    minimum = int(slider.get_attribute("min"))
    maximum = int(slider.get_attribute("max"))

    # Step 6: Calculate position for value 95
    target_value = 95

    target_x = (
        slider_box["x"]
        + slider_box["width"]
        * (target_value - minimum)
        / (maximum - minimum)
    )

    center_y = slider_box["y"] + slider_box["height"] / 2

    # Step 7: Drag slider to target position
    page.mouse.move(target_x, center_y)
    page.mouse.down()
    page.mouse.move(target_x, center_y, steps=20)
    page.mouse.up()

    # Step 8: Adjust using keyboard if necessary
    current_value = int(slider.input_value())

    while current_value != target_value:
        if current_value < target_value:
            slider.press("ArrowRight")
        else:
            slider.press("ArrowLeft")

        current_value = int(slider.input_value())

    # Step 9: Verify value
    expect(slider).to_have_value("95")

    page.screenshot(
        path="../screenshots/drag_drop_slider.png",
        full_page=True
    )

    print("SCENARIO 2 PASSED!")