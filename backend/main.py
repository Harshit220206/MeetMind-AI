import os
import json
import uuid
import shutil

from pathlib import Path

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.database import get_connection, initialize_database

from backend.services.transcription_service import transcribe_audio

from backend.services.summarization_service import analyze_meeting


# ==========================================
# INITIALIZE FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="MeetMind AI",
    description="AI-Powered Intelligent Meeting Management System",
    version="1.0.0"
)


# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",
        "http://127.0.0.1:8501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# UPLOAD DIRECTORY
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

UPLOAD_DIR = BASE_DIR / "uploads"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

@app.on_event("startup")
def startup_event():
    initialize_database()
    print("MeetMind AI Backend Started Successfully!")


# ==========================================
# HOME ROUTE
# ==========================================

@app.get("/")
def home():

    return {
        "project": "MeetMind AI",
        "message": "Welcome to MeetMind AI Backend",
        "status": "Running"
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "Healthy",
        "message": "Backend is working properly"
    }


# ==========================================
# AUDIO UPLOAD AND MEETING ANALYSIS
# ==========================================

@app.post("/meetings/analyze")
async def upload_and_analyze_meeting(
    file: UploadFile = File(...),
    title: str = Form(default="Untitled Meeting")
):

    connection = None
    file_path = None

    try:

        # Check file extension

        allowed_extensions = [
            ".mp3",
            ".wav",
            ".m4a",
            ".mp4",
            ".mpeg",
            ".webm"
        ]

        extension = Path(file.filename or "").suffix.lower()

        if extension not in allowed_extensions:

            raise HTTPException(
                status_code=400,
                detail="Unsupported audio format"
            )

        # Generate unique filename

        filename = f"{uuid.uuid4().hex}{extension}"

        file_path = UPLOAD_DIR / filename

        # Save uploaded audio

        with open(file_path, "wb") as buffer:

            shutil.copyfileobj(file.file, buffer)

        print("Audio Uploaded Successfully!")

        # ==================================
        # STEP 1: AUDIO TRANSCRIPTION
        # ==================================

        print("Starting Audio Transcription...")

        transcript = transcribe_audio(str(file_path))

        if not transcript or not transcript.strip():

            raise HTTPException(
                status_code=400,
                detail="No speech detected in audio"
            )

        print("Transcription Completed!")

        # ==================================
        # STEP 2: AI MEETING ANALYSIS
        # ==================================

        print("Starting AI Meeting Analysis...")

        analysis = analyze_meeting(transcript)

        summary = analysis.get("summary", "")

        action_items = analysis.get("action_items", [])

        decisions = analysis.get("decisions", [])

        deadlines = analysis.get("deadlines", [])

        print("AI Analysis Completed!")

        # ==================================
        # STEP 3: SAVE TO DATABASE
        # ==================================

        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO meetings (
                title,
                transcript,
                summary,
                action_items,
                decisions,
                deadlines
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                title,
                transcript,
                summary,
                json.dumps(action_items),
                json.dumps(decisions),
                json.dumps(deadlines)
            )
        )

        meeting_id = cursor.lastrowid

        connection.commit()

        print("Meeting Saved Successfully!")

        # ==================================
        # FINAL RESPONSE
        # ==================================

        return {

            "status": "Success",

            "message": "Meeting analyzed successfully",

            "meeting_id": meeting_id,

            "title": title,

            "transcript": transcript,

            "summary": summary,

            "action_items": action_items,

            "decisions": decisions,

            "deadlines": deadlines

        }

    except HTTPException:

        raise

    except Exception as error:

        print("Meeting Analysis Error:", str(error))

        raise HTTPException(
            status_code=500,
            detail=f"Meeting analysis failed: {str(error)}"
        )

    finally:

        if connection:
            connection.close()

        await file.close()


# ==========================================
# GET ALL MEETINGS
# ==========================================

@app.get("/meetings")
def get_all_meetings():

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM meetings ORDER BY id DESC"
        )

        meetings = cursor.fetchall()

        results = []

        for meeting in meetings:

            data = dict(meeting)

            for field in [
                "action_items",
                "decisions",
                "deadlines"
            ]:

                try:

                    data[field] = json.loads(
                        data[field]
                    ) if data[field] else []

                except (json.JSONDecodeError, TypeError):

                    data[field] = []

            results.append(data)

        return {
            "total_meetings": len(results),
            "meetings": results
        }

    finally:

        connection.close()


# ==========================================
# GET SINGLE MEETING BY ID
# ==========================================

@app.get("/meetings/{meeting_id}")
def get_meeting(meeting_id: int):

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM meetings WHERE id = ?",
            (meeting_id,)
        )

        meeting = cursor.fetchone()

        if not meeting:

            raise HTTPException(
                status_code=404,
                detail="Meeting not found"
            )

        data = dict(meeting)

        for field in [
            "action_items",
            "decisions",
            "deadlines"
        ]:

            try:

                data[field] = json.loads(
                    data[field]
                ) if data[field] else []

            except (json.JSONDecodeError, TypeError):

                data[field] = []

        return data

    finally:

        connection.close()