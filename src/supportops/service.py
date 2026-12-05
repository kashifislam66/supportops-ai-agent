import logging
from collections.abc import Sequence

from supportops.classifier import validate_message
from supportops.exceptions import InvalidMessageError
from supportops.models import BatchAnalysis, MessageAnalysis, SkippedMessage
from supportops.protocols import MessageClassifier

logger = logging.getLogger(__name__)


class TriageService:
    def __init__(self, classifier: MessageClassifier) -> None:
        """Initialize the TriageService with a message classifier."""
        self._classifier = classifier

    def triage_message(self, message: str) -> MessageAnalysis:
        """Triage the given message and return its category."""
        validate_message(message)
        category = self._classifier.classify(message)
        urgent = self._classifier.is_urgent(message)
        return MessageAnalysis(message=message, category=category, urgent=urgent)

    def triage_many(self, messages: Sequence[str]) -> BatchAnalysis:
        """Triage a list of messages and return their categories."""
        results = []
        skipped = []
        for index, message in enumerate(messages):
            try:
                analysis = self.triage_message(message)
                results.append(analysis)
            except InvalidMessageError as exc:
                # Log the error and continue processing other messages
                logger.warning("Skipping invalid message at index %s: %s", index, exc)
                skipped.append(SkippedMessage(message=message, reason=str(exc)))
        return BatchAnalysis(result=tuple(results), skipped=tuple(skipped))