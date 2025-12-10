import { useEffect, useState, useRef } from 'react'
import CommentBox from '../components/CommentBox'

export default function Forum() {
  const [questions, setQuestions] = useState([])
  const wsRef = useRef(null)

  // Sort questions: escalated first, then newest
  function sortQuestions(list) {
    return (list || []).slice().sort((a, b) => {
      if (!!a.escalated !== !!b.escalated) return (b.escalated ? 1 : 0) - (a.escalated ? 1 : 0)
      const ta = new Date(a.timestamp).getTime()
      const tb = new Date(b.timestamp).getTime()
      return tb - ta
    })
  }

  useEffect(() => {
    // Fetch questions + comments
    fetch('http://localhost:8000/api/questions')
      .then(r => r.json())
      .then(list => {
        Promise.all(
          list.map(async q => {
            const cs = await fetch(`http://localhost:8000/api/questions/${q.id}/comments`)
              .then(r => r.json())
              .catch(() => [])
            q.comments = cs
            return q
          })
        ).then(full => setQuestions(sortQuestions(full)))
      })

    // WebSocket connection
    const ws = new WebSocket('ws://localhost:8000/ws')
    ws.onopen = () => console.log('ws open')
    ws.onmessage = e => {
      try {
        const data = JSON.parse(e.data)
        if (data.type === 'new_question') {
          data.question.comments = []
          setQuestions(prev => sortQuestions([data.question, ...prev]))
        } else if (data.type === 'updated_question') {
          setQuestions(prev =>
            sortQuestions(
              prev.map(q =>
                q.id === data.question.id
                  ? { ...q, ...data.question, comments: q.comments || [] }
                  : q
              )
            )
          )
        } else if (data.type === 'new_comment') {
          setQuestions(prev =>
            sortQuestions(
              prev.map(q =>
                q.id === data.comment.question_id
                  ? { ...q, comments: [...(q.comments || []), data.comment] }
                  : q
              )
            )
          )
        }
      } catch (err) {
        console.error(err)
      }
    }
    wsRef.current = ws
    return () => ws.close()
  }, [])

  async function escalate(id) {
    try {
      const token = localStorage.getItem('token')
      const res = await fetch(`http://localhost:8000/api/questions/${id}/escalate`, {
        method: 'POST',
        headers: {
          Authorization: token ? `Bearer ${token}` : '',
          'Content-Type': 'application/json',
        },
      })
      if (!res.ok) {
        const err = await res.json().catch(() => null)
        alert(err?.detail || 'Could not escalate question')
        return
      }
      const updatedQuestion = await res.json()
      setQuestions(prev =>
        sortQuestions(
          prev.map(q =>
            q.id === updatedQuestion.id
              ? { ...q, ...updatedQuestion, comments: q.comments || [] }
              : q
          )
        )
      )
    } catch (error) {
      console.error('Error escalating question:', error)
      alert('Network error. Please try again.')
    }
  }

  async function postComment(questionId, message, setLocal) {
    if (!message?.trim()) return
    const body = JSON.stringify({ message })
    const res = await fetch(
      `http://localhost:8000/api/questions/${questionId}/comments`,
      { method: 'POST', headers: { 'Content-Type': 'application/json' }, body }
    )
    if (res.ok) {
      const newComment = await res.json()
      setLocal('')
      // Optimistic update
      setQuestions(prev =>
        prev.map(q =>
          q.id === questionId
            ? { ...q, comments: [...(q.comments || []), newComment] }
            : q
        )
      )
    } else {
      alert('Could not post comment')
    }
  }

  async function markAnswered(id) {
    // Prevent marking again if already answered
    const question = questions.find(q => q.id === id)
    if (!question || question.status === 'Answered') return

    let token = localStorage.getItem('token')
    if (!token) token = prompt('Admin token (leave blank to cancel)')
    if (!token) return

    const res = await fetch(`http://localhost:8000/api/questions/${id}/answer`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}` },
    })
    if (res.ok) {
      const updatedQuestion = await res.json()
      setQuestions(prev =>
        sortQuestions(
          prev.map(q =>
            q.id === updatedQuestion.id
              ? { ...q, ...updatedQuestion, comments: q.comments || [] }
              : q
          )
        )
      )
    }
  }

  return (
    <div>
      <h1>Forum</h1>
      <div className="card">
        {questions.length === 0 && <p className="small">No questions yet</p>}
        <ul className="question-list">
          {questions.map(q => (
            <li key={q.id} className={`question-item card ${q.escalated ? 'escalated' : ''}`}>
              <div className="question-meta">
                <strong>{q.status}</strong> {q.escalated ? ' 🚨' : ''}
                <span className="small">• {new Date(q.timestamp).toLocaleString()}</span>
              </div>
              <div className="question-message">{q.message}</div>
              <div>
                <button
                  className="btn ghost"
                  onClick={() => escalate(q.id)}
                  disabled={q.status === 'Answered'}
                >
                  Toggle Escalate
                </button>
                {localStorage.getItem('token') && localStorage.getItem('is_admin') === '1' && (
                    <button
                      className="btn"
                      onClick={() => markAnswered(q.id)}
                      style={{ marginLeft: 8 }}
                      disabled={q.status === 'Answered'}
                    >
                      Mark Answered
                    </button>
                  )}
              </div>
              <div style={{ marginTop: 10 }}>
                <div className="small">Replies:</div>
                <ul style={{ paddingLeft: 12 }}>
                  {(q.comments || []).map(c => (
                    <li key={c.id} className="small">
                      {new Date(c.timestamp).toLocaleString()} — {c.message}
                    </li>
                  ))}
                </ul>
                <CommentBox questionId={q.id} onPost={postComment} />
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}
