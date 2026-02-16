import React from 'react';
import { useNavigate } from 'react-router-dom';
import SearchBar from '../components/SearchBar';
import './HomePage.css';

const HomePage = () => {
  const navigate = useNavigate();

  const exampleQueries = [
    {
      title: 'Create engaging math worksheets',
      subject: 'Math',
      grade: 'Elementary'
    },
    {
      title: 'Design interactive science quizzes',
      subject: 'Science',
      grade: 'Middle'
    },
    {
      title: 'Make history presentations fun',
      subject: 'History',
      grade: 'High'
    },
    {
      title: 'Teach creative writing with AI',
      subject: 'English',
      grade: 'High'
    }
  ];

  const handleSearch = (searchParams) => {
    // Navigate to results page with search parameters
    navigate('/results', {
      state: {
        query: searchParams.query,
        subject: searchParams.subject || '',
        grade: searchParams.grade_level || '',
        triggerSearch: true
      }
    });
  };

  const handleExampleClick = (query, subject, grade) => {
    // Pass query data to results page via state
    navigate('/results', {
      state: {
        query: query,
        subject: subject,
        grade: grade,
        triggerSearch: true
      }
    });
  };

  return (
    <div className="home-page">
      <div className="hero-section">
        <h1 className="hero-title">Find the Perfect AI Tools for Your Classroom</h1>
        <p className="hero-subtitle">
          Tell us what you want to create, and we'll recommend AI tools with step-by-step instructions and ready-to-use prompts.
        </p>
      </div>

      <SearchBar onSearch={handleSearch} isLoading={false} />

      <div className="examples-section">
        <h2 className="examples-title">Try These Searches</h2>
        <div className="examples-grid">
          {exampleQueries.map((example, index) => (
            <button
              key={index}
              className="example-card"
              onClick={() => handleExampleClick(example.title, example.subject, example.grade)}
            >
              <h3>{example.title}</h3>
              <div className="example-tags">
                <span className="tag subject-tag">{example.subject}</span>
                <span className="tag grade-tag">{example.grade} School</span>
              </div>
            </button>
          ))}
        </div>
      </div>

      <div className="features-section">
        <h2 className="features-title">Why Teachers Love B-Learnix AI</h2>
        <div className="features-grid">
          <div className="feature-card">
            <div className="feature-icon">🎯</div>
            <h3>Personalized Recommendations</h3>
            <p>Get AI tool suggestions based on your grade level and subject</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">📚</div>
            <h3>Step-by-Step Guides</h3>
            <p>Detailed instructions for using each tool in your classroom</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">✨</div>
            <h3>Ready-to-Use Prompts</h3>
            <p>Copy and paste prompt templates designed for educators</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">🔓</div>
            <h3>100% Free & Open Source</h3>
            <p>No subscriptions, no hidden costs, no data tracking</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default HomePage;
