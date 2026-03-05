import os
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

def get_collection():
    path = os.getenv("CHROMA_PATH", "./chroma_db")
    client = chromadb.PersistentClient(path=path)
    
    embed_fn = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    
    
    return client.get_or_create_collection(name="knowledge_base", embedding_function=embed_fn)