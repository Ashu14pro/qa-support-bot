import os
import uuid
import chromadb
from dotenv import load_dotenv
from app.embeddings import get_embedding

load_dotenv()

USE_OPENAI = os.getenv("USE_OPENAI", "false").lower() == "true"

DB_PATH = "data/chroma_openai" if USE_OPENAI else "data/chroma_local"

client = chromadb.PersistentClient(path=DB_PATH)
collection = client.get_or_create_collection(name="website_docs")

def add_documents(chunks):
    for chunk in chunks:
        embedding = get_embedding(chunk["text"])

        collection.add(
            ids=[str(uuid.uuid4())],
            embeddings=[embedding],
            documents=[chunk["text"]],
            metadatas=[{"url": chunk["url"]}]
        )

def search_documents(query, top_k=3):
    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results