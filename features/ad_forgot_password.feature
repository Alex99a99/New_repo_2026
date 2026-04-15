Feature: Forgot Password Page
  As a user
  I want to reset my password
  So that I can regain access to my account

  Background:
    Given I am on the forgot password page

  Scenario: Successfully request password reset with valid email
    When I enter email "test12345.sky@gmail.com"
    And I click the send button
    Then I should see a confirmation message "Please check your inbox"

  Scenario: Failed password reset with invalid email format
    When I enter email "invalid-email"
    And I click the send button
    Then I should see an error message "Please enter a valid email address"

  Scenario: Failed password reset with empty email
    When I enter email ""
    And I click the send button
    Then I should see an error message "Please enter a valid email address"

  Scenario: Failed password reset with unregistered email
    When I enter email "notregistered@example.com"
    And I click the send button
    Then I should see an error message "No account found with that email address"

  Scenario: Navigate back to login page
    When I click the back to login page button
    Then I should be redirected to the login page
