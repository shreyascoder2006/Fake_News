# 🔍 Fake News Detection Web App

A comprehensive full-stack web application for detecting fake news using advanced machine learning techniques. The app features a React frontend with multiple input methods and a FastAPI backend powered by HuggingFace transformers.

## ✨ Features

### Frontend (React)
- **📝 Text Analysis**: Direct text input with title and body fields
- **🔗 URL Analysis**: Extract and analyze content from news article URLs
- **🖼️ Image Analysis**: OCR text extraction from images using Tesseract
- **📊 Results Dashboard**: Visual display of analysis results with confidence scores
- **🎨 Modern UI**: Beautiful, responsive design with intuitive user experience

### Backend (FastAPI)
- **🤖 AI-Powered Analysis**: Fine-tuned transformer models for fake news detection
- **📰 URL Scraping**: Automatic content extraction using newspaper3k
- **🔍 OCR Processing**: Text extraction from images using pytesseract
- **📈 Confidence Scoring**: Detailed confidence metrics for predictions
- **🔧 Model Training**: Complete setup for fine-tuning custom models

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- Tesseract OCR installed on your system

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd FakeNewsDetector
   ```

2. **Backend Setup**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   ```

4. **Install Tesseract OCR**
   - **Windows**: Download from [GitHub releases](https://github.com/UB-Mannheim/tesseract/wiki)
   - **macOS**: `brew install tesseract`
   - **Linux**: `sudo apt-get install tesseract-ocr`

### Running the Application

1. **Start the Backend**
   ```bash
   cd backend
   python main.py
   ```
   The API will be available at `http://localhost:8000`

2. **Start the Frontend**
   ```bash
   cd frontend
   npm start
   ```
   The web app will be available at `http://localhost:3000`

## 🎯 Usage

### Text Analysis
1. Navigate to the "📝 Text Analysis" tab
2. Enter the article title and body text
3. Click "🔍 Analyze Text" to get the fake news verdict

### URL Analysis
1. Go to the "🔗 URL Analysis" tab
2. Enter a news article URL
3. Click "📄 Extract Text" to scrape the content
4. Click "🔍 Analyze Extracted Text" to analyze the content

### Image Analysis
1. Switch to the "🖼️ Image Analysis" tab
2. Upload an image containing text
3. Click "🔍 Extract Text (OCR)" to extract text using OCR
4. Click "🔍 Analyze Extracted Text" to analyze the extracted content

## 🤖 Model Training

### Preparing Your Dataset

1. **Create a CSV file** with the following structure:
   ```csv
   text,label
   "This is a real news article about climate change",0
   "This is fake news about aliens landing",1
   ```

2. **Update the dataset path** in `backend/train_model.py`:
   ```python
   DATASET_PATH = "path/to/your/dataset.csv"
   ```

### Training the Model

1. **Run the training script**:
   ```bash
   cd backend
   python train_model.py
   ```

2. **The script will**:
   - Load and preprocess your dataset
   - Fine-tune a DistilBERT model
   - Save the trained model to `models/fine-tuned-fake-news-detector`
   - Provide evaluation metrics

### Model Configuration

You can customize the training parameters in `backend/train_model.py`:

```python
MODEL_NAME = "distilbert-base-uncased"  # Pre-trained model
MAX_LENGTH = 512                        # Maximum sequence length
BATCH_SIZE = 16                         # Training batch size
LEARNING_RATE = 2e-5                    # Learning rate
NUM_EPOCHS = 3                          # Number of training epochs
```

## 📡 API Endpoints

### `/analyze-text`
- **Method**: POST
- **Body**: `{"title": "string", "body": "string"}`
- **Response**: `{"verdict": "FAKE/REAL", "confidence": float, "extracted_text": "string"}`

### `/analyze-url`
- **Method**: POST
- **Body**: `{"url": "string"}`
- **Response**: `{"extracted_text": "string", "title": "string", "url": "string"}`

### `/analyze-image`
- **Method**: POST
- **Body**: FormData with image file
- **Response**: `{"extracted_text": "string"}`

### `/predict`
- **Method**: POST
- **Body**: `{"text": "string"}`
- **Response**: `{"verdict": "FAKE/REAL", "confidence": float, "extracted_text": "string"}`

## 🛠️ Technical Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **HuggingFace Transformers**: State-of-the-art NLP models
- **PyTorch**: Deep learning framework
- **Newspaper3k**: Article extraction and processing
- **Pytesseract**: OCR text extraction
- **PIL**: Image processing

### Frontend
- **React**: Modern JavaScript library for building user interfaces
- **Axios**: HTTP client for API requests
- **React Dropzone**: File upload with drag-and-drop
- **React Toastify**: Beautiful toast notifications
- **Styled Components**: CSS-in-JS styling

## 📁 Project Structure

```
FakeNewsDetector/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── train_model.py          # Model training script
│   ├── requirements.txt        # Python dependencies
│   └── models/                 # Trained models directory
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── Dashboard.js    # Main dashboard component
│   │   │   ├── TextAnalysis.js # Text input component
│   │   │   ├── URLAnalysis.js  # URL analysis component
│   │   │   ├── ImageAnalysis.js # Image analysis component
│   │   │   └── Results.js      # Results display component
│   │   ├── App.js              # Main app component
│   │   ├── index.js            # React entry point
│   │   └── index.css           # Global styles
│   └── package.json            # Node.js dependencies
└── README.md                   # This file
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:

```env
# Model Configuration
MODEL_PATH=models/fine-tuned-fake-news-detector
FALLBACK_MODEL=microsoft/DialoGPT-medium

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000

# CORS Configuration
FRONTEND_URL=http://localhost:3000
```

### Tesseract Configuration
If Tesseract is not in your system PATH, update the path in `backend/main.py`:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # Windows
# or
pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'  # Linux/macOS
```

## 🚨 Troubleshooting

### Common Issues

1. **Tesseract not found**
   - Ensure Tesseract is installed and in your system PATH
   - Update the tesseract_cmd path in the code if needed

2. **Model loading errors**
   - Check if the model files exist in the models directory
   - Ensure you have sufficient disk space and memory

3. **CORS errors**
   - Verify the frontend URL is correctly configured in CORS settings
   - Check that both frontend and backend are running

4. **URL scraping failures**
   - Some websites may block automated requests
   - Check the URL format and accessibility

## 📊 Performance Tips

1. **Model Optimization**
   - Use smaller models like DistilBERT for faster inference
   - Implement model caching for better performance

2. **Batch Processing**
   - Process multiple texts in batches for better efficiency
   - Use async processing for large datasets

3. **Caching**
   - Implement Redis caching for frequently analyzed content
   - Cache model predictions to avoid redundant computations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- HuggingFace for the transformer models
- FastAPI for the excellent web framework
- React community for the frontend tools
- Tesseract OCR for text extraction capabilities

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the API documentation

---

**Note**: This application is for educational and research purposes. Always verify information from multiple reliable sources before making important decisions based on the analysis results.
