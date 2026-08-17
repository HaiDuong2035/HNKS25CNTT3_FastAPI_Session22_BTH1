from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.security import decode_access_token

from core.database import get_db
from models.user import UserModel

security = HTTPBearer()

def get_current_user(cred: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    token = cred.credentials
    playload = decode_access_token(token)
    if not playload:
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            'Token không hợp lệ/đã hết hạn'
        )
    user_db = db.query(UserModel).filter(UserModel.username == playload['username']).first()
    if not user_db:
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            'Không tìm thấy người dùng'
        )
    return user_db