Feature: Login Page
  As a user
  I want to log in to the application
  So that I can access my account

  Background:
    Given I am on the login page

  Scenario: Successful login with valid credentials
    When I enter username "test12345.sky@gmail.com"
    And I enter password "%12345ytkonos"
    And I click the login button
    Then I should be redirected to the devices page

  Scenario: Failed login with invalid password
    When I enter username "test12345.sky@gmail.com"
    And I enter password "wrong_password"
    And I click the login button
    Then I should see an error message "Invalid credentials"

  Scenario: Failed login with empty username
    When I enter username ""
    And I enter password "%12345ytkonos"
    And I click the login button
    Then I should see an error message "Email is required"

  Scenario: Failed login with empty password
    When I enter username "test12345.sky@gmail.com"
    And I enter password ""
    And I click the login button
    Then I should see an error message "Password is required"


