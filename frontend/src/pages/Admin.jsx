import { useEffect, useState } from 'react'
import { api } from '../api/client'
import Navbar from '../components/Navbar'

const EMPTY = {
  event_code: '',
  name: '',
  venue: '',
  category: 'concert',
  date_time: '',
  ticket_price: '',
  seats_available: '',
}

export default function Admin() {
  const [events, setEvents] = useState([])
  const [form, setForm] = useState(EMPTY)
  const [editingId, setEditingId] = useState(null)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  async function load() {
    try {
      setEvents(await api('/api/events'))
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    load()
  }, [])

  function change(e) {
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  async function save(e) {
    e.preventDefault()
    setError('')
    setMessage('')
    const body = {
      ...form,
      date_time: form.date_time,
      ticket_price: Number(form.ticket_price),
      seats_available: Number(form.seats_available),
    }
    try {
      if (editingId) {
        await api(`/api/events/${editingId}`, { method: 'PUT', body })
        setMessage('Event updated')
      } else {
        await api('/api/events', { method: 'POST', body })
        setMessage('Event created')
      }
      setForm(EMPTY)
      setEditingId(null)
      load()
    } catch (err) {
      setError(err.message)
    }
  }

  function startEdit(event) {
    setEditingId(event.id)
    setForm({
      event_code: event.event_code,
      name: event.name,
      venue: event.venue,
      category: event.category,
      date_time: event.date_time.slice(0, 16),
      ticket_price: event.ticket_price,
      seats_available: event.seats_available,
    })
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }

  async function remove(event) {
    if (!window.confirm(`Delete "${event.name}"?`)) return
    try {
      await api(`/api/events/${event.id}`, { method: 'DELETE' })
      setMessage('Event deleted')
      load()
    } catch (err) {
      setError(err.message)
    }
  }

  async function addSeats(event) {
    const value = window.prompt('How many seats to add?')
    if (!value) return
    try {
      await api(`/api/events/${event.id}/add-seats`, {
        method: 'POST',
        body: { seats: Number(value) },
      })
      setMessage('Seats added')
      load()
    } catch (err) {
      setError(err.message)
    }
  }

  const input = 'border border-gray-300 rounded-lg px-3 py-2 text-sm text-gray-900'

  return (
    <div className="min-h-screen bg-indigo-200">
      <Navbar />
      <div className="max-w-6xl mx-auto p-4">
        <h1 className="text-2xl font-bold text-gray-900 mb-4">Admin panel</h1>

        <form onSubmit={save} className="bg-white rounded-2xl shadow p-5 grid gap-3 md:grid-cols-3 mb-6">
          <input name="event_code" placeholder="Event code" value={form.event_code} onChange={change} required className={input} />
          <input name="name" placeholder="Name" value={form.name} onChange={change} required className={input} />
          <input name="venue" placeholder="Venue" value={form.venue} onChange={change} required className={input} />
          <select name="category" value={form.category} onChange={change} className={input}>
            <option value="concert">Concert</option>
            <option value="conference">Conference</option>
            <option value="sports">Sports</option>
            <option value="theatre">Theatre</option>
          </select>
          <input name="date_time" type="datetime-local" value={form.date_time} onChange={change} required className={input} />
          <input name="ticket_price" type="number" min="0" placeholder="Ticket price" value={form.ticket_price} onChange={change} required className={input} />
          <input name="seats_available" type="number" min="0" placeholder="Seats" value={form.seats_available} onChange={change} required className={input} />
          <button type="submit" className="bg-indigo-600 text-white rounded-lg py-2 font-semibold md:col-span-2">
            {editingId ? 'Update event' : 'Add event'}
          </button>
          {editingId && (
            <button
              type="button"
              onClick={() => { setEditingId(null); setForm(EMPTY) }}
              className="border border-gray-300 rounded-lg py-2 text-gray-700"
            >
              Cancel edit
            </button>
          )}
        </form>

        {message && <p className="bg-green-50 text-green-700 rounded-lg p-3 mb-4">{message}</p>}
        {error && <p className="bg-red-50 text-red-600 rounded-lg p-3 mb-4">{error}</p>}

        <div className="bg-white rounded-2xl shadow overflow-x-auto">
          <table className="w-full text-sm text-left">
            <thead className="bg-gray-100 text-gray-600">
              <tr>
                <th className="p-3">Code</th>
                <th className="p-3">Name</th>
                <th className="p-3">Date</th>
                <th className="p-3">Seats</th>
                <th className="p-3">Actions</th>
              </tr>
            </thead>
            <tbody>
              {events.map((e) => (
                <tr key={e.id} className="border-t">
                  <td className="p-3">{e.event_code}</td>
                  <td className="p-3">{e.name}</td>
                  <td className="p-3">{new Date(e.date_time).toLocaleString()}</td>
                  <td className="p-3">{e.seats_available}</td>
                  <td className="p-3 flex gap-2">
                    <button onClick={() => startEdit(e)} className="text-indigo-600">Edit</button>
                    <button onClick={() => addSeats(e)} className="text-green-600">+Seats</button>
                    <button onClick={() => remove(e)} className="text-red-600">Delete</button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}