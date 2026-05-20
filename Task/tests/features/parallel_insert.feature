Feature: Parallel data insertion across tables

  Background:
    Given a unique test context is prepared

  Scenario: Insert user in parallel
    Given a user is created with unique data
    Then the user should exist

  Scenario: Insert profile in parallel
    Given a user is created with unique data
    And a profile is created for that user
    Then the profile should exist

  Scenario: Insert orders in parallel
    Given a user is created with unique data
    And multiple orders are created for that user
    Then orders should exist