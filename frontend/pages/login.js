import { useState } from 'react'

export default function Login(){
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [msg, setMsg] = useState('')

  function submit(e){
    e.preventDefault()
    fetch('http://localhost:8000/api/login', {
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body: JSON.stringify({ username, password })
    }).then(async r=>{
      if(r.ok){
        const data = await r.json()
        setMsg('Logged in — token stored in localStorage')
        localStorage.setItem('token', data.access_token)
        try{
          const payload = JSON.parse(atob(data.access_token.split('.')[1].replace(/-/g, '+').replace(/_/g, '/')))
          localStorage.setItem('is_admin', payload.is_admin ? '1' : '0')
          localStorage.setItem('username', payload.sub || '')
        }catch(e){/* ignore */}
        // redirect to forum after login
        window.location.href = '/forum'
      } else {
        setMsg('Login failed')
      }
    })
  }

  return (
    <div style={{display:'flex',justifyContent:'center',alignItems:'center',minHeight:'60vh'}}>
      <div className="card" style={{maxWidth:400}}>
        <h1>Login</h1>
        <form onSubmit={submit}>
          <div className="form-row">
            <input className="input" value={username} onChange={e=>setUsername(e.target.value)} placeholder="username" />
          </div>
          <div className="form-row">
            <input className="input" type="password" value={password} onChange={e=>setPassword(e.target.value)} placeholder="password" />
          </div>
          <div className="form-row">
            <button className="btn" type="submit">Login</button>
          </div>
        </form>
        {msg && <p className="small">{msg}</p>}
        <p className="small"><a href="/register">Don't have an account? Register</a></p>
      </div>
    </div>
  )
}
