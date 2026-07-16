import React from 'react'

export default function MessageBubble({ message }) {
  const isUser = message.role === 'user'

  return (
    <div className={`message ${isUser ? 'user' : 'assistant'}`}>
      <div className="message-role">{isUser ? 'You' : 'Assistant'}</div>
      <div className="message-content">{message.content}</div>
      {message.sources && message.sources.length > 0 && (
        <div className="message-sources">
          <strong>Sources:</strong>
          <ul>
            {message.sources.map((s, i) => (
              <li key={i}>
                {s.file_name} ({s.source_type})
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
