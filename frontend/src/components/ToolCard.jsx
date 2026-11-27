import React, { useState, useRef, useEffect } from 'react';
import { ChevronDown, ChevronUp, ExternalLink, Copy, Check } from 'lucide-react';
import { copyToClipboard } from '../utils/clipboard';
import './ToolCard.css';

const ToolCard = ({ tool }) => {
  const [expanded, setExpanded] = useState(false);
  const [activeTab, setActiveTab] = useState('steps');
  const [copiedPrompt, setCopiedPrompt] = useState(null);
  const copyTimerRef = useRef(null);

  useEffect(() => {
    return () => {
      if (copyTimerRef.current) {
        clearTimeout(copyTimerRef.current);
      }
    };
  }, []);

  const handleCopyPrompt = async (promptText, index) => {
    if (copyTimerRef.current) {
      clearTimeout(copyTimerRef.current);
    }

    const copied = await copyToClipboard(promptText);
    if (copied) {
      setCopiedPrompt(index);
      copyTimerRef.current = setTimeout(() => setCopiedPrompt(null), 2000);
    }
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
            aria-label={`Visit ${tool.name} (opens in a new tab)`}
            onClick={(e) => e.stopPropagation()}
          >
            <ExternalLink size={16} aria-hidden="true" />
            Visit
          </a>
          <button
            type="button"
            className="expand-button"
            aria-expanded={expanded}
            aria-label={expanded ? `Collapse ${tool.name} details` : `Expand ${tool.name} details`}
            onClick={(e) => {
              e.stopPropagation();
              setExpanded(!expanded);
            }}
          >
            {expanded ? (
              <ChevronUp size={20} aria-hidden="true" />
            ) : (
              <ChevronDown size={20} aria-hidden="true" />
            )}
          </button>
        </div>
      </div>

      {expanded && (
        <div className="tool-details">
          <div className="tabs" role="tablist" aria-label={`${tool.name} details`}>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'steps'}
              className={`tab ${activeTab === 'steps' ? 'active' : ''}`}
              onClick={() => setActiveTab('steps')}
            >
              Step-by-Step
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'prompts'}
              className={`tab ${activeTab === 'prompts' ? 'active' : ''}`}
              onClick={() => setActiveTab('prompts')}
            >
              Prompt Templates
            </button>
          </div>

          {activeTab === 'steps' && (
            <div className="tab-content" role="tabpanel">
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
            <div className="tab-content" role="tabpanel">
              {prompts.length > 0 ? (
                <div className="prompts-list">
                  {prompts.map((prompt, index) => (
                    <div key={index} className="prompt">
                      <div className="prompt-header">
                        <h4 className="prompt-title">{prompt.title}</h4>
                        <button
                          type="button"
                          className="copy-button"
                          onClick={() => handleCopyPrompt(prompt.template, index)}
                          title="Copy prompt"
                          aria-label={`Copy ${prompt.title} prompt`}
                        >
                          {copiedPrompt === index ? (
                            <Check size={16} aria-hidden="true" />
                          ) : (
                            <Copy size={16} aria-hidden="true" />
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
