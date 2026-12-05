from supportops.models import Category
from supportops.service import TriageService


class FakeClassifier:
    def classify(self, message: str) -> Category:
        return Category.REFUND

    def is_urgent(self, message: str) -> bool:
        return False

def test_triage_service():
    classifier = FakeClassifier()
    service = TriageService(classifier)

    message = "hello"
    analysis = service.triage_message(message)

    assert analysis.message == message
    assert analysis.category == Category.REFUND
    assert not analysis.urgent  # Assuming the fake classifier does not mark messages as urgent

def test_triage_many():
    classifier = FakeClassifier()
    service = TriageService(classifier)

    messages = [
        "I would like a refund for my order.",
        "This is another message.",
        "Please process my refund.",
        "  ",  # Invalid message
    ]
    analyses = service.triage_many(messages)
    
    assert len(analyses) == 3
    for analysis in analyses:
        assert analysis.category == Category.REFUND
        assert not analysis.urgent  # Assuming the fake classifier does not mark messages as urgent
