
import re


NEGATION_WORDS = {
    "not", "never", "no", "cannot", "can't",
    "won't", "wouldn't", "shouldn't", "isn't",
    "aren't", "didn't", "doesn't", "don't"
}


def tokenize(text):
    return re.findall(r"\b[\w']+\b", text.lower())


def has_negation(text):
    return any(word in NEGATION_WORDS for word in tokenize(text))


def detect_contradictions(verification_results):
    """Flag possible contradictions using evidence and negation."""

    contradiction_results = []

    for result in verification_results:
        decision = result.get("decision_text", "")
        evidence = result.get("evidence") or ""

        contradiction_found = False

        if evidence and result.get("similarity", 0) >= 0.65:
            decision_words = set(tokenize(decision))
            evidence_words = set(tokenize(evidence))

            # Check whether the statements discuss similar content.
            common_words = decision_words & evidence_words

            meaningful_words = {
                word for word in common_words
                if word not in {"the", "a", "an", "is", "are", "we", "they"}
            }

            if (
                meaningful_words
                and has_negation(decision) != has_negation(evidence)
            ):
                contradiction_found = True

        if contradiction_found:
            status = "Contradicted"
        else:
            status = result.get("status", "Unverified")

        contradiction_results.append({
            **result,
            "final_status": status
        })

    return contradiction_results
