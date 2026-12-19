
from modules.evidence_verifier import verify_decisions

cases = [
    (
        "Verified",
        "We will complete the project by Friday.",
        "We will complete the project by Friday."
    ),
    (
        "Contradicted",
        "We will complete the project by Friday.",
        "We will not complete the project by Friday."
    ),
    (
        "Uncertain",
        "We will complete the project by Friday.",
        "We will finish the project next week."
    ),
    (
        "Unverified",
        "We will complete the project by Friday.",
        "The weather is sunny."
    )
]

for expected, decision, evidence in cases:

    decisions = [{
        "decision_id": "D001",
        "decision_text": decision,
        "evidence_segment_id": "S001"
    }]

    meeting_data = {
        "segments": [
            {
                "segment_id": "S001",
                "text": decision
            },
            {
                "segment_id": "S002",
                "text": evidence
            }
        ]
    }

    result = verify_decisions(
        decisions,
        meeting_data
    )[0]["status"]

    print(
        result,
        "| Expected:", expected,
        "|", "PASS" if result == expected else "FAIL"
    )
