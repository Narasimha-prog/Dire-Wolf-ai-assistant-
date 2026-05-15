import chromadb
from chromadb.utils import embedding_functions
from config import settings

class Memory:
    """
    The 'Long-Term Memory' of Dire-Wolf.
    Wraps ChromaDB to store and retrieve code snippets and notes.
    """
    def __init__(self):
        # 1. Setup the Client (The connection to the DB)
        self.client = chromadb.PersistentClient(path=settings.DB_PATH)
        
        # 2. Setup the 'Translator' (Ollama Embedding Function)
        # This converts your text into vectors using the model you pulled
        self.embed_fn = embedding_functions.OllamaEmbeddingFunction(
            model_name=settings.EMBED_MODEL,
            url=f"{settings.OLLAMA_API_BASE}/api/embeddings"
        )
        
        # 3. Initialize the Collection (Like a Table in SQL)
        self.collection = self.client.get_or_create_collection(
            name="dire_wolf_docs",
            embedding_function=self.embed_fn
        )

    def save(self, text: str, metadata: dict, doc_id: str):
        """Equivalent to an INSERT operation in SQL."""
        self.collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[doc_id]
        )

    def search(self, query: str, limit: int = 3):
        """Equivalent to a SELECT ... WHERE ... LIMIT statement."""
        results = self.collection.query(
            query_texts=[query],
            n_results=limit
        )
        # Returns the most relevant 'context' for the Brain to read
        return results['documents'][0] if results['documents'] else []
