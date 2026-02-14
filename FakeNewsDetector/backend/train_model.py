"""
Model Training Script for Fake News Detection

This script provides scaffolding to fine-tune a HuggingFace transformer model
on a custom fake news dataset.

INSTRUCTIONS FOR USE:
1. Prepare your dataset as a CSV file with columns: 'text' and 'label'
   - 'text': The news article content
   - 'label': 0 for real news, 1 for fake news
2. Update the DATASET_PATH variable below with your dataset path
3. Run: python train_model.py

Example dataset format:
text,label
"This is a real news article about climate change",0
"This is fake news about aliens landing",1
"""

import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    TrainingArguments, 
    Trainer,
    EarlyStoppingCallback
)
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
import numpy as np
import os
from typing import Dict, List, Tuple
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# CONFIGURATION - UPDATE THESE PATHS
DATASET_PATH = "data/fake_news_dataset.csv"  # Path to your dataset
MODEL_NAME = "distilbert-base-uncased"  # Pre-trained model to fine-tune
OUTPUT_DIR = "models/fine-tuned-fake-news-detector"
MAX_LENGTH = 512
BATCH_SIZE = 16
LEARNING_RATE = 2e-5
NUM_EPOCHS = 3

class FakeNewsDataset(Dataset):
    """Custom dataset class for fake news detection"""
    
    def __init__(self, texts: List[str], labels: List[int], tokenizer, max_length: int = 512):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]
        
        # Tokenize the text
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

def load_and_preprocess_data(dataset_path: str) -> Tuple[List[str], List[int]]:
    """
    Load and preprocess the dataset
    
    Args:
        dataset_path: Path to the CSV dataset file
        
    Returns:
        Tuple of (texts, labels)
    """
    logger.info(f"Loading dataset from {dataset_path}")
    
    # Check if dataset exists
    if not os.path.exists(dataset_path):
        logger.error(f"Dataset not found at {dataset_path}")
        logger.info("Please create a CSV file with 'text' and 'label' columns")
        logger.info("Example:")
        logger.info("text,label")
        logger.info('"This is real news",0')
        logger.info('"This is fake news",1')
        raise FileNotFoundError(f"Dataset not found at {dataset_path}")
    
    # Load dataset
    df = pd.read_csv(dataset_path)
    
    # Validate required columns
    required_columns = ['text', 'label']
    if not all(col in df.columns for col in required_columns):
        raise ValueError(f"Dataset must contain columns: {required_columns}")
    
    # Clean and prepare data
    texts = df['text'].astype(str).tolist()
    labels = df['label'].astype(int).tolist()
    
    # Remove empty texts
    valid_indices = [i for i, text in enumerate(texts) if text.strip()]
    texts = [texts[i] for i in valid_indices]
    labels = [labels[i] for i in valid_indices]
    
    logger.info(f"Loaded {len(texts)} samples")
    logger.info(f"Label distribution: {pd.Series(labels).value_counts().to_dict()}")
    
    return texts, labels

def compute_metrics(eval_pred):
    """Compute metrics for evaluation"""
    predictions, labels = eval_pred
    predictions = np.argmax(predictions, axis=1)
    
    precision, recall, f1, _ = precision_recall_fscore_support(labels, predictions, average='weighted')
    accuracy = accuracy_score(labels, predictions)
    
    return {
        'accuracy': accuracy,
        'f1': f1,
        'precision': precision,
        'recall': recall
    }

def train_model():
    """Main training function"""
    logger.info("Starting model training...")
    
    # Load and preprocess data
    texts, labels = load_and_preprocess_data(DATASET_PATH)
    
    # Split data into train and validation sets
    train_texts, val_texts, train_labels, val_labels = train_test_split(
        texts, labels, test_size=0.2, random_state=42, stratify=labels
    )
    
    logger.info(f"Training samples: {len(train_texts)}")
    logger.info(f"Validation samples: {len(val_texts)}")
    
    # Load tokenizer and model
    logger.info(f"Loading tokenizer and model: {MODEL_NAME}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME, 
        num_labels=2,  # Binary classification: real vs fake
        problem_type="single_label_classification"
    )
    
    # Create datasets
    train_dataset = FakeNewsDataset(train_texts, train_labels, tokenizer, MAX_LENGTH)
    val_dataset = FakeNewsDataset(val_texts, val_labels, tokenizer, MAX_LENGTH)
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=BATCH_SIZE,
        per_device_eval_batch_size=BATCH_SIZE,
        warmup_steps=500,
        weight_decay=0.01,
        logging_dir=f'{OUTPUT_DIR}/logs',
        logging_steps=10,
        evaluation_strategy="steps",
        eval_steps=100,
        save_strategy="steps",
        save_steps=100,
        load_best_model_at_end=True,
        metric_for_best_model="f1",
        greater_is_better=True,
        learning_rate=LEARNING_RATE,
        report_to=None,  # Disable wandb/tensorboard
    )
    
    # Create trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        compute_metrics=compute_metrics,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=3)]
    )
    
    # Train the model
    logger.info("Starting training...")
    trainer.train()
    
    # Save the final model
    logger.info(f"Saving model to {OUTPUT_DIR}")
    trainer.save_model()
    tokenizer.save_pretrained(OUTPUT_DIR)
    
    # Evaluate on validation set
    logger.info("Evaluating model...")
    eval_results = trainer.evaluate()
    
    logger.info("Training completed!")
    logger.info(f"Final evaluation results: {eval_results}")
    
    return trainer, eval_results

def create_sample_dataset():
    """Create a sample dataset for testing purposes"""
    sample_data = [
        ("Scientists discover new species in the Amazon rainforest", 0),
        ("Breaking: Aliens land in New York City", 1),
        ("New study shows benefits of regular exercise", 0),
        ("Celebrity dies in mysterious circumstances", 1),
        ("Climate change affects global weather patterns", 0),
        ("Government covers up alien contact", 1),
        ("New technology improves renewable energy efficiency", 0),
        ("Vaccines cause autism, study claims", 1),
        ("Economic growth continues in developing countries", 0),
        ("Moon landing was faked by NASA", 1),
    ]
    
    df = pd.DataFrame(sample_data, columns=['text', 'label'])
    
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    # Save sample dataset
    sample_path = "data/sample_fake_news_dataset.csv"
    df.to_csv(sample_path, index=False)
    logger.info(f"Sample dataset created at {sample_path}")
    
    return sample_path

if __name__ == "__main__":
    # Check if dataset exists, if not create a sample one
    if not os.path.exists(DATASET_PATH):
        logger.info("Dataset not found. Creating sample dataset...")
        sample_path = create_sample_dataset()
        DATASET_PATH = sample_path
        logger.info("You can replace this with your own dataset and update DATASET_PATH")
    
    # Train the model
    try:
        trainer, results = train_model()
        logger.info("Model training completed successfully!")
        logger.info("The fine-tuned model is saved and ready for inference.")
        
    except Exception as e:
        logger.error(f"Training failed: {e}")
        raise
