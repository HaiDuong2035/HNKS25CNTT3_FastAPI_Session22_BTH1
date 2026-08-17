from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.database import get_db
from core.auth_middleware import get_current_user
from schemas.auth import UserInput
from services import auth
from models.user import UserModel

router = APIRouter(prefix='/api')

@router.post('/register')
def register_user(user_infor: UserInput, db: Session = Depends(get_db)):
    return auth.register(user_infor, db)

@router.post('/login')
def login_user(user_infor: UserInput, db: Session = Depends(get_db)):
    return auth.login(user_infor, db)

@router.get('/profile')
def get_user_profile(current_user: UserModel = Depends(get_current_user)):
    return current_user