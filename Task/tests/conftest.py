import pytest
from sqlalchemy.orm import Session
from app.db.session import SessionLocal, engine
from app.db.base import Base
from app.db.models.user import User
from app.db.models.profile import Profile
from app.db.models.order import Order

from app.repository.user_repo import (
    delete_user_by_email,
    delete_user_by_id,
)


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def db_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


@pytest.fixture
def context():
    return {}


@pytest.fixture(autouse=True)
def cleanup(db_session:Session, context:dict):

    yield

    user_id = context.get("user_id")
    if user_id:
        delete_user_by_id(db_session, user_id)

    email = context.get("email")
    if email:
        delete_user_by_email(db_session, email)