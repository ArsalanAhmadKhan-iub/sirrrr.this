#!/usr/bin/env python3
"""
Setup script for Instagram automation
Helps users create the required storage_state.json file
"""

import os
import json
import subprocess
import sys
from pathlib import Path

def check_playwright_installed():
    """Check if Playwright is installed"""
    try:
        import playwright
        return True
    except ImportError:
        return False

def install_playwright():
    """Install Playwright"""
    print("📦 Installing Playwright...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "playwright"], check=True)
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)
        print("✅ Playwright installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install Playwright: {e}")
        return False

def create_storage_state():
    """Help user create storage state using Playwright codegen"""
    print("\n🔧 Creating Instagram storage state...")
    print("This will open a browser where you need to:")
    print("1. Go to instagram.com")
    print("2. Log into your Instagram account")
    print("3. Close the browser when done")
    print("\nPress Enter to continue...")
    input()
    
    try:
        # Use playwright codegen to help create storage state
        cmd = [
            sys.executable, "-m", "playwright", "codegen",
            "--target", "python",
            "--save-storage", "storage_state.json",
            "https://www.instagram.com"
        ]
        
        print("🌐 Opening browser for Instagram login...")
        subprocess.run(cmd, check=True)
        
        if Path("storage_state.json").exists():
            print("✅ Storage state created successfully!")
            
            # Validate the storage state
            with open("storage_state.json", "r") as f:
                data = json.load(f)
            
            if "cookies" in data and len(data["cookies"]) > 0:
                print(f"✅ Found {len(data['cookies'])} cookies in storage state")
                return True
            else:
                print("⚠️ Storage state created but no cookies found")
                print("   Make sure you logged into Instagram before closing the browser")
                return False
        else:
            print("❌ Storage state file was not created")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create storage state: {e}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def create_env_file():
    """Create .env file with storage state for local testing"""
    print("\n📝 Creating .env file for local testing...")
    
    if not Path("storage_state.json").exists():
        print("❌ storage_state.json not found")
        return False
    
    try:
        with open("storage_state.json", "r") as f:
            storage_data = json.dumps(json.load(f))
        
        env_content = f"""# Instagram Automation Environment Variables
IG_STORAGE_STATE_PATH=storage_state.json
PLAYWRIGHT_HEADLESS=false
DRY_RUN=false

# For GitHub Actions (use as secret):
# IG_STORAGE_STATE_JSON={storage_data}
"""
        
        with open(".env", "w") as f:
            f.write(env_content)
        
        print("✅ .env file created")
        print("💡 You can now run: python main.py")
        return True
        
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def setup_github_secret():
    """Provide instructions for setting up GitHub secret"""
    print("\n🔐 Setting up GitHub Secret...")
    
    if not Path("storage_state.json").exists():
        print("❌ storage_state.json not found")
        print("   Run the storage state creation first")
        return False
    
    try:
        with open("storage_state.json", "r") as f:
            storage_data = json.load(f)
        
        storage_json = json.dumps(storage_data, separators=(',', ':'))
        
        print("📋 To set up GitHub Actions:")
        print("1. Go to your repository on GitHub")
        print("2. Click Settings > Secrets and Variables > Actions")
        print("3. Click 'New repository secret'")
        print("4. Name: IG_STORAGE_STATE_JSON")
        print("5. Value: (copy the JSON below)")
        print("\n" + "="*50)
        print("📄 JSON to copy (click to select all):")
        print("="*50)
        print(storage_json)
        print("="*50)
        print("\n⚠️ SECURITY WARNING:")
        print("   - This contains your Instagram login session")
        print("   - Only share this with trusted repository collaborators")
        print("   - The session will expire eventually and need renewal")
        
        return True
        
    except Exception as e:
        print(f"❌ Error reading storage state: {e}")
        return False

def main():
    """Main setup function"""
    print("=" * 60)
    print("🚀 INSTAGRAM AUTOMATION SETUP")
    print("=" * 60)
    
    print("This script will help you set up Instagram automation.")
    print("You'll need a valid Instagram account to proceed.\n")
    
    # Check Playwright
    if not check_playwright_installed():
        print("📦 Playwright not found. Installing...")
        if not install_playwright():
            print("❌ Setup failed. Please install Playwright manually.")
            return False
    
    # Create storage state
    print("\n🔧 Storage State Setup")
    print("You need to create a storage state file with your Instagram login.")
    
    if Path("storage_state.json").exists():
        print("✅ storage_state.json already exists")
        overwrite = input("Do you want to recreate it? (y/N): ").lower().strip()
        if overwrite == 'y':
            if not create_storage_state():
                return False
    else:
        if not create_storage_state():
            return False
    
    # Setup options
    print("\n🛠️ Setup Options:")
    print("1. Create .env file for local testing")
    print("2. Show GitHub secret setup instructions")
    print("3. Both")
    print("4. Skip")
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice in ['1', '3']:
        create_env_file()
    
    if choice in ['2', '3']:
        setup_github_secret()
    
    print("\n🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("   Local testing: python main.py")
    print("   GitHub Actions: Push to repository (if secret is set)")
    print("   Test automation: python test_automation.py")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        sys.exit(1)