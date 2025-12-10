from sqlmodel import Session, select
from ..domain import Question
from typing import Optional
import asyncio


class QuestionService:
    def __init__(self, session: Session, broadcaster: Optional[object] = None):
        self.session = session
        self.broadcaster = broadcaster
    
    def create_question(self, message: str, user_id: int | None = None) -> Question:
        """Create a new question."""
        question = Question(message=message, user_id=user_id)
        self.session.add(question)
        self.session.commit()
        self.session.refresh(question)
        # broadcast asynchronously if a broadcaster is available
        if self.broadcaster:
            payload = {
                "type": "new_question",
                "question": {
                    "id": question.id,
                    "message": question.message,
                    "timestamp": question.timestamp.isoformat(),
                    "status": question.status,
                    "escalated": question.escalated,
                }
            }
            try:
                asyncio.create_task(self.broadcaster.broadcast(payload))
            except Exception:
                pass
        return question
    
    def get_all_questions(self) -> list[Question]:
        """Get all questions sorted by escalated (desc) then timestamp (desc)."""
        return self.session.exec(
            select(Question).order_by(Question.escalated.desc(), Question.timestamp.desc())
        ).all()
    
    def get_question_by_id(self, question_id: int) -> Question | None:
        """Get question by ID."""
        return self.session.get(Question, question_id)
    
    def mark_answered(self, question_id: int) -> Question:
        """Mark question as answered."""
        question = self.get_question_by_id(question_id)
        if not question:
            raise ValueError(f"Question {question_id} not found")
        
        if question.status == "Answered":
            # Already answered, just return it
            return question
        
        question.status = "Answered"
        self.session.add(question)
        self.session.commit()
        self.session.refresh(question)
        # broadcast asynchronously if a broadcaster is available
        if self.broadcaster:
            payload = {
                "type": "updated_question",
                "question": {
                    "id": question.id,
                    "status": question.status,
                    "escalated": question.escalated,
                }
            }
            try:
                asyncio.create_task(self.broadcaster.broadcast(payload))
            except Exception:
                pass
        return question
    
    def toggle_escalate(self, question_id: int) -> Question:
        """Toggle escalation status of a question."""
        question = self.get_question_by_id(question_id)
        if not question:
            raise ValueError(f"Question {question_id} not found")
        
        if question.status == "Answered":
            raise ValueError("Cannot escalate an answered question")
        
        question.escalated = not question.escalated
        question.status = "Escalated" if question.escalated else "Pending"
        self.session.add(question)
        self.session.commit()
        self.session.refresh(question)
        # broadcast asynchronously if a broadcaster is available
        if self.broadcaster:
            payload = {
                "type": "updated_question",
                "question": {
                    "id": question.id,
                    "status": question.status,
                    "escalated": question.escalated,
                }
            }
            try:
                asyncio.create_task(self.broadcaster.broadcast(payload))
            except Exception:
                pass
        return question
