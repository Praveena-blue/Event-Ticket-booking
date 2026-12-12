import { Navigate, Route, Routes } from 'react-router-dom'
import { useAuth } from './context/AuthContext'
import Login from './pages/Login'
import Register from './pages/Register'

// Temporary home page. We replace it with the real events page next.
function Home() {
  const { user, logout } = useAuth()
  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold">Logged in as {user?.role}</h1>
      <button onClick={logout} className="mt-4 px-4 py-2 bg-gray-800 text-white rounded-lg">
        Log out
      </button>
    </div>
  )
}

// Sends people without a token to the login page.
function Protected({ children }) {
  const { user } = useAuth()
  return user ? children : <Navigate to="/login" replace />
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/" element={<Protected><Home /></Protected>} />
    </Routes>
  )
}