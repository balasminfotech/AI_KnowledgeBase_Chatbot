from fastapi import FastAPI, UploadFile, File, HTTPException
import shutil
import os
from pydantic import BaseModel

from config import DATA_FOLDER
from services.pdf_loader import PDFLoader
from services.embedding import EmbeddingModel
from services.vector_store import VectorStore
from services.chatbot import ChatBot
from utils.logger import logger

app = FastAPI(title="AI Knowledge Base Chatbot")

# Load embedding model once
embedding_model = EmbeddingModel().load_model()


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "AI Knowledge Base Chatbot is Running"}


@app.get("/health")
def health():
    return {"status": "running"}


@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):
    try:
        # Save uploaded PDF
        file_path = os.path.join(DATA_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        logger.info(f"Uploaded PDF: {file.filename}")

        # Load PDF
        loader = PDFLoader(file_path)
        documents = loader.load_pdf()

        # Split PDF
        chunks = loader.split_documents(documents)

        # Create Vector Store
        vector_store = VectorStore(embedding_model)
        vector_store.create_vector_store(chunks)

        return {
            "message": "PDF uploaded and indexed successfully.",
            "chunks": len(chunks)
        }

    except Exception as e:
        logger.error(str(e))
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        vector_store = VectorStore(embedding_model).load_vector_store()

        chatbot = ChatBot(vector_store)

        results = chatbot.ask_question(request.question)

        answer = "\n\n".join([doc.page_content for doc in results])

        return {
            "question": request.question,
            "answer": answer
        }

    except Exception as e:
        logger.error(str(e))
        raise HTTPException(status_code=500, detail=str(e))