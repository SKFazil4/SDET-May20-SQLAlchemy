Feature: Profile management via User

Scenario: Create user with profile
  When I create a user with profile
  Then user should be created with profile

Scenario: Fetch user profile
  Given user with profile exists
  When I fetch user by email
  Then profile should be returned with user

Scenario: Update user profile
  Given user with profile exists
  When I update user profile bio
  Then profile bio should be updated

Scenario: Delete user profile
  Given user with profile exists
  When I delete user profile
  Then profile should not exist