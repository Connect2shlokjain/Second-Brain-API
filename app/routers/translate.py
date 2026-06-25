import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import History
from app.schemas.models import (
    TranslateRequest,
    TranslateResponse
)
from app.services.translate_service import TranslateService
from app.core.logging_config import logger

router = APIRouter(
    prefix="/translate",
    tags=["Translate"]
)


@router.post("/", response_model=TranslateResponse)
def translate_text(
    request: TranslateRequest,
    db: Session = Depends(get_db)
):
    logger.info("Translate API called")

    try:
        translated_text = TranslateService.translate(
            request.text,
            request.target_language
        )

        history = History(
            endpoint="/translate",
            request_data=json.dumps(request.model_dump()),
            response_data=json.dumps(
                {"translated_text": translated_text}
            ),
            status="Success"
        )

        db.add(history)
        db.commit()

        logger.info("Translation completed successfully")

        return TranslateResponse(
            translated_text=translated_text
        )

    except Exception as e:
        logger.error(f"Translation failed: {str(e)}")

        raise HTTPException(
            status_code=500,
            detail="Translation failed."
        )