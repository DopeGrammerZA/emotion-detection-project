"""
Unit tests for emotion detection module
"""

import unittest
import sys
import os

# Add parent directory to path to import module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from emotion_detection.emotion_detection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    """Test cases for emotion detection functionality"""
    
    def test_joy_emotion(self):
        """Test that joy is correctly identified as dominant emotion"""
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result['dominant_emotion'], 'joy')
        self.assertIsNotNone(result['joy'])
        self.assertGreater(result['joy'], 0)
    
    def test_anger_emotion(self):
        """Test that anger is correctly identified as dominant emotion"""
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result['dominant_emotion'], 'anger')
        self.assertIsNotNone(result['anger'])
        self.assertGreater(result['anger'], 0)
    
    def test_disgust_emotion(self):
        """Test that disgust is correctly identified as dominant emotion"""
        result = emotion_detector("I feel disgusted just hearing about this")
        self.assertEqual(result['dominant_emotion'], 'disgust')
        self.assertIsNotNone(result['disgust'])
        self.assertGreater(result['disgust'], 0)
    
    def test_sadness_emotion(self):
        """Test that sadness is correctly identified as dominant emotion"""
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')
        self.assertIsNotNone(result['sadness'])
        self.assertGreater(result['sadness'], 0)
    
    def test_fear_emotion(self):
        """Test that fear is correctly identified as dominant emotion"""
        result = emotion_detector("I am really afraid that this will happen")
        self.assertEqual(result['dominant_emotion'], 'fear')
        self.assertIsNotNone(result['fear'])
        self.assertGreater(result['fear'], 0)
    
    def test_empty_input(self):
        """Test handling of empty input"""
        result = emotion_detector("")
        self.assertIsNone(result['dominant_emotion'])
        self.assertIsNone(result['anger'])
        self.assertIsNone(result['disgust'])
        self.assertIsNone(result['fear'])
        self.assertIsNone(result['joy'])
        self.assertIsNone(result['sadness'])
    
    def test_output_structure(self):
        """Test that output has correct structure"""
        result = emotion_detector("This is a test")
        expected_keys = ['anger', 'disgust', 'fear', 'joy', 'sadness', 'dominant_emotion']
        for key in expected_keys:
            self.assertIn(key, result)
    
    def test_emotion_scores_range(self):
        """Test that emotion scores are between 0 and 1"""
        result = emotion_detector("This is a test")
        emotions = ['anger', 'disgust', 'fear', 'joy', 'sadness']
        for emotion in emotions:
            if result[emotion] is not None:
                self.assertGreaterEqual(result[emotion], 0)
                self.assertLessEqual(result[emotion], 1)

def suite():
    """Create test suite"""
    suite = unittest.TestSuite()
    suite.addTest(TestEmotionDetection('test_joy_emotion'))
    suite.addTest(TestEmotionDetection('test_anger_emotion'))
    suite.addTest(TestEmotionDetection('test_disgust_emotion'))
    suite.addTest(TestEmotionDetection('test_sadness_emotion'))
    suite.addTest(TestEmotionDetection('test_fear_emotion'))
    suite.addTest(TestEmotionDetection('test_empty_input'))
    suite.addTest(TestEmotionDetection('test_output_structure'))
    suite.addTest(TestEmotionDetection('test_emotion_scores_range'))
    return suite

if __name__ == '__main__':
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())
