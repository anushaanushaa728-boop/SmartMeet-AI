
import re
from difflib import SequenceMatcher

NEGATION_WORDS = {
    "not", "no", "never", "cannot", "can't",
    "won't", "wouldn't", "shouldn't", "isn't",
    "aren't", "didn't", "doesn't", "don't"
}


def tokenize(sentence):
    return re.findall(r"\b[\w']+\b", sentence.lower())


def has_negation(sentence):
    return any(word in NEGATION_WORDS for word in tokenize(sentence))


def get_confidence(score):
    if score >= 0.75:
        return "High"
    elif score >= 0.50:
        return "Medium"
    return "Low"


def calculate_similarity(text1, text2):
    words1 = set(tokenize(text1))
    words2 = set(tokenize(text2))

    if not words1 or not words2:
        return 0.0

    overlap = len(words1 & words2) / len(words1 | words2)

    sequence = SequenceMatcher(
        None, text1.lower(), text2.lower()
    ).ratio()

    return (0.7 * overlap) + (0.3 * sequence)


def verify_decisions(decisions, meeting_data):
    results = []

    segments = meeting_data.get("segments", [])

    for decision in decisions:
        decision_text = decision["decision_text"]
        source_id = decision.get("evidence_segment_id")

        # Find the original transcript segment.
        source_segment = next(
            (
                segment for segment in segments
                if str(segment.get("segment_id")) == str(source_id)
            ),
            None
        )

        if source_segment is None:
            results.append({
                "decision_id": decision["decision_id"],
                "decision_text": decision_text,
                "evidence": None,
                "similarity": 0.0,
                "status": "Unverified",
                "confidence": "Low"
            })
            continue

        source_text = source_segment.get("text", "")

        # The original segment is the primary evidence.
        source_score = calculate_similarity(
            decision_text, source_text
        )

        if source_score >= 0.65:
            status = (
                "Contradicted"
                if has_negation(decision_text)
                != has_negation(source_text)
                else "Verified"
            )

            final_score = source_score
            selected_segment = source_segment

        else:
            # Search other segments for possible supporting evidence.
            best_segment = None
            best_score = 0.0
            contradiction_segment = None
            contradiction_score = 0.0

            for segment in segments:
                if str(segment.get("segment_id")) == str(source_id):
                    continue

                evidence_text = segment.get("text", "")

                similarity = calculate_similarity(
                    decision_text, evidence_text
                )

                if (
                    similarity >= 0.65
                    and has_negation(decision_text)
                    != has_negation(evidence_text)
                    and similarity > contradiction_score
                ):
                    contradiction_score = similarity
                    contradiction_segment = segment

                elif (
                    similarity > best_score
                    and has_negation(decision_text)
                    == has_negation(evidence_text)
                ):
                    best_score = similarity
                    best_segment = segment

            if contradiction_segment is not None:
                status = "Contradicted"
                selected_segment = contradiction_segment
                final_score = contradiction_score

            elif best_segment is not None and best_score >= 0.65:
                status = "Verified"
                selected_segment = best_segment
                final_score = best_score

            elif best_segment is not None and best_score >= 0.25:
                status = "Uncertain"
                selected_segment = best_segment
                final_score = best_score

            else:
                status = "Unverified"
                selected_segment = None
                final_score = 0.0

        results.append({
            "decision_id": decision["decision_id"],
            "decision_text": decision_text,
            "evidence": (
                selected_segment["text"]
                if selected_segment else None
            ),
            "similarity": round(final_score, 2),
            "status": status,
            "confidence": get_confidence(final_score)
        })

    return results
