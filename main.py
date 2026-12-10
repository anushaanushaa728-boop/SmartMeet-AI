
import json

from modules.decision_extractor import (
    load_meeting_data,
    extract_decisions
)
from modules.evidence_verifier import verify_decisions
from modules.contradiction_detector import detect_contradictions
from modules.speaker_identifier import identify_speakers


def main():
    print("\n===== SMARTMEETAI =====")

    # Load transcript
    meeting_data = load_meeting_data()

    # Extract possible decisions
    decisions = extract_decisions(meeting_data)

    # Verify decisions
    verification_results = verify_decisions(
        decisions,
        meeting_data
    )

    # Detect possible contradictions
    final_results = detect_contradictions(
        verification_results
    )

    # Group transcript by speaker
    speakers = identify_speakers(meeting_data)

    # Display results
    print("\n--- EXTRACTED DECISIONS ---")
    print(json.dumps(decisions, indent=4))

    print("\n--- VERIFICATION RESULTS ---")
    print(json.dumps(final_results, indent=4))

    print("\n--- SPEAKER DETAILS ---")
    print(json.dumps(speakers, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()
