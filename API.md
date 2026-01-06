# Postman Collection for Agentic RAG API

This file documents the API endpoints. Import into Postman or use with curl.

## Base URL
- Local: `http://localhost:8000`
- Deployed: `https://your-backend-url`

## Endpoints

### 1. Health Check
```
GET /health
```
**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00.000Z"
}
```

### 2. Upload PDF
```
POST /upload
Content-Type: multipart/form-data

Body:
- file: [select PDF file]
```

**Response:**
```json
{
  "doc_id": "a1b2c3d4e5f6",
  "filename": "document.pdf",
  "chunks": 42,
  "status": "success"
}
```

**Error:**
```json
{
  "detail": "Maximum 3 documents allowed"
}
```

### 3. List Documents
```
GET /documents
```

**Response:**
```json
[
  {
    "doc_id": "a1b2c3d4e5f6",
    "filename": "document.pdf",
    "chunks": 42,
    "uploaded_at": "2024-01-15T10:30:00"
  }
]
```

### 4. Delete Document
```
DELETE /documents/{doc_id}
```

**Response:**
```json
{
  "status": "deleted",
  "doc_id": "a1b2c3d4e5f6"
}
```

### 5. Chat (Q&A)
```
POST /chat
Content-Type: application/json

Body:
{
  "query": "What does the document say about X?",
  "session_id": "optional-session-id"
}
```

**Response:**
```json
{
  "answer": "Based on the documents provided, the answer to your question is...",
  "citations": [
    {
      "source": "document.pdf",
      "page": 5,
      "text": "Relevant excerpt from the document..."
    },
    {
      "source": "document2.pdf",
      "page": 12,
      "text": "Another relevant excerpt..."
    }
  ],
  "confidence": 0.87,
  "reflection_used": true,
  "session_id": "optional-session-id"
}
```

## Example Workflows

### Workflow 1: Upload and Ask

```bash
# 1. Upload document
curl -X POST "http://localhost:8000/upload" \
  -F "file=@document.pdf"

# Response:
# {
#   "doc_id": "a1b2c3d4e5f6",
#   "filename": "document.pdf",
#   "chunks": 42,
#   "status": "success"
# }

# 2. Ask question
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the main topic?",
    "session_id": "session-123"
  }'

# Response: Answer with citations
```

### Workflow 2: Multi-document Q&A

```bash
# 1. Upload multiple documents
for file in doc1.pdf doc2.pdf doc3.pdf; do
  curl -X POST "http://localhost:8000/upload" -F "file=@$file"
done

# 2. List all documents
curl "http://localhost:8000/documents"

# 3. Ask question across all documents
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"query": "Compare points from all documents"}'

# 4. Clean up (delete documents)
curl -X DELETE "http://localhost:8000/documents/a1b2c3d4e5f6"
```

## Integration with Frontend

The frontend uses the `api.ts` client which handles:
- File multipart encoding
- JSON serialization
- Error handling
- Base URL configuration

```typescript
// Example usage in React
const apiClient = new APIClient('http://localhost:8000')

// Upload
const response = await apiClient.uploadPDF(file)

// Chat
const answer = await apiClient.chat({
  query: 'Your question',
  session_id: sessionId
})
```

## Notes

- Session ID is optional but recommended for tracking conversation context
- Confidence score ranges from 0 (low) to 1 (high)
- reflection_used indicates if answer was refined through the reflection loop
- Citations automatically extracted from retrieved documents
- Max 3 documents at a time
