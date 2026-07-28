import pytest

from appium import webdriver
from appium.options.android import UiAutomator2Options


def get_options():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "emulator-5554"

    options.app_package = "com.google.android.apps.nexuslauncher"
    options.app_activity = "com.google.android.apps.nexuslauncher.NexusLauncherActivity"

    options.no_reset = True
    options.new_command_timeout = 300

    return options


@pytest.fixture
def driver():
    driver = webdriver.Remote("http://127.0.0.1:4723", options=get_options())

    yield driver

    try:
        driver.press_keycode(187)

        size = driver.get_window_size()

        start_x = size["width"] // 2
        start_y = int(size["height"] * 0.70)
        end_x = size["width"] // 2
        end_y = int(size["height"] * 0.20)

        driver.swipe(start_x, start_y, end_x, end_y, 700)

        driver.press_keycode(3)
    finally:
        driver.quit()