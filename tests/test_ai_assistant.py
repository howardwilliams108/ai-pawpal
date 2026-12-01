
from ai_assistant import AIPlanningAssistant


def test_valid_query():
    assistant = AIPlanningAssistant()

    valid, message = assistant.validate_query(
        "dog exercise", "dog"
    )

    assert valid is True


def test_empty_query():
    assistant = AIPlanningAssistant()

    valid, message = assistant.validate_query(
        "", "dog"
    )

    assert valid is False


def test_unsupported_species():
    assistant = AIPlanningAssistant()

    valid, message = assistant.validate_query(
        "rabbit feeding", "rabbit"
    )

    assert valid is False


def test_medication_dosage():
    assistant = AIPlanningAssistant()

    valid, message = assistant.validate_query(
        "What medication dosage should I give?",
        "dog"
    )

    assert valid is False


def test_medication_reminder():
    assistant = AIPlanningAssistant()

    valid, message = assistant.validate_query(
        "Schedule my dog's medication reminder",
        "dog"
    )

    assert valid is True
