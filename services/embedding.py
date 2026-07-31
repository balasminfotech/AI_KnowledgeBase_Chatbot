from langchain_huggingface import HuggingFaceEmbeddings

from config import EMBEDDING_MODEL
from utils.logger import logger


class EmbeddingModel:
    """
    Loads the HuggingFace embedding model.
    """

    def __init__(self):
        self.embedding = None

    def load_model(self):
        """
        Load embedding model.
        """
        try:
            if self.embedding is None:
                logger.info(f"Loading embedding model: {EMBEDDING_MODEL}")

                self.embedding = HuggingFaceEmbeddings(
                    model_name=EMBEDDING_MODEL
                )

                logger.info("Embedding model loaded successfully.")

            return self.embedding

        except Exception as e:
            logger.error(f"Error loading embedding model: {e}")
            raise