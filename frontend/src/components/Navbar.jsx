import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function Navbar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  function handleLogout() {
    logout()
    navigate('/login')
  }

  return (
    <nav className="bg-indigo-700 text-white">
      <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between">
        <Link to="/" className="font-bold text-lg">
          🎟️ TicketHub
        </Link>
        <div className="flex items-center gap-4 text-sm">
          <Link to="/">Events</Link>
          <Link to="/my-bookings">My Bookings</Link>
          {user?.role === 'ADMIN' && <Link to="/admin">Admin</Link>}
          <button onClick={handleLogout} className="bg-white/20 px-3 py-1 rounded-lg">
            Log out
          </button>
        </div>
      </div>
    </nav>
  )
}