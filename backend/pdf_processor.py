from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain.schema import Document
from typing import List
import os
import hashlib
from datetime import datetime

class PDFProcessor:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
    
    def process_pdf(self, file_path: str, file_name: str) -> List[Document]:
        """Load and chunk a PDF document"""
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        
        # Add metadata
        for doc in documents:
            doc.metadata["source"] = file_name
            doc.metadata["uploaded_at"] = datetime.now().isoformat()
        
        # Split documents into chunks
        chunks = self.text_splitter.split_documents(documents)
        return chunks
    
    def create_document_id(self, file_name: str) -> str:
        """Create a unique ID for a document"""
        return hashlib.md5(file_name.encode()).hexdigest()[:12]
