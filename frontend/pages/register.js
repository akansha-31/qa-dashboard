import { useState } from 'react'

export default function Register(){
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [msg, setMsg] = useState('')

  function submit(e){
    e.preventDefault()
    fetch('http://localhost:8000/api/register', {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({ username, password })
    }).then(async r=>{
      if(r.ok){
        setMsg('Registered, you can login')
        // optionally redirect to login
        window.location.href = '/login'
      } else {
        setMsg('Register failed')
      }
    })
  }

  return (
    <div style={{display:'flex',justifyContent:'center',alignItems:'center',minHeight:'60vh'}}>
      <div className="card" style={{maxWidth:400}}>
        <h1>Register</h1>
        <form onSubmit={submit}>
          <div className="form-row">
            <input className="input" value={username} onChange={e=>setUsername(e.target.value)} placeholder="username" />
          </div>
          <div className="form-row">
            <input className="input" type="password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="password" />
          </div>
          <div className="form-row">
            <button className="btn" type="submit">Register</button>
          </div>
        </form>
        {msg && <p className="small">{msg}</p>}
        <p className="small"><a href="/login">Already have an account? Login</a></p>
      </div>
    </div>
  )
}
