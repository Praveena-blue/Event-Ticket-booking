import { useEffect, useState } from 'react'
import { api } from '../api/client'
import BookingModal from '../components/BookingModal'
import EventCard from '../components/EventCard'
import Navbar from '../components/Navbar'

const EMPTY = { name: '', venue: '', category: '', min_price: '', max_price: '' }

export default function Events() {
  const [events, setEvents] = useState([])
  const [filters, setFilters] = useState(EMPTY)
  const [selected, setSelected] = useState(null)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  async function load() {
    try {
      // Only send the filters that have a value.
      const params = new URLSearchParams()
      Object.entries(filters).forEach(([k, v]) => v && params.append(k, v))
      setEvents(await api(`/api/events/search?${params}`))
      setError('')
    } catch (err) {
      setError(err.message)
    }
  }

  // Wait 400 ms after typing stops, so we do not call the API on every key.
  useEffect(() => {
    const timer = setTimeout(load, 400)
    return () => clearTimeout(timer)
  }, [filters])

  function change(e) {
    setFilters({ ...filters, [e.target.name]: e.target.value })
  }

  const input = 'border border-gray-300 rounded-lg px-3 py-2 text-sm text-gray-900'

  return (
    <div className="min-h-screen bg-indigo-200">
      <Navbar />
      <div className="max-w-6xl mx-auto p-4">
        <h1 className="text-2xl font-bold text-gray-900 mb-4">Upcoming events</h1>

        <div className="grid grid-cols-2 md:grid-cols-5 gap-2 mb-6">
          <input name="name" placeholder="Name" value={filters.name} onChange={change} className={input} />
          <input name="venue" placeholder="Venue" value={filters.venue} onChange={change} className={input} />
          <select name="category" value={filters.category} onChange={change} className={input}>
            <option value="">All categories</option>
            <option value="concert">Concert</option>
            <option value="conference">Conference</option>
            <option value="sports">Sports</option>
            <option value="theatre">Theatre</option>
          </select>
          <input name="min_price" type="number" placeholder="Min price" value={filters.min_price} onChange={change} className={input} />
          <input name="max_price" type="number" placeholder="Max price" value={filters.max_price} onChange={change} className={input} />
        </div>

        {message && <p className="bg-green-50 text-green-700 rounded-lg p-3 mb-4">{message}</p>}
        {error && <p className="bg-red-50 text-red-600 rounded-lg p-3 mb-4">{error}</p>}

        {events.length === 0 ? (
          <p className="text-gray-500">No events found.</p>
        ) : (
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {events.map((e) => (
              <EventCard key={e.id} event={e} onBook={setSelected} />
            ))}
          </div>
        )}
      </div>

      {selected && (
        <BookingModal
          event={selected}
          onClose={() => setSelected(null)}
          onBooked={() => {
            setSelected(null)
            setMessage('Booking confirmed! See it in My Bookings.')
            load()
          }}
        />
      )}
    </div>
  )
}