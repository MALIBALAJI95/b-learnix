import React, { useState, useEffect } from 'react';
import { useLocation, useNavigate } from 'react-router-dom';
import { Search, ArrowLeft } from 'lucide-react';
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
  
  const recommendations = useStore((state) => state.recommendations);
  const setRecommendations = useStore((state) => state.setRecommendations);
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
    
    try {
      const result = await queryAPI({
        query: searchQuery,
        subject: searchSubject,
        grade_level: searchGrade
      });

      if (result.success) {
        setRecommendations(result.data.recommendations);
      } else {
        setError(result.error || 'Failed to fetch recommendations');
      }
    } catch (err) {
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
        <div className="search-refinement">
          <form onSubmit={handleSearch} className="refine-form">
            <div className="form-group">
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Refine your search..."
                className="refine-input"
              />
            </div>
            <div className="form-group">
              <select
                value={subject}
                onChange={(e) => setSubject(e.target.value)}
                className="refine-select"
              >
                <option value="">All Subjects</option>
                <option value="Math">Math</option>
                <option value="Science">Science</option>
                <option value="English">English</option>
                <option value="History">History</option>
                <option value="Geography">Geography</option>
              </select>
            </div>
            <div className="form-group">
              <select
                value={grade}
                onChange={(e) => setGrade(e.target.value)}
                className="refine-select"
              >
                <option value="">All Grades</option>
                <option value="Elementary">Elementary</option>
                <option value="Middle">Middle School</option>
                <option value="High">High School</option>
              </select>
            </div>
            <button type="submit" className="refine-button" disabled={loading}>
              <Search size={18} />
              {loading ? 'Searching...' : 'Search'}
            </button>
          </form>
        </div>

        {loading && <LoadingSpinner />}

        {error && (
          <div className="error-message">
            <p>{error}</p>
          </div>
        )}

        {!loading && recommendations.length > 0 && (
          <div className="results-content">
            <div className="results-info">
              <h2>Recommended AI Tools</h2>
              <p className="results-count">Found {recommendations.length} tools for "{query}"</p>
            </div>
            <ToolRecommendations tools={recommendations} />
          </div>
        )}

        {!loading && recommendations.length === 0 && !error && (
          <div className="no-results">
            <p>No results found. Try refining your search or try a different query.</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default ResultsPage;
