from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import CHUNK_SIZE, CHUNK_OVERLAP
from utils.logger import logger

class PDFLoader:

    def __init__(self, pdf_path):
        self.pdf_path = pdf_path

    def load_pdf(self):
        """
        Load PDF and return LangChain Document objects.
        """
        try:
            loader = PyPDFLoader(self.pdf_path)
            documents = loader.load()

            logger.info(f"PDF Loaded Successfully: {self.pdf_path}")

            return documents

        except Exception as e:
            logger.error(f"Error loading PDF: {e}")
            raise

    def split_documents(self, documents):
        """
        Split documents into smaller chunks.
        """
        try:
            splitter = RecursiveCharacterTextSplitter(
                chunk_size=CHUNK_SIZE,
                chunk_overlap=CHUNK_OVERLAP
            )

            chunks = splitter.split_documents(documents)

            logger.info(f"Created {len(chunks)} chunks")

            return chunks

        except Exception as e:
            logger.error(f"Error splitting document: {e}")
            raise