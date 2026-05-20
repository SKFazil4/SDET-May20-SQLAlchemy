Feature: User CRUD operations

Scenario: Create user
  When I create a user
  Then user should be created

Scenario: Read user
  Given user is created
  When I fetch user by email
  Then user should be returned

Scenario: Update user
  Given user is created
  When I update user email
  Then user email should be updated

Scenario: Delete user
  Given user is created
  When I delete the user
  Then user should not exist