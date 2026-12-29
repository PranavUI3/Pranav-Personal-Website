from pydantic import BaseModel


class ChatResponse(BaseModel):
    success: bool
    conversation_id: str | None = None
    answer: str
    agent: str | None = None
