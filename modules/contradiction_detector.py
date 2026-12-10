
def detect_contradictions(verification_results):
    """Flag decisions whose evidence may contradict them."""

    contradiction_results = []

    for result in verification_results:
        decision = result["decision_text"].lower()
        evidence = (result["evidence"] or "").lower()

        contradiction_found = False

        # Basic contradiction checks
        if "budget" in decision and "budget" in evidence:
            if "not decided" in evidence or "decide madilla" in evidence:
                contradiction_found = True

        if contradiction_found:
            status = "Contradicted"
        else:
            status = result["status"]

        contradiction_results.append({
            **result,
            "final_status": status
        })

    return contradiction_results
