from typing import Literal

from pydantic import BaseModel, Field


# -----------------------------
# Summarize
# -----------------------------
class SummarizeRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=20,
        max_length=5000,
        description="Text to summarize"
    )


class SummarizeResponse(BaseModel):
    summary: str


# -----------------------------
# Translate
# -----------------------------
class TranslateRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=5000
    )

    target_language: Literal[
        "English",
        "Hindi",
        "French",
        "German",
        "Spanish"
    ]


class TranslateResponse(BaseModel):
    translated_text: str


# -----------------------------
# Generate Email
# -----------------------------
class EmailRequest(BaseModel):
    purpose: str = Field(
        ...,
        min_length=5,
        max_length=500
    )

    tone: Literal[
        "Professional",
        "Formal",
        "Friendly",
        "Casual"
    ]


class EmailResponse(BaseModel):
    email: str