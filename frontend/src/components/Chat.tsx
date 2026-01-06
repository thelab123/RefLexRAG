import React, { useState } from 'react'
import { FiSend } from 'react-icons/fi'

interface ChatInputProps {
  onSubmit: (query: string) => void
  disabled: boolean
  placeholder?: string
}

export const ChatInput: React.FC<ChatInputProps> = ({
  onSubmit,
  disabled,
  placeholder = 'Ask a question about your documents...',
}) => {
  const [input, setInput] = useState('')

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (input.trim()) {
      onSubmit(input)
      setInput('')
    }
  }

  return (
    <form onSubmit={handleSubmit} className="flex gap-3">
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder={placeholder}
        disabled={disabled}
        className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:bg-gray-100 disabled:cursor-not-allowed"
      />
      <button
        type="submit"
        disabled={disabled || !input.trim()}
        className="px-6 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition disabled:bg-gray-300 disabled:cursor-not-allowed flex items-center gap-2"
      >
        <FiSend />
        Send
      </button>
    </form>
  )
}

interface CitationProps {
  source: string
  page: number
  text: string
}

const Citation: React.FC<CitationProps> = ({ source, page, text }) => (
  <div className="mt-2 p-3 bg-blue-50 border-l-4 border-blue-500 rounded">
    <div className="text-sm font-semibold text-gray-700">
      📄 {source} (Page {page})
    </div>
    <p className="text-sm text-gray-600 mt-1 line-clamp-2">{text}</p>
  </div>
)

interface ChatMessageProps {
  message: {
    id: string
    type: 'question' | 'answer'
    content: string
    citations?: Array<{
      source: string
      page: number
      text: string
    }>
    confidence?: number
    reflection_used?: boolean
  }
}

export const ChatMessage: React.FC<ChatMessageProps> = ({ message }) => {
  const isAnswer = message.type === 'answer'

  return (
    <div className={`flex gap-4 mb-6 ${isAnswer ? '' : 'flex-row-reverse'}`}>
      <div
        className={`flex-1 max-w-2xl ${
          isAnswer ? '' : 'flex flex-row-reverse'
        }`}
      >
        <div
          className={`rounded-lg px-4 py-3 ${
            isAnswer
              ? 'bg-gray-100 text-gray-900'
              : 'bg-blue-500 text-white'
          }`}
        >
          <p className="text-sm leading-relaxed">{message.content}</p>

          {isAnswer && message.citations && message.citations.length > 0 && (
            <div className="mt-4 space-y-2">
              <div className="text-xs font-semibold text-gray-600 uppercase">
                Sources:
              </div>
              {message.citations.map((citation, idx) => (
                <Citation key={idx} {...citation} />
              ))}
            </div>
          )}

          {isAnswer && (
            <div className="mt-4 pt-4 border-t border-gray-300 text-xs text-gray-600">
              <div className="flex items-center justify-between flex-wrap gap-2">
                <div>
                  Confidence:{' '}
                  <span className="font-semibold">
                    {((message.confidence || 0) * 100).toFixed(0)}%
                  </span>
                </div>
                {message.reflection_used && (
                  <div className="bg-purple-100 text-purple-700 px-2 py-1 rounded text-xs">
                    ✨ Refined with reflection
                  </div>
                )}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

interface ChatWindowProps {
  messages: ChatMessageProps['message'][]
  loading: boolean
}

export const ChatWindow: React.FC<ChatWindowProps> = ({
  messages,
  loading,
}) => {
  const messagesEndRef = React.useRef<HTMLDivElement>(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  React.useEffect(() => {
    scrollToBottom()
  }, [messages, loading])

  return (
    <div className="flex-1 overflow-y-auto p-6">
      {messages.length === 0 ? (
        <div className="h-full flex items-center justify-center text-gray-500 text-center">
          <div>
            <p className="text-lg font-semibold mb-2">No messages yet</p>
            <p className="text-sm">
              Upload documents and ask a question to get started
            </p>
          </div>
        </div>
      ) : (
        <div>
          {messages.map((msg) => (
            <ChatMessage key={msg.id} message={msg} />
          ))}
          {loading && (
            <div className="flex gap-4 mb-6">
              <div className="flex-1 max-w-2xl">
                <div className="rounded-lg px-4 py-3 bg-gray-100 animate-pulse">
                  <div className="h-4 bg-gray-300 rounded w-3/4"></div>
                </div>
              </div>
            </div>
          )}
        </div>
      )}
      <div ref={messagesEndRef} />
    </div>
  )
}
