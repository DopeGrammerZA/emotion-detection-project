"""
Test script to verify formatted output from emotion_detector
"""

import json
from emotion_detection.emotion_detection import emotion_detector

def test_emotion_detection():
    """Test the emotion detector with sample text"""
    
    # Test with a happy statement
    print("=" * 60)
    print("TEST 1: Happy Statement")
    print("=" * 60)
    result1 = emotion_detector("I love this new technology!")
    print(json.dumps(result1, indent=2))
    print()
    
    # Test with an angry statement
    print("=" * 60)
    print("TEST 2: Angry Statement")
    print("=" * 60)
    result2 = emotion_detector("I am really mad about this situation!")
    print(json.dumps(result2, indent=2))
    print()
    
    # Test with a sad statement
    print("=" * 60)
    print("TEST 3: Sad Statement")
    print("=" * 60)
    result3 = emotion_detector("I am so sad and depressed today")
    print(json.dumps(result3, indent=2))
    print()
    
    # Test with a fearful statement
    print("=" * 60)
    print("TEST 4: Fearful Statement")
    print("=" * 60)
    result4 = emotion_detector("I am terrified of what might happen")
    print(json.dumps(result4, indent=2))
    print()

if __name__ == "__main__":
    test_emotion_detection()
