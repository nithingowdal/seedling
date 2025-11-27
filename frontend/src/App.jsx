import React, { useState } from 'react';
import './index.css';

function App() {
  const [repoUrl, setRepoUrl] = useState('');
  const [issueNumber, setIssueNumber] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const analyzeIssue = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          repo_url: repoUrl,
          issue_number: parseInt(issueNumber),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Failed to analyze issue');
      }

      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <header className="header">
        <h1>GitHub Issue Assistant</h1>
        <p>AI-Powered Analysis & Prioritization</p>
      </header>

      <main>
        <form onSubmit={analyzeIssue} className="search-form">
          <div className="input-group">
            <label htmlFor="repoUrl">Repository URL</label>
            <input
              id="repoUrl"
              type="url"
              placeholder="https://github.com/owner/repo"
              value={repoUrl}
              onChange={(e) => setRepoUrl(e.target.value)}
              required
            />
          </div>
          <div className="input-group">
            <label htmlFor="issueNumber">Issue Number</label>
            <input
              id="issueNumber"
              type="number"
              placeholder="123"
              value={issueNumber}
              onChange={(e) => setIssueNumber(e.target.value)}
              required
            />
          </div>
          <button type="submit" disabled={loading} className="analyze-btn">
            {loading ? 'Analyzing...' : 'Analyze Issue'}
          </button>
        </form>

        {error && (
          <div className="error-message">
            <p>Error: {error}</p>
          </div>
        )}

        {result && (
          <div className="result-card">
            <div className="result-header">
              <span className={`badge type-${result.type}`}>{result.type}</span>
              <span className={`badge priority-${result.priority_score}`}>
                Priority: {result.priority_score}/5
              </span>
            </div>

            <h2>Summary</h2>
            <p className="summary-text">{result.summary}</p>

            <div className="details-grid">
              <div className="detail-item">
                <h3>Impact</h3>
                <p>{result.potential_impact}</p>
              </div>
              <div className="detail-item">
                <h3>Justification</h3>
                <p>{result.priority_justification}</p>
              </div>
            </div>

            <div className="labels-section">
              <h3>Suggested Labels</h3>
              <div className="labels-list">
                {result.suggested_labels.map((label, index) => (
                  <span key={index} className="github-label">
                    {label}
                  </span>
                ))}
              </div>
            </div>

            <div className="actions-section" style={{ marginTop: '2rem', borderTop: '1px solid var(--border-color)', paddingTop: '1rem' }}>
              <button
                onClick={() => navigator.clipboard.writeText(JSON.stringify(result, null, 2))}
                className="copy-btn"
                style={{
                  background: 'transparent',
                  border: '1px solid var(--border-color)',
                  padding: '0.5rem 1rem',
                  borderRadius: '0.5rem',
                  cursor: 'pointer',
                  color: 'var(--text-secondary)',
                  fontSize: '0.9rem',
                  display: 'flex',
                  alignItems: 'center',
                  gap: '0.5rem'
                }}
              >
                📋 Copy Analysis JSON
              </button>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
