import MyBookings from './pages/MyBookings'
import Admin from './pages/Admin'
import { Navigate, Route, Routes } from 'react-router-dom'
import { useAuth } from './context/AuthContext'
import Events from './pages/Events'
import Login from './pages/Login'
import Register from './pages/Register'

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
      <Route path="/" element={<Protected><Events /></Protected>} />
      <Route path="/admin" element={<Protected><Admin /></Protected>} />
      <Route path="/my-bookings" element={<Protected><MyBookings /></Protected>} />
    </Routes>
  )
}
