from typing import Protocol

from supportops.models import Category


class MessageClassifier(Protocol):
    """Contract for any classifier that assigns a category to a message."""

    def classify(self, message: str) -> Category:
        """Classify the given message and return its category."""
        ...

    def is_urgent(self, message: str) -> bool:
        """Return True if the message is all caps or contains an urgent keyword."""
        ...