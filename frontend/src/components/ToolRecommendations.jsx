import React from 'react';
import ToolCard from './ToolCard';
import './ToolRecommendations.css';

const ToolRecommendations = ({ tools = [] }) => {
  const bestTool = tools?.[0];

  if (!bestTool) {
    return (
      <div className="tool-recommendations">
        <p className="no-tools">No tools recommended. Try a different search.</p>
      </div>
    );
  }

  return (
    <div className="tool-recommendations">
      <div className="tools-list">
        <ToolCard tool={bestTool} />
      </div>
    </div>
  );
};

export default ToolRecommendations;
