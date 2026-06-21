def build_report(scores: dict, explanation: dict):
    return {
        "verbal_score": scores["verbal_score"],
        "non_verbal_score": scores["non_verbal_score"],
        "confidence_score": scores["confidence_score"],
        "strengths": explanation["strengths"],
        "improvements": explanation["improvements"]
    }
