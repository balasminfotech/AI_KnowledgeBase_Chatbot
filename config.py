# config.py

import os

# Base Project Directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data Folder
DATA_FOLDER = os.path.join(BASE_DIR, "data")

# ChromaDB Storage
CHROMA_DB_PATH = os.path.join(BASE_DIR, "chromadb")

# Log File
LOG_FILE = os.path.join(BASE_DIR, "logs", "app.log")

# Embedding Model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Text Splitter Settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50