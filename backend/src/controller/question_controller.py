from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Header

from ..service.user_service import UserService
from ..system.dependencies import (
    get_question_service,
    get_user_service
)
from ..service.question_service import QuestionService
from ..controller.models import QuestionRequest, QuestionResponse

router = APIRouter(prefix="/api/questions", tags=["questions"])


@router.post("", response_model=QuestionResponse)
def submit_question(
    data: QuestionRequest,
    service: QuestionService = Depends(get_question_service),
    user_service: UserService = Depends(get_user_service),
    authorization: Optional[str] = Header(None)
):
    # Extract token from Authorization header
    token = None
    if authorization and authorization.startswith("Bearer "):
        token = authorization.replace("Bearer ", "")
    
    # Get current user (will be None if no token or invalid token)
    current_user = user_service.get_current_user(token) if token else None
    user_id = current_user.id if current_user else None
    
    question = service.create_question(data.message, user_id)
    return question.to_json()

@router.get("", response_model=list[QuestionResponse])
def get_all(service: QuestionService = Depends(get_question_service)):
    return [q.to_json() for q in service.get_all_questions()]

@router.post("/{qid}/answer")
def mark_answered(
    qid: int,
    service: QuestionService = Depends(get_question_service),
    authorization: str = Header(None),  # get token from Authorization header
    user_service: UserService = Depends(get_user_service)
):
    token = None
    if authorization and authorization.startswith("Bearer "):
        token = authorization.replace("Bearer ", "")
    if not token:
        raise HTTPException(status_code=403, detail="Token required")

    user = user_service.require_admin(token)
    if not user:
        raise HTTPException(status_code=403, detail="Not authorized")

    return service.mark_answered(qid).to_json


@router.post("/{qid}/escalate", response_model=QuestionResponse)
def toggle_escalate(
    qid: int,
    service: QuestionService = Depends(get_question_service)
):
    return service.toggle_escalate(qid).to_json()
