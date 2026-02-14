from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import newspaper
import pytesseract
from PIL import Image
import io
import json
import os
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline
import torch
import pandas as pd
from typing import Optional, Dict, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Fake News Detection API", version="1.0.0")

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for model
model = None
tokenizer = None
classifier = None

# Pydantic models for request/response
class TextAnalysisRequest(BaseModel):
    title: str
    body: str

class URLAnalysisRequest(BaseModel):
    url: str

class PredictionRequest(BaseModel):
    text: str

class AnalysisResponse(BaseModel):
    verdict: str
    confidence: float
    extracted_text: Optional[str] = None

class URLExtractionResponse(BaseModel):
    extracted_text: str
    title: str
    url: str

class ImageExtractionResponse(BaseModel):
    extracted_text: str

def load_model():
    """Load the fine-tuned model for inference"""
    global model, tokenizer, classifier
    
    try:
        # Check if fine-tuned model exists
        model_path = "models/fine-tuned-fake-news-detector"
        
        if os.path.exists(model_path):
            logger.info("Loading fine-tuned model...")
            tokenizer = AutoTokenizer.from_pretrained(model_path)
            model = AutoModelForSequenceClassification.from_pretrained(model_path)
            classifier = pipeline("text-classification", model=model, tokenizer=tokenizer)
        else:
            logger.info("Fine-tuned model not found. Using pre-trained model...")
            # Fallback to a pre-trained model for demonstration
            model_name = "microsoft/DialoGPT-medium"
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModelForSequenceClassification.from_pretrained(model_name)
            classifier = pipeline("text-classification", model=model, tokenizer=tokenizer)
            
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        # Use a simple fallback classifier
        classifier = None

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    load_model()

@app.get("/")
async def root():
    return {"message": "Fake News Detection API is running"}

@app.post("/analyze-text", response_model=AnalysisResponse)
async def analyze_text(request: TextAnalysisRequest):
    """
    Analyze text content for fake news detection
    """
    try:
        # Combine title and body for analysis
        combined_text = f"{request.title} {request.body}"
        
        if classifier:
            # Use the fine-tuned model
            result = classifier(combined_text)
            
            # Extract prediction
            prediction = result[0]
            label = prediction['label']
            confidence = prediction['score']
            
            # Map label to verdict (adjust based on your model's labels)
            verdict = "FAKE" if label == "LABEL_1" or "fake" in label.lower() else "REAL"
            
        else:
            # Fallback: simple keyword-based detection
            fake_keywords = ['fake', 'hoax', 'misleading', 'false', 'untrue', 'fabricated']
            real_keywords = ['verified', 'confirmed', 'factual', 'accurate', 'true']
            
            text_lower = combined_text.lower()
            fake_score = sum(1 for keyword in fake_keywords if keyword in text_lower)
            real_score = sum(1 for keyword in real_keywords if keyword in text_lower)
            
            if fake_score > real_score:
                verdict = "FAKE"
                confidence = min(0.8, 0.5 + (fake_score * 0.1))
            else:
                verdict = "REAL"
                confidence = min(0.8, 0.5 + (real_score * 0.1))
        
        return AnalysisResponse(
            verdict=verdict,
            confidence=confidence,
            extracted_text=combined_text
        )
        
    except Exception as e:
        logger.error(f"Error in analyze_text: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze-url", response_model=URLExtractionResponse)
async def analyze_url(request: URLAnalysisRequest):
    """
    Extract text content from a URL using newspaper3k
    """
    try:
        # Create article object
        article = newspaper.Article(request.url)
        article.download()
        article.parse()
        
        # Extract text content
        extracted_text = article.text
        title = article.title or "No title found"
        
        if not extracted_text:
            raise HTTPException(status_code=400, detail="Could not extract text from URL")
        
        return URLExtractionResponse(
            extracted_text=extracted_text,
            title=title,
            url=request.url
        )
        
    except Exception as e:
        logger.error(f"Error in analyze_url: {e}")
        raise HTTPException(status_code=500, detail=f"Error extracting content from URL: {str(e)}")

@app.post("/analyze-image", response_model=ImageExtractionResponse)
async def analyze_image(file: UploadFile = File(...)):
    """
    Extract text from image using OCR (Tesseract)
    """
    try:
        # Validate file type
        if not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read image file
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data))
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        # Extract text using OCR
        extracted_text = pytesseract.image_to_string(image)
        
        if not extracted_text.strip():
            raise HTTPException(status_code=400, detail="No text found in image")
        
        return ImageExtractionResponse(extracted_text=extracted_text.strip())
        
    except Exception as e:
        logger.error(f"Error in analyze_image: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

@app.post("/predict", response_model=AnalysisResponse)
async def predict(request: PredictionRequest):
    """
    Make prediction using the loaded model
    """
    try:
        if classifier:
            # Use the fine-tuned model
            result = classifier(request.text)
            
            # Extract prediction
            prediction = result[0]
            label = prediction['label']
            confidence = prediction['score']
            
            # Map label to verdict (adjust based on your model's labels)
            verdict = "FAKE" if label == "LABEL_1" or "fake" in label.lower() else "REAL"
            
        else:
            # Fallback: simple keyword-based detection
            fake_keywords = ['fake', 'hoax', 'misleading', 'false', 'untrue', 'fabricated']
            real_keywords = ['verified', 'confirmed', 'factual', 'accurate', 'true']
            
            text_lower = request.text.lower()
            fake_score = sum(1 for keyword in fake_keywords if keyword in text_lower)
            real_score = sum(1 for keyword in real_keywords if keyword in text_lower)
            
            if fake_score > real_score:
                verdict = "FAKE"
                confidence = min(0.8, 0.5 + (fake_score * 0.1))
            else:
                verdict = "REAL"
                confidence = min(0.8, 0.5 + (real_score * 0.1))
        
        return AnalysisResponse(
            verdict=verdict,
            confidence=confidence,
            extracted_text=request.text
        )
        
    except Exception as e:
        logger.error(f"Error in predict: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "model_loaded": classifier is not None}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
