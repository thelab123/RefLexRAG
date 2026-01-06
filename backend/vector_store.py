from typing import List, Optional, Dict, Any
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
from langchain_anthropic import AnthropicEmbeddings
import chromadb
from chromadb.config import Settings as ChromaSettings
import os
from config import settings

class VectorStore:
    def __init__(self):
        # Initialize embeddings
        if settings.llm_provider == "anthropic":
            self.embeddings = AnthropicEmbeddings()
        else:
            self.embeddings = OpenAIEmbeddings(
                openai_api_key=settings.openai_api_key
            )
        
        # Initialize Chroma
        os.makedirs(settings.chroma_persist_dir, exist_ok=True)
        self.client = chromadb.Client(
            ChromaSettings(
                chroma_db_impl="duckdb+parquet",
                persist_directory=settings.chroma_persist_dir,
                anonymized_telemetry=False
            )
        )
        self.collection = self.client.get_or_create_collection(
            name="documents",
            metadata={"hnsw:space": "cosine"}
        )
    
    def add_documents(self, documents: List[Document], doc_id: str):
        """Add documents to vector store"""
        texts = [doc.page_content for doc in documents]
        metadatas = [
            {
                "source": doc.metadata.get("source", "unknown"),
                "page": str(doc.metadata.get("page", 0)),
                "doc_id": doc_id
            }
            for doc in documents
        ]
        
        # Generate embeddings and add to collection
        embeddings = self.embeddings.embed_documents(texts)
        
        ids = [f"{doc_id}_{i}" for i in range(len(texts))]
        self.collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )
    
    def search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Search for relevant documents"""
        query_embedding = self.embeddings.embed_query(query)
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k
        )
        
        documents = []
        for i in range(len(results["documents"][0])):
            documents.append({
                "content": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i] if results["distances"] else None
            })
        
        return documents
    
    def delete_documents(self, doc_id: str):
        """Delete all documents with given doc_id"""
        # Get all documents with this doc_id
        results = self.collection.get(
            where={"doc_id": {"$eq": doc_id}}
        )
        
        if results["ids"]:
            self.collection.delete(ids=results["ids"])
    
    def get_all_doc_ids(self) -> List[str]:
        """Get all unique document IDs"""
        all_docs = self.collection.get()
        doc_ids = set()
        for metadata in all_docs["metadatas"]:
            if "doc_id" in metadata:
                doc_ids.add(metadata["doc_id"])
        return list(doc_ids)
