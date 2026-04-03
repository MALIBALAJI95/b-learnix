import React, { useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import ToolsCatalog from './pages/ToolsCatalog'
import Header from './components/Header'
import { useStore } from './store/useStore'
import './App.css'

function App() {
  const theme = useStore((state) => state.theme)
  
  // Apply theme to document element
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme)
  }, [theme])
  
  return (
    <Router>
      <div className="app">
        <Header />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<ToolsCatalog />} />
          </Routes>
        </main>
      </div>
    </Router>
  )
}

export default App
