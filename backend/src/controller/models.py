from pydantic import BaseModel

class QuestionRequest(BaseModel):
    message: str

class CommentRequest(BaseModel):
    message: str

class QuestionResponse(BaseModel):
    id: int
    message: str
    timestamp: str
    status: str
    escalated: bool

class CommentResponse(BaseModel):
    id: int
    question_id: int
    message: str
    timestamp: str

class UserResponse(BaseModel):
    id: int
    username: str
    is_admin: bool

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

class RegisterRequest(BaseModel):
    username: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str
