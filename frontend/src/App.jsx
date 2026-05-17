import React, { useState } from 'react'

const API_URL = 'http://127.0.0.1:8000/chat'

export default function App() {
  const [form, setForm] = useState({
    message: 'Help me understand my digital habits',
    screen_time_hours: 5,
    unlock_count: 80,
    social_media_hours: 3,
    sleep_hours: 7,
    age_group: 'adult'
  })

  const [response, setResponse] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleChange = (event) => {
    const { name, value } = event.target
    setForm((prev) => ({
      ...prev,
      [name]: ['message', 'age_group'].includes(name) ? value : Number(value)
    }))
  }

  const handleSubmit = async (event) => {
    event.preventDefault()
    setLoading(true)
    setError('')

    try {
      const result = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(form)
      })

      if (!result.ok) {
        throw new Error('Failed to connect to backend')
      }

      const data = await result.json()
      setResponse(data)
    } catch (err) {
      setError(err.message || 'Something went wrong')
    } finally {
      setLoading(false)
    }
  }

  const riskColor = response?.risk_level === 'Low'
    ? '#16a34a'
    : response?.risk_level === 'Moderate'
    ? '#ca8a04'
    : response?.risk_level === 'High'
    ? '#ea580c'
    : '#dc2626'

  return (
    <div className="app-shell">
      <div className="container">
        <div className="left-panel">
          <h1>Digital Addiction Monitor Bot</h1>
          <p className="subtitle">Track screen habits, calculate addiction risk, and get smart recommendations.</p>

          <form onSubmit={handleSubmit} className="card form-card">
            <label>
              Chat Message
              <textarea
                name="message"
                value={form.message}
                onChange={handleChange}
                rows="3"
                placeholder="Ask the bot how to improve your digital habits"
              />
            </label>

            <div className="grid-2">
              <label>
                Screen Time Hours
                <input type="number" step="0.1" name="screen_time_hours" value={form.screen_time_hours} onChange={handleChange} />
              </label>
              <label>
                Unlock Count
                <input type="number" name="unlock_count" value={form.unlock_count} onChange={handleChange} />
              </label>
              <label>
                Social Media Hours
                <input type="number" step="0.1" name="social_media_hours" value={form.social_media_hours} onChange={handleChange} />
              </label>
              <label>
                Sleep Hours
                <input type="number" step="0.1" name="sleep_hours" value={form.sleep_hours} onChange={handleChange} />
              </label>
            </div>

            <label>
              Age Group
              <select name="age_group" value={form.age_group} onChange={handleChange}>
                <option value="teen">Teen</option>
                <option value="adult">Adult</option>
                <option value="senior">Senior</option>
              </select>
            </label>

            <button type="submit" disabled={loading}>
              {loading ? 'Analyzing...' : 'Analyze Now'}
            </button>
          </form>
        </div>

        <div className="right-panel card output-card">
          <h2>Analysis Result</h2>
          {error && <div className="error-box">{error}</div>}
          {!response && !error && <p>Submit your details to see your addiction score and recommendations.</p>}

          {response && (
            <>
              <div className="score-box" style={{ borderColor: riskColor }}>
                <div>
                  <p className="label-text">Risk Level</p>
                  <h3 style={{ color: riskColor }}>{response.risk_level}</h3>
                </div>
                <div>
                  <p className="label-text">Score</p>
                  <h3>{response.score}/100</h3>
                </div>
              </div>

              <div className="bot-reply">
                <h4>Bot Reply</h4>
                <p>{response.reply}</p>
              </div>

              <div className="metrics-box">
                <h4>Your Metrics</h4>
                <ul>
                  <li>Screen Time: {response.metrics.screen_time_hours} hrs</li>
                  <li>Unlock Count: {response.metrics.unlock_count}</li>
                  <li>Social Media: {response.metrics.social_media_hours} hrs</li>
                  <li>Sleep: {response.metrics.sleep_hours} hrs</li>
                </ul>
              </div>

              <div className="recommendation-box">
                <h4>Recommendations</h4>
                <ul>
                  {response.recommendations.map((item, index) => (
                    <li key={index}>{item}</li>
                  ))}
                </ul>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  )
}
