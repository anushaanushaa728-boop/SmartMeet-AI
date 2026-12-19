
import { useState } from 'react'
import './App.css'

function App() {
  const [file, setFile] = useState(null)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleFileChange = (event) => {
    const selectedFile = event.target.files?.[0] || null

    setFile(selectedFile)
    setResult(null)
    setError('')
  }

  const handleAnalyze = async () => {
    if (!file) {
      setError('Please select a JSON transcript or audio file first.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const fileName = file.name.toLowerCase()
      const isJson = fileName.endsWith('.json')

      let response

      if (isJson) {
        // JSON transcript analysis
        const fileText = await file.text()
        const meetingData = JSON.parse(fileText)

        response = await fetch(
          'http://127.0.0.1:8000/api/analyze',
          {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json'
            },
            body: JSON.stringify(meetingData)
          }
        )
      } else {
        // Audio transcription and analysis
        const allowedAudioExtensions = [
          '.mp3',
          '.wav',
          '.m4a',
          '.ogg',
          '.flac'
        ]

        const isSupportedAudio = allowedAudioExtensions.some(
          (extension) => fileName.endsWith(extension)
        )

        if (!isSupportedAudio) {
          throw new Error(
            'Unsupported file. Please select JSON, MP3, WAV, M4A, OGG or FLAC.'
          )
        }

        const formData = new FormData()
        formData.append('file', file)

        response = await fetch(
          'http://127.0.0.1:8000/api/transcribe',
          {
            method: 'POST',
            body: formData
          }
        )
      }

      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          data.detail || 'Meeting analysis failed.'
        )
      }

      setResult(data)

    } catch (err) {
      setError(
        err instanceof SyntaxError
          ? 'Invalid JSON file. Please select a valid transcript.'
          : err.message || 'Could not connect to the Python API.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <aside className="sidebar">
        <h2 className="logo">
          SmartMeet<span> AI</span>
        </h2>

        <nav>
          <a className="active" href="#dashboard">Dashboard</a>
          <a href="#upload">Upload Meeting</a>
          <a href="#transcript">Transcript</a>
          <a href="#summary">Meeting Summary</a>
          <a href="#decisions">Decisions</a>
        </nav>

        <div className="sidebar-bottom">
          <p>Kannada + English</p>
          <small>Mixed-Speech Intelligence</small>
        </div>
      </aside>

      <main className="main-content" id="dashboard">
        <header className="topbar">
          <div>
            <h1>Meeting Dashboard</h1>
            <p>Welcome to SmartMeet AI</p>
          </div>

          <div className="profile">SM</div>
        </header>

        <section className="welcome">
          <div>
            <p className="eyebrow">
              INTELLIGENT MEETING ASSISTANT
            </p>

            <h2>Turn conversations into clear decisions.</h2>

            <p>
              Analyze Kannada-English meeting transcripts,
              extract decisions and verify them using transcript evidence.
            </p>
          </div>

          <div className="welcome-icon">🎙️</div>
        </section>

        <section className="stats">
          <div className="stat-card">
            <span>📋</span>
            <h3>Meeting Segments</h3>
            <strong>{result?.total_segments ?? 0}</strong>
          </div>

          <div className="stat-card">
            <span>🎯</span>
            <h3>Extracted Decisions</h3>
            <strong>{result?.total_decisions ?? 0}</strong>
          </div>

          <div className="stat-card">
            <span>📁</span>
            <h3>Uploaded File</h3>
            <strong>{file ? '1' : '0'}</strong>
          </div>
        </section>

        <section className="upload-section" id="upload">
          <h2>Upload Meeting Transcript or Audio</h2>

          <p>
            Select a JSON transcript or meeting audio recording.
          </p>

          <label className="upload-box">
            <span className="upload-icon">📄</span>

            <strong>Select your transcript or audio file</strong>

            <p>
              Supported formats: JSON, MP3, WAV, M4A, OGG, FLAC
            </p>

            <input
              type="file"
              accept=".json,.mp3,.wav,.m4a,.ogg,.flac,application/json,audio/*"
              onChange={handleFileChange}
            />

            <span className="upload-button">Browse Files</span>
          </label>

          {file && (
            <p className="file-selected">
              Selected: {file.name}
            </p>
          )}

          <button
            onClick={handleAnalyze}
            disabled={loading || !file}
            style={{
              marginTop: '18px',
              padding: '12px 24px',
              border: 'none',
              borderRadius: '8px',
              background: '#7254d6',
              color: 'white',
              cursor: loading || !file ? 'not-allowed' : 'pointer',
              opacity: loading || !file ? 0.6 : 1
            }}
          >
            {loading ? 'Processing Meeting...' : 'Analyze Meeting'}
          </button>

          {error && (
            <p style={{ color: '#d33', marginTop: '15px' }}>
              {error}
            </p>
          )}

          {result && (
            <p style={{ color: '#23845b', marginTop: '15px' }}>
              Meeting analyzed successfully!
            </p>
          )}
        </section>

        <section className="results-grid">
          <div className="result-card" id="transcript">
            <h2>📄 Meeting Transcript</h2>

            {result?.transcript?.length ? (
              result.transcript.map((segment) => (
                <p key={segment.segment_id}>
                  <strong>{segment.speaker_id}:</strong>{' '}
                  {segment.text}
                </p>
              ))
            ) : (
              <p>
                Your meeting transcript will appear here after analysis.
              </p>
            )}

            <span className="status">
              {result ? 'Transcript processed' : 'Waiting for transcript'}
            </span>
          </div>

          <div className="result-card" id="summary">
            <h2>✨ AI Meeting Summary</h2>

            {result ? (
              <>
                <p>Total segments: {result.total_segments}</p>

                <p>Total decisions: {result.total_decisions}</p>

                <p>
                  Speakers identified:{' '}
                  {Array.isArray(result.speakers)
                    ? result.speakers.length
                    : 'See speaker results'}
                </p>
              </>
            ) : (
              <p>
                Meeting analysis information will appear here.
              </p>
            )}

            <span className="status">
              {result ? 'Analysis completed' : 'Waiting for analysis'}
            </span>
          </div>

          <div className="result-card" id="decisions">
            <h2>🎯 Decisions & Action Items</h2>

            {result?.decisions?.length ? (
              result.decisions.map((decision, index) => (
                <p key={decision.decision_id || index}>
                  <strong>
                    {decision.decision_id || `Decision ${index + 1}`}:
                  </strong>{' '}
                  {decision.decision_text}
                </p>
              ))
            ) : (
              <p>
                Extracted meeting decisions will appear here.
              </p>
            )}

            <span className="status">
              {result ? 'Decisions processed' : 'No decisions yet'}
            </span>
          </div>

          <div className="result-card">
            <h2>🔍 Evidence Verification</h2>

            {result?.verification?.length ? (
              result.verification.map((item, index) => (
                <div key={item.decision_id || index}>
                  <p>
                    <strong>{item.decision_id}:</strong>{' '}
                    {item.decision_text}
                  </p>

                  <p>
                    Status: {item.final_status || item.status}
                  </p>

                  <p>
                    Evidence: {item.evidence || 'No matching evidence'}
                  </p>

                  <p>Confidence: {item.confidence}</p>
                </div>
              ))
            ) : (
              <p>
                Verification results will appear here after analysis.
              </p>
            )}

            <span className="status">
              {result ? 'Verification completed' : 'Not verified'}
            </span>
          </div>
        </section>

        {result && (
          <section
            className="result-card"
            style={{ marginTop: '20px' }}
          >
            <h2>👥 Speaker Identification</h2>

            <pre
              style={{
                color: '#555',
                whiteSpace: 'pre-wrap'
              }}
            >
              {JSON.stringify(result.speakers, null, 2)}
            </pre>
          </section>
        )}

        <footer>
          SmartMeet AI | Kannada-English Mixed-Speech Meeting Minutes
        </footer>
      </main>
    </div>
  )
}

export default App
