#!/usr/bin/env python3
"""
Test script for Instagram automation - validates basic functionality
without requiring Playwright or actual browser automation
"""

import os
import sys
import json
from pathlib import Path

def test_file_structure():
    """Test that required files exist"""
    print("🧪 Testing file structure...")
    
    required_files = [
        'main.py',
        'hashtags.py',
        'requirements.txt',
        'day_counter.txt',
        'drive_links.txt',
        '.github/workflows/post.yml'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required files found")
        return True

def test_drive_links():
    """Test that drive links file has valid URLs"""
    print("🧪 Testing drive links...")
    
    try:
        with open('drive_links.txt', 'r') as f:
            links = [line.strip() for line in f if line.strip()]
        
        if not links:
            print("❌ drive_links.txt is empty")
            return False
            
        valid_links = [link for link in links if link.startswith('http')]
        if len(valid_links) != len(links):
            print(f"⚠️ Found {len(links) - len(valid_links)} invalid URLs")
        
        print(f"✅ Found {len(valid_links)} valid URLs")
        return len(valid_links) > 0
        
    except Exception as e:
        print(f"❌ Error reading drive_links.txt: {e}")
        return False

def test_day_counter():
    """Test day counter functionality"""
    print("🧪 Testing day counter...")
    
    try:
        with open('day_counter.txt', 'r') as f:
            content = f.read().strip()
        
        day = int(content)
        if day < 1:
            print(f"❌ Invalid day counter: {day}")
            return False
        
        print(f"✅ Day counter is valid: {day}")
        return True
        
    except ValueError:
        print(f"❌ Day counter is not a valid number: {content}")
        return False
    except Exception as e:
        print(f"❌ Error reading day counter: {e}")
        return False

def test_storage_state():
    """Test storage state configuration"""
    print("🧪 Testing storage state...")
    
    storage_path = os.getenv("IG_STORAGE_STATE_PATH", "storage_state.json")
    storage_json = os.getenv("IG_STORAGE_STATE_JSON")
    
    if Path(storage_path).exists():
        try:
            with open(storage_path, 'r') as f:
                data = json.load(f)
            if 'cookies' in data:
                print(f"✅ Storage state file found with {len(data['cookies'])} cookies")
                return True
            else:
                print("❌ Storage state file missing cookies")
                return False
        except Exception as e:
            print(f"❌ Invalid storage state file: {e}")
            return False
    elif storage_json:
        print("✅ IG_STORAGE_STATE_JSON environment variable is set")
        return True
    else:
        print("⚠️ No storage state found (file or env var)")
        print("💡 This is expected for initial setup")
        return False

def test_github_workflow():
    """Test GitHub workflow configuration"""
    print("🧪 Testing GitHub workflow...")
    
    try:
        with open('.github/workflows/post.yml', 'r') as f:
            content = f.read()
        
        required_elements = [
            'IG_STORAGE_STATE_JSON',
            'playwright install',
            'python main.py'
        ]
        
        missing_elements = []
        for element in required_elements:
            if element not in content:
                missing_elements.append(element)
        
        if missing_elements:
            print(f"❌ Workflow missing: {missing_elements}")
            return False
        else:
            print("✅ GitHub workflow appears correctly configured")
            return True
            
    except Exception as e:
        print(f"❌ Error reading workflow file: {e}")
        return False

def test_environment():
    """Test environment configuration"""
    print("🧪 Testing environment...")
    
    # Check CI environment detection
    ci_vars = ['CI', 'GITHUB_ACTIONS', 'TRAVIS']
    ci_detected = any(os.getenv(var) for var in ci_vars)
    
    print(f"📍 CI environment detected: {ci_detected}")
    print(f"📍 PLAYWRIGHT_HEADLESS: {os.getenv('PLAYWRIGHT_HEADLESS', 'not set')}")
    print(f"📍 IG_STORAGE_STATE_PATH: {os.getenv('IG_STORAGE_STATE_PATH', 'not set')}")
    
    return True

def main():
    """Run all tests"""
    print("=" * 60)
    print("🧪 INSTAGRAM AUTOMATION TEST SUITE")
    print("=" * 60)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Drive Links", test_drive_links),
        ("Day Counter", test_day_counter),
        ("Storage State", test_storage_state),
        ("GitHub Workflow", test_github_workflow),
        ("Environment", test_environment),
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
    print("📊 TEST RESULTS")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\n📈 {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("🎉 All tests passed! Automation should work correctly.")
    else:
        print("⚠️ Some tests failed. Please fix the issues before running automation.")
        
    return passed == len(results)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)