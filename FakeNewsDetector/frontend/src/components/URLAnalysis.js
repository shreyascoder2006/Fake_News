import React, { useState } from 'react';
import axios from 'axios';
import { toast } from 'react-toastify';

const URLAnalysis = ({ onResults, onLoading, loading }) => {
  const [url, setUrl] = useState('');
  const [extractedText, setExtractedText] = useState('');
  const [extractedTitle, setExtractedTitle] = useState('');

  const handleUrlChange = (e) => {
    setUrl(e.target.value);
  };

  const handleExtractText = async () => {
    if (!url.trim()) {
      toast.error('Please enter a valid URL');
      return;
    }

    // Basic URL validation
    try {
      new URL(url);
    } catch {
      toast.error('Please enter a valid URL');
      return;
    }

    onLoading(true);
    
    try {
      const response = await axios.post('/analyze-url', {
        url: url
      });

      setExtractedText(response.data.extracted_text);
      setExtractedTitle(response.data.title);
      
      toast.success('Text extracted successfully!');
    } catch (error) {
      console.error('Error extracting text from URL:', error);
      toast.error('Error extracting text from URL. Please try again.');
    } finally {
      onLoading(false);
    }
  };

  const handleAnalyze = async () => {
    if (!extractedText.trim()) {
      toast.error('Please extract text from URL first');
      return;
    }

    onLoading(true);
    
    try {
      const response = await axios.post('/predict', {
        text: extractedText
      });

      onResults({
        type: 'url',
        input: { url, title: extractedTitle, text: extractedText },
        verdict: response.data.verdict,
        confidence: response.data.confidence,
        extracted_text: response.data.extracted_text
      });

      toast.success('Analysis completed successfully!');
    } catch (error) {
      console.error('Error analyzing extracted text:', error);
      toast.error('Error analyzing text. Please try again.');
    } finally {
      onLoading(false);
    }
  };

  const handleClear = () => {
    setUrl('');
    setExtractedText('');
    setExtractedTitle('');
  };

  return (
    <div className="card">
      <h2>🔗 URL Analysis</h2>
      <p>Enter a news article URL to extract and analyze the content for fake news detection.</p>
      
      <div className="form-group">
        <label htmlFor="url">Article URL:</label>
        <input
          type="url"
          id="url"
          value={url}
          onChange={handleUrlChange}
          placeholder="https://example.com/news-article"
          disabled={loading}
        />
      </div>

      <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
        <button
          type="button"
          className="btn"
          onClick={handleExtractText}
          disabled={loading || !url.trim()}
        >
          {loading ? (
            <>
              <span className="loading"></span> Extracting...
            </>
          ) : (
            '📄 Extract Text'
          )}
        </button>
        
        <button
          type="button"
          className="btn btn-secondary"
          onClick={handleClear}
          disabled={loading}
        >
          Clear
        </button>
      </div>

      {extractedText && (
        <div className="result-card">
          <h3>Extracted Content:</h3>
          {extractedTitle && <h4>{extractedTitle}</h4>}
          <p>{extractedText.substring(0, 500)}...</p>
          
          <button
            type="button"
            className="btn"
            onClick={handleAnalyze}
            disabled={loading}
            style={{ marginTop: '15px' }}
          >
            {loading ? (
              <>
                <span className="loading"></span> Analyzing...
              </>
            ) : (
              '🔍 Analyze Extracted Text'
            )}
          </button>
        </div>
      )}
    </div>
  );
};

export default URLAnalysis;
