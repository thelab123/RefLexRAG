from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class UploadResponse(BaseModel):
    doc_id: str
    filename: str
    chunks: int
    status: str

class ChatRequest(BaseModel):
    query: str
    session_id: Optional[str] = None

class Citation(BaseModel):
    source: str
    page: int
    text: str

class ChatResponse(BaseModel):
    answer: str
    citations: List[Citation]
    confidence: float
    reflection_used: bool
    session_id: str

class DocumentInfo(BaseModel):
    doc_id: str
    filename: str
    chunks: int
    uploaded_at: str
