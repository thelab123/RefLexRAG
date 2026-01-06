from typing import List, Dict, Any
from models import Citation
import re

class CitationExtractor:
    """Extract citations from documents and answers"""
    
    @staticmethod
    def extract_citations(
        answer: str,
        retrieved_docs: List[Dict[str, Any]]
    ) -> List[Citation]:
        """
        Extract citations from answer based on retrieved documents
        """
        citations = []
        seen_sources = set()
        
        for doc in retrieved_docs:
            source = doc.get("metadata", {}).get("source", "Unknown")
            page = int(doc.get("metadata", {}).get("page", 0))
            content = doc.get("content", "")
            
            # Check if document content appears in answer (fuzzy match)
            if CitationExtractor._is_referenced(answer, content):
                citation_key = f"{source}_{page}"
                if citation_key not in seen_sources:
                    citations.append(Citation(
                        source=source,
                        page=page,
                        text=content[:200] + "..." if len(content) > 200 else content
                    ))
                    seen_sources.add(citation_key)
        
        return citations
    
    @staticmethod
    def _is_referenced(answer: str, content: str) -> bool:
        """Check if content is referenced in answer"""
        # Simple check: look for significant overlap
        answer_words = set(answer.lower().split())
        content_words = set(content.lower().split())
        
        # If more than 30% of content words appear in answer
        overlap = len(answer_words & content_words) / max(len(content_words), 1)
        return overlap > 0.3
    
    @staticmethod
    def format_citations_for_response(citations: List[Citation]) -> List[Dict[str, Any]]:
        """Format citations for JSON response"""
        return [
            {
                "source": c.source,
                "page": c.page,
                "text": c.text
            }
            for c in citations
        ]
