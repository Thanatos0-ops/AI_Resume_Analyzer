from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import JSONResponse
from config import UPLOAD_DIR
app = FastAPI()

ALLOWED_TYPES = {
    "application/pdf": ".pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
}


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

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
    
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    save_path = UPLOAD_DIR / file.filename

    with open(save_path, "wb") as f:

        content = await file.read()
        f.write(content)

    await file.close()

    return JSONResponse(
        {
            'status': "ok",
            "filename": file.filename,
            "content_type": file.content_type
        }
    )
