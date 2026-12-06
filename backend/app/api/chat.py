import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.chat_service import ask_question

router = APIRouter()
logger = logging.getLogger(__name__)


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=1000
    )


@router.post("/ask")
def chat(request: ChatRequest):
    try:
        return ask_question(request.question)

    except Exception:
        logger.exception("Chat request failed")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong. Please try again later."
        )
