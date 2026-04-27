# Q&A Support Bot (RAG, Embeddings, Vector Database)

## 📌 Overview

This project is a **Q&A Support Bot** built using the **Retrieval Augmented Generation (RAG)** approach.

It crawls website content, processes it, stores embeddings in a vector database, and answers user queries based only on the retrieved content.

The system supports **two modes**:

* 🟢 Local Mode (Free, no API key)
* 🔵 OpenAI Mode (Using API key)

---

## 🚀 Features

* 🌐 Website crawling
* 🧹 Text cleaning
* ✂️ Text chunking
* 🧠 Embedding generation
* 🗄️ Vector storage using ChromaDB
* 🔍 Semantic search
* 💬 Question answering API
* 🔄 Switch between Local and OpenAI modes

---

## 🛠️ Tech Stack

* Python
* FastAPI
* BeautifulSoup
* SentenceTransformers (Local embeddings)
* OpenAI API (Optional)
* ChromaDB
* Uvicorn

---

## 📂 Project Structure

```
qa-support-bot/
│
├── app/
│   ├── main.py
│   ├── crawler.py
│   ├── cleaner.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── rag.py
│   └── init_db.py
│
├── data/
│   ├── chroma_local/
│   └── chroma_openai/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone <your-repo-link>
cd qa-support-bot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Configuration

Create a `.env` file:

```
USE_OPENAI=false
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the Server

```bash
uvicorn app.main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

API Docs:

```
http://127.0.0.1:8000/docs
```

---

## 🔄 Usage Flow

1. Start the server
2. Call `/crawl` API
3. Call `/ask` API

---

## 📡 API Endpoints

### 🟢 Home

```
GET /
```

---

### 🔵 Crawl Website

```
POST /crawl
```

Body:

```json
{
  "url": "https://example.com",
  "max_pages": 5
}
```

---

### 🟣 Ask Question

```
POST /ask
```

Body:

```json
{
  "question": "What is this website about?"
}
```

---

## 🧠 Modes Explained

### 🟢 Local Mode (Default)

```
USE_OPENAI=false
```

* Uses SentenceTransformers
* Completely free
* Runs locally

---

### 🔵 OpenAI Mode

```
USE_OPENAI=true
```

* Uses OpenAI embeddings + GPT
* Requires API key
* Better answer quality

⚠️ Important:
After switching modes, you must:

```
Delete data/chroma_openai/ or chroma_local/
Run /crawl again
```

---

## 🧪 Testing

Use:

* Postman
* curl
* FastAPI docs (`/docs`)

---

## ⚠️ Notes

* `.env`, `venv`, and `data/` folders are ignored in Git
* ChromaDB stores embeddings locally
* Answers are generated only from retrieved content

---

## 📌 Future Improvements

* Add frontend (chat UI)
* Deploy to cloud (Render / Railway)
* Add authentication
* Improve answer generation

---

## 📎 Submission

1. Push code to `main`
2. Create `feedback` branch
3. Submit PR (feedback → main)

---

## 🙌 Conclusion

This project demonstrates a complete **RAG pipeline**:

Crawling → Cleaning → Chunking → Embedding → Vector Storage → Retrieval → Answer Generation

---

⭐ If you like this project, consider giving it a star!
