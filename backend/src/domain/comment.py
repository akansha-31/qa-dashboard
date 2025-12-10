from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class Comment(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    
    id: Optional[int] = Field(default=None, primary_key=True)
    message: str = Field(min_length=1)  # Ensure non-empty messages
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    question_id: int = Field(foreign_key="question.id")
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")
    
    def to_json(self):
        """Convert to JSON-serializable dict"""
        return {
            "id": self.id,
            "message": self.message,
            "timestamp": self.timestamp.isoformat(),
            "question_id": self.question_id,
            "user_id": self.user_id
        }