import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import axios from 'axios';
import { toast } from 'react-toastify';

const ImageAnalysis = ({ onResults, onLoading, loading }) => {
  const [extractedText, setExtractedText] = useState('');
  const [uploadedFile, setUploadedFile] = useState(null);

  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setUploadedFile(file);
      setExtractedText('');
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png', '.gif', '.bmp', '.tiff']
    },
    multiple: false
  });

  const handleExtractText = async () => {
    if (!uploadedFile) {
      toast.error('Please upload an image first');
      return;
    }

    onLoading(true);
    
    try {
      const formData = new FormData();
      formData.append('file', uploadedFile);

      const response = await axios.post('/analyze-image', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      setExtractedText(response.data.extracted_text);
      toast.success('Text extracted successfully!');
    } catch (error) {
      console.error('Error extracting text from image:', error);
      toast.error('Error extracting text from image. Please try again.');
    } finally {
      onLoading(false);
    }
  };

  const handleAnalyze = async () => {
    if (!extractedText.trim()) {
      toast.error('Please extract text from image first');
      return;
    }

    onLoading(true);
    
    try {
      const response = await axios.post('/predict', {
        text: extractedText
      });

      onResults({
        type: 'image',
        input: { 
          filename: uploadedFile?.name, 
          text: extractedText 
        },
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
    setUploadedFile(null);
    setExtractedText('');
  };

  return (
    <div className="card">
      <h2>🖼️ Image Analysis</h2>
      <p>Upload an image containing text to extract and analyze for fake news detection using OCR.</p>
      
      <div
        {...getRootProps()}
        className={`file-upload ${isDragActive ? 'dragover' : ''}`}
        style={{ marginBottom: '20px' }}
      >
        <input {...getInputProps()} />
        {uploadedFile ? (
          <div>
            <p>📁 {uploadedFile.name}</p>
            <p>Click or drag to replace file</p>
          </div>
        ) : (
          <div>
            <p>📁 Drag & drop an image here, or click to select</p>
            <p>Supports: JPEG, PNG, GIF, BMP, TIFF</p>
          </div>
        )}
      </div>

      <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
        <button
          type="button"
          className="btn"
          onClick={handleExtractText}
          disabled={loading || !uploadedFile}
        >
          {loading ? (
            <>
              <span className="loading"></span> Extracting...
            </>
          ) : (
            '🔍 Extract Text (OCR)'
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
          <h3>Extracted Text:</h3>
          <div style={{ 
            background: '#f8f9fa', 
            padding: '15px', 
            borderRadius: '5px',
            border: '1px solid #e9ecef',
            maxHeight: '200px',
            overflowY: 'auto'
          }}>
            <p style={{ whiteSpace: 'pre-wrap', margin: 0 }}>
              {extractedText}
            </p>
          </div>
          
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

export default ImageAnalysis;
