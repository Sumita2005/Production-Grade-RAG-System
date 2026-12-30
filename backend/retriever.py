
import chromadb
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

from document_loader import load_documents
from chunker import chunk_text

model = None
client = None
collection = None
bm25 = None
sparse_chunks = []
sparse_metadata = []


def initialize():
    global model, client, collection, bm25
    global sparse_chunks, sparse_metadata

    model = SentenceTransformer("BAAI/bge-small-en-v1.5")

    client = chromadb.PersistentClient(path="../data/chroma")
    collection = client.get_collection(name="documents")

    documents = load_documents()

    for document in documents:
        chunks = chunk_text(document["content"])

        for chunk_id, chunk in enumerate(chunks):
            sparse_chunks.append(chunk)
            sparse_metadata.append({
                "filename": document["filename"],
                "chunk_id": chunk_id
            })

    tokenized_chunks = [
        chunk.lower().split() for chunk in sparse_chunks
    ]

    if tokenized_chunks:
        bm25 = BM25Okapi(tokenized_chunks)


def search(query, top_k=2):
    if model is None:
        initialize()

    # 1. Dense retrieval using ChromaDB
    query_embedding = model.encode([query]).tolist()

    dense_results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count())
    )

    # 2. Sparse retrieval using BM25
    sparse_scores = bm25.get_scores(query.lower().split())
    sparse_indices = sorted(
        range(len(sparse_scores)),
        key=lambda i: sparse_scores[i],
        reverse=True
    )[:top_k]

    # 3. Combine rankings using Reciprocal Rank Fusion
    rrf_scores = {}
    documents_by_text = {}

    for rank, document in enumerate(
        dense_results["documents"][0], start=1
    ):
        rrf_scores[document] = rrf_scores.get(document, 0) + (
            1 / (60 + rank)
        )
        documents_by_text[document] = document

    for rank, index in enumerate(sparse_indices, start=1):
        document = sparse_chunks[index]
        rrf_scores[document] = rrf_scores.get(document, 0) + (
            1 / (60 + rank)
        )
        documents_by_text[document] = document

    ranked_documents = sorted(
        rrf_scores,
        key=lambda document: rrf_scores[document],
        reverse=True
    )[:top_k]

    metadata_by_text = {}

    for document, metadata in zip(
        dense_results["documents"][0],
        dense_results["metadatas"][0]
    ):
        metadata_by_text[document] = metadata

    for document, metadata in zip(sparse_chunks, sparse_metadata):
        metadata_by_text[document] = metadata

    return {
        "documents": [ranked_documents],
        "metadatas": [[metadata_by_text[doc] for doc in ranked_documents]]
    }


if __name__ == "__main__":
    results = search("How do access tokens work?")

    for i, document in enumerate(results["documents"][0], start=1):
        print(f"\n--- Result {i} ---")
        print(document)
