from fastapi import FastAPI
from app.routers.auth import router as Authrouter
from app.database import Base,engine
from app.routers.admin import router as admin_router

Base.metadata.create_all(bind=engine)


app = FastAPI()


app.include_router(admin_router)
app.include_router(Authrouter)

@app.get("/")
def root():
    return {"message": "Social API is running"}