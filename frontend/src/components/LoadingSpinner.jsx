import React from 'react';
import './LoadingSpinner.css';

const LoadingSpinner = ({ message = 'Finding the best tools for you...' }) => {
  return (
    <div className="loading-container" role="status" aria-live="polite">
      <div className="spinner" aria-hidden="true">
        <div className="spinner-circle"></div>
      </div>
      <p className="loading-message">{message}</p>
    </div>
  );
};

export default LoadingSpinner;
