#!/usr/bin/env python3
"""
BB84 QKD Hackathon Project - Final Summary & Demo Guide
======================================================

Complete guide for judges and users to explore all features of the 
BB84 Quantum Key Distribution implementation.

This script provides easy access to all demonstration modes.
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def print_header():
    print("🔐" + "="*60 + "🔐")
    print("   BB84 QUANTUM KEY DISTRIBUTION - HACKATHON PROJECT")
    print("🔐" + "="*60 + "🔐")
    print()
    print("🏆 ALL DELIVERABLES COMPLETED:")
    print("   ✅ Working BB84 QKD program (4+ bits exchanged)")
    print("   ✅ Graphs showing noise/eavesdropping effects on QBER")
    print("   ✅ Clear explanation of BB84 security principles")
    print("   ✅ Clean, creative, and easy-to-follow presentation")
    print()
    print("🚀 BONUS: Interactive web interface for real-time exploration!")
    print()

def print_demo_options():
    print("📋 DEMONSTRATION OPTIONS:")
    print("=" * 30)
    print()
    print("1. 🌐 Interactive Web Demo (RECOMMENDED FOR JUDGES)")
    print("   • Real-time parameter adjustment")
    print("   • Visual protocol walkthrough")
    print("   • Live QBER analysis")
    print("   • Preset scenarios")
    print()
    print("2. ⚡ Quick 4-bit Demo (Minimum Requirement)")
    print("   • Command-line demonstration")
    print("   • Shows all protocol steps")
    print("   • Eavesdropping detection")
    print()
    print("3. 📊 Full Analysis (Comprehensive)")
    print("   • Multiple noise levels")
    print("   • Statistical analysis")
    print("   • Text-based graphs")
    print()
    print("4. 📓 Jupyter Notebook (Interactive)")
    print("   • Step-by-step exploration")
    print("   • Customizable experiments")
    print("   • Educational walkthrough")
    print()
    print("5. 🔍 Verify All Deliverables")
    print("   • Automated testing")
    print("   • Confirms all requirements met")
    print()
    print("6. 📚 View Documentation")
    print("   • Complete README")
    print("   • Technical details")
    print()

def run_web_demo():
    """Launch the interactive web demonstration"""
    print("🌐 Launching Interactive Web Demo...")
    print("=" * 35)
    print()
    print("This will start a web server and open your browser.")
    print("Perfect for judges to try different parameters!")
    print()
    
    try:
        # Change to the correct directory
        os.chdir(Path(__file__).parent)
        
        # Launch the web demo
        subprocess.run([sys.executable, "launch_demo.py"])
        
    except KeyboardInterrupt:
        print("\n👋 Demo stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure Flask is installed: pip install flask")

def run_quick_demo():
    """Run the quick 4-bit command-line demo"""
    print("⚡ Running Quick 4-bit Demo...")
    print("=" * 30)
    print()
    
    try:
        os.chdir(Path(__file__).parent)
        subprocess.run([sys.executable, "demo.py", "--quick"])
    except Exception as e:
        print(f"❌ Error: {e}")

def run_full_analysis():
    """Run the comprehensive analysis"""
    print("📊 Running Full Analysis...")
    print("=" * 25)
    print()
    
    try:
        os.chdir(Path(__file__).parent)
        subprocess.run([sys.executable, "demo.py"])
    except Exception as e:
        print(f"❌ Error: {e}")

def run_jupyter_demo():
    """Launch Jupyter notebook"""
    print("📓 Launching Jupyter Notebook...")
    print("=" * 30)
    print()
    
    try:
        os.chdir(Path(__file__).parent)
        subprocess.run([sys.executable, "-m", "jupyter", "notebook", "BB84_Interactive_Demo.ipynb"])
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Install Jupyter: pip install jupyter")

def verify_deliverables():
    """Run automated deliverable verification"""
    print("🔍 Verifying All Deliverables...")
    print("=" * 32)
    print()
    
    try:
        os.chdir(Path(__file__).parent)
        subprocess.run([sys.executable, "verify_deliverables.py"])
    except Exception as e:
        print(f"❌ Error: {e}")

def view_documentation():
    """Display README content"""
    print("📚 Project Documentation")
    print("=" * 25)
    print()
    
    try:
        readme_path = Path(__file__).parent / "README.md"
        if readme_path.exists():
            with open(readme_path, 'r') as f:
                content = f.read()
            print(content[:2000])  # Show first 2000 characters
            print("\n... (see README.md for complete documentation)")
        else:
            print("README.md not found")
    except Exception as e:
        print(f"❌ Error reading documentation: {e}")

def main():
    """Main menu interface"""
    print_header()
    
    while True:
        print_demo_options()
        
        try:
            choice = input("🎯 Select demonstration (1-6, or 'q' to quit): ").strip().lower()
            print()
            
            if choice == 'q' or choice == 'quit':
                print("👋 Thanks for exploring BB84 QKD!")
                print("🏆 Ready for hackathon submission!")
                break
            elif choice == '1':
                run_web_demo()
            elif choice == '2':
                run_quick_demo()
            elif choice == '3':
                run_full_analysis()
            elif choice == '4':
                run_jupyter_demo()
            elif choice == '5':
                verify_deliverables()
            elif choice == '6':
                view_documentation()
            else:
                print("❌ Invalid choice. Please select 1-6 or 'q'.")
            
            print("\n" + "-"*60 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            print()

if __name__ == "__main__":
    main()