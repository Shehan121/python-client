#!/usr/bin/env python

# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from typing import TYPE_CHECKING

from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.extensions.flutter_integration.flutter_finder import FlutterFinder

if TYPE_CHECKING:
    from appium.webdriver.extensions.flutter_integration.flutter_commands import FlutterCommand
    from appium.webdriver.webdriver import WebDriver


def test_flutter_finders(driver: 'WebDriver', flutter_command: 'FlutterCommand') -> None:
    """Smoke test of every Flutter finder strategy in one session. Unit tests cover the requests they send."""
    # by key
    user_name_field = driver.find_element(*FlutterFinder.by_key('username_text_field').as_args())
    assert user_name_field.text == 'admin'
    user_name_field.clear()
    user_name_field.send_keys('admin123')
    assert user_name_field.text == 'admin123'
    # the app only accepts the original user name
    user_name_field.clear()
    user_name_field.send_keys('admin')
    assert user_name_field.text == 'admin'

    # by type, also from a parent element
    login_button = driver.find_element(AppiumBy.FLUTTER_INTEGRATION_TYPE, 'ElevatedButton')
    assert login_button.find_element(AppiumBy.FLUTTER_INTEGRATION_TYPE, 'Text').text == 'Login'

    # by text
    login_button = driver.find_element(*FlutterFinder.by_text('Login').as_args())
    assert login_button.text == 'Login'
    login_button.click()
    assert len(driver.find_elements(AppiumBy.FLUTTER_INTEGRATION_TEXT, 'Slider')) == 1

    # by text containing
    vertical_swipe_label = driver.find_element(AppiumBy.FLUTTER_INTEGRATION_TEXT_CONTAINING, 'Vertical')
    assert vertical_swipe_label.text == 'Vertical Swiping'

    # by semantics label
    flutter_command.scroll_till_visible(FlutterFinder.by_text('Lazy Loading')).click()
    message_field = driver.find_element(AppiumBy.FLUTTER_INTEGRATION_SEMANTICS_LABEL, 'message_field')
    assert message_field.text == 'Hello world'
