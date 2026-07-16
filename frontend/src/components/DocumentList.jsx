import React from 'react'
import { deleteDocument } from '../api'

export default function DocumentList({ documents, onDelete }) {
  const handleDelete = async (id) => {
    try {
      await deleteDocument(id)
      if (onDelete) onDelete(id)
    } catch (err) {
      alert(err.message)
    }
  }

  if (!documents || documents.length === 0) {
    return (
      <div className="document-list">
        <h3>Uploaded Documents</h3>
        <p className="empty">No documents uploaded yet.</p>
      </div>
    )
  }

  return (
    <div className="document-list">
      <h3>Uploaded Documents</h3>
      {documents.map((doc) => (
        <div key={doc.document_id} className="doc-item">
          <div className="doc-info">
            <span className="doc-name">{doc.file_name}</span>
            <span className="doc-meta">
              {doc.source_type} &middot; {doc.chunk_count} chunks
            </span>
          </div>
          <button
            className="doc-delete"
            onClick={() => handleDelete(doc.document_id)}
          >
            &times;
          </button>
        </div>
      ))}
    </div>
  )
}
