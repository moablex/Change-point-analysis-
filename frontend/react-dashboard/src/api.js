import axios from 'axios';

const API_BASE = 'http://localhost:5000/api';

export const fetchPrices = async () => {
  const res = await axios.get(`${API_BASE}/prices`);
  return res.data;
};

export const fetchEvents = async () => {
  const res = await axios.get(`${API_BASE}/events`);
  return res.data;
};