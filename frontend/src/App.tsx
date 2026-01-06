import React, { useEffect, useState } from 'react'
import { FiAlertCircle, FiX } from 'react-icons/fi'
import APIClient from '../api'
import { useAppStore } from '../store'
import { PDFUploader, DocumentList } from './PDFUploader'
import { ChatInput, ChatWindow } from './Chat'

const App: React.FC = () => {
  const {
    apiUrl,
    documents,
    messages,
    loading,
    error,
    sessionId,
    addDocument,
    removeDocument,
    setDocuments,
    addMessage,
    setLoading,
    setError,
  } = useAppStore()

  const [apiClient] = useState(() => new APIClient(apiUrl))
  const [deleting, setDeleting] = useState<string | null>(null)

  // Load documents on mount
  useEffect(() => {
    loadDocuments()
  }, [])

  const loadDocuments = async () => {
    try {
      const docs = await apiClient.listDocuments()
      setDocuments(docs)
      setError(null)
    } catch (error: any) {
      console.error('Failed to load documents:', error)
    }
  }

  const handleUploadSuccess = () => {
    loadDocuments()
    setError(null)
  }

  const handleUploadError = (errorMsg: string) => {
    setError(errorMsg)
  }

  const handleDeleteDocument = async (docId: string) => {
    setDeleting(docId)
    try {
      await apiClient.deleteDocument(docId)
      removeDocument(docId)
      setError(null)
    } catch (error: any) {
      setError(error.response?.data?.detail || 'Failed to delete document')
    } finally {
      setDeleting(null)
    }
  }

  const handleChatSubmit = async (query: string) => {
    if (!query.trim() || loading) return

    // Add user message
    const userMessage = {
      id: Date.now().toString(),
      type: 'question' as const,
      content: query,
      timestamp: new Date(),
    }
    addMessage(userMessage)

    setLoading(true)
    setError(null)

    try {
      const response = await apiClient.chat({
        query,
        session_id: sessionId,
      })

      const botMessage = {
        id: (Date.now() + 1).toString(),
        type: 'answer' as const,
        content: response.answer,
        citations: response.citations,
        confidence: response.confidence,
        reflection_used: response.reflection_used,
        timestamp: new Date(),
      }
      addMessage(botMessage)
    } catch (error: any) {
      const errorMsg =
        error.response?.data?.detail || 'Failed to get response'
      setError(errorMsg)
      console.error('Chat error:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="h-screen flex flex-col bg-white">
      {/* Header */}
      <div className="border-b border-gray-200 bg-gradient-to-r from-blue-600 to-blue-700 text-white p-6">
        <h1 className="text-3xl font-bold">📄 Agentic RAG Q&A</h1>
        <p className="text-blue-100 mt-1">
          Upload PDFs and ask questions with AI-powered answers and citations
        </p>
      </div>

      <div className="flex flex-1 overflow-hidden">
        {/* Sidebar - Documents */}
        <div className="w-80 border-r border-gray-200 flex flex-col bg-gray-50 overflow-hidden">
          <div className="p-6 border-b border-gray-200">
            <h2 className="text-lg font-bold text-gray-900 mb-4">
              Documents ({documents.length}/3)
            </h2>
            <PDFUploader
              onUploadSuccess={handleUploadSuccess}
              onError={handleUploadError}
              maxFiles={3}
              currentFileCount={documents.length}
              apiClient={apiClient}
            />
          </div>
          <div className="flex-1 overflow-y-auto p-6">
            <DocumentList
              documents={documents}
              onDelete={handleDeleteDocument}
              deleting={deleting}
            />
          </div>
        </div>

        {/* Main - Chat */}
        <div className="flex-1 flex flex-col">
          {/* Error Alert */}
          {error && (
            <div className="bg-red-50 border-b border-red-200 p-4 flex items-start gap-3">
              <FiAlertCircle className="text-red-600 flex-shrink-0 mt-0.5" />
              <div className="flex-1">
                <p className="text-red-800 text-sm">{error}</p>
              </div>
              <button
                onClick={() => setError(null)}
                className="text-red-600 hover:text-red-800"
              >
                <FiX />
              </button>
            </div>
          )}

          {/* Chat Area */}
          {documents.length === 0 ? (
            <div className="flex-1 flex items-center justify-center text-gray-500 text-center">
              <div>
                <p className="text-lg font-semibold mb-2">
                  📚 No documents uploaded
                </p>
                <p className="text-sm">
                  Start by uploading up to 3 PDF documents using the sidebar
                </p>
              </div>
            </div>
          ) : (
            <>
              <ChatWindow messages={messages} loading={loading} />

              <div className="border-t border-gray-200 p-6 bg-gray-50">
                <ChatInput
                  onSubmit={handleChatSubmit}
                  disabled={loading || documents.length === 0}
                  placeholder="Ask a question about your documents..."
                />
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  )
}

export default App
