import React, { useState } from 'react'
import './App.css'

function App() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleSearch = async (e) => {
    e.preventDefault()
    if (!query.trim()) return

    setLoading(true)
    try {
      // This would connect to our AI engine
      // For now, we'll simulate a response
      setTimeout(() => {
        setResults({
          summary: "This is a simulated AI summary of your query.",
          citations: [
            { title: "Example Source 1", url: "https://example.com/1" },
            { title: "Example Source 2", url: "https://example.com/2" }
          ]
        })
        setLoading(false)
      }, 1000)
    } catch (error) {
      console.error('Search error:', error)
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>AI Browser Assistant</h1>
      </header>
      
      <main className="app-main">
        <form onSubmit={handleSearch} className="search-form">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask me anything..."
            className="search-input"
          />
          <button type="submit" disabled={loading} className="search-button">
            {loading ? 'Thinking...' : 'Ask'}
          </button>
        </form>
        
        {results && (
          <div className="results">
            <div className="summary">
              <h2>Summary</h2>
              <p>{results.summary}</p>
            </div>
            
            <div className="citations">
              <h3>Sources</h3>
              <ul>
                {results.citations.map((citation, index) => (
                  <li key={index}>
                    <a href={citation.url} target="_blank" rel="noopener noreferrer">
                      {citation.title}
                    </a>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

export default App