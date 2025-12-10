from sqlmodel import Session, select
from ..domain import Comment
from typing import Optional
import asyncio

class CommentService:
    def __init__(self, session: Session, broadcaster: Optional[object] = None):
        self.session = session
        self.broadcaster = broadcaster
    
    def create_comment(self, question_id: int, message: str, user_id: int | None = None) -> Comment:
        """Create a new comment on a question."""
        comment = Comment(question_id=question_id, message=message, user_id=user_id)
        self.session.add(comment)
        self.session.commit()
        self.session.refresh(comment)

        # broadcast asynchronously if a broadcaster is available
        if self.broadcaster:
            payload = {
                "type": "new_comment",
                "comment": {
                    "id": comment.id,
                    "question_id": comment.question_id,
                    "message": comment.message,
                    "timestamp": comment.timestamp.isoformat(),
                }
            }
            try:
                asyncio.create_task(self.broadcaster.broadcast(payload))
            except Exception:
                pass

        return comment
    
    def get_comments_by_question(self, question_id: int) -> list[Comment]:
        """Get all comments for a question sorted by timestamp."""
        return self.session.exec(
            select(Comment).where(Comment.question_id == question_id).order_by(Comment.timestamp)
        ).all()
