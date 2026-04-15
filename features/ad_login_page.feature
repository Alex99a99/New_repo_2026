Feature: Login Page
  As a user
  I want to log in to the application
  So that I can access my account

  Background:
    Given I am on the login page

  Scenario: Successful login with valid credentials
    When I enter username "standard_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should be redirected to the devices page

  Scenario: Failed login with invalid password
    When I enter username "standard_user"
    And I enter password "wrong_password"
    And I click the login button
    Then I should see an error message "Username and password do not match any user in this service"

  Scenario: Failed login with empty username
    When I enter username ""
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see an error message "Username is required"

  Scenario: Failed login with empty password
    When I enter username "standard_user"
    And I enter password ""
    And I click the login button
    Then I should see an error message "Password is required"

  Scenario: Failed login with locked out user
    When I enter username "locked_out_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see an error message "Sorry, this user has been locked out"
