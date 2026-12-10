
import json
from pathlib import Path
from faster_whisper import WhisperModel

BASE_DIR = Path(__file__).resolve().parent.parent

AUDIO_FILE = BASE_DIR / "audio" / "kannada_english_test.mp3.mpeg"
OUTPUT_FILE = BASE_DIR / "output" / "transcript_no_glossary.json"

def transcribe_audio():

    print("Loading Faster-Whisper model...")

    model = WhisperModel(
        "small",
        device="cpu",
        compute_type="int8"
    )

    print("Model loaded successfully!")
    print("Starting transcription without glossary...")

    segments, info = model.transcribe(
        str(AUDIO_FILE),
        task="transcribe",
        language="kn",
        beam_size=5,
        vad_filter=True
    )

    transcript_segments = []

    for index, segment in enumerate(segments, start=1):
        data = {
            "segment_id": index,
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        }

        transcript_segments.append(data)
        print(f"Segment {index}: {data['text']}")

    transcript = {
        "project": "SmartMeet AI",
        "language": info.language,
        "audio_file": AUDIO_FILE.name,
        "segments": transcript_segments
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(transcript, file, ensure_ascii=False, indent=4)

    print("\nTranscription completed!")
    print(f"Language detected: {info.language}")
    print(f"Transcript saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    transcribe_audio()
