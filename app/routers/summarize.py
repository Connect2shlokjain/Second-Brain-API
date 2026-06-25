import json

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import History
from app.schemas.models import SummarizeRequest, SummarizeResponse
from app.services.summarize_service import SummarizeService
from app.core.logging_config import logger

router = APIRouter(
    prefix="/summarize",
    tags=["Summarize"]
)


@router.post("/", response_model=SummarizeResponse)
def summarize_text(
    request: SummarizeRequest,
    db: Session = Depends(get_db)
):
    logger.info("Summarize API called")

    summary = SummarizeService.summarize(request.text)

    history = History(
        endpoint="/summarize",
        request_data=json.dumps(request.model_dump()),
        response_data=json.dumps({"summary": summary}),
        status="Success"
    )

    db.add(history)
    db.commit()

    logger.info("Summary generated successfully")

    return SummarizeResponse(summary=summary)