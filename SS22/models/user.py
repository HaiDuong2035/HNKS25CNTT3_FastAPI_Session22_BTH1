from sqlalchemy import Column, String, Integer
from core.database import Base

class UserModel(Base):
    __tablename__='users'
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), nullable=False, unique=True)
    hashed_password = Column(String(255), nullable=False)