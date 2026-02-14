import React, { useState } from 'react';
import axios from 'axios';
import { toast } from 'react-toastify';

const TextAnalysis = ({ onResults, onLoading, loading }) => {
  const [formData, setFormData] = useState({
    title: '',
    body: ''
  });

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!formData.title.trim() || !formData.body.trim()) {
      toast.error('Please fill in both title and body fields');
      return;
    }

    onLoading(true);
    
    try {
      const response = await axios.post('/analyze-text', {
        title: formData.title,
        body: formData.body
      });

      onResults({
        type: 'text',
        input: formData,
        verdict: response.data.verdict,
        confidence: response.data.confidence,
        extracted_text: response.data.extracted_text
      });

      toast.success('Analysis completed successfully!');
    } catch (error) {
      console.error('Error analyzing text:', error);
      toast.error('Error analyzing text. Please try again.');
    } finally {
      onLoading(false);
    }
  };

  const handleClear = () => {
    setFormData({ title: '', body: '' });
  };

  return (
    <div className="card">
      <h2>📝 Text Analysis</h2>
      <p>Enter the title and body of the news article to analyze for fake news detection.</p>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="title">Article Title:</label>
          <input
            type="text"
            id="title"
            name="title"
            value={formData.title}
            onChange={handleInputChange}
            placeholder="Enter the article title..."
            disabled={loading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="body">Article Body:</label>
          <textarea
            id="body"
            name="body"
            value={formData.body}
            onChange={handleInputChange}
            placeholder="Enter the article content..."
            rows="8"
            disabled={loading}
          />
        </div>

        <div style={{ display: 'flex', gap: '10px' }}>
          <button
            type="submit"
            className="btn"
            disabled={loading}
          >
            {loading ? (
              <>
                <span className="loading"></span> Analyzing...
              </>
            ) : (
              '🔍 Analyze Text'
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
      </form>

      {formData.title && formData.body && (
        <div className="result-card" style={{ marginTop: '20px' }}>
          <h3>Preview:</h3>
          <h4>{formData.title}</h4>
          <p>{formData.body.substring(0, 200)}...</p>
        </div>
      )}
    </div>
  );
};

export default TextAnalysis;
