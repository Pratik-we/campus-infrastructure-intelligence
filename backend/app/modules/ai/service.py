"""Unified AI triage service orchestrating classification, deduplication, and priority."""

from dataclasses import dataclass

from app.modules.ai.classifier import ClassificationResult, classify_issue
from app.modules.ai.duplicate_detection import DuplicateMatch, find_best_duplicate
from app.modules.ai.priority_prediction import predict_priority


@dataclass(frozen=True)
class AITriageOutput:
    classification: ClassificationResult
    duplicate: DuplicateMatch | None
    priority: str


def run_ai_triage(
    title: str,
    description: str,
    open_candidates: list[tuple[str, str]] | None = None,
    asset_criticality: str = "medium",
    recent_failure_count: int = 0,
) -> AITriageOutput:
    """Run all AI triage steps for a newly submitted issue report."""
    classification = classify_issue(title=title, description=description)
    duplicate = (
        find_best_duplicate(f"{title} {description}", open_candidates)
        if open_candidates
        else None
    )
    priority = predict_priority(
        title=title,
        description=description,
        asset_criticality=asset_criticality,
        recent_failure_count=recent_failure_count,
    )
    return AITriageOutput(
        classification=classification,
        duplicate=duplicate,
        priority=priority,
    )
