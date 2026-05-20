from sqlalchemy import select, insert, update, delete
from sqlalchemy.orm import Session
from app.db.models.order import Order


# -------------------------
# CREATE
# -------------------------
def create_order_db(session: Session, order: dict):
    stmt = (
        insert(Order)
        .values(
            user_id=order["user_id"],
            product=order["product"],
            amount=order["amount"],
        )
        .returning(Order)
    )

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one()


# -------------------------
# READ
# -------------------------
def get_order_by_id(session: Session, order_id: int):
    stmt = select(Order).where(Order.id == order_id)
    return session.execute(stmt).scalar_one_or_none()


def get_orders_by_user_id(session: Session, user_id: int):
    stmt = select(Order).where(Order.user_id == user_id)
    return session.execute(stmt).scalars().all()


# -------------------------
# UPDATE
# -------------------------
def update_order(session: Session, order_id: int, product: str, amount: int):
    stmt = (
        update(Order)
        .where(Order.id == order_id)
        .values(product=product, amount=amount)
        .returning(Order)
    )

    result = session.execute(stmt)
    session.commit()
    return result.scalar_one_or_none()


# -------------------------
# DELETE
# -------------------------
def delete_order_by_id(session: Session, order_id: int):
    session.execute(delete(Order).where(Order.id == order_id))
    session.commit()


def delete_orders_by_user_id(session: Session, user_id: int):
    session.execute(delete(Order).where(Order.user_id == user_id))
    session.commit()