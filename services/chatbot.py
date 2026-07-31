from utils.logger import logger


class ChatBot:

    def __init__(self, vector_store):
        self.vector_store = vector_store

    def ask_question(self, question, k=3):
        """
        Search the vector database and return the most relevant chunks.
        """
        try:
            logger.info(f"Question received: {question}")

            results = self.vector_store.similarity_search(
                question,
                k=k
            )

            logger.info(f"Retrieved {len(results)} matching document(s).")

            return results

        except Exception as e:
            logger.error(f"Error during similarity search: {e}")
            raise