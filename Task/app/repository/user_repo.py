from sqlalchemy import select, insert, update, delete
from sqlalchemy.orm import Session
from app.db.models.user import User


# -------------------------
# CREATE
# -------------------------
def create_user_db(session: Session, user: dict):
    stmt = (
        insert(User)
        .values(
            first_name=user["first_name"],
            last_name=user["last_name"],
            email=user["email"],
        )
        .returning(User)
    )

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one()


# -------------------------
# READ
# -------------------------
def get_user_by_id(session: Session, user_id: int):
    stmt = select(User).where(User.id == user_id)
    return session.execute(stmt).scalar_one_or_none()


def get_user_by_email(session: Session, email: str):
    stmt = select(User).where(User.email == email)
    return session.execute(stmt).scalar_one_or_none()


def get_user_by_first_name(session: Session, first_name: str):
    stmt = select(User).where(User.first_name == first_name)
    return session.execute(stmt).scalar_one_or_none()


# -------------------------
# UPDATE
# -------------------------
def update_user_email(session: Session, user_id: int, new_email: str):
    stmt = (
        update(User)
        .where(User.id == user_id)
        .values(email=new_email)
        .returning(User)
    )

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one_or_none()


def update_user_name(session: Session, user_id: int, first_name: str, last_name: str):
    stmt = (
        update(User)
        .where(User.id == user_id)
        .values(first_name=first_name, last_name=last_name)
        .returning(User)
    )

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one_or_none()


# -------------------------
# DELETE
# -------------------------
def delete_user_by_id(session: Session, user_id: int):
    session.execute(delete(User).where(User.id == user_id))
    session.commit()


def delete_user_by_email(session: Session, email: str):
    session.execute(delete(User).where(User.email == email))
    session.commit()