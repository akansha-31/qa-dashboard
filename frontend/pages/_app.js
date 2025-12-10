import '../styles.css'
import { useEffect, useState } from 'react'

function Header(){
  const [token, setToken] = useState(null)
  const [isAdmin, setIsAdmin] = useState(false)
  const [username, setUsername] = useState('')

  useEffect(()=>{
    const t = typeof window !== 'undefined' ? localStorage.getItem('token') : null
    setToken(t)
    if(t){
      try{
        const payload = JSON.parse(atob(t.split('.')[1].replace(/-/g, '+').replace(/_/g, '/')))
        setIsAdmin(!!payload.is_admin)
        setUsername(payload.sub || '')
      }catch(e){
        setIsAdmin(false)
      }
    }
  }, [])

  function logout(){
    localStorage.removeItem('token')
    localStorage.removeItem('is_admin')
    localStorage.removeItem('username')
    window.location.href = '/'
  }

  return (
    <>
      <a href="/">📝 Submit</a>
      <span style={{margin:'0 8px', color:'#d1d5db'}}>|</span>
      <a href="/forum">💬 Forum</a>
      <span style={{margin:'0 8px', color:'#d1d5db'}}>|</span>
      <div className="spacer"></div>
      {token ? (
        <div style={{display:'flex',alignItems:'center',gap:12}}>
          {isAdmin && <div className="admin-badge">🔑 Admin</div>}
          <span className="small">{username}</span>
          <button className="btn ghost" onClick={logout}>Logout</button>
        </div>
      ) : (
        <>
          <a href="/login">Login</a>
          <span style={{margin:'0 8px', color:'#d1d5db'}}>|</span>
          <a href="/register">Register</a>
        </>
      )}
    </>
  )
}

export default function App({ Component, pageProps }) {
  return (
    <>
      <div className="header">
        <div className="container" style={{display:'flex',alignItems:'center'}}>
          <Header />
        </div>
      </div>
      <div className="container" style={{marginTop:12}}>
        <Component {...pageProps} />
      </div>
    </>
  )
}
