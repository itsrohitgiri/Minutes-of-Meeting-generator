from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from . import transcribe, summarizer, schemas
import os
import uuid
import logging

app = FastAPI(title="Minutes of Meeting Generator")

# Logging setup
logging.basicConfig(level=logging.INFO)

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Later restrict to frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure uploads folder exists
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Allowed audio/video extensions
ALLOWED_EXTENSIONS = {".mp3", ".wav", ".m4a", ".mp4", ".mov", ".avi"}

@app.get("/")
def root():
    return {"message": "MoM Generator Backend is running 🚀"}


@app.post("/upload", response_model=schemas.MoMResponse)
async def upload_file(file: UploadFile = File(...)):
    """
    Upload a meeting recording (audio/video).
    Transcribe → Summarize → Generate structured Minutes of Meeting.
    """
    try:
        filename_ext = os.path.splitext(file.filename)[1].lower()
        if filename_ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(status_code=400, detail="Unsupported file type.")

        # Generate unique filename
        unique_filename = f"{uuid.uuid4().hex}_{file.filename}"
        file_path = os.path.join(UPLOAD_FOLDER, unique_filename)

        # Save uploaded file
        try:
            with open(file_path, "wb") as f:
                f.write(await file.read())
            logging.info(f"File saved: {file_path}")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")

        # Step 1: Transcription
        try:
            transcript = transcribe.transcribe_audio(file_path)
            logging.info("Transcription completed.")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Transcription error: {str(e)}")

        # Step 2: Summarization into MoM
        try:
            mom = summarizer.generate_mom(transcript)
            logging.info("Summarization completed.")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Summarization error: {str(e)}")

        # Optional: delete uploaded file after processing
        # os.remove(file_path)
        logging.info(f"Processing finished for: {file_path}")

        return mom

    except HTTPException as he:
        logging.error(f"HTTPException: {he.detail}")
        raise he
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")
