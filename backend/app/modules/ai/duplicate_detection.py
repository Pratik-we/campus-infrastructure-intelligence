"""Duplicate issue report detection using lexical similarity over active candidates."""

from dataclasses import dataclass
from difflib import SequenceMatcher


@dataclass(frozen=True)
class DuplicateMatch:
    candidate_report_id: str
    similarity_score: float
    is_likely_duplicate: bool


def find_best_duplicate(
    incoming_text: str,
    candidates: list[tuple[str, str]],
    threshold: float = 0.78,
) -> DuplicateMatch | None:
    """Compare incoming report text against open candidate reports for the same asset/location."""
    normalized_incoming = incoming_text.strip().lower()
    best_match: DuplicateMatch | None = None

    for report_id, candidate_text in candidates:
        score = SequenceMatcher(None, normalized_incoming, candidate_text.strip().lower()).ratio()
        if best_match is None or score > best_match.similarity_score:
            best_match = DuplicateMatch(
                candidate_report_id=report_id,
                similarity_score=round(score, 3),
                is_likely_duplicate=score >= threshold,
            )

    return best_match
