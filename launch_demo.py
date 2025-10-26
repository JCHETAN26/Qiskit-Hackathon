#!/usr/bin/env python3
"""
BB84 QKD Interactive Demo - Launcher
===================================

Simple launcher script for the BB84 QKD web application.
Opens the web interface automatically for judges to try.
"""

import os
import sys
import time
import webbrowser
import threading
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)  # Wait for Flask to start
    webbrowser.open('http://localhost:5001')
    print("🌐 Browser opened! If it didn't open automatically, visit: http://localhost:5001")

def main():
    print("🔐 BB84 QKD Interactive Demo - Starting Web Interface")
    print("=" * 55)
    print()
    print("🎯 Perfect for hackathon judges to try!")
    print("🔬 Interactive quantum cryptography demonstration")
    print("📊 Real-time QBER analysis and security assessment")
    print()
    
    # Check if we're in the right directory
    if not os.path.exists('bb84_qkd.py'):
        print("❌ Error: bb84_qkd.py not found!")
        print("Please run this script from the Quantum_Key_Distribution directory")
        return
    
    # Start browser opening thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Import and run Flask app
    try:
        from app import app
        print("🚀 Starting web server...")
        print("🌐 Interface will be available at: http://localhost:5001")
        print("📱 Judges can interact with all parameters in real-time!")
        print()
        print("Press Ctrl+C to stop the server")
        print("-" * 40)
        
        app.run(host='0.0.0.0', port=5001, debug=False)
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Make sure Flask is installed: pip install flask")
    except KeyboardInterrupt:
        print("\n👋 Demo stopped. Thanks for trying BB84 QKD!")
    except Exception as e:
        print(f"❌ Error starting web interface: {e}")

if __name__ == "__main__":
    main()