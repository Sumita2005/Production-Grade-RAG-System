import chromadb
from sentence_transformers import SentenceTransformer
from document_loader import load_documents
from chunker import chunk_text


model = SentenceTransformer("BAAI/bge-small-en-v1.5")

client = chromadb.PersistentClient(path="../data/chroma")

collection = client.get_or_create_collection(
    name="documents"
)


documents = load_documents()

all_chunks = []
all_ids = []
all_metadata = []

chunk_id = 0

for document in documents:
    chunks = chunk_text(document["content"])

    for chunk in chunks:
        all_chunks.append(chunk)
        all_ids.append(f"chunk_{chunk_id}")
        all_metadata.append({
            "filename": document["filename"],
            "chunk_id": chunk_id
        })

        chunk_id += 1


embeddings = model.encode(all_chunks).tolist()


collection.add(
    ids=all_ids,
    documents=all_chunks,
    embeddings=embeddings,
    metadatas=all_metadata
)


print("Documents stored:", collection.count())