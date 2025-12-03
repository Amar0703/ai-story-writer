# src/sentiment_checker.py
from transformers import pipeline
import os

def get_sentiment_analyzer():
    return pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def check_tone(text: str) -> dict:
    clf = get_sentiment_analyzer()
    res = clf(text[:512])  # classifier has input length limits
    # returns list like [{'label': 'POSITIVE', 'score': 0.99}]
    return res[0]
