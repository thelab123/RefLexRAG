import axios, { AxiosInstance } from 'axios'

export interface UploadResponse {
  doc_id: string
  filename: string
  chunks: number
  status: string
}

export interface ChatRequest {
  query: string
  session_id?: string
}

export interface Citation {
  source: string
  page: number
  text: string
}

export interface ChatResponse {
  answer: string
  citations: Citation[]
  confidence: number
  reflection_used: boolean
  session_id: string
}

export interface DocumentInfo {
  doc_id: string
  filename: string
  chunks: number
  uploaded_at: string
}

class APIClient {
  private client: AxiosInstance

  constructor(baseURL: string) {
    this.client = axios.create({
      baseURL,
      timeout: 30000,
    })
  }

  async uploadPDF(file: File): Promise<UploadResponse> {
    const formData = new FormData()
    formData.append('file', file)

    const response = await this.client.post<UploadResponse>(
      '/upload',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      }
    )

    return response.data
  }

  async listDocuments(): Promise<DocumentInfo[]> {
    const response = await this.client.get<DocumentInfo[]>('/documents')
    return response.data
  }

  async deleteDocument(docId: string): Promise<void> {
    await this.client.delete(`/documents/${docId}`)
  }

  async chat(request: ChatRequest): Promise<ChatResponse> {
    const response = await this.client.post<ChatResponse>('/chat', request)
    return response.data
  }

  setBaseURL(url: string) {
    this.client = axios.create({
      baseURL: url,
      timeout: 30000,
    })
  }
}

export default APIClient
