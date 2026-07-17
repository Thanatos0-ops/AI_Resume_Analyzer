from fastapi import FastAPI
import backend.resume
from backend.database import engine
from backend.models import Base

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(backend.resume.router)


@app.get("/")
def root():
    
    return{
        "message": "AI Resume Analyzer API running"
    }