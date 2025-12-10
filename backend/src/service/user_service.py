from datetime import datetime, timedelta
from jose import jwt, JWTError
from passlib.context import CryptContext
from sqlmodel import Session, select
from ..domain import User
from ..system.config import config

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

class UserService:
    def __init__(self, session: Session):
        self.session = session

    def create_user(self, username: str, password: str):
        existing = self.session.exec(
            select(User).where(User.username == username)
        ).first()
        if existing:
            raise ValueError("Username already exists")

        user = User(
            username=username,
            hashed_password=pwd_context.hash(password),
            is_admin=True
        )
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def login(self, username: str, password: str):
        user = self.session.exec(
            select(User).where(User.username == username)
        ).first()

        if not user or not pwd_context.verify(password, user.hashed_password):
            return None

        payload = {
            "sub": username,
            "is_admin": user.is_admin,
            "exp": datetime.utcnow() + timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES)
        }
        return jwt.encode(payload, config.SECRET_KEY, algorithm=config.ALGORITHM)


    def get_current_user(self, token: str):
        """Verify JWT and return user."""
        try:
            payload = jwt.decode(token, config.SECRET_KEY, algorithms=[config.ALGORITHM])
            username = payload.get("sub")
            if username is None:
                return None
        except JWTError:
            return None

        return self.session.exec(
            select(User).where(User.username == username)
        ).first()

    def require_admin(self, token: str):
        user = self.get_current_user(token)
        if not user or not user.is_admin:
            return None
        return user
