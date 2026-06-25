from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import History
from app.core.logging_config import logger

router = APIRouter(
    prefix="/history",
    tags=["History"]
)


@router.get("/")
def get_history(
    db: Session = Depends(get_db)
):
    logger.info("Fetching request history")

    history = (
        db.query(History)
        .order_by(History.created_at.desc())
        .all()
    )

    return [
        {
            "id": item.id,
            "endpoint": item.endpoint,
            "request_data": item.request_data,
            "response_data": item.response_data,
            "status": item.status,
            "created_at": item.created_at
        }
        for item in history
    ]