# 📚 AI Knowledge Base Chatbot (RAG Application)

A production-ready Retrieval-Augmented Generation (RAG) application built with **FastAPI**, **LangChain**, **ChromaDB**, and **HuggingFace Embeddings**.

This application allows users to upload PDF documents, convert them into vector embeddings, store them in ChromaDB, and perform semantic question answering using similarity search.

---

# 🚀 Features

- Upload PDF documents
- Extract text from PDF
- Split text into chunks
- Generate embeddings using HuggingFace
- Store embeddings in ChromaDB
- Semantic similarity search
- REST API using FastAPI
- Interactive Swagger UI
- Logging
- Production-ready project structure

---

# 🛠 Technologies Used

- Python 3.13
- FastAPI
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Sentence Transformers
- PyPDF
- Uvicorn

---

# 📂 Project Structure

```text
AI_KnowledgeBase_Chatbot/
│
├── chromadb/
├── data/
│   └── sample.pdf
│
├── logs/
│   └── app.log
│
├── screenshots/
│   ├── 01_swagger_ui.png
│   ├── 02_home_api.png
│   ├── 03_health_api.png
│   ├── 04_upload_pdf_api.png
│   ├── 05_ask_question_api.png
│
├── services/
│   ├── chatbot.py
│   ├── embedding.py
│   ├── pdf_loader.py
│   └── vector_store.py
│
├── utils/
│   └── logger.py
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/balasminfotech/AI_KnowledgeBase_Chatbot.git
```

Navigate to project

```bash
cd AI_KnowledgeBase_Chatbot
```

Create virtual environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Application

```bash
uvicorn app:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# 📌 API Endpoints

## GET /

Returns application status.

Example Response

```json
{
    "message": "AI Knowledge Base Chatbot is Running"
}
```

---

## GET /health

Example Response

```json
{
    "status": "running"
}
```

---

## POST /upload

Uploads a PDF and stores embeddings in ChromaDB.

Example Response

```json
{
    "message": "PDF uploaded and indexed successfully.",
    "chunks": 1
}
```

---

## POST /ask

Request

```json
{
    "question": "What is Django?"
}
```

Response

```json
{
    "question": "What is Django?",
    "answer": "Django is a Python web framework."
}
```

---

# 📷 Screenshots

## Swagger UI

![Swagger UI](screenshots/01_swagger_ui.png)

---

## Home API

![Home API](screenshots/02_home_api.png)

---

## Health API

![Health API](screenshots/03_health_api.png)

---

## Upload PDF

![Upload PDF](screenshots/04_upload_pdf_api.png)

---

## Ask Question

![Ask Question](screenshots/05_ask_question_api.png)

---

# 📖 Future Improvements

- OpenAI Integration
- Google Gemini Integration
- Ollama Local LLM
- Conversation Memory
- Multiple PDF Upload
- Streaming Responses
- User Authentication
- Docker Support

---

# 👨‍💻 Author

Balasubramanian V

---

# ⭐ If you found this project useful, please give it a Star.