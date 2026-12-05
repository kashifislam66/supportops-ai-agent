import logging

from supportops.classifier import DEFAULT_RULES, RuleBasedClassifier
from supportops.logging_config import setup_logging
from supportops.service import TriageService

logger = logging.getLogger(__name__)


def main() -> None:
    """Execute the core customer support triage processing workspace."""

    setup_logging()

    test_messages = [
        "My order is late, I want to speak to your manager",
        "Where is my order? It has been delayed.",
        "I need a full refund immediately!",
        "PLEASE FIX THIS LOGIN ERROR RIGHT NOW",
        "Just wanted to say thank you for your help.",
        "",
        "   ",
        None,
    ]

    logger.info("Starting SupportOps triage")
    print("--- Processing Customer Messages ---\n")
    service = TriageService(RuleBasedClassifier(DEFAULT_RULES))
    batch  = service.triage_many(test_messages)
    print(f"Processed {batch.success_count}/{batch.total_messages} messages.")
    for res in batch.result:
        print(f"[{res.category.value}] urgent={res.urgent}: {res.message}")

    if batch.skipped:
        print("\n--- Skipped Messages ---")
        for skipped in batch.skipped:
            print(f"Skipped: {skipped.message} (Reason: {skipped.reason})")

if __name__ == "__main__":
    main()
