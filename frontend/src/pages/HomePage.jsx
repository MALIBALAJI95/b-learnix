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
      grade: 'Elementary',
      icon: '🧮'
    },
    {
      title: 'Design interactive science quizzes',
      subject: 'Science',
      grade: 'Middle',
      icon: '🔬'
    },
    {
      title: 'Make history presentations fun',
      subject: 'History',
      grade: 'High',
      icon: '📚'
    },
    {
      title: 'Teach creative writing with AI',
      subject: 'English',
      grade: 'High',
      icon: '✍️'
    },
    {
      title: 'Build coding lessons for students',
      subject: 'Computer Science',
      grade: 'Middle',
      icon: '💻'
    },
    {
      title: 'Create art project tutorials',
      subject: 'Art',
      grade: 'Elementary',
      icon: '🎨'
    }
  ];

  const stats = [
    { number: '10+', label: 'AI Tools' },
    { number: '100%', label: 'Free' },
    { number: '∞', label: 'Possibilities' },
    { number: '24/7', label: 'Available' }
  ];

  const testimonials = [
    {
      text: "B-Learnix AI has transformed how I plan my lessons. I can find the perfect tool in seconds!",
      author: "Sarah M.",
      role: "5th Grade Science Teacher",
      avatar: "SM"
    },
    {
      text: "The step-by-step guides and prompt templates save me hours every week. Absolutely amazing!",
      author: "James K.",
      role: "High School Math Teacher",
      avatar: "JK"
    },
    {
      text: "Finally, an AI tool designed specifically for teachers. It understands what we need in the classroom.",
      author: "Maria L.",
      role: "Middle School English Teacher",
      avatar: "ML"
    }
  ];

  const handleSearch = (searchParams) => {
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
        <h1 className="hero-title">🍎 Find the Perfect AI Tools for Your Classroom</h1>
        <p className="hero-subtitle">
          Tell us what you want to create, and we'll recommend AI tools with step-by-step instructions and ready-to-use prompts. Designed by teachers, for teachers.
        </p>
      </div>

      <SearchBar onSearch={handleSearch} isLoading={false} />

      {/* Stats Section */}
      <div className="stats-section">
        <div className="stats-grid">
          {stats.map((stat, index) => (
            <div key={index} className="stat-card">
              <div className="stat-number">{stat.number}</div>
              <div className="stat-label">{stat.label}</div>
            </div>
          ))}
        </div>
      </div>

      <div className="examples-section">
        <h2 className="examples-title">✨ Try These Popular Searches</h2>
        <div className="examples-grid">
          {exampleQueries.map((example, index) => (
            <button
              key={index}
              className="example-card"
              onClick={() => handleExampleClick(example.title, example.subject, example.grade)}
            >
              <div style={{ fontSize: '32px', marginBottom: '8px' }}>{example.icon}</div>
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
        <h2 className="features-title">🎓 Why Teachers Love B-Learnix AI</h2>
        <div className="features-grid">
          <div className="feature-card">
            <div className="feature-icon">🎯</div>
            <h3>Personalized Recommendations</h3>
            <p>Get AI tool suggestions based on your grade level and subject. Every recommendation is tailored to your classroom needs.</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">📚</div>
            <h3>Step-by-Step Guides</h3>
            <p>Detailed instructions for using each tool in your classroom. No tech experience required!</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">✨</div>
            <h3>Ready-to-Use Prompts</h3>
            <p>Copy and paste prompt templates designed specifically for educators. Save hours of planning time.</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">🔓</div>
            <h3>100% Free & Open Source</h3>
            <p>No subscriptions, no hidden costs, no data tracking. Education should be accessible to all.</p>
          </div>
        </div>
      </div>

      {/* Testimonials Section */}
      <div className="testimonials-section">
        <h2 className="testimonials-title">💬 What Teachers Are Saying</h2>
        <div className="testimonials-grid">
          {testimonials.map((testimonial, index) => (
            <div key={index} className="testimonial-card">
              <p className="testimonial-text">"{testimonial.text}"</p>
              <div className="testimonial-author">
                <div className="author-avatar">{testimonial.avatar}</div>
                <div className="author-info">
                  <h4>{testimonial.author}</h4>
                  <p>{testimonial.role}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default HomePage;
