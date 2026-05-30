from behave import given, when, then
from pages.login_page import LoginPage


@given("I am on the login page")
def step_navigate_to_login(context):
    context.login_page = LoginPage(context.page)
    context.login_page.navigate()


@when('I enter username "{username}"')
def step_enter_username(context, username):
    context.login_page.enter_username(username)


@when('I enter password "{password}"')
def step_enter_password(context, password):
    context.login_page.enter_password(password)


@when("I click the login button")
def step_click_login(context):
    context.login_page.click_login()


@then("I should be redirected to the devices page")
def step_redirected_to_devices(context):
    assert context.login_page.is_on_devices_page()


@then('I should see an error message "{expected_message}"')
def step_see_error_message(context, expected_message):
    actual = context.login_page.get_error_message()
    assert actual == expected_message, f"Expected '{expected_message}', got '{actual}'"