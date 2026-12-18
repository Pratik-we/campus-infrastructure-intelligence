"""Background worker tasks for async AI enrichment, notifications, and analytics rollups."""

import logging

logger = logging.getLogger(__name__)


async def enqueue_report_enrichment(report_id: str) -> None:
    """Run post-submission AI enrichment and notification dispatch."""
    logger.info("Enqueued background enrichment for report %s", report_id)
