from sqlalchemy import func, or_
from sqlalchemy.orm import Query, Session

from app.models import User
from app.schemas import UserCreate, UserUpdate
from app.security import hash_password


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, payload: UserCreate) -> User:
    user = User(
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email,
        phone_number=payload.phone_number,
        city=payload.city,
        age=payload.age,
        user_type=payload.user_type.value,
        hashed_password=hash_password(payload.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, user: User, payload: UserUpdate) -> User:
    data = payload.model_dump(exclude_unset=True)
    if "password" in data:
        user.hashed_password = hash_password(data.pop("password"))
    if "user_type" in data:
        data["user_type"] = data["user_type"].value

    for field, value in data.items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user: User) -> None:
    db.delete(user)
    db.commit()


def build_user_query(
    db: Session,
    city: str | None = None,
    user_type: str | None = None,
    min_age: int | None = None,
    max_age: int | None = None,
    name: str | None = None,
) -> Query:
    query = db.query(User)

    if city:
        query = query.filter(User.city.ilike(f"%{city.strip()}%"))
    if user_type:
        query = query.filter(User.user_type == user_type)
    if min_age is not None:
        query = query.filter(User.age >= min_age)
    if max_age is not None:
        query = query.filter(User.age <= max_age)
    if name:
        cleaned = name.strip()
        query = query.filter(
            or_(
                User.first_name.ilike(f"%{cleaned}%"),
                User.last_name.ilike(f"%{cleaned}%"),
            )
        )

    return query.order_by(User.id.asc())


def get_total_users(db: Session) -> int:
    return db.query(func.count(User.id)).scalar() or 0


def get_average_age(db: Session) -> float:
    average = db.query(func.avg(User.age)).scalar()
    return round(float(average), 2) if average is not None else 0.0


def get_top_cities(db: Session, limit: int = 3):
    return (
        db.query(User.city, func.count(User.id).label("users_count"))
        .group_by(User.city)
        .order_by(func.count(User.id).desc(), User.city.asc())
        .limit(limit)
        .all()
    )
