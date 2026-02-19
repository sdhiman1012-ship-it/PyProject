Feature: Login

 Background: Common steps
  Given Browser launched
   When User provide Credentials and click submit

@blocker
 Scenario: Login Functionality
   Then User is logged In to SFDC

@minor
 Scenario: Create Account
    When Navigate to Account page
    Then Click on create new
     And Enter details and click save
    Then Account is created

@critical
 Scenario: Create Contact
    When Navigate to Account page
    Then Click on create new
    And  Enter details and click save
    Then Account is created
    When Click on New Contact button under Account
    And  Provide all required details
    And  Click on save button
    Then Contact is created
@DataCreation
 Scenario: Multiple Account Data Creation
   When Navigate to Account page
   Then Click on create new
   Then  Enter inputs from excel and click save

