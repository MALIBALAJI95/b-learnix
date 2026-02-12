import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import Chat from './components/Chat';
import DocumentUpload from './components/DocumentUpload';
import MessageList from './components/MessageList';

const App: React.FC = () => {
  return (
    <Router>
      <div>
        <h1>B-Learnix AI</h1>
        <Switch>
          <Route path="/" exact component={Chat} />
          <Route path="/upload" component={DocumentUpload} />
          <Route path="/messages" component={MessageList} />
        </Switch>
      </div>
    </Router>
  );
};

export default App;