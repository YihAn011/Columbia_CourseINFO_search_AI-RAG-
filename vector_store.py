import os
from typing import List, Optional, Set

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import time

os.getenv("GOOGLE_API_KEY")
class CourseVectorStore:
    def __init__(self, embeddings=None):
        self.embeddings = embeddings or GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
        self.vector_store = None
    def create_vector_store(self, documents: List[Document]) -> None:
        """
        Create a FAISS vector store from the provided documents.

        Args:
            documents (List[Document]): List of LangChain Document objects.
        """
        if not documents:
            raise ValueError("No documents provided to create vector store.")
        # self.vector_store = FAISS.from_documents(documents, self.embeddings)
        batch_size = 50
        for i in range(0, len(documents), batch_size):
            batch = documents[i:i+batch_size]
            if self.vector_store is None:
                self.vector_store = FAISS.from_documents(batch, self.embeddings)
            else:
                self.vector_store.add_documents(batch)
            
            # 等待 60 秒避免速率限制（免费层 100/分钟）
            if i + batch_size < len(documents):
                print(f"Processed {min(i+batch_size, len(documents))}/{len(documents)} documents, waiting 60s...")
                time.sleep(60)

    async def similarity_search(self, query: str, k: int = 5) -> List[Document]:
        return self.similarity_search_sync(query, k)
        
    def similarity_search_sync(self, query: str, k: int = 5) -> List[Document]:
        if self.vector_store is None:
            raise ValueError("Vector store has not been created yet.")
        
        results = self.vector_store.similarity_search(query, k=k)
        return results
    def save_local(self, path: str) -> None:
        if self.vector_store is None:
            raise ValueError("Vector store has not been created yet.")
        os.makedirs(path, exist_ok=True)
        self.vector_store.save_local(path)
    @classmethod
    def load_local(cls, path: str):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Vector store path does not exist: {path}")
        embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
        inst = cls(embeddings=embeddings)
        inst.vector_store = FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)
        return inst
