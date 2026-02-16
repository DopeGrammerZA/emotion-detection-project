"""
Flask server module for Emotion Detection Application.
This module provides a web interface for emotion analysis using Watson NLP.
"""

from flask import Flask, render_template, request
from emotion_detection.emotion_detection import emotion_detector

# Initialize Flask application
app = Flask(__name__)

@app.route('/')
def render_index_page():
    """
    Render the main page of the application

    Returns:
        str: Rendered HTML template
    """
    return render_template('index.html')

@app.route('/emotionDetector', methods=['POST'])
def emotion_detector_route():
    """
    Handle emotion detection requests from the web interface

    Returns:
        str: Formatted emotion analysis result or error message
    """
    # Get text from form
    text_to_analyze = request.form.get('text')

    # Validate input
    if not text_to_analyze or not text_to_analyze.strip():
        return "Invalid text! Please try again with a valid text input."

    # Analyze emotions
    result = emotion_detector(text_to_analyze)

    # Check for valid result
    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again with a valid text input."

    # Format the response
    response = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return response

if __name__ == '__main__':
    # Run the Flask application
    app.run(host='0.0.0.0', port=5000, debug=True)
