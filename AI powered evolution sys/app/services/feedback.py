def generate_feedback(score):

    if score >= 8:
        return (
            "Excellent answer. "
            "Concepts are covered well."
        )

    elif score >= 5:
        return (
            "Good answer. "
            "Add more details."
        )

    else:
        return (
            "Needs improvement. "
            "Review concepts again."
        )