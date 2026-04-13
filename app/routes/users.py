from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.dependencies import require_admin
from app.models import User
from app.schemas import UserListResponse, UserResponse, UserType, UserUpdate


router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", response_model=UserListResponse, dependencies=[Depends(require_admin)])
def get_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    city: str | None = None,
    user_type: UserType | None = None,
    min_age: int | None = Query(None, gt=0),
    max_age: int | None = Query(None, gt=0),
    name: str | None = None,
    db: Session = Depends(get_db),
):
    if min_age is not None and max_age is not None and min_age > max_age:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="min_age cannot exceed max_age")

    query = crud.build_user_query(
        db,
        city=city,
        user_type=user_type.value if user_type else None,
        min_age=min_age,
        max_age=max_age,
        name=name,
    )
    total = query.count()
    users = query.offset((page - 1) * page_size).limit(page_size).all()
    return UserListResponse(total=total, page=page, page_size=page_size, users=users)


@router.put("/{user_id}", response_model=UserResponse, dependencies=[Depends(require_admin)])
def update_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if payload.email and payload.email != user.email:
        existing = crud.get_user_by_email(db, payload.email)
        if existing:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    return crud.update_user(db, user, payload)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    crud.delete_user(db, user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
