import { createContext, useContext, useState } from 'react'
import { api, getToken, setToken } from '../api/client'

const AuthContext = createContext(null)

// Reads the role from the JWT payload so the UI can show admin-only screens.
function readUser(token) {
  if (!token) return null
  try {
    const payload = JSON.parse(atob(token.split('.')[1]))
    return { id: payload.sub, role: payload.role }
  } catch {
    return null
  }
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => readUser(getToken()))

  async function login(email, password) {
    const data = await api('/api/auth/login', {
      method: 'POST',
      body: { email, password },
    })
    setToken(data.access_token)
    setUser(readUser(data.access_token))
  }

  async function register(name, email, password) {
    await api('/api/auth/register', {
      method: 'POST',
      body: { name, email, password },
    })
    await login(email, password)
  }

  function logout() {
    setToken(null)
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ user, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  return useContext(AuthContext)
}