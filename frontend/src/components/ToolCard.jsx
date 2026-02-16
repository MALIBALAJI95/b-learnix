import React, { useState } from 'react';
import { ChevronDown, ChevronUp, ExternalLink, Copy, Check } from 'lucide-react';
import './ToolCard.css';

const ToolCard = ({ tool }) => {
  const [expanded, setExpanded] = useState(false);
  const [activeTab, setActiveTab] = useState('steps');
  const [copiedPrompt, setCopiedPrompt] = useState(null);

  const handleCopyPrompt = (promptText, index) => {
    navigator.clipboard.writeText(promptText);
    setCopiedPrompt(index);
    setTimeout(() => setCopiedPrompt(null), 2000);
  };

  const tags = tool.tags || [];
  const steps = tool.steps || [];
  const prompts = tool.prompt_templates || [];

  return (
    <div className="tool-card">
      <div className="tool-header" onClick={() => setExpanded(!expanded)}>
        <div className="tool-info">
          <h3 className="tool-name">{tool.name}</h3>
          <p className="tool-description">{tool.description}</p>
          <div className="tool-meta">
            <span className="category-badge">{tool.category}</span>
            {tool.is_free && <span className="free-badge">Free</span>}
          </div>
        </div>
        <div className="tool-actions">
          <a
            href={tool.url}
            target="_blank"
            rel="noopener noreferrer"
            className="visit-button"
            onClick={(e) => e.stopPropagation()}
          >
            <ExternalLink size={16} />
            Visit
          </a>
          <button className="expand-button">
            {expanded ? <ChevronUp size={20} /> : <ChevronDown size={20} />}
          </button>
        </div>
      </div>

      {expanded && (
        <div className="tool-details">
          <div className="tabs">
            <button
              className={`tab ${activeTab === 'steps' ? 'active' : ''}`}
              onClick={() => setActiveTab('steps')}
            >
              Step-by-Step
            </button>
            <button
              className={`tab ${activeTab === 'prompts' ? 'active' : ''}`}
              onClick={() => setActiveTab('prompts')}
            >
              Prompt Templates
            </button>
          </div>

          {activeTab === 'steps' && (
            <div className="tab-content">
              {steps.length > 0 ? (
                <div className="steps-list">
                  {steps.map((step, index) => (
                    <div key={index} className="step">
                      <div className="step-number">{index + 1}</div>
                      <div className="step-content">
                        <h4 className="step-title">{step.title}</h4>
                        <p className="step-description">{step.description}</p>
                      </div>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="no-content">No step-by-step guide available</p>
              )}
            </div>
          )}

          {activeTab === 'prompts' && (
            <div className="tab-content">
              {prompts.length > 0 ? (
                <div className="prompts-list">
                  {prompts.map((prompt, index) => (
                    <div key={index} className="prompt">
                      <div className="prompt-header">
                        <h4 className="prompt-title">{prompt.title}</h4>
                        <button
                          className="copy-button"
                          onClick={() => handleCopyPrompt(prompt.template, index)}
                          title="Copy prompt"
                        >
                          {copiedPrompt === index ? (
                            <Check size={16} />
                          ) : (
                            <Copy size={16} />
                          )}
                        </button>
                      </div>
                      <p className="prompt-description">{prompt.description}</p>
                      <pre className="prompt-template">{prompt.template}</pre>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="no-content">No prompt templates available</p>
              )}
            </div>
          )}

          {tags.length > 0 && (
            <div className="tool-tags">
              {tags.map((tag, index) => (
                <span key={index} className="tag">
                  {tag}
                </span>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default ToolCard;
