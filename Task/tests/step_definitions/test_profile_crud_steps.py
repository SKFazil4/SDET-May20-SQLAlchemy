import uuid
from pytest_bdd import scenarios, given, when, then
from sqlalchemy.orm import Session

from app.repository.user_repo import (
    create_user_db,
    get_user_by_email,
)

from app.repository.profile_repo import (
    create_profile_db,
    get_profile_by_user_id,
    update_profile_bio,
    delete_profile_by_user_id,
)

scenarios("../features/profile.feature")


@when("I create a user with profile")
def create_user_with_profile(db_session:Session, context:dict):
    uid = str(uuid.uuid4())

    user = create_user_db(db_session, {
        "first_name": f"user_{uid}",
        "last_name": "test",
        "email": f"{uid}@test.com"
    })

    profile = create_profile_db(db_session, {
        "user_id": user.id,
        "bio": "initial bio"
    })

    context["user"] = user
    context["profile"] = profile
    context["email"] = user.email
    context["user_id"] = user.id


@then("user should be created with profile")
def verify_user_with_profile(context:dict):
    assert context["user"] is not None
    assert context["profile"] is not None
    assert context["profile"].user_id == context["user"].id


@given("user with profile exists")
def user_with_profile(db_session:Session, context:dict):
    uid = str(uuid.uuid4())

    user = create_user_db(db_session, {
        "first_name": f"user_{uid}",
        "last_name": "test",
        "email": f"{uid}@test.com"
    })

    profile = create_profile_db(db_session, {
        "user_id": user.id,
        "bio": "initial bio"
    })

    context["user"] = user
    context["profile"] = profile
    context["email"] = user.email
    context["user_id"] = user.id


@when("I fetch user by email")
def fetch_user(db_session:Session, context:dict):
    context["result"] = get_user_by_email(db_session, context["email"])


@then("profile should be returned with user")
def verify_profile_returned(context:dict):
    assert context["result"] is not None
    assert context["result"].profile is not None
    assert context["result"].profile.bio == "initial bio"



@when("I update user profile bio")
def update_profile(db_session:Session, context:dict):
    updated = update_profile_bio(
        db_session,
        context["user_id"],
        "updated bio"
    )

    context["profile"] = updated


@then("profile bio should be updated")
def verify_profile_update(context:dict):
    assert context["profile"].bio == "updated bio"




@when("I delete user profile")
def delete_profile(db_session:Session, context:dict):
    delete_profile_by_user_id(db_session, context["user_id"])


@then("profile should not exist")
def verify_profile_deleted(db_session:Session, context:dict):
    profile = get_profile_by_user_id(db_session, context["user_id"])
    assert profile is None