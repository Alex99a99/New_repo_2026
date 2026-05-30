from behave import given, when, then
from pages.forgot_password_page import ForgotPasswordPage


@given("I am on the forgot password page")
def step_navigate_to_forgot_password(context):
    context.forgot_password_page = ForgotPasswordPage(context.page)
    context.forgot_password_page.navigate()


@when('I enter email "{email}"')
def step_enter_email(context, email):
    context.forgot_password_page.enter_email(email)


@when("I click the send button")
def step_click_send(context):
    context.forgot_password_page.click_send()


@when("I click the back to login page button")
def step_click_back_to_login(context):
    context.forgot_password_page.click_back_to_login()


@then('I should see a confirmation message "{expected_message}"')
def step_see_confirmation_message(context, expected_message):
    actual = context.forgot_password_page.get_confirmation_message()
    assert actual == expected_message, f"Expected '{expected_message}', got '{actual}'"


@then('I should see an error message "{expected_message}"')
def step_see_error_message(context, expected_message):
    actual = context.forgot_password_page.get_error_message()
    assert actual == expected_message, f"Expected '{expected_message}', got '{actual}'"


@then("I should be redirected to the login page")
def step_redirected_to_login(context):
    assert context.forgot_password_page.is_on_login_page()