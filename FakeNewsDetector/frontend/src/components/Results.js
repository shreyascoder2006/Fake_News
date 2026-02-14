import React from 'react';

const Results = ({ results, onClear }) => {
  if (!results) return null;

  const getVerdictColor = (verdict) => {
    return verdict === 'FAKE' ? '#dc3545' : '#28a745';
  };

  const getVerdictIcon = (verdict) => {
    return verdict === 'FAKE' ? '❌' : '✅';
  };

  const getConfidenceClass = (verdict) => {
    return verdict === 'FAKE' ? 'confidence-fake' : 'confidence-real';
  };

  const getResultClass = (verdict) => {
    return verdict === 'FAKE' ? 'result-fake' : 'result-real';
  };

  const formatConfidence = (confidence) => {
    return (confidence * 100).toFixed(1);
  };

  const renderInputDetails = () => {
    switch (results.type) {
      case 'text':
        return (
          <div>
            <h4>📝 Input Text:</h4>
            <p><strong>Title:</strong> {results.input.title}</p>
            <p><strong>Body:</strong> {results.input.body.substring(0, 200)}...</p>
          </div>
        );
      
      case 'url':
        return (
          <div>
            <h4>🔗 Input URL:</h4>
            <p><strong>URL:</strong> <a href={results.input.url} target="_blank" rel="noopener noreferrer">{results.input.url}</a></p>
            <p><strong>Title:</strong> {results.input.title}</p>
            <p><strong>Extracted Text:</strong> {results.input.text.substring(0, 200)}...</p>
          </div>
        );
      
      case 'image':
        return (
          <div>
            <h4>🖼️ Input Image:</h4>
            <p><strong>Filename:</strong> {results.input.filename}</p>
            <p><strong>Extracted Text:</strong> {results.input.text.substring(0, 200)}...</p>
          </div>
        );
      
      default:
        return null;
    }
  };

  return (
    <div className={`result-card ${getResultClass(results.verdict)}`}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h2>🎯 Analysis Results</h2>
        <button
          className="btn btn-secondary"
          onClick={onClear}
          style={{ padding: '8px 16px', fontSize: '14px' }}
        >
          ✕ Clear Results
        </button>
      </div>

      <div style={{ textAlign: 'center', marginBottom: '30px' }}>
        <div style={{ fontSize: '3rem', marginBottom: '10px' }}>
          {getVerdictIcon(results.verdict)}
        </div>
        <h3 style={{ 
          color: getVerdictColor(results.verdict),
          fontSize: '2rem',
          marginBottom: '10px'
        }}>
          {results.verdict === 'FAKE' ? 'FAKE NEWS DETECTED' : 'REAL NEWS'}
        </h3>
        
        <div style={{ marginBottom: '20px' }}>
          <p style={{ fontSize: '1.2rem', marginBottom: '10px' }}>
            Confidence: {formatConfidence(results.confidence)}%
          </p>
          <div className="confidence-bar">
            <div 
              className={`confidence-fill ${getConfidenceClass(results.verdict)}`}
              style={{ width: `${formatConfidence(results.confidence)}%` }}
            ></div>
          </div>
        </div>
      </div>

      <div style={{ marginBottom: '20px' }}>
        {renderInputDetails()}
      </div>

      <div style={{ 
        background: '#f8f9fa', 
        padding: '15px', 
        borderRadius: '5px',
        border: '1px solid #e9ecef'
      }}>
        <h4>📊 Analysis Details:</h4>
        <ul style={{ margin: '10px 0', paddingLeft: '20px' }}>
          <li><strong>Analysis Type:</strong> {results.type.charAt(0).toUpperCase() + results.type.slice(1)}</li>
          <li><strong>Verdict:</strong> {results.verdict}</li>
          <li><strong>Confidence Score:</strong> {formatConfidence(results.confidence)}%</li>
          <li><strong>Model Used:</strong> Fine-tuned Transformer Model</li>
        </ul>
      </div>

      {results.verdict === 'FAKE' && (
        <div style={{ 
          background: '#fff3cd', 
          border: '1px solid #ffeaa7',
          borderRadius: '5px',
          padding: '15px',
          marginTop: '20px'
        }}>
          <h4>⚠️ Warning:</h4>
          <p>This content has been flagged as potentially fake news. Please verify the information from reliable sources before sharing or acting on it.</p>
        </div>
      )}

      {results.verdict === 'REAL' && (
        <div style={{ 
          background: '#d1ecf1', 
          border: '1px solid #bee5eb',
          borderRadius: '5px',
          padding: '15px',
          marginTop: '20px'
        }}>
          <h4>✅ Verification:</h4>
          <p>This content appears to be legitimate news. However, always cross-reference information from multiple reliable sources for important decisions.</p>
        </div>
      )}
    </div>
  );
};

export default Results;
