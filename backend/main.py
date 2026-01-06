from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
import os
import tempfile
import uuid
from typing import List, Optional
from datetime import datetime

from config import settings
from pdf_processor import PDFProcessor
from vector_store import VectorStore
from reflection_agent import ReflectionAgent
from citation_extractor import CitationExtractor
from models import UploadResponse, ChatRequest, ChatResponse, DocumentInfo, Citation

# Initialize
app = FastAPI(
    title="Agentic RAG API",
    description="PDF Q&A with Reflection Architecture",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global instances
pdf_processor = PDFProcessor(
    chunk_size=settings.chunk_size,
    chunk_overlap=settings.chunk_overlap
)
vector_store = VectorStore()
reflection_agent = ReflectionAgent()

# Store document metadata
documents_metadata = {}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    """Upload a PDF document"""
    # Check file limit
    current_doc_ids = vector_store.get_all_doc_ids()
    if len(current_doc_ids) >= settings.max_pdfs:
        raise HTTPException(
            status_code=400,
            detail=f"Maximum {settings.max_pdfs} documents allowed. Please delete a document first."
        )
    
    # Validate file
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    try:
        # Save to temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_path = tmp_file.name
        
        # Process PDF
        documents = pdf_processor.process_pdf(tmp_path, file.filename)
        
        # Create document ID
        doc_id = pdf_processor.create_document_id(file.filename)
        
        # Add to vector store
        vector_store.add_documents(documents, doc_id)
        
        # Store metadata
        documents_metadata[doc_id] = {
            "filename": file.filename,
            "chunks": len(documents),
            "uploaded_at": datetime.now().isoformat(),
            "doc_id": doc_id
        }
        
        # Cleanup
        os.unlink(tmp_path)
        
        return UploadResponse(
            doc_id=doc_id,
            filename=file.filename,
            chunks=len(documents),
            status="success"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents", response_model=List[DocumentInfo])
async def list_documents():
    """List all uploaded documents"""
    return [
        DocumentInfo(
            doc_id=doc_id,
            filename=meta["filename"],
            chunks=meta["chunks"],
            uploaded_at=meta["uploaded_at"]
        )
        for doc_id, meta in documents_metadata.items()
    ]

@app.delete("/documents/{doc_id}")
async def delete_document(doc_id: str):
    """Delete a document"""
    if doc_id not in documents_metadata:
        raise HTTPException(status_code=404, detail="Document not found")
    
    try:
        vector_store.delete_documents(doc_id)
        del documents_metadata[doc_id]
        return {"status": "deleted", "doc_id": doc_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Submit a question and get an answer with citations"""
    
    # Validate input
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    # Check if documents are uploaded
    if not documents_metadata:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one PDF document first"
        )
    
    try:
        # Generate session ID if not provided
        session_id = request.session_id or str(uuid.uuid4())
        
        # Search for relevant documents
        retrieved_docs = vector_store.search(request.query, k=5)
        
        if not retrieved_docs:
            return ChatResponse(
                answer="I couldn't find relevant information in the uploaded documents to answer your question.",
                citations=[],
                confidence=0.0,
                reflection_used=False,
                session_id=session_id
            )
        
        # Prepare context from retrieved documents
        context = "\n\n".join([
            f"Source: {doc['metadata'].get('source', 'Unknown')}\n"
            f"Page: {doc['metadata'].get('page', 'N/A')}\n"
            f"Content: {doc['content']}"
            for doc in retrieved_docs
        ])
        
        # Generate answer with reflection
        answer, confidence, used_reflection = reflection_agent.process_with_reflection(
            context=context,
            question=request.query,
            max_iterations=settings.max_reflection_iterations
        )
        
        # Extract citations
        citations = CitationExtractor.extract_citations(answer, retrieved_docs)
        
        return ChatResponse(
            answer=answer,
            citations=citations,
            confidence=confidence,
            reflection_used=used_reflection,
            session_id=session_id
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Agentic RAG API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "upload": "POST /upload",
            "documents": "GET /documents",
            "delete": "DELETE /documents/{doc_id}",
            "chat": "POST /chat"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port
    )
