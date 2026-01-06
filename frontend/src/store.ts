import { create } from 'zustand'

interface Document {
  doc_id: string
  filename: string
  chunks: number
  uploaded_at: string
}

interface Citation {
  source: string
  page: number
  text: string
}

interface Message {
  id: string
  type: 'question' | 'answer'
  content: string
  citations?: Citation[]
  confidence?: number
  reflection_used?: boolean
  timestamp: Date
}

interface AppState {
  apiUrl: string
  documents: Document[]
  messages: Message[]
  loading: boolean
  error: string | null
  sessionId: string

  // Document actions
  addDocument: (doc: Document) => void
  removeDocument: (docId: string) => void
  setDocuments: (docs: Document[]) => void

  // Chat actions
  addMessage: (message: Message) => void
  clearMessages: () => void

  // UI actions
  setLoading: (loading: boolean) => void
  setError: (error: string | null) => void

  // API URL
  setApiUrl: (url: string) => void
}

export const useAppStore = create<AppState>((set) => ({
  apiUrl: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  documents: [],
  messages: [],
  loading: false,
  error: null,
  sessionId: Math.random().toString(36).substring(7),

  addDocument: (doc) =>
    set((state) => ({
      documents: [...state.documents, doc],
    })),

  removeDocument: (docId) =>
    set((state) => ({
      documents: state.documents.filter((d) => d.doc_id !== docId),
    })),

  setDocuments: (docs) => set({ documents: docs }),

  addMessage: (message) =>
    set((state) => ({
      messages: [...state.messages, message],
    })),

  clearMessages: () => set({ messages: [] }),

  setLoading: (loading) => set({ loading }),

  setError: (error) => set({ error }),

  setApiUrl: (url) => set({ apiUrl: url }),
}))
