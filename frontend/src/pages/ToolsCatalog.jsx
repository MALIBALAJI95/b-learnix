import React, { useState, useMemo, useRef, useEffect } from 'react';
import { Copy, Check, ExternalLink, BookOpen, X } from 'lucide-react';
import { TOOLS_CATALOG, CATEGORY_LABELS } from '../data/toolsCatalog';
import { copyToClipboard } from '../utils/clipboard';
import './ToolsCatalog.css';

const ToolsCatalog = () => {
  const [copiedToolId, setCopiedToolId] = useState(null);
  const [copyErrorToolId, setCopyErrorToolId] = useState(null);
  const [expandedToolId, setExpandedToolId] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [hoveredToolId, setHoveredToolId] = useState(null);
  const copyTimerRef = useRef(null);

  useEffect(() => {
    return () => {
      if (copyTimerRef.current) {
        clearTimeout(copyTimerRef.current);
      }
    };
  }, []);

  useEffect(() => {
    const handleKeyDown = (event) => {
      if (event.key === 'Escape') {
        setExpandedToolId(null);
        setHoveredToolId(null);
      }
    };

    document.addEventListener('keydown', handleKeyDown);
    return () => document.removeEventListener('keydown', handleKeyDown);
  }, []);

  const handleCopyPrompt = async (tool) => {
    if (copyTimerRef.current) {
      clearTimeout(copyTimerRef.current);
    }

    const copied = await copyToClipboard(tool.master_prompt);
    if (copied) {
      setCopyErrorToolId(null);
      setCopiedToolId(tool.tool_id);

      // Auto-close only if the user has not switched to a different tool prompt.
      copyTimerRef.current = setTimeout(() => {
        setExpandedToolId((current) => (current === tool.tool_id ? null : current));
        setCopiedToolId((current) => (current === tool.tool_id ? null : current));
      }, 1500);
    } else {
      setCopiedToolId(null);
      setCopyErrorToolId(tool.tool_id);
      copyTimerRef.current = setTimeout(() => {
        setCopyErrorToolId((current) => (current === tool.tool_id ? null : current));
      }, 3000);
    }
  };

  const toggleExpanded = (toolId) => {
    setExpandedToolId((current) => (current === toolId ? null : toolId));
  };

  const getCategoryLabel = (category) => CATEGORY_LABELS[category] || category || 'General';

  const filteredTools = useMemo(() => {
    const query = searchQuery.trim().toLowerCase();
    if (!query) {
      return TOOLS_CATALOG;
    }

    return TOOLS_CATALOG.filter((tool) => {
      const categoryLabel = getCategoryLabel(tool.category).toLowerCase();
      return (
        tool.name.toLowerCase().includes(query) ||
        tool.description.toLowerCase().includes(query) ||
        categoryLabel.includes(query)
      );
    });
  }, [searchQuery]);

  return (
    <div className="tools-catalog">
      <div className="catalog-header">
        <h1>AI Teaching Tools Catalog</h1>
        <p className="catalog-subtitle">
          Explore our curated library of {TOOLS_CATALOG.length} AI tools for teachers. Each tool
          comes with a master prompt ready to copy and use in your classroom.
        </p>
      </div>

      <div className="search-container">
        <div className="search-input-box">
          <input
            type="search"
            className="search-box"
            aria-label="Search AI teaching tools"
            placeholder="Search tools by name, description, or category... (e.g., lesson planning, quiz, assessment)"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
          {searchQuery && (
            <button
              type="button"
              className="search-clear-button"
              onClick={() => setSearchQuery('')}
              aria-label="Clear search query"
            >
              <X size={18} aria-hidden="true" />
            </button>
          )}
        </div>
        {searchQuery && (
          <span className="search-results-count" aria-live="polite">
            Showing {filteredTools.length} of {TOOLS_CATALOG.length} tools
          </span>
        )}
      </div>

      <div className="tools-grid">
        {filteredTools.length > 0 ? (
          filteredTools.map((tool) => {
            const isExpanded = expandedToolId === tool.tool_id;
            const isTooltipVisible = hoveredToolId === tool.tool_id;
            const tooltipId = `how-to-use-${tool.tool_id}`;
            const promptSectionId = `prompt-${tool.tool_id}`;

            return (
              <div key={tool.tool_id} className={`tool-card ${isExpanded ? 'expanded' : ''}`}>
                <div className="tool-header">
                  <div className="tool-title-section">
                    <div
                      className="tool-name-wrapper"
                      onMouseEnter={() => setHoveredToolId(tool.tool_id)}
                      onMouseLeave={() => setHoveredToolId(null)}
                    >
                      <h3>
                        <button
                          type="button"
                          className="tool-name-trigger"
                          aria-expanded={isTooltipVisible}
                          aria-describedby={isTooltipVisible ? tooltipId : undefined}
                          onFocus={() => setHoveredToolId(tool.tool_id)}
                          onBlur={() =>
                            setHoveredToolId((current) =>
                              current === tool.tool_id ? null : current
                            )
                          }
                          onClick={() =>
                            setHoveredToolId((current) =>
                              current === tool.tool_id ? null : tool.tool_id
                            )
                          }
                        >
                          {tool.name}
                        </button>
                      </h3>
                      {isTooltipVisible && (
                        <div id={tooltipId} role="tooltip" className="tool-tooltip">
                          <div className="tooltip-title">How to Use:</div>
                          <p className="tooltip-content">
                            {tool.how_to_use.split('\n').map((line, idx) => (
                              <span key={idx}>
                                {line}
                                <br />
                              </span>
                            ))}
                          </p>
                        </div>
                      )}
                    </div>
                    <span className={`category-badge ${tool.category}`}>
                      {getCategoryLabel(tool.category)}
                    </span>
                    {tool.is_free && <span className="free-badge">Free</span>}
                  </div>
                  <div className="tool-links">
                    <a
                      href={tool.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="tool-link"
                      title={`Visit ${tool.name} website`}
                      aria-label={`Visit ${tool.name} website (opens in a new tab)`}
                    >
                      <ExternalLink size={18} aria-hidden="true" />
                    </a>
                    <a
                      href={tool.documentation_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="tool-link"
                      title={`View ${tool.name} documentation`}
                      aria-label={`View ${tool.name} documentation (opens in a new tab)`}
                    >
                      <BookOpen size={18} aria-hidden="true" />
                    </a>
                  </div>
                </div>

                <p className="tool-description">{tool.description}</p>

                <button
                  type="button"
                  className="expand-button"
                  aria-expanded={isExpanded}
                  aria-controls={promptSectionId}
                  onClick={() => toggleExpanded(tool.tool_id)}
                >
                  {isExpanded ? 'Hide Master Prompt' : 'Show Master Prompt'}
                </button>

                {isExpanded && (
                  <div
                    id={promptSectionId}
                    className="prompt-section"
                    role="region"
                    aria-label={`${tool.name} master prompt`}
                  >
                    <div className="prompt-header-row">
                      <div className="prompt-label">{tool.name} — Master Prompt:</div>
                      <button
                        type="button"
                        className="prompt-close-button"
                        onClick={() => setExpandedToolId(null)}
                        aria-label={`Close ${tool.name} master prompt`}
                      >
                        <X size={18} aria-hidden="true" />
                      </button>
                    </div>
                    <div className="prompt-box">
                      <div className="prompt-text">{tool.master_prompt}</div>
                      <button
                        type="button"
                        className="copy-button"
                        onClick={() => handleCopyPrompt(tool)}
                        title="Copy prompt to clipboard"
                      >
                        {copiedToolId === tool.tool_id ? (
                          <>
                            <Check size={16} aria-hidden="true" />
                            <span>Copied!</span>
                          </>
                        ) : (
                          <>
                            <Copy size={16} aria-hidden="true" />
                            <span>Copy Prompt</span>
                          </>
                        )}
                      </button>
                    </div>
                    {copyErrorToolId === tool.tool_id && (
                      <p className="copy-error-message" role="alert">
                        Unable to copy automatically. Please select and copy the prompt text above.
                      </p>
                    )}
                  </div>
                )}
              </div>
            );
          })
        ) : (
          <div className="no-results" role="status">
            <p>No tools found matching &ldquo;{searchQuery}&rdquo;</p>
            <p className="no-results-hint">
              Try searching for different keywords or browse all tools by clearing the search.
            </p>
            <button
              type="button"
              className="reset-search-button"
              onClick={() => setSearchQuery('')}
            >
              Clear Search
            </button>
          </div>
        )}
      </div>

      <div className="catalog-footer">
        <h2>How to Use These Tools</h2>
        <ol className="usage-steps">
          <li>Find the tool that matches your teaching need</li>
          <li>Click the tool website link to access it</li>
          <li>Expand the tool card and copy the Master Prompt</li>
          <li>Paste the prompt directly into the tool</li>
          <li>
            Customize the variables ({'{grade_level}'}, {'{topic}'}, etc.)
          </li>
          <li>Generate your classroom materials</li>
        </ol>

        <div className="developer-credit">
          <p>
            Developed by{' '}
            <a
              href="https://github.com/MALIBALAJI95"
              target="_blank"
              rel="noopener noreferrer"
              className="github-link"
            >
              Balaji Mali
            </a>
          </p>
        </div>
      </div>
    </div>
  );
};

export default ToolsCatalog;
