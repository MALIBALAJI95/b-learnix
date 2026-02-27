import React, { useState, useRef, useEffect } from 'react'
import { Search, Loader2, ChevronDown, X } from 'lucide-react'
import './SearchBar.css'

function SearchBar({ onSearch, isLoading }) {
  const [query, setQuery] = useState('')
  const [subject, setSubject] = useState('')
  const [gradeLevel, setGradeLevel] = useState('')
  const [institutionType, setInstitutionType] = useState('')
  
  // Searchable dropdown states
  const [showSubjectDropdown, setShowSubjectDropdown] = useState(false)
  const [showGradeDropdown, setShowGradeDropdown] = useState(false)
  const [showInstitutionDropdown, setShowInstitutionDropdown] = useState(false)
  const [subjectSearch, setSubjectSearch] = useState('')
  const [gradeSearch, setGradeSearch] = useState('')
  const [institutionSearch, setInstitutionSearch] = useState('')
  
  const subjectRef = useRef(null)
  const gradeRef = useRef(null)
  const institutionRef = useRef(null)

  // Comprehensive subject options
  const subjects = [
    { value: '', label: 'All Subjects', icon: '📚' },
    { value: 'mathematics', label: 'Mathematics', icon: '🧮' },
    { value: 'science', label: 'Science', icon: '🔬' },
    { value: 'physics', label: 'Physics', icon: '⚛️' },
    { value: 'chemistry', label: 'Chemistry', icon: '🧪' },
    { value: 'biology', label: 'Biology', icon: '🧬' },
    { value: 'english', label: 'English', icon: '📖' },
    { value: 'literature', label: 'Literature', icon: '📚' },
    { value: 'history', label: 'History', icon: '🏛️' },
    { value: 'geography', label: 'Geography', icon: '🌍' },
    { value: 'computer-science', label: 'Computer Science', icon: '💻' },
    { value: 'programming', label: 'Programming', icon: '👨‍💻' },
    { value: 'engineering', label: 'Engineering', icon: '⚙️' },
    { value: 'mechanical', label: 'Mechanical Engineering', icon: '🔧' },
    { value: 'electrical', label: 'Electrical Engineering', icon: '⚡' },
    { value: 'civil', label: 'Civil Engineering', icon: '🏗️' },
    { value: 'art', label: 'Art & Design', icon: '🎨' },
    { value: 'music', label: 'Music', icon: '🎵' },
    { value: 'physical-education', label: 'Physical Education', icon: '⚽' },
    { value: 'economics', label: 'Economics', icon: '💰' },
    { value: 'business', label: 'Business Studies', icon: '💼' },
    { value: 'languages', label: 'Foreign Languages', icon: '🗣️' },
    { value: 'social-studies', label: 'Social Studies', icon: '👥' },
    { value: 'psychology', label: 'Psychology', icon: '🧠' },
    { value: 'philosophy', label: 'Philosophy', icon: '💭' }
  ]

  // Comprehensive grade level options
  const gradeLevels = [
    { value: '', label: 'All Grades', icon: '🎓' },
    { value: 'pre-k', label: 'Pre-Kindergarten', icon: '👶' },
    { value: 'kindergarten', label: 'Kindergarten', icon: '🎈' },
    { value: 'grade-1', label: 'Grade 1', icon: '1️⃣' },
    { value: 'grade-2', label: 'Grade 2', icon: '2️⃣' },
    { value: 'grade-3', label: 'Grade 3', icon: '3️⃣' },
    { value: 'grade-4', label: 'Grade 4', icon: '4️⃣' },
    { value: 'grade-5', label: 'Grade 5', icon: '5️⃣' },
    { value: 'grade-6', label: 'Grade 6', icon: '6️⃣' },
    { value: 'grade-7', label: 'Grade 7', icon: '7️⃣' },
    { value: 'grade-8', label: 'Grade 8', icon: '8️⃣' },
    { value: 'grade-9', label: 'Grade 9', icon: '9️⃣' },
    { value: 'grade-10', label: 'Grade 10', icon: '🔟' },
    { value: 'grade-11', label: 'Grade 11', icon: '📚' },
    { value: 'grade-12', label: 'Grade 12', icon: '🎓' },
    { value: 'undergraduate', label: 'Undergraduate', icon: '🎓' },
    { value: 'graduate', label: 'Graduate/Masters', icon: '👨‍🎓' },
    { value: 'phd', label: 'PhD/Doctorate', icon: '🎓' }
  ]

  // Institution type options
  const institutionTypes = [
    { value: '', label: 'All Institutions', icon: '🏫' },
    { value: 'primary-school', label: 'Primary School', icon: '🏫' },
    { value: 'middle-school', label: 'Middle School', icon: '🏫' },
    { value: 'high-school', label: 'High School', icon: '🏫' },
    { value: 'college', label: 'College', icon: '🎓' },
    { value: 'university', label: 'University', icon: '🏛️' },
    { value: 'engineering-college', label: 'Engineering College', icon: '⚙️' },
    { value: 'medical-college', label: 'Medical College', icon: '🏥' },
    { value: 'business-school', label: 'Business School', icon: '💼' },
    { value: 'arts-college', label: 'Arts College', icon: '🎨' },
    { value: 'technical-institute', label: 'Technical Institute', icon: '🔧' },
    { value: 'polytechnic', label: 'Polytechnic', icon: '⚙️' },
    { value: 'academy', label: 'Academy', icon: '📚' },
    { value: 'training-center', label: 'Training Center', icon: '📖' },
    { value: 'online-school', label: 'Online School', icon: '💻' }
  ]

  // Filter options based on search
  const filteredSubjects = subjects.filter(s => 
    s.label.toLowerCase().includes(subjectSearch.toLowerCase())
  )
  const filteredGrades = gradeLevels.filter(g => 
    g.label.toLowerCase().includes(gradeSearch.toLowerCase())
  )
  const filteredInstitutions = institutionTypes.filter(i => 
    i.label.toLowerCase().includes(institutionSearch.toLowerCase())
  )

  // Close dropdowns when clicking outside
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (subjectRef.current && !subjectRef.current.contains(event.target)) {
        setShowSubjectDropdown(false)
      }
      if (gradeRef.current && !gradeRef.current.contains(event.target)) {
        setShowGradeDropdown(false)
      }
      if (institutionRef.current && !institutionRef.current.contains(event.target)) {
        setShowInstitutionDropdown(false)
      }
    }
    document.addEventListener('mousedown', handleClickOutside)
    return () => document.removeEventListener('mousedown', handleClickOutside)
  }, [])

  const handleSubmit = (e) => {
    e.preventDefault()
    if (query.trim()) {
      onSearch({ 
        query: query.trim(), 
        subject: subject || null, 
        grade_level: gradeLevel || null,
        institution_type: institutionType || null
      })
    }
  }

  const getSelectedLabel = (value, options) => {
    const option = options.find(o => o.value === value)
    return option ? option.label : options[0].label
  }

  return (
    <div className="search-bar-wrapper">
      <form className="search-bar-form" onSubmit={handleSubmit}>
        {/* Main Search Input */}
        <div className="main-search-container">
          <div className="search-input-wrapper-main">
            <Search className="search-icon-main" size={22} />
            <input
              type="text"
              className="search-input-main"
              placeholder="What do you want to create? (e.g., 'Create a physics worksheet for engineering students')"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              disabled={isLoading}
            />
            {query && (
              <button
                type="button"
                className="clear-button"
                onClick={() => setQuery('')}
              >
                <X size={18} />
              </button>
            )}
          </div>
        </div>

        {/* Filters Row */}
        <div className="filters-container">
          {/* Subject Dropdown */}
          <div className="custom-dropdown" ref={subjectRef}>
            <button
              type="button"
              className="dropdown-trigger"
              onClick={() => {
                setShowSubjectDropdown(!showSubjectDropdown)
                setShowGradeDropdown(false)
                setShowInstitutionDropdown(false)
              }}
              disabled={isLoading}
            >
              <span className="dropdown-label">
                {subjects.find(s => s.value === subject)?.icon || '📚'} {getSelectedLabel(subject, subjects)}
              </span>
              <ChevronDown size={18} />
            </button>
            {showSubjectDropdown && (
              <div className="dropdown-menu">
                <div className="dropdown-search">
                  <Search size={16} />
                  <input
                    type="text"
                    placeholder="Search subjects..."
                    value={subjectSearch}
                    onChange={(e) => setSubjectSearch(e.target.value)}
                    onClick={(e) => e.stopPropagation()}
                  />
                </div>
                <div className="dropdown-options">
                  {filteredSubjects.map(option => (
                    <button
                      key={option.value}
                      type="button"
                      className={`dropdown-option ${subject === option.value ? 'selected' : ''}`}
                      onClick={() => {
                        setSubject(option.value)
                        setShowSubjectDropdown(false)
                        setSubjectSearch('')
                      }}
                    >
                      <span className="option-icon">{option.icon}</span>
                      <span className="option-label">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Grade Level Dropdown */}
          <div className="custom-dropdown" ref={gradeRef}>
            <button
              type="button"
              className="dropdown-trigger"
              onClick={() => {
                setShowGradeDropdown(!showGradeDropdown)
                setShowSubjectDropdown(false)
                setShowInstitutionDropdown(false)
              }}
              disabled={isLoading}
            >
              <span className="dropdown-label">
                {gradeLevels.find(g => g.value === gradeLevel)?.icon || '🎓'} {getSelectedLabel(gradeLevel, gradeLevels)}
              </span>
              <ChevronDown size={18} />
            </button>
            {showGradeDropdown && (
              <div className="dropdown-menu">
                <div className="dropdown-search">
                  <Search size={16} />
                  <input
                    type="text"
                    placeholder="Search grades..."
                    value={gradeSearch}
                    onChange={(e) => setGradeSearch(e.target.value)}
                    onClick={(e) => e.stopPropagation()}
                  />
                </div>
                <div className="dropdown-options">
                  {filteredGrades.map(option => (
                    <button
                      key={option.value}
                      type="button"
                      className={`dropdown-option ${gradeLevel === option.value ? 'selected' : ''}`}
                      onClick={() => {
                        setGradeLevel(option.value)
                        setShowGradeDropdown(false)
                        setGradeSearch('')
                      }}
                    >
                      <span className="option-icon">{option.icon}</span>
                      <span className="option-label">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Institution Type Dropdown */}
          <div className="custom-dropdown" ref={institutionRef}>
            <button
              type="button"
              className="dropdown-trigger"
              onClick={() => {
                setShowInstitutionDropdown(!showInstitutionDropdown)
                setShowSubjectDropdown(false)
                setShowGradeDropdown(false)
              }}
              disabled={isLoading}
            >
              <span className="dropdown-label">
                {institutionTypes.find(i => i.value === institutionType)?.icon || '🏫'} {getSelectedLabel(institutionType, institutionTypes)}
              </span>
              <ChevronDown size={18} />
            </button>
            {showInstitutionDropdown && (
              <div className="dropdown-menu">
                <div className="dropdown-search">
                  <Search size={16} />
                  <input
                    type="text"
                    placeholder="Search institutions..."
                    value={institutionSearch}
                    onChange={(e) => setInstitutionSearch(e.target.value)}
                    onClick={(e) => e.stopPropagation()}
                  />
                </div>
                <div className="dropdown-options">
                  {filteredInstitutions.map(option => (
                    <button
                      key={option.value}
                      type="button"
                      className={`dropdown-option ${institutionType === option.value ? 'selected' : ''}`}
                      onClick={() => {
                        setInstitutionType(option.value)
                        setShowInstitutionDropdown(false)
                        setInstitutionSearch('')
                      }}
                    >
                      <span className="option-icon">{option.icon}</span>
                      <span className="option-label">{option.label}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Search Button */}
          <button 
            type="submit" 
            className="search-submit-button"
            disabled={isLoading || !query.trim()}
          >
            {isLoading ? (
              <>
                <Loader2 className="spinner-icon" size={20} />
                <span>Searching...</span>
              </>
            ) : (
              <>
                <Search size={20} />
                <span>Find Tools</span>
              </>
            )}
          </button>
        </div>
      </form>
    </div>
  )
}

export default SearchBar
