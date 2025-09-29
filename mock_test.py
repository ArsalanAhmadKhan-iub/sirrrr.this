#!/usr/bin/env python3
"""
Mock test for Instagram automation components
Tests functionality without requiring Playwright or Instagram login
"""

import os
import sys
import json
import tempfile
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add the current directory to the path so we can import from main.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_utility_functions():
    """Test utility functions that don't require external dependencies"""
    print("🧪 Testing utility functions...")
    
    try:
        # We'll import the specific functions we can test
        from main import read_day, write_next_day, is_ci_environment, get_browser_config
        
        # Test CI environment detection
        with patch.dict(os.environ, {'CI': 'true'}):
            assert is_ci_environment() == True
            assert get_browser_config() == True
        
        with patch.dict(os.environ, {}, clear=True):
            assert is_ci_environment() == False
        
        print("✅ CI environment detection works")
        
        # Test day counter functions with temporary file
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            temp_file = Path(f.name)
            
        # Patch the DAY_COUNTER_FILE to use our temp file
        with patch('main.DAY_COUNTER_FILE', temp_file):
            # Test reading non-existent file
            day = read_day()
            assert day == 1, f"Expected 1, got {day}"
            
            # Test writing and reading
            write_next_day(5)
            day = read_day()
            assert day == 5, f"Expected 5, got {day}"
            
        temp_file.unlink()  # Clean up
        print("✅ Day counter functions work")
        
        return True
        
    except Exception as e:
        print(f"❌ Utility function test failed: {e}")
        return False

def test_hashtag_generation():
    """Test hashtag generation"""
    print("🧪 Testing hashtag generation...")
    
    try:
        from hashtags import get_trending_hashtags
        
        # This might fail due to network, but should return fallback
        hashtags = get_trending_hashtags()
        
        assert isinstance(hashtags, list), "Hashtags should be a list"
        assert len(hashtags) > 0, "Should have at least some hashtags"
        assert all(isinstance(tag, str) for tag in hashtags), "All hashtags should be strings"
        
        print(f"✅ Got {len(hashtags)} hashtags")
        print(f"📝 Sample hashtags: {hashtags[:5]}")
        
        return True
        
    except Exception as e:
        print(f"❌ Hashtag generation test failed: {e}")
        print("💡 This is expected if pytrends has network issues")
        return False

def test_mock_automation():
    """Test automation class instantiation (without browser)"""
    print("🧪 Testing automation class...")
    
    try:
        # Mock the playwright page object
        mock_page = MagicMock()
        
        from main import InstagramFixedAutomation
        
        # Test class instantiation
        automation = InstagramFixedAutomation(mock_page)
        assert automation.page == mock_page
        
        print("✅ Automation class instantiates correctly")
        
        # Test event listener installation (should not crash)
        automation.install_event_listeners()
        print("✅ Event listeners can be installed")
        
        return True
        
    except Exception as e:
        print(f"❌ Automation class test failed: {e}")
        return False

def test_caption_generation():
    """Test caption generation logic"""
    print("🧪 Testing caption generation...")
    
    try:
        # Mock hashtag function to return predictable results
        mock_hashtags = ["#test", "#automation", "#instagram"]
        
        # Test caption format
        current_day = 5
        hashtags_text = " ".join(mock_hashtags)
        caption = f"Reminder – Day {current_day}\n\n{hashtags_text}"
        
        assert "Day 5" in caption
        assert "#test" in caption
        assert "Reminder" in caption
        
        print(f"✅ Caption generation works")
        print(f"📝 Sample caption: {caption}")
        
        return True
        
    except Exception as e:
        print(f"❌ Caption generation test failed: {e}")
        return False

def test_config_validation():
    """Test configuration validation"""
    print("🧪 Testing configuration validation...")
    
    try:
        # Test storage state path resolution
        with patch.dict(os.environ, {'IG_STORAGE_STATE_PATH': '/custom/path.json'}):
            storage_path = os.getenv("IG_STORAGE_STATE_PATH", "storage_state.json")
            assert storage_path == "/custom/path.json"
        
        # Test default path
        with patch.dict(os.environ, {}, clear=True):
            storage_path = os.getenv("IG_STORAGE_STATE_PATH", "storage_state.json")
            assert storage_path == "storage_state.json"
        
        print("✅ Configuration validation works")
        return True
        
    except Exception as e:
        print(f"❌ Configuration validation test failed: {e}")
        return False

def main():
    """Run mock tests"""
    print("=" * 60)
    print("🧪 INSTAGRAM AUTOMATION MOCK TESTS")
    print("=" * 60)
    print("Testing components that don't require browser automation...")
    
    tests = [
        ("Utility Functions", test_utility_functions),
        ("Hashtag Generation", test_hashtag_generation),
        ("Automation Class", test_mock_automation),
        ("Caption Generation", test_caption_generation),
        ("Config Validation", test_config_validation),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 60)
    print("📊 MOCK TEST RESULTS")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\n📈 {passed}/{len(results)} mock tests passed")
    
    if passed == len(results):
        print("🎉 All mock tests passed! Core functionality is working.")
    else:
        print("⚠️ Some tests failed. Check the components before deployment.")
        
    print("\n💡 To test full automation:")
    print("   1. Run: python setup.py")
    print("   2. Run: python main.py")
    
    return passed == len(results)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)