import React, { useState, useEffect, useCallback } from 'react'
import DocumentUpload from './components/DocumentUpload'
import DocumentList from './components/DocumentList'
import ChatInterface from './components/ChatInterface'
import { getDocuments } from './api'

export default function App() {
  const [documents, setDocuments] = useState([])

  const loadDocuments = useCallback(async () => {
    try {
      const result = await getDocuments()
      setDocuments(result.documents)
    } catch {
      setDocuments([])
    }
  }, [])

  useEffect(() => {
    loadDocuments()
  }, [loadDocuments])

  const handleUploadSuccess = () => {
    loadDocuments()
  }

  const handleDelete = () => {
    loadDocuments()
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>RAG Document Chatbot</h1>
      </header>
      <div className="app-body">
        <aside className="sidebar">
          <DocumentUpload onUploadSuccess={handleUploadSuccess} />
          <DocumentList
            documents={documents}
            onDelete={handleDelete}
          />
        </aside>
        <main className="main-content">
          <ChatInterface />
        </main>
      </div>
    </div>
  )
}
