import React, { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import ToolsCatalog from './pages/ToolsCatalog';
import Header from './components/Header';
import ErrorBoundary from './components/ErrorBoundary';
import { useStore } from './store/useStore';
import './App.css';

function NotFoundPage() {
  return (
    <section className="not-found-section" aria-labelledby="not-found-title">
      <div className="not-found-card">
        <h2 id="not-found-title">Page Not Found</h2>
        <p>The page you requested does not exist in B-Learnix AI.</p>
        <Link to="/" className="not-found-link">
          Return to Tools Catalog
        </Link>
      </div>
    </section>
  );
}

function App() {
  const theme = useStore((state) => state.theme);

  // Apply theme to document element
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  return (
    <ErrorBoundary>
      <Router>
        <div className="app">
          <a href="#main-content" className="skip-link">
            Skip to main content
          </a>
          <Header />
          <main id="main-content" className="main-content" tabIndex={-1}>
            <Routes>
              <Route path="/" element={<ToolsCatalog />} />
              <Route path="*" element={<NotFoundPage />} />
            </Routes>
          </main>
        </div>
      </Router>
    </ErrorBoundary>
  );
}

export default App;
