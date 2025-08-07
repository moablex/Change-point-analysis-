import React from 'react';

const Filters = () => {
  return (
    <div className="my-4">
      <label className="mr-2">Date Range:</label>
      <input type="date" className="border mr-2" />
      <input type="date" className="border" />
      <button className="ml-4 px-4 py-1 bg-blue-600 text-white rounded">Apply</button>
    </div>
  );
};

export default Filters;