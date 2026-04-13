from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import AverageAgeResponse, CityStat, CountResponse, TopCitiesResponse


router = APIRouter(prefix="/stats", tags=["Statistics"])


@router.get("/count", response_model=CountResponse)
def get_user_count(db: Session = Depends(get_db)):
    return CountResponse(total_users=crud.get_total_users(db))


@router.get("/average-age", response_model=AverageAgeResponse)
def get_average_age(db: Session = Depends(get_db)):
    return AverageAgeResponse(average_age=crud.get_average_age(db))


@router.get("/top-cities", response_model=TopCitiesResponse)
def get_top_cities(db: Session = Depends(get_db)):
    results = crud.get_top_cities(db)
    return TopCitiesResponse(
        top_cities=[CityStat(city=row.city, users_count=row.users_count) for row in results]
    )
