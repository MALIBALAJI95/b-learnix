import React from 'react';
import ToolCard from './ToolCard';
import './ToolRecommendations.css';

const ToolRecommendations = ({ tools = [] }) => {
  if (!tools || tools.length === 0) {
    return (
      <div className="tool-recommendations">
        <p className="no-tools">No tools recommended. Try a different search.</p>
      </div>
    );
  }

  return (
    <div className="tool-recommendations">
      <div className="tools-list">
        {tools.map((tool, index) => (
          <ToolCard key={tool.id || index} tool={tool} />
        ))}
      </div>
    </div>
  );
};

export default ToolRecommendations;
