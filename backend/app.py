from fastapi import FastAPI
from backend.api import recommend, auth
from dotenv import load_dotenv

load_dotenv()  # loads from .env

app = FastAPI()

# include routers from submodules
app.include_router(recommend.router, prefix="/recommend", tags=["recommend"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])