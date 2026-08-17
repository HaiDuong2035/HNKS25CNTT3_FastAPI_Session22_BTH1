import bcrypt, jwt, os
from datetime import datetime, timedelta, timezone

SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')

def hashed_password(password: str):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def check_password(password: str, hashed_password: str):
    return bcrypt.checkpw(password.encode(), hashed_password.encode())

def create_access_token(data: dict):
    return jwt.encode(
        {**data, 'exp': datetime.now(timezone.utc) + timedelta(minutes=30)},
        SECRET_KEY,
        ALGORITHM
    )

def decode_access_token(token):
    try:
        return jwt.decode(token, SECRET_KEY, ALGORITHM)
    except:
        return None