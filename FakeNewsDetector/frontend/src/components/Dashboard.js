import React, { useState } from 'react';
import TextAnalysis from './TextAnalysis';
import URLAnalysis from './URLAnalysis';
import ImageAnalysis from './ImageAnalysis';
import Results from './Results';

const Dashboard = () => {
  const [activeTab, setActiveTab] = useState('text');
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleResults = (newResults) => {
    setResults(newResults);
  };

  const handleLoading = (isLoading) => {
    setLoading(isLoading);
  };

  const tabs = [
    { id: 'text', label: '📝 Text Analysis', component: TextAnalysis },
    { id: 'url', label: '🔗 URL Analysis', component: URLAnalysis },
    { id: 'image', label: '🖼️ Image Analysis', component: ImageAnalysis },
  ];

  return (
    <div>
      <div className="tabs">
        {tabs.map(tab => (
          <button
            key={tab.id}
            className={`tab ${activeTab === tab.id ? 'active' : ''}`}
            onClick={() => setActiveTab(tab.id)}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {tabs.map(tab => {
        const Component = tab.component;
        return (
          <div
            key={tab.id}
            className={`tab-content ${activeTab === tab.id ? 'active' : ''}`}
          >
            <Component
              onResults={handleResults}
              onLoading={handleLoading}
              loading={loading}
            />
          </div>
        );
      })}

      {results && (
        <Results
          results={results}
          onClear={() => setResults(null)}
        />
      )}
    </div>
  );
};

export default Dashboard;
