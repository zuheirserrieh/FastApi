from fastapi import FastAPI

from app.database import Base, engine
from app.routes.auth import router as auth_router
from app.routes.stats import router as stats_router
from app.routes.users import router as users_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Auth API",
    description="Simple authentication and user management API.",
    version="1.0.0",
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(stats_router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "FastAPI Auth API is running"}
