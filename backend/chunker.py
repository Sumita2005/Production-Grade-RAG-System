from document_loader import load_documents
def chunk_text(text, max_length=400):
    paragraphs = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        if len(current_chunk) + len(paragraph) <= max_length:
            current_chunk += paragraph + "\n\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = paragraph + "\n\n"

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


if __name__ == "__main__":
    documents = load_documents()

    for document in documents:
        chunks = chunk_text(document["content"])

        print(f"\nDocument: {document['filename']}")
        print(f"Number of chunks: {len(chunks)}")

        for i, chunk in enumerate(chunks):
            print(f"\n--- Chunk {i + 1} ---")
            print(chunk)