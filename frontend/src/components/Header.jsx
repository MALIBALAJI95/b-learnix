import React from 'react';
import { Link } from 'react-router-dom';
import { BookOpen } from 'lucide-react';
import './Header.css';

function Header() {
  return (
    <header className="header">
      <div className="header-container">
        <Link to="/" className="logo" aria-label="B-Learnix AI home">
          <BookOpen size={32} aria-hidden="true" />
          <div>
            <h1>B-Learnix AI</h1>
            <p className="tagline">AI Lesson Co-Pilot for Teachers</p>
          </div>
        </Link>

        <nav className="header-nav" aria-label="Primary navigation" />
      </div>
    </header>
  );
}

export default Header;
