from fastapi import APIRouter, Depends
from ..service.comment_service import CommentService
from ..controller.models import CommentRequest, CommentResponse
from ..system.dependencies import get_comment_service

router = APIRouter(
    prefix="/api/questions/{question_id}/comments",
    tags=["comments"]
)


@router.post("", response_model=CommentResponse)
def post_comment(
    question_id: int,
    data: CommentRequest,  
    service: CommentService = Depends(get_comment_service)
):
    # public commenting - no auth, no token, user_id = None
    comment = service.create_comment(
        question_id=question_id,
        message=data.message,
        user_id=None
    )
    return comment.to_json()


@router.get("", response_model=list[CommentResponse])
def get_comments(
    question_id: int,
    service: CommentService = Depends(get_comment_service)
):
    return [c.to_json() for c in service.get_comments_by_question(question_id)]
