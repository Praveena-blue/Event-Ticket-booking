const COLORS = {
  concert: 'bg-pink-100 text-pink-700',
  conference: 'bg-blue-100 text-blue-700',
  sports: 'bg-green-100 text-green-700',
  theatre: 'bg-amber-100 text-amber-700',
}

export default function EventCard({ event, onBook }) {
  const started = new Date(event.date_time) <= new Date()
  const soldOut = event.seats_available === 0
  const disabled = started || soldOut
  const label = started ? 'Started' : soldOut ? 'Sold out' : 'Book'

  return (
    <div className="bg-white rounded-2xl shadow p-5 flex flex-col gap-2">
      <span
        className={`self-start text-xs font-semibold px-2 py-1 rounded-full ${
          COLORS[event.category] || 'bg-gray-100 text-gray-700'
        }`}
      >
        {event.category}
      </span>
      <h3 className="text-lg font-bold text-gray-900">{event.name}</h3>
      <p className="text-sm text-gray-500">📍 {event.venue}</p>
      <p className="text-sm text-gray-500">
        🗓️ {new Date(event.date_time).toLocaleString()}
      </p>
      <div className="flex justify-between items-center mt-2">
        <span className="font-bold text-indigo-600">₹{event.ticket_price}</span>
        <span className="text-sm text-gray-500">{event.seats_available} seats left</span>
      </div>
      <button
        disabled={disabled}
        onClick={() => onBook(event)}
        className="mt-2 bg-indigo-600 text-white rounded-lg py-2 font-semibold hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed"
      >
        {label}
      </button>
    </div>
  )
}