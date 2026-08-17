from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

from routers.auth import router
from core.database import Base, engine


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)