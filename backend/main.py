
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil

# Initialize app
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# -------- Root endpoint --------
@app.get("/")
def read_root():
    return {"message": "Backend is running successfully!"}


# -------- Query endpoint --------
class QueryRequest(BaseModel):
    question: str

@app.post("/query")
def handle_query(request: QueryRequest):
    """
    Receives a research question from frontend.
    Later you will connect this to your model/logic.
    """
    return {"answer": f"This is a placeholder answer to your question: {request.question}"}


UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Save the uploaded file to backend/uploads folder
    """
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"filename": file.filename, "status": "saved"}
