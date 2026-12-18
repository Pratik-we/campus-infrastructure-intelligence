"""Priority prediction combining safety signals, asset criticality, and repeat failures."""

CRITICAL_HAZARD_TERMS = ("spark", "smoke", "burning", "fire", "electric shock", "flooding", "exposed wire")


def predict_priority(
    title: str,
    description: str,
    asset_criticality: str = "medium",
    recent_failure_count: int = 0,
    duplicate_count: int = 0,
) -> str:
    """Predict work order priority level: low, medium, high, or critical."""
    text = f"{title} {description}".lower()
    if any(term in text for term in CRITICAL_HAZARD_TERMS):
        return "critical"

    score = {"low": 1, "medium": 2, "high": 3, "critical": 4}.get(asset_criticality, 2)
    if recent_failure_count >= 3 or duplicate_count >= 3:
        score += 1

    if score >= 4:
        return "critical"
    if score == 3:
        return "high"
    if score == 2:
        return "medium"
    return "low"
