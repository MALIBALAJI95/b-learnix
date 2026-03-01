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
    },
    {
      title: 'Build coding lessons for students',
      subject: 'Computer Science',
      grade: 'Middle'
    },
    {
      title: 'Create art project tutorials',
      subject: 'Art',
      grade: 'Elementary'
    }
  ];

  const stats = [
    { number: '1', label: 'Lesson Workflow' },
    { number: '5', label: 'Outputs Per Query' },
    { number: '10+', label: 'Teacher Tools' },
    { number: '24/7', label: 'Co-Pilot Support' }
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
        <h1 className="hero-title">Plan Better Lessons with Your AI Co-Pilot</h1>
        <p className="hero-subtitle">
          Turn one teaching request into a full classroom workflow: lesson plan, tool + worksheet prompt, activity ideas, assessment format, and rubric snapshot.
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
        <h2 className="examples-title">Try These Lesson Briefs</h2>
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
        <h2 className="features-title">Why Teachers Love the Co-Pilot Workflow</h2>
        <div className="features-grid">
          <div className="feature-card">
            <h3>Full Lesson Plan Generation</h3>
            <p>Get a classroom-ready lesson structure with objectives, hook, activity, closure, and homework from one prompt.</p>
          </div>
          <div className="feature-card">
            <h3>Tool + Worksheet Workflow</h3>
            <p>Pair each recommended tool with practical worksheet prompts teachers can use immediately.</p>
          </div>
          <div className="feature-card">
            <h3>Assessment + Rubric Built In</h3>
            <p>Generate a quick assessment format and rubric snapshot so instruction and evaluation stay aligned.</p>
          </div>
          <div className="feature-card">
            <h3>Activity Ideas on Demand</h3>
            <p>Get engaging activity suggestions to move from planning into classroom execution faster.</p>
          </div>
        </div>
      </div>

      {/* Testimonials Section */}
      <div className="testimonials-section">
        <h2 className="testimonials-title">What Teachers Are Saying</h2>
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
