# Controller exports
from .user_controller import router as user_router
from .question_controller import router as question_router
from .comment_controller import router as comment_router

__all__ = ["user_router", "question_router", "comment_router"]
