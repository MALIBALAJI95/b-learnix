import React from 'react'
import { Link } from 'react-router-dom'
import { BookOpen, Sun, Moon } from 'lucide-react'
import { useStore } from '../store/useStore'
import './Header.css'

function Header() {
  const { theme, toggleTheme } = useStore()
  
  return (
    <header className="header">
      <div className="header-container">
        <Link to="/" className="logo">
          <BookOpen size={32} />
          <div>
            <h1>B-Learnix AI</h1>
            <p className="tagline">AI Lesson Co-Pilot for Teachers</p>
          </div>
        </Link>
        
        <button 
          className="theme-toggle" 
          onClick={toggleTheme}
          aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} mode`}
        >
          {theme === 'light' ? <Moon size={20} /> : <Sun size={20} />}
        </button>
      </div>
    </header>
  )
}

export default Header
