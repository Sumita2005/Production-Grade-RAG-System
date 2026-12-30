from pathlib import Path


DOCUMENTS_DIR = Path(__file__).parent.parent / "data" / "documents"


def load_documents():
    documents = []

    for file_path in DOCUMENTS_DIR.glob("*.md"):
        content = file_path.read_text(encoding="utf-8")

        documents.append({
            "filename": file_path.name,
            "content": content
        })

    return documents


if __name__ == "__main__":
    documents = load_documents()

    for document in documents:
        print(f"Loaded: {document['filename']}")
        print(document["content"])
