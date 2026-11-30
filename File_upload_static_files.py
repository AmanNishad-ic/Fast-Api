
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import shutil
import os

app = FastAPI()

# Step 1: Create uploads folder
UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)


# Step 2: Static file setup
app.mount(
    "/files",
    StaticFiles(directory=UPLOAD_DIR),
    name="files"
)


# Step 3: Upload file API
@app.post("/upload")
def upload_file(file: UploadFile = File(...)):

    filename = os.path.basename(file.filename)

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="File not selected"
        )

    file_path = os.path.join(UPLOAD_DIR, filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "File uploaded successfully",
        "filename": filename,
        "file_url": f"http://127.0.0.1:8000/files/{filename}"
    }


# Step 4: Get file API
@app.get("/file/{filename}")
def get_file(filename: str):

    filename = os.path.basename(filename)
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not os.path.isfile(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    return FileResponse(file_path)


# Step 5: Get all uploaded files
@app.get("/files")
def get_all_files():

    files = os.listdir(UPLOAD_DIR)

    return {
        "total_files": len(files),
        "files": [
            {
                "filename": filename,
                "file_url": f"http://127.0.0.1:8000/files/{filename}"
            }
            for filename in files
            if os.path.isfile(os.path.join(UPLOAD_DIR, filename))
        ]
    }


# Step 6: Home API
@app.get("/")
def home():
    return {
        "message": "File Upload API Running Successfully"
    }
