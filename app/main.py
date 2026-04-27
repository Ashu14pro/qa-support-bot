from fastapi import FastAPI
from pydantic import BaseModel

from app.crawler import crawl_website
from app.cleaner import clean_text
from app.chunker import chunk_text
from app.vector_store import add_documents
from app.rag import generate_answer

app = FastAPI(title="Q&A Support Bot")

class CrawlRequest(BaseModel):
    url: str
    max_pages: int = 10

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Q&A Support Bot API is running"}

@app.post("/crawl")
def crawl_site(request: CrawlRequest):
    pages = crawl_website(request.url, request.max_pages)

    all_chunks = []

    for page in pages:
        cleaned_text = clean_text(page["text"])
        chunks = chunk_text(cleaned_text)

        for chunk in chunks:
            all_chunks.append({
                "url": page["url"],
                "text": chunk
            })

    add_documents(all_chunks)

    return {
        "message": "Website crawled and stored successfully",
        "pages_crawled": len(pages),
        "chunks_created": len(all_chunks)
    }

@app.post("/ask")
def ask_question(request: QuestionRequest):
    response = generate_answer(request.question)
    return response