import uuid
from pytest_bdd import scenarios, given, when, then
from sqlalchemy.orm import Session

from app.repository.user_repo import (
    create_user_db,
    get_user_by_email,
    update_user_email,
    delete_user_by_email,
)

scenarios("../features/user.feature")



@given("user is created")
@when("I create a user")
def create_user(db_session:Session, context:dict):
    uid = str(uuid.uuid4())

    user = create_user_db(db_session, {
        "first_name": f"user_{uid}",
        "last_name": "test",
        "email": f"{uid}@test.com"
    })

    context["email"] = user.email
    context["user_id"] = user.id
    context["created_user"] = user


@then("user should be created")
def verify_user_created(context:dict):
    assert context.get("created_user") is not None
    assert context["created_user"].id is not None
    assert context["created_user"].email is not None




@when("I fetch user by email")
def fetch_user(db_session:Session, context:dict):
    context["result"] = get_user_by_email(db_session, context["email"])


@then("user should be returned")
def verify_user(context:dict):
    assert context["result"] is not None
    assert context["result"].email == context["email"]




@when("I update user email")
def update_user(db_session:Session, context:dict):
    new_email = f"updated_{context['email']}"

    updated = update_user_email(
        db_session,
        context["user_id"],
        new_email
    )

    context["email"] = updated.email


@then("user email should be updated")
def verify_update(context:dict):
    assert context["email"].startswith("updated_")




@when("I delete the user")
def delete_user(db_session:Session, context:dict):
    delete_user_by_email(db_session, context["email"])


@then("user should not exist")
def verify_delete(db_session:Session, context:dict):
    user = get_user_by_email(db_session, context["email"])
    assert user is None