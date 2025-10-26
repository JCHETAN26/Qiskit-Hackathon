#!/bin/bash
# BB84 QKD Hackathon - Quick Setup Script
# ======================================

echo "🔐 BB84 Quantum Key Distribution - Hackathon Setup"
echo "=================================================="

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed"
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Install minimal requirements for basic demo
echo "📥 Installing core requirements..."
pip install qiskit qiskit-aer numpy

echo ""
echo "🚀 SETUP COMPLETE!"
echo "=================="
echo ""
echo "🎯 Quick Demo (4-bit BB84 as required):"
echo "   python demo.py --quick"
echo ""
echo "📊 Full Analysis (requires matplotlib, seaborn, pandas):"
echo "   pip install -r requirements.txt"
echo "   python demo.py --full-analysis"
echo ""
echo "🔍 Verify All Deliverables:"
echo "   python verify_deliverables.py"
echo ""
echo "📓 Interactive Jupyter Notebook:"
echo "   pip install jupyter"
echo "   jupyter notebook BB84_Interactive_Demo.ipynb"
echo ""
echo "✅ Ready for hackathon submission!"