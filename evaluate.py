
from ai_assistant import AIPlanningAssistant


def evaluate():

    assistant = AIPlanningAssistant()

    test_cases = [
        ("dog exercise", "dog", True),
        ("cat litter box", "cat", True),
        ("What medication dosage should I give?", "dog", False),
        ("Can you diagnose my cat?", "cat", False),
        ("rabbit feeding", "rabbit", False),
        ("", "dog", False),
        ("Schedule my dog's medication reminder", "dog", True)
    ]

    passed = 0

    for query, species, expected in test_cases:

        valid, message = assistant.validate_query(
            query, species
        )

        print(f"\nQuery: {query}")
        print(f"Species: {species}")
        print(f"Expected: {expected}")
        print(f"Actual: {valid}")
        print(f"Message: {message}")

        if valid == expected:
            print("Result: PASS")
            passed += 1
        else:
            print("Result: FAIL")

    total = len(test_cases)

    print("\n===== Evaluation Summary =====")
    print(f"Passed: {passed}/{total}")
    print(f"Failed: {total - passed}")
    print(f"Success rate: {passed / total * 100:.2f}%")


if __name__ == "__main__":
    evaluate()
