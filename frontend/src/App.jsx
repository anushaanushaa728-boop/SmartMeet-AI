
import { useState } from 'react'
import './App.css'

function App() {
  const [file, setFile] = useState(null)

  const handleFileChange = (event) => {
    setFile(event.target.files[0])
  }

  return (
    <div className="app">
      <aside className="sidebar">
        <h2 className="logo">SmartMeet<span> AI</span></h2>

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
            <p className="eyebrow">INTELLIGENT MEETING ASSISTANT</p>
            <h2>Turn conversations into clear decisions.</h2>
            <p>
              Transcribe Kannada-English meetings, generate minutes
              and verify every decision using audio evidence.
            </p>
          </div>
          <div className="welcome-icon">🎙️</div>
        </section>

        <section className="stats">
          <div className="stat-card">
            <span>📁</span>
            <h3>Meetings</h3>
            <strong>0</strong>
          </div>
          <div className="stat-card">
            <span>📝</span>
            <h3>Transcripts</h3>
            <strong>0</strong>
          </div>
          <div className="stat-card">
            <span>✅</span>
            <h3>Decisions</h3>
            <strong>0</strong>
          </div>
        </section>

        <section className="upload-section" id="upload">
          <h2>Upload Meeting Audio</h2>
          <p>Upload an audio recording to generate intelligent meeting minutes.</p>

          <label className="upload-box">
            <span className="upload-icon">☁️</span>
            <h3>{file ? file.name : 'Choose an audio file'}</h3>
            <p>Supported formats: WAV, MP3, M4A</p>
            <input
              type="file"
              accept=".wav,.mp3,.m4a,audio/*"
              onChange={handleFileChange}
            />
            <span className="upload-button">Browse Files</span>
          </label>

          {file && (
            <p className="file-selected">
              Selected: {file.name}
            </p>
          )}
        </section>

        <section className="results-grid">
          <div className="result-card" id="transcript">
            <h2>📄 Meeting Transcript</h2>
            <p>Your Kannada-English transcript will appear here after processing.</p>
            <span className="status">Waiting for audio</span>
          </div>

          <div className="result-card" id="summary">
            <h2>✨ AI Meeting Summary</h2>
            <p>Your meeting summary and important discussion points will appear here.</p>
            <span className="status">Waiting for analysis</span>
          </div>

          <div className="result-card" id="decisions">
            <h2>🎯 Decisions & Action Items</h2>
            <p>Important decisions, assigned tasks and deadlines will appear here.</p>
            <span className="status">No decisions yet</span>
          </div>

          <div className="result-card">
            <h2>🔍 Evidence Verification</h2>
            <p>Verify extracted decisions against the original audio recording.</p>
            <span className="status">Not verified</span>
          </div>
        </section>

        <footer>
          SmartMeet AI | Kannada-English Mixed-Speech Meeting Minutes
        </footer>
      </main>
    </div>
  )
}

export default App
