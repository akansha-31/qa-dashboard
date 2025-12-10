import { useState } from 'react'

export default function CommentBox({questionId, onPost}){
  const [text, setText] = useState('')
  return (
    <div style={{marginTop:8}}>
      <textarea className="input" rows={2} value={text} onChange={e=>setText(e.target.value)} placeholder="Write a reply..." />
      <div style={{marginTop:6}}>
        <button className="btn" onClick={()=>onPost(questionId, text, setText)}>Reply</button>
      </div>
    </div>
  )
}
