import re
from dataclasses import dataclass
from enum import StrEnum


class Category(StrEnum):
    ESCALATE = "escalate"
    REFUND = "refund"
    TECHNICAL = "technical"
    ORDER_STATUS = "order_status"
    GENERAL = "general"


@dataclass(frozen=True, slots=True)
class MessageAnalysis:
    message: str
    category: Category
    urgent: bool

@dataclass(frozen=True, slots=True)
class Rule:
    category: Category
    pattern: re.Pattern[str]

@dataclass(frozen=True, slots=True)
class SkippedMessage:
    message: str
    reason: str

@dataclass(frozen=True, slots=True)
class BatchAnalysis:
    result: tuple[MessageAnalysis, ...]
    skipped: tuple[SkippedMessage, ...]

    @property
    def total_messages(self) -> int:
        return len(self.result) + len(self.skipped)

    @property
    def total_skipped(self) -> int:
        return len(self.skipped)

    @property
    def success_count(self) -> int:
        return len(self.result)