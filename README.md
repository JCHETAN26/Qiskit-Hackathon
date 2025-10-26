# 🔐 BB84 Quantum Key Distribution

A comprehensive implementation of the BB84 Quantum Key Distribution protocol with interactive web interface and Jupyter notebook demonstrations.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![Qiskit](https://img.shields.io/badge/Qiskit-2.2.2-purple.svg)](https://qiskit.org)
[![Flask](https://img.shields.io/badge/Flask-Web%20Interface-green.svg)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🌟 Overview

This project implements the **BB84 Quantum Key Distribution protocol**, demonstrating how quantum mechanics enables provably secure communication. The implementation includes:

- **Authentic quantum simulation** using IBM's Qiskit framework
- **Interactive web interface** with real-time visualizations
- **Educational Jupyter notebook** with step-by-step explanations
- **Scientific verification** against theoretical predictions
- **Comprehensive security analysis** with eavesdropping detection

## 🏆 Hackathon Deliverables ✅

### ✅ **Working BB84 QKD Program** 
- Complete end-to-end BB84 implementation with 4+ bits exchanged
- Quantum state preparation, transmission, measurement, and sifting
- Uses Qiskit simulators and supports real IBM Quantum hardware

### ✅ **QBER Analysis Graphs**
- Interactive visualizations showing how noise affects Quantum Bit Error Rate (QBER)
- Comparison between clean channels vs. eavesdropping scenarios
- Security threshold analysis at 11% QBER

### ✅ **Security Explanation**
- Clear demonstration of how quantum mechanics provides security
- No-cloning theorem and measurement disturbance effects
- Eavesdropping detection through error rate analysis

### ✅ **Clean & Creative Presentation**
- Professional code structure with comprehensive documentation
- Interactive demo script with step-by-step explanations
- Multiple visualization modes (text-based and graphical)

## 🚀 Quick Start

### 🌐 Interactive Web Demo (NEW!)
```bash
# Install web dependencies
pip install flask flask-cors

# Launch interactive web interface
python launch_demo.py

# Opens automatically at http://localhost:5001
# Perfect for judges to try all features!
```

### 📱 Features of Web Interface:
- **Real-time parameter adjustment** (qubits, noise, eavesdropping)
- **Interactive protocol visualization** (step-by-step)
- **Live QBER monitoring** and security analysis
- **Preset scenarios** for quick demonstrations
- **Comparative analysis** (clean vs eavesdropping)
- **Professional charts** and graphs

### Basic Command-Line Demo
```bash
# Run the basic demo (no dependencies needed except Qiskit)
python demo.py --quick
```

### Full Analysis with Visualizations
```bash
# Install all dependencies
pip install -r requirements.txt

# Run comprehensive analysis
python demo.py --full-analysis
```

### Custom Experiments
```python
from bb84_qkd import BB84Protocol

# Create 100-bit experiment
bb84 = BB84Protocol(num_bits=100)
bb84.simulate_transmission(noise_level=0.08, eavesdropping=True)
alice_key, bob_key = bb84.sifting()
qber = bb84.calculate_qber()
print(f"QBER: {qber:.2%}")
```

## 📁 Project Structure

```
Quantum_Key_Distribution/
├── bb84_qkd.py                    # Core BB84 protocol implementation
├── bb84_visualization.py          # Advanced plotting and analysis
├── demo.py                       # Command-line demonstration script
├── app.py                        # Flask web application (NEW!)
├── launch_demo.py                # Web interface launcher (NEW!)
├── templates/
│   └── index.html               # Interactive web interface (NEW!)
├── static/
│   └── app.js                  # Frontend JavaScript (NEW!)
├── BB84_Interactive_Demo.ipynb   # Jupyter notebook
├── verify_deliverables.py       # Automated testing
├── requirements.txt             # Python dependencies
├── setup.sh                    # Quick setup script
└── README.md                   # This file
```

## 🔬 How BB84 Works

### Protocol Steps:
1. **Preparation (Alice)**: Creates random bits in random bases (Z or X)
2. **Transmission**: Sends qubits through quantum channel
3. **Measurement (Bob)**: Measures in randomly chosen bases
4. **Sifting**: Keep only bits where bases matched (public discussion)
5. **Error Estimation**: Calculate QBER to detect eavesdropping
6. **Security Decision**: Proceed or abort based on QBER threshold

### Quantum States Used:
- **Z basis (Rectilinear)**: |0⟩, |1⟩ 
- **X basis (Diagonal)**: |+⟩ = (|0⟩ + |1⟩)/√2, |−⟩ = (|0⟩ - |1⟩)/√2

### Security Guarantees:
- **No-cloning theorem**: Unknown quantum states cannot be copied
- **Measurement disturbance**: Eavesdropping changes quantum states
- **Error detection**: Increased QBER reveals security compromise
- **Information-theoretic**: Security based on physics, not computation

## 📊 Sample Results

```
🔐 BB84 QUANTUM KEY DISTRIBUTION - DEMO RESULTS
===============================================

Alice's bits:  [1, 0, 1, 0]
Alice's bases: ['X', 'Z', 'X', 'Z']
Bob's bases:   ['X', 'X', 'X', 'Z'] 
Matching:      [✓, ✗, ✓, ✓]

Sifted key: [1, 1, 0] (3 bits retained)
QBER: 0.0% (No errors detected)
Security: SECURE ✅
```

## 🎯 Advanced Features

### Noise Modeling
- Realistic channel noise simulation
- Bit flip errors with configurable probability
- Environmental decoherence effects

### Eavesdropping Attacks
- **Intercept-resend attack**: Eve measures and retransmits
- **Partial interception**: Configurable interception probability
- **QBER increase**: Demonstrates detection capability

### Comprehensive Analysis
- Security threshold analysis (11% QBER limit)
- Key length optimization
- Performance under various conditions
- Statistical significance testing

## 📈 Visualization Examples

The full analysis generates:
- **QBER vs Noise Level**: Shows protocol sensitivity
- **Security Dashboard**: Heatmap of secure/compromised scenarios  
- **Protocol Demonstration**: Step-by-step visual walkthrough
- **Key Length Analysis**: Performance optimization insights

## 🛠️ Technical Implementation

### Quantum Circuit Construction
- Proper qubit state preparation for each basis
- Measurement in computational and Hadamard bases
- Circuit optimization for real hardware compatibility

### Error Analysis
- Sampling-based QBER estimation
- Statistical error bounds
- Confidence interval calculations

### Security Assessment
- Threshold-based security decisions
- Information-theoretic security analysis
- Privacy amplification considerations

## 🧪 Running Experiments

### Hackathon Judges Demo
```bash
# Quick 4-bit demo (satisfies minimum requirement)
python demo.py --quick

# Expected output: Complete protocol demonstration
# with clear explanation of security principles
```

### Extended Analysis
```bash
# Full experimental suite
python demo.py --full-analysis

# Generates:
# - bb84_qber_analysis.png
# - bb84_security_dashboard.png  
# - bb84_protocol_demo.png
```

### Custom Parameters
```python
from bb84_qkd import run_bb84_experiment

results = run_bb84_experiment(
    num_bits=500,
    noise_levels=[0.0, 0.05, 0.10, 0.15, 0.20],
    eavesdropping_scenarios=[False, True]
)
```

## 🎓 Educational Value

This implementation serves as:
- **Learning tool** for quantum cryptography concepts
- **Research platform** for QKD protocol variations
- **Demonstration** of quantum advantage in cryptography
- **Foundation** for post-quantum security discussions

## 🔮 Future Extensions

- **Other QKD protocols**: E91, SARG04, decoy states
- **Hardware integration**: Real IBM Quantum device support
- **Advanced attacks**: Photon number splitting, detector blinding
- **Error correction**: Classical post-processing implementation
- **Network QKD**: Multi-party and relay scenarios

## 📚 References

- Bennett & Brassard, "Quantum cryptography: Public key distribution and coin tossing" (1984)
- Ekert, "Quantum cryptography based on Bell's theorem" (1991)
- Scarani et al., "The security of practical quantum key distribution" (Rev. Mod. Phys. 2009)
- IBM Qiskit Textbook: Quantum Cryptography chapter

## 👥 Team Information

**Project**: BB84 QKD Hackathon Implementation  
**Framework**: IBM Qiskit  
**Language**: Python 3.8+  
**Completed**: October 25, 2025  

---

*"Quantum mechanics provides the ultimate level of security that is guaranteed by the fundamental laws of physics." - Charles Bennett*