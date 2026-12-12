import { useEffect, useState } from 'react'
import { api } from '../api/client'
import Navbar from '../components/Navbar'

export default function MyBookings() {
  const [bookings, setBookings] = useState([])
  const [events, setEvents] = useState({})
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  async function load() {
    try {
      const list = await api('/api/bookings/me')
      setBookings(list)
      // Upcoming events tell us the event name and whether it has started.
      const upcoming = await api('/api/events')
      setEvents(Object.fromEntries(upcoming.map((e) => [e.id, e])))
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    load()
  }, [])

  async function cancel(booking) {
    setError('')
    setMessage('')
    try {
      await api(`/api/bookings/${booking.id}/cancel`, { method: 'POST' })
      setMessage('Booking cancelled')
      load()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div className="min-h-screen bg-indigo-200">
      <Navbar />
      <div className="max-w-4xl mx-auto p-4">
        <h1 className="text-2xl font-bold text-gray-900 mb-4">My bookings</h1>

        {message && <p className="bg-green-50 text-green-700 rounded-lg p-3 mb-4">{message}</p>}
        {error && <p className="bg-red-50 text-red-600 rounded-lg p-3 mb-4">{error}</p>}

        {bookings.length === 0 ? (
          <p className="text-gray-500">You have no bookings yet.</p>
        ) : (
          <div className="space-y-3">
            {bookings.map((b) => {
              const event = events[b.event_id]
              // Cancel is only offered while the booking is confirmed and the event is upcoming.
              const canCancel = b.status === 'CONFIRMED' && event
              return (
                <div key={b.id} className="bg-white rounded-2xl shadow p-4 flex justify-between items-center">
                  <div>
                    <p className="font-bold text-gray-900">
                      {event ? event.name : `Event #${b.event_id}`}
                    </p>
                    <p className="text-sm text-gray-500">
                      {b.tickets} ticket(s) · ₹{b.total_price} · booked {new Date(b.booked_at).toLocaleString()}
                    </p>
                    <span
                      className={`text-xs font-semibold px-2 py-1 rounded-full ${
                        b.status === 'CONFIRMED' ? 'bg-green-100 text-green-700' : 'bg-gray-200 text-gray-600'
                      }`}
                    >
                      {b.status}
                    </span>
                  </div>
                  {canCancel && (
                    <button onClick={() => cancel(b)} className="text-red-600 border border-red-200 rounded-lg px-3 py-1">
                      Cancel
                    </button>
                  )}
                </div>
              )
            })}
          </div>
        )}
      </div>
    </div>
  )
}