import { useState } from 'react'

export default function Home() {
  const [message, setMessage] = useState('')
  const [status, setStatus] = useState(null)

  async function submit(e) {
    e.preventDefault()
    if (!message.trim()) {
      setStatus('Please enter a question')
      return
    }

    try {
      const res = await fetch('http://localhost:8000/api/questions', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message }) // send as JSON
      })

      if (res.ok) {
        setStatus('Submitted')
        setMessage('')
      } else {
        const err = await res.json().catch(() => null)
        setStatus(err?.detail || 'Error submitting')
      }
    } catch (error) {
      console.error(error)
      setStatus('Network error')
    }
  }

  return (
    <div className="card">
      <h1>Submit a Question</h1>
      <form onSubmit={submit}>
        <div className="form-row">
          <textarea
            className="input"
            rows={4}
            value={message}
            onChange={e => setMessage(e.target.value)}
            placeholder="Write your question here..."
          />
        </div>
        <div className="form-row">
          <button className="btn" type="submit">Submit</button>
        </div>
      </form>
      {status && <p className="small">{status}</p>}
      <p className="small"><a href="/forum">Go to Forum</a></p>
    </div>
  )
}
