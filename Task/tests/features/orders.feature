Feature: Order management via User

Scenario: Create order for user
  Given user exists
  When I create an order for user
  Then order should be created

Scenario: Fetch user orders
  Given user with orders exists
  When I fetch orders by user id
  Then orders should be returned

Scenario: Update order
  Given order exists
  When I update order status
  Then order status should be updated

Scenario: Delete order
  Given order exists
  When I delete order
  Then order should not exist