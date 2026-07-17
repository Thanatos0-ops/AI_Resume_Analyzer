from pathlib import Path
import uuid

from fastapi import FastAPI, APIRouter, File, HTTPException, UploadFile, Request, Response, Depends
from fastapi.responses import JSONResponse

from sqlalchemy.orm import Session

from backend.config import UPLOAD_DIR, COOKIE_NAME
from backend.database import get_db
from backend.models import User, Resume
from backend.dependencies import get_or_create_user


router = APIRouter()


ALLOWED_TYPES = {
    "application/pdf": ".pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
}


@router.post("/upload")
async def upload_document(request: Request, response: Response, file: UploadFile = File(...), db: Session = Depends(get_db)):

    user_id = get_or_create_user(request=request, response=response, db=db)

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400, 
            detail="Only PDF and DOCX files are allowed."
        )
    
    extension = ALLOWED_TYPES[file.content_type]

    if not file.filename.lower().endswith(extension):
        raise HTTPException(
            status_code=400,
            detail="Filename must end with {extension}"
        )
    
    USER_DIR = UPLOAD_DIR / user_id
    USER_DIR.mkdir(parents=True, exist_ok=True)
    

    save_path = USER_DIR / file.filename

    content = await file.read()

    with open(save_path, "wb") as f:

        f.write(content)

    await file.close()

    resume = Resume(
        filename = file.filename,
        filepath = str(save_path),
        user_id = user_id
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return JSONResponse(
        {
            'status': "ok",
            "filename": file.filename,
            "content_type": file.content_type,
            "user_id": user_id,
            "resume_id": resume.id
        }
    )



@router.post("/description")
async def job_description(job: str):

    return {
        "message": "Job description recieved",
        "description": job
    }