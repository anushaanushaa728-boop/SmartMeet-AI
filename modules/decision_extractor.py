
import json
import re
from pathlib import Path


def load_meeting_data(file_path="data/meeting_transcript.json"):
    """Load transcript data from JSON."""

    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def extract_decisions(meeting_data):
    """Extract meaningful decisions and action items."""

    decisions = []

    action_patterns = [
        r"\bwill\s+(?:complete|finish|prepare|submit|test|develop|implement|share|send|create|update|integrate|deliver|review)\b",
        r"\bmust\s+(?:complete|finish|prepare|submit|test|develop|implement|share|send|create|update)\b",
        r"\bneed to\s+(?:complete|finish|prepare|submit|test|develop|implement|share|send|create|update)\b",
        r"\bshould\s+(?:complete|finish|prepare|submit|test|develop|implement|share|send|create|update)\b",
        r"\b(?:agreed to|decided to)\s+\w+",
        r"\b(?:deadline|due date)\b"
    ]

    for segment in meeting_data.get("segments", []):
        sentence = segment.get("text", "").strip()

        if not sentence:
            continue

        parts = re.split(
            r"(?i)(?=\bMember\s+\d+\s+(?:will|must|need to|should)\b)",
            sentence
        )

        for part in parts:
            part = part.strip(" ,.;")

            # Remove trailing conjunctions left after splitting.
            part = re.sub(
                r"(?i)\s+\b(?:and|or)\s*$",
                "",
                part
            ).strip(" ,.;")

            if not part:
                continue

            if not any(
                re.search(pattern, part, re.IGNORECASE)
                for pattern in action_patterns
            ):
                continue

            decisions.append({
                "decision_id": f"D{len(decisions) + 1:03d}",
                "decision_text": part,
                "speaker_id": segment.get("speaker_id", "Unknown"),
                "evidence_segment_id": segment.get("segment_id", "Unknown")
            })

    return decisions
