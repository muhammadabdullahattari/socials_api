from fastapi import FastAPI
from app.routers.auth import router as Authrouter
from app.database import Base,engine
from app.routers.admin import router as admin_router
import app.models
from app.routers.posts import router as post_router
from app.routers.comments import router as comment_router


app = FastAPI()

app.include_router(admin_router)
app.include_router(Authrouter)
app.include_router(post_router)
app.include_router(comment_router)


@app.get("/")
def root():
    return {"message": "Social API is running"}
