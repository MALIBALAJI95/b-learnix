import React from 'react'
import { Link } from 'react-router-dom'
import { BookOpen } from 'lucide-react'
import './Header.css'

function Header() {
  return (
    <header className="header">
      <div className="header-container">
        <Link to="/" className="logo">
          <BookOpen size={32} />
          <div>
            <h1>B-Learnix AI</h1>
            <p className="tagline">AI Tool Navigator for Teachers</p>
          </div>
        </Link>
      </div>
    </header>
  )
}

export default Header
