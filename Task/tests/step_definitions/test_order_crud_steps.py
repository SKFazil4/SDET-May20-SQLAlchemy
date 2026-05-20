import uuid
from pytest_bdd import scenarios, given, when, then

from app.repository.user_repo import create_user_db
from app.repository.order_repo import *

scenarios("../features/orders.feature")


@given("user exists")
def user_exists(db_session:Session, context:dict):
    uid = str(uuid.uuid4())

    user = create_user_db(db_session, {
        "first_name": f"user_{uid}",
        "last_name": "test",
        "email": f"{uid}@test.com"
    })

    context["user_id"] = user.id



@when("I create an order for user")
def create_order(db_session:Session, context:dict):
    order = create_order_db(db_session, {
        "user_id": context["user_id"],
        "product": "Laptop",
        "amount": 50000
    })

    context["order"] = order
    context["order_id"] = order.id


@then("order should be created")
def verify_order_created(context:dict):
    assert context["order"] is not None
    assert context["order"].product == "Laptop"
    assert context["order"].amount == 50000



@given("user with orders exists")
def user_with_orders(db_session:Session, context:dict):
    uid = str(uuid.uuid4())

    user = create_user_db(db_session, {
        "first_name": f"user_{uid}",
        "last_name": "test",
        "email": f"{uid}@test.com"
    })

    create_order_db(db_session, {
        "user_id": user.id,
        "product": "Phone",
        "amount": 20000
    })

    context["user_id"] = user.id


@when("I fetch orders by user id")
def fetch_orders(db_session:Session, context:dict):
    context["result"] = get_orders_by_user_id(db_session, context["user_id"])


@then("orders should be returned")
def verify_orders(context:dict):
    assert context["result"] is not None
    assert len(context["result"]) > 0



@given("order exists")
def order_exists(db_session:Session, context:dict):
    uid = str(uuid.uuid4())

    user = create_user_db(db_session, {
        "first_name": f"user_{uid}",
        "last_name": "test",
        "email": f"{uid}@test.com"
    })

    order = create_order_db(db_session, {
        "user_id": user.id,
        "product": "Laptop",
        "amount": 50000
    })

    context["order_id"] = order.id


@when("I update order status")
def update_order_step(db_session:Session, context:dict):
    updated = update_order(
        db_session,
        context["order_id"],
        product="Updated Laptop",
        amount=60000
    )

    context["order"] = updated


@then("order status should be updated")
def verify_update(context:dict):
    assert context["order"] is not None
    assert context["order"].product == "Updated Laptop"
    assert context["order"].amount == 60000



@when("I delete order")
def delete_order(db_session:Session, context:dict):
    delete_order_by_id(db_session, context["order_id"])


@then("order should not exist")
def verify_delete(db_session:Session, context:dict):
    order = get_order_by_id(db_session, context["order_id"])
    assert order is None