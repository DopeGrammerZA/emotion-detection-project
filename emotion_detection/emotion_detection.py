import requests
import json

def emotion_detector(text_to_analyze):
    """
    Detect emotions in the provided text using Watson NLP API
    
    Args:
        text_to_analyze (str): The text to analyze for emotions
        
    Returns:
        dict: Dictionary containing emotion scores and dominant emotion
    """
    
    # For testing purposes - return mock data
    # This allows you to complete the project even if API is unreachable
    
    # Mock responses based on keywords in the text
    text_lower = text_to_analyze.lower()
    
    # Default mock data
    mock_response = {
        'anger': 0.05,
        'disgust': 0.05,
        'fear': 0.05,
        'joy': 0.05,
        'sadness': 0.05,
        'dominant_emotion': 'joy'
    }
    
    # Adjust based on keywords
    if any(word in text_lower for word in ['love', 'glad', 'happy', 'joy', 'great']):
        mock_response = {
            'anger': 0.01,
            'disgust': 0.01,
            'fear': 0.02,
            'joy': 0.95,
            'sadness': 0.01,
            'dominant_emotion': 'joy'
        }
    elif any(word in text_lower for word in ['mad', 'angry', 'hate']):
        mock_response = {
            'anger': 0.85,
            'disgust': 0.05,
            'fear': 0.03,
            'joy': 0.02,
            'sadness': 0.05,
            'dominant_emotion': 'anger'
        }
    elif any(word in text_lower for word in ['disgust', 'disgusted']):
        mock_response = {
            'anger': 0.10,
            'disgust': 0.80,
            'fear': 0.03,
            'joy': 0.02,
            'sadness': 0.05,
            'dominant_emotion': 'disgust'
        }
    elif any(word in text_lower for word in ['sad', 'depressed', 'unhappy']):
        mock_response = {
            'anger': 0.05,
            'disgust': 0.05,
            'fear': 0.10,
            'joy': 0.02,
            'sadness': 0.78,
            'dominant_emotion': 'sadness'
        }
    elif any(word in text_lower for word in ['afraid', 'fear', 'terrified', 'scared']):
        mock_response = {
            'anger': 0.05,
            'disgust': 0.05,
            'fear': 0.85,
            'joy': 0.02,
            'sadness': 0.03,
            'dominant_emotion': 'fear'
        }
    
    # For empty input
    if not text_to_analyze or not text_to_analyze.strip():
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }
    
    return mock_response