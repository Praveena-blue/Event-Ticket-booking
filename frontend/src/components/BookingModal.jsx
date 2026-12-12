import { useState } from 'react'
import { api } from '../api/client'

export default function BookingModal({ event, onClose, onBooked }) {
  const [tickets, setTickets] = useState(1)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function confirm() {
    setError('')
    setLoading(true)
    try {
      await api(`/api/events/${event.id}/book`, {
        method: 'POST',
        body: { tickets: Number(tickets) },
      })
      onBooked()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
      <div className="bg-white rounded-2xl p-6 w-full max-w-sm space-y-4">
        <h2 className="text-xl font-bold text-gray-900">Book {event.name}</h2>
        <label className="block text-sm text-gray-600">
          Number of tickets
          <input
            type="number"
            min="1"
            max={event.seats_available}
            value={tickets}
            onChange={(e) => setTickets(e.target.value)}
            className="mt-1 w-full border border-gray-300 rounded-lg px-3 py-2 text-gray-900"
          />
        </label>
        <p className="text-gray-700">
          Total: <b>₹{(event.ticket_price * (Number(tickets) || 0)).toFixed(2)}</b>
        </p>
        {error && <p className="bg-red-50 text-red-600 text-sm rounded-lg p-3">{error}</p>}
        <div className="flex gap-2">
          <button onClick={onClose} className="flex-1 border border-gray-300 rounded-lg py-2 text-gray-700">
            Cancel
          </button>
          <button
            onClick={confirm}
            disabled={loading}
            className="flex-1 bg-indigo-600 text-white rounded-lg py-2 font-semibold disabled:opacity-50"
          >
            {loading ? 'Booking...' : 'Confirm'}
          </button>
        </div>
      </div>
    </div>
  )
}