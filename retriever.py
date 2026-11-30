
from pathlib import Path
import re


class DocumentRetriever:

    def __init__(self, docs_folder="docs"):
        self.docs_folder = Path(docs_folder)
        self.documents = {}
        self.load_documents()

    def load_documents(self):

        filenames = [
            "dog_care.md",
            "cat_care.md",
            "safety_guidelines.md"
        ]

        for filename in filenames:
            file_path = self.docs_folder / filename

            if file_path.is_file():
                self.documents[filename] = file_path.read_text(
                    encoding="utf-8"
                )

    def tokenize(self, text):
        return re.findall(r"\b[a-z]+\b", text.lower())

    def calculate_relevance(self, query, document):

        query_words = set(self.tokenize(query))
        document_words = set(self.tokenize(document))

        common_words = query_words.intersection(document_words)

        return len(common_words)

    def retrieve(self, query, species, top_k=2):

        species = species.lower().strip()
        results = []

        allowed_documents = ["safety_guidelines.md"]

        if species == "dog":
            allowed_documents.append("dog_care.md")

        elif species == "cat":
            allowed_documents.append("cat_care.md")

        for filename, document in self.documents.items():

            if filename not in allowed_documents:
                continue

            score = self.calculate_relevance(query, document)

            if score > 0:
                results.append((filename, document, score))

        results.sort(key=lambda item: item[2], reverse=True)

        return results[:top_k]



if __name__ == "__main__":

    retriever = DocumentRetriever()

    print("Loaded documents:")

    for filename in retriever.documents:
        print(filename)

    test_cases = [
        ("dog exercise", "dog"),
        ("cat litter box", "cat"),
        ("medication dosage", "dog"),
        ("computer programming", "cat"),
        ("rabbit feeding", "rabbit")
    ]

    for query, species in test_cases:

        print("\n" + "=" * 50)
        print(f"Query: {query}")
        print(f"Species: {species}")

        results = retriever.retrieve(query, species)

        if not results:
            print("No relevant documents found.")
            continue

        for filename, document, score in results:
            print(f"Document: {filename}")
            print(f"Relevance score: {score}")
