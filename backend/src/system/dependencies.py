from fastapi import Depends
from fastapi.security import HTTPBearer
from sqlmodel import Session
from ..service.question_service import QuestionService
from ..system.database import get_session
from ..service.user_service import UserService
from ..service.comment_service import CommentService
from ..system.broadcast import manager


security = HTTPBearer()
def get_user_service(
    session: Session = Depends(get_session)
) -> UserService:
    return UserService(session)

def get_question_service(
    session: Session = Depends(get_session)
) -> QuestionService:
    return QuestionService(session, broadcaster=manager)

def get_comment_service(session=Depends(get_session)):
    return CommentService(session, broadcaster=manager)

def get_token(token: str = Depends(security)):
    return token.credentials