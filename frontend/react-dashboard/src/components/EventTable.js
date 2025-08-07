import React from 'react';

const EventTable = ({ events }) => {
  return (
    <div className="mt-6">
      <h2 className="text-lg font-semibold">Key Events</h2>
      <table className="min-w-full table-auto border">
        <thead>
          <tr>
            <th className="px-4 py-2">Date</th>
            <th className="px-4 py-2">Event</th>
          </tr>
        </thead>
        <tbody>
          {events.map((event, idx) => (
            <tr key={idx}>
              <td className="border px-4 py-2">{event.date}</td>
              <td className="border px-4 py-2">{event.name}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default EventTable;