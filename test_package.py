"""
Test script to verify the packaged module works correctly
"""

import sys
import os

# Add the current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("TESTING PACKAGED MODULE")
print("=" * 60)

# Method 1: Import from package
try:
    from emotion_detection import emotion_detection
    print("✅ Method 1: from emotion_detection import emotion_detection")
    
    # Test the function
    result = emotion_detection.emotion_detector("This is a test")
    print(f"✅ Function called successfully")
    print(f"✅ Result type: {type(result)}")
    
except Exception as e:
    print(f"❌ Method 1 failed: {e}")

print()

# Method 2: Import specific function
try:
    from emotion_detection.emotion_detection import emotion_detector
    print("✅ Method 2: from emotion_detection.emotion_detection import emotion_detector")
    
    # Test the function
    result = emotion_detector("This is another test")
    print(f"✅ Function called successfully")
    print(f"✅ Sample result: {result}")
    
except Exception as e:
    print(f"❌ Method 2 failed: {e}")

print("\n✅ Package test completed!")
