from fastapi import FastAPI

from app.api.routes.addresses import router as address_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
)

app.include_router(
    address_router,
    prefix=f"{settings.API_V1_STR}/addresses",
    tags=["Addresses"],
)


@app.get("/")
def root():
    return {
        "message": "Address Book API is running"
    }