
from sentence_transformers import SentenceTransformer, util

# Load the AI model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Words that can reverse a statement's meaning
NEGATION_WORDS = {
    "not", "no", "never", "cannot", "can't",
    "won't", "wouldn't", "shouldn't", "isn't",
    "aren't", "didn't", "doesn't", "don't"
}


def has_negation(sentence):
    """Check whether a sentence contains negation."""
    words = (
        sentence.lower()
        .replace(".", "")
        .replace(",", "")
        .split()
    )

    return any(word in NEGATION_WORDS for word in words)


def get_confidence(score):
    """Calculate a confidence category from similarity."""

    if score >= 0.75:
        return "High"

    elif score >= 0.50:
        return "Medium"

    else:
        return "Low"


def verify_decisions(decisions, meeting_data):
    """Compare decisions with transcript evidence."""

    results = []

    for decision in decisions:

        decision_text = decision["decision_text"]

        best_score = 0
        best_segment = None

        decision_embedding = model.encode(decision_text)

        for segment in meeting_data["segments"]:

            evidence_text = segment["text"]

            evidence_embedding = model.encode(evidence_text)

            similarity = util.cos_sim(
                decision_embedding,
                evidence_embedding
            ).item()

            if similarity > best_score:
                best_score = similarity
                best_segment = segment

        # Determine verification status
        if best_segment is None:
            status = "Unverified"

        elif (
            best_score >= 0.65
            and has_negation(decision_text)
            != has_negation(best_segment["text"])
        ):
            status = "Contradicted"

        elif best_score >= 0.65:
            status = "Verified"

        elif best_score >= 0.40:
            status = "Uncertain"

        else:
            status = "Unverified"

        # Calculate confidence category
        confidence = get_confidence(best_score)

        results.append({
            "decision_id": decision["decision_id"],
            "decision_text": decision_text,
            "evidence": best_segment["text"] if best_segment else None,
            "similarity": round(best_score, 2),
            "status": status,
            "confidence": confidence
        })

    return results
