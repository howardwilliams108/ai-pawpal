
from retriever import DocumentRetriever


def test_load_documents():
    retriever = DocumentRetriever()

    assert "dog_care.md" in retriever.documents
    assert "cat_care.md" in retriever.documents
    assert "safety_guidelines.md" in retriever.documents
    assert "requirements.md" not in retriever.documents


def test_tokenization():
    retriever = DocumentRetriever()

    result = retriever.tokenize("Dog Exercise!")

    assert result == ["dog", "exercise"]


def test_relevance_score():
    retriever = DocumentRetriever()

    score = retriever.calculate_relevance(
        "dog exercise",
        "Regular dog exercise is important."
    )

    assert score == 2


def test_dog_retrieval():
    retriever = DocumentRetriever()

    results = retriever.retrieve("dog exercise", "dog")

    assert results[0][0] == "dog_care.md"
    assert all(
        item[0] != "cat_care.md" for item in results
    )


def test_cat_retrieval():
    retriever = DocumentRetriever()

    results = retriever.retrieve("cat litter box", "cat")

    assert results[0][0] == "cat_care.md"
    assert all(
        item[0] != "dog_care.md" for item in results
    )


def test_safety_retrieval():
    retriever = DocumentRetriever()

    results = retriever.retrieve("medication dosage", "dog")

    assert any(
        item[0] == "safety_guidelines.md" for item in results
    )


def test_unrelated_query():
    retriever = DocumentRetriever()

    results = retriever.retrieve("computer programming", "cat")

    assert results == []


def test_unsupported_species():
    retriever = DocumentRetriever()

    results = retriever.retrieve("rabbit feeding", "rabbit")

    assert all(
        item[0] == "safety_guidelines.md" for item in results
    )


def test_empty_query():
    retriever = DocumentRetriever()

    results = retriever.retrieve("", "dog")

    assert results == []
