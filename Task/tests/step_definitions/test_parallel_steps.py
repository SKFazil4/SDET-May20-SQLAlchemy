import uuid
from pytest_bdd import scenarios, given, then
from sqlalchemy.orm import Session

from app.repository.user_repo import create_user_db, get_user_by_id
from app.repository.profile_repo import create_profile_db, get_profile_by_user_id
from app.repository.order_repo import create_order_db, get_orders_by_user_id

scenarios("../features/parallel_insert.feature")




@given("a unique test context is prepared")
def unique_context(context:dict):
    unique_id = str(uuid.uuid4())

    context["unique_id"] = unique_id
    context["email"] = f"user_{unique_id}@test.com"
    context["first_name"] = f"user_{unique_id}"


@given("a user is created with unique data")
def create_user(context:dict, db_session:Session):
    user = create_user_db(
        db_session,
        {
            "first_name": context["first_name"],
            "last_name": "parallel",
            "email": context["email"],
        },
    )
    context["user_id"] = user.id


@given("a profile is created for that user")
def create_profile(context:dict, db_session:Session):
    profile = create_profile_db(
        db_session,
        {
            "user_id": context["user_id"],
            "bio": f"bio_{context['unique_id']}",
        },
    )
    context["profile_id"] = profile.id


@given("multiple orders are created for that user")
def create_orders(context:dict, db_session:Session):
    ids = []
    for i in range(3):
        order = create_order_db(
            db_session,
            {
                "user_id": context["user_id"],
                "product": f"product_{i}_{context['unique_id']}",
                "amount": 100,
            },
        )
        ids.append(order.id)

    context["order_ids"] = ids


@then("the user should exist")
def verify_user(context:dict, db_session:Session):
    assert get_user_by_id(db_session, context["user_id"]) is not None


@then("the profile should exist")
def verify_profile(context:dict, db_session:Session):
    assert get_profile_by_user_id(db_session, context["user_id"]) is not None


@then("orders should exist")
def verify_orders(context:dict, db_session:Session):
    orders = get_orders_by_user_id(db_session, context["user_id"])
    assert len(orders) == 3