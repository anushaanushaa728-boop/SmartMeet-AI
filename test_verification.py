
from modules.evidence_verifier import verify_decisions

# Test decision
decisions = [
    {
        "decision_id": "D001",
        "decision_text": "We will complete the project by Friday."
    }
]

# Opposite statement in the transcript
meeting_data = {
    "segments": [
        {
            "segment_id": "S001",
            "speaker_id": "SPK1",
            "start": 5.0,
            "end": 9.0,
            "text": "We will not complete the project by Friday."
        }
    ]
}

# Run verification
results = verify_decisions(decisions, meeting_data)

print("\n===== CONTRADICTION TEST =====")

for result in results:
    print("Decision:", result["decision_text"])
    print("Evidence:", result["evidence"])
    print("Similarity:", result["similarity"])
    print("Status:", result["status"])
