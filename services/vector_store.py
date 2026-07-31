from langchain_chroma import Chroma

from config import CHROMA_DB_PATH
from utils.logger import logger


class VectorStore:

    def __init__(self, embedding_model):
        self.embedding_model = embedding_model

    def create_vector_store(self, chunks):
        """
        Create and persist a Chroma vector database.
        """
        try:
            db = Chroma.from_documents(
                documents=chunks,
                embedding=self.embedding_model,
                persist_directory=CHROMA_DB_PATH
            )

            logger.info("Vector Store created successfully.")

            return db

        except Exception as e:
            logger.error(f"Error creating vector store: {e}")
            raise

    def load_vector_store(self):
        """
        Load an existing Chroma vector database.
        """
        try:
            db = Chroma(
                persist_directory=CHROMA_DB_PATH,
                embedding_function=self.embedding_model
            )

            logger.info("Vector Store loaded successfully.")

            return db

        except Exception as e:
            logger.error(f"Error loading vector store: {e}")
            raise