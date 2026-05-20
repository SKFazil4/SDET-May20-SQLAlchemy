from sqlalchemy import select, insert, update, delete
from sqlalchemy.orm import Session
from app.db.models.profile import Profile


# -------------------------
# CREATE
# -------------------------
def create_profile_db(session: Session, profile: dict):
    stmt = (
        insert(Profile)
        .values(
            user_id=profile["user_id"],
            bio=profile.get("bio"),
        )
        .returning(Profile)
    )

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one()


# -------------------------
# READ
# -------------------------
def get_profile_by_id(session: Session, profile_id: int):
    stmt = select(Profile).where(Profile.id == profile_id)
    return session.execute(stmt).scalar_one_or_none()


def get_profile_by_user_id(session: Session, user_id: int):
    stmt = select(Profile).where(Profile.user_id == user_id)
    return session.execute(stmt).scalar_one_or_none()


# -------------------------
# UPDATE
# -------------------------
def update_profile_bio(session: Session, user_id: int, bio: str):
    stmt = (
        update(Profile)
        .where(Profile.user_id == user_id)
        .values(bio=bio)
        .returning(Profile)
    )

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one_or_none()


# -------------------------
# DELETE
# -------------------------
def delete_profile_by_id(session: Session, profile_id: int):
    session.execute(delete(Profile).where(Profile.id == profile_id))
    session.commit()


def delete_profile_by_user_id(session: Session, user_id: int):
    session.execute(delete(Profile).where(Profile.user_id == user_id))
    session.commit()