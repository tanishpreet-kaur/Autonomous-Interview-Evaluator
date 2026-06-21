def build_report(scores):
    verbal = scores["verbal_score"]
    non_verbal = scores["non_verbal_score"]
    confidence = scores["confidence_score"]

    strengths = []
    improvements = []

    # Strengths
    if verbal >= 0.7:
        strengths.append("Clear and relevant answers")
    if non_verbal >= 0.7:
        strengths.append("Good non-verbal communication")
    if confidence >= 0.75:
        strengths.append("Confident overall presentation")

    # Improvements
    if verbal < 0.6:
        improvements.append("Improve answer structure and clarity")
    if non_verbal < 0.6:
        improvements.append("Maintain better eye contact and posture")
    if confidence < 0.6:
        improvements.append("Practice mock interviews to build confidence")

    if not strengths:
        strengths.append("Shows willingness to learn")

    return {
        "verbal_score": verbal,
        "non_verbal_score": non_verbal,
        "confidence_score": confidence,
        "strengths": strengths,
        "improvements": improvements
    }
