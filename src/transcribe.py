

import json
from pathlib import Path
from faster_whisper import WhisperModel

# =====================================
# SMARTMEET AI - SPEECH RECOGNITION
# Member 1: AI/ML and Speech Recognition
# =====================================

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output files
AUDIO_FILE = BASE_DIR / "audio" / "meeting_recording.MP3.mp3"
OUTPUT_FILE = BASE_DIR / "output" / "final_meeting_transcript.json"

# Whisper configuration
MODEL_SIZE = "small"
DEVICE = "cpu"
COMPUTE_TYPE = "int8"


def transcribe_audio():

    # Check audio file
    if not AUDIO_FILE.exists():
        print("ERROR: Audio file not found!")
        print(f"Expected location: {AUDIO_FILE}")
        return

    # Load Whisper model
    print("Loading Faster-Whisper model...")

    model = WhisperModel(
        MODEL_SIZE,
        device=DEVICE,
        compute_type=COMPUTE_TYPE
    )

    print("Model loaded successfully!")

    # Load project glossary
    GLOSSARY_FILE = BASE_DIR / "glossary" / "kannada_english_terms.txt"

    if not GLOSSARY_FILE.exists():
        print("ERROR: Glossary file not found!")
        print(f"Expected location: {GLOSSARY_FILE}")
        return

    with open(GLOSSARY_FILE, "r", encoding="utf-8") as file:
        glossary_terms = [
            line.strip()
            for line in file
            if line.strip()
        ]

    glossary_prompt = ", ".join(glossary_terms)

    print("Glossary loaded successfully!")
    print(f"Glossary terms: {len(glossary_terms)}")
    print("Starting speech recognition...")

    # Transcribe audio
    segments, info = model.transcribe(
    str(AUDIO_FILE),
    task="transcribe",
    initial_prompt=glossary_prompt,
    beam_size=5,
    vad_filter=True
)
    # Prepare transcript
    transcript_segments = []

    for index, segment in enumerate(segments, start=1):

        segment_data = {
            "segment_id": index,
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        }

        transcript_segments.append(segment_data)

        print(f"Segment {index}: {segment_data['text']}")

    # Final JSON structure
    transcript = {
        "project": "SmartMeet AI",
        "language": info.language,
        "audio_file": AUDIO_FILE.name,
        "segments": transcript_segments
    }

    # Create output folder
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save JSON using UTF-8
    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            transcript,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\nTranscription completed!")
    print(f"Language detected: {info.language}")
    print(f"Transcript saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    transcribe_audio()
