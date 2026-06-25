import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import History
from app.schemas.models import (
    EmailRequest,
    EmailResponse
)
from app.services.email_service import EmailService
from app.core.logging_config import logger

router = APIRouter(
    prefix="/generate-email",
    tags=["Generate Email"]
)


@router.post("/", response_model=EmailResponse)
def generate_email(
    request: EmailRequest,
    db: Session = Depends(get_db)
):
    logger.info("Generate Email API called")

    try:
        email = EmailService.generate_email(
            request.purpose,
            request.tone
        )

        history = History(
            endpoint="/generate-email",
            request_data=json.dumps(request.model_dump()),
            response_data=json.dumps({"email": email}),
            status="Success"
        )

        db.add(history)
        db.commit()

        logger.info("Email generated successfully")

        return EmailResponse(email=email)

    except Exception as e:
        logger.error(f"Email generation failed: {str(e)}")

        raise HTTPException(
            status_code=500,
            detail="Email generation failed."
        )