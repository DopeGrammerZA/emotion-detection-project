"""
Test script to verify emotion_detection module can be imported
"""

# Try to import the module
try:
    from emotion_detection import emotion_detection
    print("✅ Module imported successfully!")
    print(f"✅ Functions available: {dir(emotion_detection)}")
    
    # Test if emotion_detector function exists
    if hasattr(emotion_detection, 'emotion_detector'):
        print("✅ emotion_detector function is available")
    else:
        print("❌ emotion_detector function not found")
        
except ImportError as e:
    print(f"❌ Import failed: {e}")
    print("Please check your module structure")
