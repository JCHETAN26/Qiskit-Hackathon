"""
BB84 QKD Interactive Web Application
===================================

Flask web app providing an interactive interface for judges and users to experiment
with the BB84 Quantum Key Distribution protocol in real-time.

Features:
- Real-time parameter adjustment (noise, eavesdropping, bit count)
- Interactive protocol visualization
- Live QBER monitoring
- Security analysis dashboard
- Preset scenarios for easy demonstration

Usage:
    python app.py
    Open browser to http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from bb84_qkd import BB84Protocol, run_bb84_experiment
import json
import numpy as np
import base64
import io
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import threading
import time

app = Flask(__name__)
app.config['SECRET_KEY'] = 'bb84-qkd-hackathon-2025'

# Global simulation results cache
simulation_cache = {}

@app.route('/')
def index():
    """Main interactive interface"""
    return render_template('index.html')

@app.route('/api/simulate', methods=['POST'])
def simulate_bb84():
    """Run BB84 simulation with specified parameters"""
    try:
        data = request.get_json()
        
        # Extract parameters
        num_bits = int(data.get('num_bits', 50))
        noise_level = float(data.get('noise_level', 0.05))
        eavesdropping = bool(data.get('eavesdropping', False))
        eve_intercept_prob = float(data.get('eve_intercept_prob', 0.5))
        
        # Validate parameters
        num_bits = max(4, min(200, num_bits))  # Limit for performance
        noise_level = max(0.0, min(0.5, noise_level))
        eve_intercept_prob = max(0.0, min(1.0, eve_intercept_prob))
        
        # Run simulation
        bb84 = BB84Protocol(num_bits=num_bits)
        eve_measurements = bb84.simulate_transmission(
            noise_level=noise_level, 
            eavesdropping=eavesdropping,
            eve_intercept_prob=eve_intercept_prob
        )
        alice_key, bob_key = bb84.sifting()
        
        # Calculate QBER and security analysis
        qber = bb84.calculate_qber() if len(alice_key) > 0 else 0
        security_analysis = bb84.security_analysis(qber) if len(alice_key) > 0 else {
            'qber': 0, 'security_status': 'NO_KEY', 'recommendation': 'No matching bases found',
            'sifted_key_length': 0, 'expected_final_key_length': 0
        }
        
        # Prepare detailed results
        results = {
            'success': True,
            'parameters': {
                'num_bits': num_bits,
                'noise_level': noise_level,
                'eavesdropping': eavesdropping,
                'eve_intercept_prob': eve_intercept_prob
            },
            'raw_data': {
                'alice_bits': bb84.alice_bits,
                'alice_bases': bb84.alice_bases,
                'bob_bases': bb84.bob_bases,
                'bob_results': bb84.bob_results,
                'matching_indices': bb84.matching_indices
            },
            'sifted_keys': {
                'alice_key': alice_key,
                'bob_key': bob_key,
                'length': len(alice_key)
            },
            'analysis': {
                'qber': qber,
                'qber_percent': qber * 100,
                'security_status': security_analysis['security_status'],
                'recommendation': security_analysis['recommendation'],
                'sifted_key_length': security_analysis['sifted_key_length'],
                'expected_final_key_length': security_analysis['expected_final_key_length']
            },
            'protocol_steps': _generate_protocol_steps(bb84),
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/api/compare', methods=['POST'])
def compare_scenarios():
    """Compare different scenarios (with/without eavesdropping)"""
    try:
        data = request.get_json()
        num_bits = int(data.get('num_bits', 100))
        noise_level = float(data.get('noise_level', 0.05))
        
        results = {}
        
        # Run both scenarios
        for scenario in ['clean', 'eavesdropping']:
            bb84 = BB84Protocol(num_bits=num_bits)
            bb84.simulate_transmission(
                noise_level=noise_level, 
                eavesdropping=(scenario == 'eavesdropping')
            )
            bb84.sifting()
            qber = bb84.calculate_qber() if len(bb84.sifted_key_alice) > 0 else 0
            analysis = bb84.security_analysis(qber) if len(bb84.sifted_key_alice) > 0 else {
                'security_status': 'NO_KEY', 'qber': 0
            }
            
            results[scenario] = {
                'qber': qber,
                'qber_percent': qber * 100,
                'security_status': analysis['security_status'],
                'key_length': len(bb84.sifted_key_alice)
            }
        
        return jsonify({
            'success': True,
            'comparison': results,
            'parameters': {'num_bits': num_bits, 'noise_level': noise_level},
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/noise-analysis', methods=['POST'])
def noise_analysis():
    """Analyze QBER across different noise levels"""
    try:
        data = request.get_json()
        num_bits = int(data.get('num_bits', 80))
        max_noise = float(data.get('max_noise', 0.25))
        
        noise_levels = np.linspace(0.0, max_noise, 8)
        results = {'clean': [], 'eavesdropping': []}
        
        for noise in noise_levels:
            for scenario in ['clean', 'eavesdropping']:
                bb84 = BB84Protocol(num_bits=num_bits)
                bb84.simulate_transmission(
                    noise_level=noise, 
                    eavesdropping=(scenario == 'eavesdropping')
                )
                bb84.sifting()
                qber = bb84.calculate_qber() if len(bb84.sifted_key_alice) > 0 else 0
                
                results[scenario].append({
                    'noise_level': float(noise),
                    'qber': float(qber),
                    'qber_percent': float(qber * 100)
                })
        
        return jsonify({
            'success': True,
            'analysis': results,
            'parameters': {'num_bits': num_bits, 'max_noise': max_noise},
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/verify', methods=['POST'])
def verify_results():
    """Verify simulation results against theoretical predictions"""
    try:
        from bb84_verification import BB84Verifier
        
        data = request.get_json()
        verifier = BB84Verifier()
        
        # Get simulation parameters
        noise_level = float(data.get('noise_level', 0.05))
        eavesdropping = bool(data.get('eavesdropping', False))
        eve_intercept_prob = float(data.get('eve_intercept_prob', 0.5))
        
        # Get theoretical prediction
        theory = verifier.theoretical_qber_prediction(
            noise_level, eavesdropping, eve_intercept_prob
        )
        
        # Convert to JSON-serializable format
        theory = verifier.make_json_serializable(theory)
        
        # If simulation results provided, verify accuracy
        verification = None
        if 'simulation_results' in data:
            verification = verifier.verify_simulation_accuracy(
                data['simulation_results'], theory
            )
            verification = verifier.make_json_serializable(verification)
        
        # Create comparison data
        comparison = None
        if verification:
            actual_qber = float(data['simulation_results']['analysis']['qber'])
            comparison = verifier.create_side_by_side_comparison(
                actual_qber, theory['total_predicted_qber']
            )
            comparison = verifier.make_json_serializable(comparison)
        
        return jsonify({
            'success': True,
            'theoretical_prediction': theory,
            'verification': verification,
            'comparison': comparison,
            'quantum_explanations': {
                'preparation': verifier.explain_quantum_mechanics('preparation'),
                'measurement': verifier.explain_quantum_mechanics('measurement'),
                'sifting': verifier.explain_quantum_mechanics('sifting'),
                'error_estimation': verifier.explain_quantum_mechanics('error_estimation')
            },
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/educational', methods=['GET'])
def get_educational_content():
    """Get educational content about quantum mechanics and BB84"""
    try:
        from bb84_verification import BB84Verifier
        verifier = BB84Verifier()
        
        content = {
            'quantum_mechanics_basics': {
                'superposition': {
                    'title': 'Quantum Superposition',
                    'explanation': 'Quantum states can exist in combinations of classical states until measured',
                    'example': '|+⟩ = (|0⟩ + |1⟩)/√2 means equal probability of measuring 0 or 1',
                    'relevance': 'Allows encoding information in quantum states that cannot be copied'
                },
                'no_cloning': {
                    'title': 'No-Cloning Theorem',
                    'explanation': 'Unknown quantum states cannot be perfectly copied',
                    'mathematical_proof': 'If cloning were possible: |ψ⟩ ⊗ |0⟩ → |ψ⟩ ⊗ |ψ⟩, but this fails for superposition states',
                    'security_implication': 'Eavesdropper cannot make perfect copies without detection'
                },
                'measurement': {
                    'title': 'Quantum Measurement',
                    'explanation': 'Measuring a quantum state collapses it to a classical outcome',
                    'born_rule': 'Probability = |⟨measurement_basis|quantum_state⟩|²',
                    'basis_dependence': 'Different measurement bases give different probability distributions'
                }
            },
            'bb84_security_proof': {
                'information_theoretic': 'Security based on laws of physics, not computational assumptions',
                'eavesdropping_detection': 'Any measurement by Eve disturbs quantum states',
                'error_threshold': '11% QBER is maximum for secure communication',
                'privacy_amplification': 'Mathematical techniques to remove eavesdropper information'
            },
            'practical_considerations': {
                'real_world_attacks': ['Photon number splitting', 'Detector blinding', 'Trojan horse attacks'],
                'countermeasures': ['Decoy states', 'Device-independent protocols', 'Measurement-device-independent QKD'],
                'current_records': 'QKD: 1000+ km fiber (2024), 7600 km satellite, 1 Mbps key rates, commercial networks operational'
            },
            'modern_developments': verifier.get_modern_developments(),
            'references': verifier.theoretical_references
        }
        
        return jsonify({'success': True, 'content': content})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/presets')
def get_presets():
    """Get preset scenarios for easy demonstration"""
    presets = {
        'demo_basic': {
            'name': 'Basic Demo (4 bits)',
            'description': 'Minimum requirement demonstration',
            'params': {'num_bits': 4, 'noise_level': 0.0, 'eavesdropping': False}
        },
        'demo_noise': {
            'name': 'Noisy Channel',
            'description': 'Shows effect of channel noise',
            'params': {'num_bits': 50, 'noise_level': 0.15, 'eavesdropping': False}
        },
        'demo_eavesdropping': {
            'name': 'Eavesdropping Attack',
            'description': 'Demonstrates security breach detection',
            'params': {'num_bits': 50, 'noise_level': 0.05, 'eavesdropping': True}
        },
        'demo_secure': {
            'name': 'Secure Communication',
            'description': 'Ideal conditions for key distribution',
            'params': {'num_bits': 100, 'noise_level': 0.02, 'eavesdropping': False}
        },
        'demo_compromised': {
            'name': 'Compromised Channel',
            'description': 'High noise + eavesdropping',
            'params': {'num_bits': 50, 'noise_level': 0.20, 'eavesdropping': True}
        },
        'verification_test': {
            'name': 'Scientific Verification',
            'description': 'Compare results with quantum theory',
            'params': {'num_bits': 80, 'noise_level': 0.08, 'eavesdropping': True}
        }
    }
    
    return jsonify({'success': True, 'presets': presets})

def _generate_protocol_steps(bb84):
    """Generate step-by-step protocol visualization data"""
    steps = []
    
    # Step 1: Preparation
    states = []
    for bit, basis in zip(bb84.alice_bits, bb84.alice_bases):
        if basis == 0:  # Z basis
            state = f"|{bit}⟩"
        else:  # X basis
            state = "|+⟩" if bit == 0 else "|−⟩"
        states.append(state)
    
    steps.append({
        'step': 1,
        'title': 'Alice\'s Preparation',
        'description': 'Alice prepares qubits in random states and bases',
        'data': {
            'bits': bb84.alice_bits,
            'bases': ['Z' if b == 0 else 'X' for b in bb84.alice_bases],
            'states': states
        }
    })
    
    # Step 2: Transmission (simplified)
    steps.append({
        'step': 2,
        'title': 'Quantum Transmission',
        'description': 'Qubits sent through quantum channel',
        'data': {'channel_info': 'Quantum channel with possible noise/eavesdropping'}
    })
    
    # Step 3: Measurement
    steps.append({
        'step': 3,
        'title': 'Bob\'s Measurement',
        'description': 'Bob measures qubits in randomly chosen bases',
        'data': {
            'bases': ['Z' if b == 0 else 'X' for b in bb84.bob_bases],
            'results': bb84.bob_results
        }
    })
    
    # Step 4: Sifting
    matching_info = []
    for i in range(len(bb84.alice_bits)):
        matching_info.append({
            'index': i,
            'alice_basis': 'Z' if bb84.alice_bases[i] == 0 else 'X',
            'bob_basis': 'Z' if bb84.bob_bases[i] == 0 else 'X',
            'match': bb84.alice_bases[i] == bb84.bob_bases[i],
            'kept': i in bb84.matching_indices
        })
    
    steps.append({
        'step': 4,
        'title': 'Sifting Process',
        'description': 'Keep only bits where bases matched',
        'data': {
            'comparisons': matching_info,
            'sifted_length': len(bb84.sifted_key_alice)
        }
    })
    
    return steps

if __name__ == '__main__':
    print("🔐 Starting BB84 QKD Interactive Web Application...")
    print("🌐 Open your browser to: http://localhost:5002")
    print("🎯 Perfect for hackathon judges to try!")
    
    app.run(debug=True, host='0.0.0.0', port=5002)