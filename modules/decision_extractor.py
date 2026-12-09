
import json
from pathlib import Path


def load_meeting_data(file_path="data/meeting_transcript.json"):
    """Load meeting transcript from the JSON file."""
    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def extract_decisions(meeting_data):
    """Extract possible decisions from meeting transcript."""

    decisions = []

    decision_keywords = [
        "will",
        "must",
        "need to",
        "shall",
        "decided",
        "responsible"
    ]

    for segment in meeting_data["segments"]:
        sentence = segment["text"]
        lower_sentence = sentence.lower()

        if any(keyword in lower_sentence for keyword in decision_keywords):
            decisions.append({
                "decision_id": f"D{len(decisions) + 1:03d}",
                "decision_text": sentence,
                "speaker_id": segment["speaker_id"],
                "evidence_segment_id": segment["segment_id"]
            })

    return decisions
