"""Utility functions for score statistics."""


def validate_scores(scores):
    """Return the scores as a list and check that each score is valid."""
    if not scores:
        raise ValueError("At least one score is required.")

    for score in scores:
        if not 0 <= score <= 100:
            raise ValueError("Scores must be between 0 and 100.")

    return list(scores)


def calculate_statistics(scores):
    """Calculate basic statistics for a sequence of scores."""
    checked_scores = validate_scores(scores)
    return {
        "count": len(checked_scores),
        "average": sum(checked_scores) / float(len(checked_scores)),
        "highest": max(checked_scores),
        "lowest": min(checked_scores),
    }
