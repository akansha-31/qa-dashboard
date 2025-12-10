from sqlmodel import SQLModel, Field
from datetime import datetime
from enum import Enum
from typing import Optional

class QuestionStatus(str, Enum):
    PENDING = "Pending"
    ESCALATED = "Escalated"
    ANSWERED = "Answered"

class Question(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    id: Optional[int] = Field(default=None, primary_key=True)
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    status: QuestionStatus = QuestionStatus.PENDING
    escalated: bool = False
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")

    def to_json(self):
        return {
            "id": self.id,
            "message": self.message,
            "timestamp": self.timestamp.isoformat(),  # Convert to ISO string
            "status": self.status,  # Get enum value
            "escalated": self.escalated,
            "user_id": self.user_id
        }
