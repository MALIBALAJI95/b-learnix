import React, { useState, useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { Search, ArrowLeft, CheckCircle, AlertCircle, Zap, ClipboardList, Lightbulb, GraduationCap, FileText } from 'lucide-react';
import ToolRecommendations from '../components/ToolRecommendations';
import LoadingSpinner from '../components/LoadingSpinner';
import { useStore } from '../store/useStore';
import { queryAPI } from '../services/queryService';
import './ResultsPage.css';

const ResultsPage = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [searchPerformed, setSearchPerformed] = useState(false);
  
  const recommendations = useStore((state) => state.recommendations);
  const setRecommendations = useStore((state) => state.setRecommendations);
  const lessonCopilot = useStore((state) => state.lessonCopilot);
  const setLessonCopilot = useStore((state) => state.setLessonCopilot);
  const query = useStore((state) => state.query);
  const setQuery = useStore((state) => state.setQuery);
  const subject = useStore((state) => state.subject);
  const setSubject = useStore((state) => state.setSubject);
  const grade = useStore((state) => state.grade);
  const setGrade = useStore((state) => state.setGrade);

  // Handle location state for direct navigation
  useEffect(() => {
    if (location.state?.triggerSearch) {
      setQuery(location.state.query);
      setSubject(location.state.subject);
      setGrade(location.state.grade);
      performSearch(location.state.query, location.state.subject, location.state.grade);
    }
  }, [location.state]);

  const performSearch = async (searchQuery, searchSubject, searchGrade) => {
    if (!searchQuery.trim()) {
      setError('Please enter a search query');
      return;
    }

    setLoading(true);
    setError(null);
    setSearchPerformed(true);
    
    try {
      const result = await queryAPI({
        query: searchQuery,
        subject: searchSubject,
        grade_level: searchGrade
      });

      if (result.success) {
        setRecommendations(result.data.recommendations);
        setLessonCopilot(result.data.lesson_copilot || null);
      } else {
        setLessonCopilot(null);
        setError(result.error || 'Failed to fetch recommendations');
      }
    } catch (err) {
      setLessonCopilot(null);
      setError('An error occurred while fetching recommendations');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = (e) => {
    e.preventDefault();
    performSearch(query, subject, grade);
  };

  const handleNewSearch = () => {
    navigate('/');
  };

  return (
    <div className="results-page">
      <div className="results-header">
        <button className="back-button" onClick={handleNewSearch}>
          <ArrowLeft size={20} />
          <span>New Search</span>
        </button>
      </div>

      <div className="results-container">
        {/* Search Summary Section */}
        {searchPerformed && (
          <div className="search-summary">
            <div className="summary-content">
              <h1 className="summary-title">Search Results</h1>
              <div className="search-filters-display">
                <div className="filter-tag">
                  <Search size={16} />
                  <span>"{query}"</span>
                </div>
                {subject && (
                  <div className="filter-tag">
                    <span className="tag-label">Subject:</span>
                    <span>{subject}</span>
                  </div>
                )}
                {grade && (
                  <div className="filter-tag">
                    <span className="tag-label">Grade:</span>
                    <span>{grade}</span>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* Search Refinement Form */}
        <div className="search-refinement">
          <h3 className="refinement-title">Refine Your Search</h3>
          <form onSubmit={handleSearch} className="refine-form">
            <div className="refine-grid">
              <div className="form-group">
                <label htmlFor="main-search">What are you looking for?</label>
                <input
                  id="main-search"
                  type="text"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="e.g., AI tools for essay writing, Math tutoring..."
                  className="refine-input"
                />
              </div>
              <div className="form-group">
                <label htmlFor="subject-filter">Subject</label>
                <select
                  id="subject-filter"
                  value={subject}
                  onChange={(e) => setSubject(e.target.value)}
                  className="refine-select"
                >
                  <option value="">All Subjects</option>
                  <option value="Mathematics">Mathematics</option>
                  <option value="Physics">Physics</option>
                  <option value="Chemistry">Chemistry</option>
                  <option value="Biology">Biology</option>
                  <option value="English">English</option>
                  <option value="History">History</option>
                  <option value="Geography">Geography</option>
                  <option value="Computer Science">Computer Science</option>
                  <option value="Engineering">Engineering</option>
                </select>
              </div>
              <div className="form-group">
                <label htmlFor="grade-filter">Grade Level</label>
                <select
                  id="grade-filter"
                  value={grade}
                  onChange={(e) => setGrade(e.target.value)}
                  className="refine-select"
                >
                  <option value="">All Grades</option>
                  <option value="Pre-K">Pre-K</option>
                  <option value="Elementary">Elementary</option>
                  <option value="Middle School">Middle School</option>
                  <option value="High School">High School</option>
                  <option value="Undergraduate">Undergraduate</option>
                  <option value="Graduate">Graduate</option>
                </select>
              </div>
              <button type="submit" className="refine-button" disabled={loading}>
                <Search size={18} />
                <span>{loading ? 'Searching...' : 'Search'}</span>
              </button>
            </div>
          </form>
        </div>

        {/* Loading State */}
        {loading && (
          <div className="loading-section">
            <LoadingSpinner />
            <p className="loading-text">Finding the best AI tools for you...</p>
          </div>
        )}

        {/* Error State */}
        {error && !loading && (
          <div className="error-section">
            <AlertCircle size={48} />
            <h3>Oops! Something went wrong</h3>
            <p>{error}</p>
            <button onClick={() => setError(null)} className="dismiss-error">
              Try Again
            </button>
          </div>
        )}

        {/* Results Display */}
        {!loading && !error && recommendations.length > 0 && (
          <div className="results-content">
            <div className="results-header-section">
              <div className="results-stats">
                <div className="stat-item">
                  <Zap size={24} />
                  <div className="stat-info">
                    <span className="stat-number">{recommendations.length}</span>
                    <span className="stat-label">Tools Found</span>
                  </div>
                </div>
                <div className="stat-item">
                  <CheckCircle size={24} />
                  <div className="stat-info">
                    <span className="stat-number">100%</span>
                    <span className="stat-label">Classroom Ready</span>
                  </div>
                </div>
              </div>
              <p className="results-description">
                Workflow-ready output for teachers: lesson plan, tools, activities, assessment, and rubric.
              </p>
            </div>

            {lessonCopilot && (
              <section className="copilot-section">
                <div className="copilot-header">
                  <h2>
                    <ClipboardList size={24} />
                    AI Lesson Co-Pilot
                  </h2>
                  <p>{lessonCopilot.summary}</p>
                </div>

                <div className="copilot-grid">
                  <article className="copilot-card">
                    <h3><GraduationCap size={18} /> Lesson Plan</h3>
                    <p className="copilot-title">{lessonCopilot.lesson_plan?.title}</p>
                    <p className="copilot-meta">Duration: {lessonCopilot.lesson_plan?.duration}</p>
                    <ul>
                      {(lessonCopilot.lesson_plan?.objectives || []).map((objective, index) => (
                        <li key={`objective-${index}`}>{objective}</li>
                      ))}
                    </ul>
                    <p><strong>Hook:</strong> {lessonCopilot.lesson_plan?.hook}</p>
                    <p><strong>Main Activity:</strong> {lessonCopilot.lesson_plan?.main_activity}</p>
                    <p><strong>Closure:</strong> {lessonCopilot.lesson_plan?.closure}</p>
                    <p><strong>Homework:</strong> {lessonCopilot.lesson_plan?.homework}</p>
                  </article>

                  <article className="copilot-card">
                    <h3><Lightbulb size={18} /> Activity Ideas</h3>
                    <ul>
                      {(lessonCopilot.activity_ideas || []).map((idea, index) => (
                        <li key={`idea-${index}`}>{idea}</li>
                      ))}
                    </ul>
                  </article>

                  <article className="copilot-card">
                    <h3><FileText size={18} /> Assessment Format</h3>
                    <p><strong>Format:</strong> {lessonCopilot.assessment?.format}</p>
                    <p>{lessonCopilot.assessment?.instructions}</p>
                    <ul>
                      {(lessonCopilot.assessment?.success_criteria || []).map((criterion, index) => (
                        <li key={`criteria-${index}`}>{criterion}</li>
                      ))}
                    </ul>
                  </article>

                  <article className="copilot-card">
                    <h3><CheckCircle size={18} /> Rubric Snapshot</h3>
                    <div className="rubric-list">
                      {(lessonCopilot.rubric?.criteria || []).map((item, index) => (
                        <div key={`rubric-${index}`} className="rubric-item">
                          <h4>{item.criterion}</h4>
                          <p><strong>Excellent:</strong> {item.excellent}</p>
                          <p><strong>Proficient:</strong> {item.proficient}</p>
                          <p><strong>Developing:</strong> {item.developing}</p>
                        </div>
                      ))}
                    </div>
                  </article>
                </div>

                <article className="copilot-card workflow-card">
                  <h3><Zap size={18} /> Tool + Worksheet Workflow</h3>
                  <div className="workflow-list">
                    {(lessonCopilot.tool_workflow || []).map((workflow, index) => (
                      <div key={`workflow-${index}`} className="workflow-item">
                        <h4>{workflow.tool_name}</h4>
                        <p>{workflow.use_case}</p>
                        <pre>{workflow.worksheet_prompt}</pre>
                      </div>
                    ))}
                  </div>
                </article>
              </section>
            )}

            <ToolRecommendations tools={recommendations} />
          </div>
        )}

        {/* No Results State */}
        {!loading && !error && searchPerformed && recommendations.length === 0 && (
          <div className="no-results-section">
            <div className="no-results-icon">📚</div>
            <h3>No Results Found</h3>
            <p>We couldn't find AI tools matching your search criteria.</p>
            <p className="no-results-suggestion">Try refining your search with different keywords or filter options.</p>
            <button onClick={() => setQuery('')} className="reset-button">
              Clear Search
            </button>
          </div>
        )}

        {/* Empty State */}
        {!loading && !error && !searchPerformed && (
          <div className="empty-state-section">
            <div className="empty-state-icon">🔍</div>
            <h3>Start Your Search</h3>
            <p>Use the search form above to find AI tools tailored for your teaching needs.</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default ResultsPage;
