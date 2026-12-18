"""Issue category classification baseline for campus infrastructure reports."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ClassificationResult:
    category: str
    confidence: float


CATEGORY_KEYWORDS: dict[str, tuple[str, ...]] = {
    "av_projector": ("projector", "hdmi", "vga", "display", "screen", "speaker", "mic"),
    "network_wifi": ("wifi", "wi-fi", "internet", "router", "lan", "ethernet", "network"),
    "electrical": ("power", "socket", "switch", "spark", "short circuit", "breaker", "light", "fan"),
    "lab_equipment": ("oscilloscope", "multimeter", "microscope", "pc", "workstation", "lab", "printer"),
    "hvac": ("ac", "air conditioner", "cooling", "ventilation", "thermostat", "leak"),
    "plumbing": ("water", "tap", "pipe", "washroom", "sink", "drain"),
    "furniture_civil": ("chair", "desk", "bench", "door", "window", "lock", "board"),
}


def classify_issue(title: str, description: str) -> ClassificationResult:
    """Classify an issue report into a campus maintenance category."""
    text = f"{title} {description}".lower()
    best_category = "other"
    best_hits = 0

    for category, keywords in CATEGORY_KEYWORDS.items():
        hits = sum(1 for kw in keywords if kw in text)
        if hits > best_hits:
            best_hits = hits
            best_category = category

    confidence = min(0.95, 0.55 + 0.15 * best_hits) if best_hits > 0 else 0.40
    return ClassificationResult(category=best_category, confidence=round(confidence, 2))
