import React, { useState } from 'react'
import { Search, Loader2 } from 'lucide-react'
import './SearchBar.css'

function SearchBar({ onSearch, isLoading }) {
  const [query, setQuery] = useState('')
  const [subject, setSubject] = useState('')
  const [gradeLevel, setGradeLevel] = useState('')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (query.trim()) {
      onSearch({ 
        query: query.trim(), 
        subject: subject || null, 
        grade_level: gradeLevel || null 
      })
    }
  }

  return (
    <form className="search-bar" onSubmit={handleSubmit}>
      <div className="search-input-container">
        <Search className="search-icon" size={24} />
        <input
          type="text"
          className="search-input"
          placeholder="What do you want to create? (e.g., 'Create a science worksheet for Class 7')"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          disabled={isLoading}
        />
      </div>
      
      <div className="search-filters">
        <select 
          className="filter-select"
          value={subject}
          onChange={(e) => setSubject(e.target.value)}
          disabled={isLoading}
        >
          <option value="">All Subjects</option>
          <option value="math">Math</option>
          <option value="science">Science</option>
          <option value="english">English</option>
          <option value="history">History</option>
          <option value="geography">Geography</option>
        </select>

        <select 
          className="filter-select"
          value={gradeLevel}
          onChange={(e) => setGradeLevel(e.target.value)}
          disabled={isLoading}
        >
          <option value="">All Grades</option>
          <option value="elementary">Elementary</option>
          <option value="middle">Middle School</option>
          <option value="high">High School</option>
        </select>

        <button 
          type="submit" 
          className="search-button"
          disabled={isLoading || !query.trim()}
        >
          {isLoading ? (
            <>
              <Loader2 className="spinner" size={20} />
              Searching...
            </>
          ) : (
            <>
              <Search size={20} />
              Find Tools
            </>
          )}
        </button>
      </div>
    </form>
  )
}

export default SearchBar
