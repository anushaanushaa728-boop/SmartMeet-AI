
import os
import tempfile

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

from modules.audio_transcriber import transcribe_audio
from modules.decision_extractor import extract_decisions
from modules.evidence_verifier import verify_decisions
from modules.contradiction_detector import detect_contradictions
from modules.speaker_identifier import identify_speakers


app = FastAPI(title="SmartMeet AI API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Segment(BaseModel):
    segment_id: str
    speaker_id: str
    start: float
    end: float
    text: str


class MeetingData(BaseModel):
    segments: List[Segment]


def analyze_transcript(meeting_data):
    if not meeting_data["segments"]:
        raise HTTPException(
            status_code=400,
            detail="No transcript segments provided."
        )

    decisions = extract_decisions(meeting_data)
    verification = verify_decisions(decisions, meeting_data)
    results = detect_contradictions(verification)
    speakers = identify_speakers(meeting_data)

    return {
        "success": True,
        "transcript": meeting_data["segments"],
        "decisions": decisions,
        "verification": results,
        "speakers": speakers,
        "total_segments": len(meeting_data["segments"]),
        "total_decisions": len(decisions)
    }


@app.get("/")
def home():
    return {
        "success": True,
        "message": "SmartMeet AI API is running"
    }


@app.post("/api/analyze")
def analyze_meeting(meeting: MeetingData):
    try:
        meeting_data = {
            "segments": [
                segment.model_dump()
                for segment in meeting.segments
            ]
        }

        return analyze_transcript(meeting_data)

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.post("/api/transcribe")
async def upload_audio(file: UploadFile = File(...)):
    allowed_extensions = {".wav", ".mp3", ".m4a", ".ogg", ".flac"}

    extension = os.path.splitext(file.filename or "")[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported audio format."
        )

    temp_path = None

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="The uploaded audio file is empty."
            )

        if len(content) > 25 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="Audio file must be 25 MB or smaller."
            )

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:
            temp_file.write(content)
            temp_path = temp_file.name

        meeting_data = transcribe_audio(temp_path)

        return analyze_transcript(meeting_data)

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Audio transcription failed: {str(error)}"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
