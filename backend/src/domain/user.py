from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    __table_args__ = {'extend_existing': True}
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
    hashed_password: str
    is_admin: bool = False
    
    def to_json(self):
        return {
            "id": self.id,
            "username": self.username,
            "is_admin": self.is_admin
        }