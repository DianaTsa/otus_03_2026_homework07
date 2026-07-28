from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput


def swipe(driver, start_x, start_y, end_x, end_y):
    finger = PointerInput("touch", "finger")
    actions = ActionBuilder(driver, mouse=finger)

    actions.pointer_action.move_to_location(start_x, start_y)
    actions.pointer_action.pointer_down()
    actions.pointer_action.pause(0.2)
    actions.pointer_action.move_to_location(end_x, end_y)
    actions.pointer_action.pointer_up()

    actions.perform()


def swipe_down_list(driver):
    size = driver.get_window_size()

    start_x = size["width"] // 2
    start_y = int(size["height"] * 0.80)
    end_x = size["width"] // 2
    end_y = int(size["height"] * 0.30)

    swipe(driver, start_x, start_y, end_x, end_y)


def open_apps_list(driver):
    element = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Package Names")
    element.click()


def get_visible_app_names(driver):
    elements = driver.find_elements(AppiumBy.ID, "com.csdroid.pkg:id/tv_title")
    return [element.text.strip() for element in elements if element.text.strip()]


def find_calendar(driver):
    elements = driver.find_elements(AppiumBy.ID, "com.csdroid.pkg:id/tv_title")

    for element in elements:
        if element.text.strip() in ["Календарь", "Calendar"] and element.is_displayed():
            return element

    return None


def test_find_calendar(driver):
    open_apps_list(driver)

    previous_app_names = get_visible_app_names(driver)

    while True:
        element = find_calendar(driver)

        if element is not None:
            element.click()
            return

        swipe_down_list(driver)

        current_app_names = get_visible_app_names(driver)

        if current_app_names == previous_app_names:
            raise AssertionError(
                f'Достигнут конец списка приложений, но "Calendar" не найден. '

            )

        previous_app_names = current_app_names