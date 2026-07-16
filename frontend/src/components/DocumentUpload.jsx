import React, { useState } from 'react'
import { uploadFile } from '../api'

export default function DocumentUpload({ onUploadSuccess }) {
  const [file, setFile] = useState(null)
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!file) return
    setUploading(true)
    setError('')
    try {
      const result = await uploadFile(file)
      setFile(null)
      if (onUploadSuccess) onUploadSuccess(result)
    } catch (err) {
      setError(err.message)
    } finally {
      setUploading(false)
    }
  }

  return (
    <form className="upload-form" onSubmit={handleSubmit}>
      <h3>Upload Document</h3>
      <input
        type="file"
        accept=".xlsx,.pdf"
        onChange={(e) => setFile(e.target.files[0])}
        disabled={uploading}
      />
      <button type="submit" disabled={!file || uploading}>
        {uploading ? 'Uploading...' : 'Upload'}
      </button>
      {error && <p className="error">{error}</p>}
    </form>
  )
}
