from app.vector_store import search_documents

def generate_answer(query):
    results = search_documents(query)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    if not documents:
        return {
            "answer": "I could not find the answer in the crawled website content.",
            "sources": []
        }

    context = "\n\n".join(documents)

    answer = f"""
Based on the website content:

{context[:1200]}

Answer:
The answer is based only on the retrieved website content above.
"""

    sources = list(set([meta["url"] for meta in metadatas]))

    return {
        "answer": answer,
        "sources": sources
    }