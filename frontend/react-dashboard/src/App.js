import React, { useEffect, useState } from 'react';
import PriceChart from './components/PriceChart';
import EventTable from './components/EventTable';
import Filters from './components/Filters';
import { fetchPrices, fetchEvents } from './api';

function App() {
  const [prices, setPrices] = useState([]);
  const [events, setEvents] = useState([]);

  useEffect(() => {
    fetchPrices().then(setPrices);
    fetchEvents().then(setEvents);
  }, []);

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold">Brent Oil Change Point Dashboard</h1>
      <Filters />
      <PriceChart data={prices} events={events} />
      <EventTable events={events} />
    </div>
  );
}

export default App;
