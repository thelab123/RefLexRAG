import React, { useState } from 'react'
import { FiUpload, FiX, FiFile } from 'react-icons/fi'
import APIClient from '../api'

interface PDFUploaderProps {
  onUploadSuccess: () => void
  onError: (error: string) => void
  maxFiles: number
  currentFileCount: number
  apiClient: APIClient
}

export const PDFUploader: React.FC<PDFUploaderProps> = ({
  onUploadSuccess,
  onError,
  maxFiles,
  currentFileCount,
  apiClient,
}) => {
  const [isDragging, setIsDragging] = useState(false)
  const [uploading, setUploading] = useState(false)

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault()
    setIsDragging(true)
  }

  const handleDragLeave = () => {
    setIsDragging(false)
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    setIsDragging(false)
    handleFiles(e.dataTransfer.files)
  }

  const handleFileInput = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      handleFiles(e.target.files)
    }
  }

  const handleFiles = async (files: FileList) => {
    if (currentFileCount >= maxFiles) {
      onError(`Maximum ${maxFiles} files allowed`)
      return
    }

    const file = files[0]

    if (!file.name.endsWith('.pdf')) {
      onError('Only PDF files are allowed')
      return
    }

    setUploading(true)

    try {
      await apiClient.uploadPDF(file)
      onUploadSuccess()
    } catch (error: any) {
      onError(error.response?.data?.detail || 'Upload failed')
    } finally {
      setUploading(false)
    }
  }

  const remainingSlots = maxFiles - currentFileCount

  return (
    <div className="w-full">
      <div
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition ${
          isDragging
            ? 'border-blue-500 bg-blue-50'
            : 'border-gray-300 hover:border-gray-400'
        } ${uploading ? 'opacity-50 cursor-not-allowed' : ''}`}
      >
        <div className="flex flex-col items-center gap-3">
          <FiUpload className="text-3xl text-gray-400" />
          <div>
            <p className="text-lg font-semibold text-gray-700">
              Drop PDF here or click to upload
            </p>
            <p className="text-sm text-gray-500">
              {remainingSlots} of {maxFiles} slots remaining
            </p>
          </div>
          <input
            type="file"
            accept=".pdf"
            onChange={handleFileInput}
            disabled={uploading || remainingSlots === 0}
            className="hidden"
            id="pdf-input"
          />
          <label
            htmlFor="pdf-input"
            className={`px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 transition cursor-pointer ${
              uploading || remainingSlots === 0
                ? 'opacity-50 cursor-not-allowed'
                : ''
            }`}
          >
            {uploading ? 'Uploading...' : 'Select File'}
          </label>
        </div>
      </div>
    </div>
  )
}

interface DocumentListProps {
  documents: Array<{
    doc_id: string
    filename: string
    chunks: number
    uploaded_at: string
  }>
  onDelete: (docId: string) => void
  deleting: string | null
}

export const DocumentList: React.FC<DocumentListProps> = ({
  documents,
  onDelete,
  deleting,
}) => {
  if (documents.length === 0) {
    return (
      <div className="text-center py-8 text-gray-500">
        <p>No documents uploaded yet</p>
      </div>
    )
  }

  return (
    <div className="space-y-3">
      {documents.map((doc) => (
        <div
          key={doc.doc_id}
          className="flex items-center justify-between p-4 bg-gray-50 rounded-lg border border-gray-200 hover:border-gray-300 transition"
        >
          <div className="flex items-center gap-3 flex-1">
            <FiFile className="text-gray-400" />
            <div className="min-w-0">
              <p className="font-medium text-gray-700 truncate">
                {doc.filename}
              </p>
              <p className="text-sm text-gray-500">
                {doc.chunks} chunks • {new Date(doc.uploaded_at).toLocaleDateString()}
              </p>
            </div>
          </div>
          <button
            onClick={() => onDelete(doc.doc_id)}
            disabled={deleting === doc.doc_id}
            className="p-2 text-red-500 hover:bg-red-50 rounded transition disabled:opacity-50"
            title="Delete document"
          >
            {deleting === doc.doc_id ? (
              <span className="text-sm">Deleting...</span>
            ) : (
              <FiX size={20} />
            )}
          </button>
        </div>
      ))}
    </div>
  )
}
