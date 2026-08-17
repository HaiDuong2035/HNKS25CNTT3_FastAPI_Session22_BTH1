from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.user import UserModel
from schemas.auth import UserInput
from core.security import hashed_password, check_password, create_access_token

def register(user_infor: UserInput, db: Session):

    if db.query(UserModel).filter(UserModel.username == user_infor.username).first():
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            'Tên người dùng đã tồn tại'
        )

    new_user = UserModel(
        username = user_infor.username,
        hashed_password = hashed_password(user_infor.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            str(e)
        )

def login(user_infor: UserInput, db: Session):

    user_db = db.query(UserModel).filter(UserModel.username == user_infor.username).first()

    if user_db and check_password(user_infor.password, user_db.hashed_password):
        return {
            'access_token': create_access_token({'username': user_db.username}),
            'token_type': 'bearer'
        }

    raise HTTPException(
        status.HTTP_401_UNAUTHORIZED,
        'Đăng nhập thất bại'
    )