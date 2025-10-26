
import numpy as np
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
import random
from typing import List, Tuple, Dict
import seaborn as sns

class BB84Protocol:
    """Implementation of the BB84 Quantum Key Distribution Protocol"""
    
    def __init__(self, num_bits: int = 100):
        """
        Initialize BB84 protocol
        
        Args:
            num_bits: Number of bits to transmit
        """
        self.num_bits = num_bits
        self.simulator = AerSimulator()
        
        # Protocol data
        self.alice_bits = []
        self.alice_bases = []
        self.bob_bases = []
        self.bob_results = []
        self.sifted_key_alice = []
        self.sifted_key_bob = []
        self.matching_indices = []
        
    def generate_random_bits_and_bases(self) -> Tuple[List[int], List[int]]:
        """Generate random bits and bases for Alice"""
        bits = [random.randint(0, 1) for _ in range(self.num_bits)]
        bases = [random.randint(0, 1) for _ in range(self.num_bits)]  # 0=Z basis, 1=X basis
        return bits, bases
    
    def prepare_qubit_state(self, bit: int, basis: int) -> QuantumCircuit:
        """
        Prepare qubit in the specified state and basis
        
        Args:
            bit: 0 or 1
            basis: 0 (Z/rectilinear) or 1 (X/diagonal)
            
        Returns:
            QuantumCircuit with prepared qubit
        """
        qc = QuantumCircuit(1, 1)
        
        if basis == 0:  # Z basis (rectilinear): |0⟩, |1⟩
            if bit == 1:
                qc.x(0)  # |1⟩ state
            # |0⟩ state needs no preparation
        else:  # X basis (diagonal): |+⟩, |−⟩
            if bit == 0:
                qc.h(0)  # |+⟩ = (|0⟩ + |1⟩)/√2
            else:
                qc.x(0)  # First create |1⟩
                qc.h(0)  # Then |−⟩ = (|0⟩ - |1⟩)/√2
        
        return qc
    
    def measure_qubit(self, qc: QuantumCircuit, measurement_basis: int) -> QuantumCircuit:
        """
        Measure qubit in specified basis
        
        Args:
            qc: Quantum circuit with prepared qubit
            measurement_basis: 0 (Z basis) or 1 (X basis)
            
        Returns:
            Complete circuit with measurement
        """
        if measurement_basis == 1:  # X basis measurement
            qc.h(0)  # Rotate to measure in X basis
        
        qc.measure(0, 0)
        return qc
    
    def simulate_transmission(self, noise_level: float = 0.0, eavesdropping: bool = False, 
                            eve_intercept_prob: float = 0.5) -> None:
        """
        Simulate the complete BB84 transmission
        
        Args:
            noise_level: Probability of bit flip errors
            eavesdropping: Whether Eve is present
            eve_intercept_prob: Probability that Eve intercepts each qubit
        """
        print(f"Starting BB84 transmission with {self.num_bits} qubits...")
        print(f"Noise level: {noise_level:.2%}")
        print(f"Eavesdropping: {'Yes' if eavesdropping else 'No'}")
        
        # Step 1: Alice prepares random bits and bases
        self.alice_bits, self.alice_bases = self.generate_random_bits_and_bases()
        
        # Step 2: Bob chooses random measurement bases
        self.bob_bases = [random.randint(0, 1) for _ in range(self.num_bits)]
        
        # Step 3: Simulate quantum transmission and measurement
        self.bob_results = []
        eve_measurements = []
        
        for i in range(self.num_bits):
            # Alice prepares the qubit
            qc = self.prepare_qubit_state(self.alice_bits[i], self.alice_bases[i])
            
            # Eve's intercept-resend attack (if present)
            if eavesdropping and random.random() < eve_intercept_prob:
                # Eve measures in random basis
                eve_basis = random.randint(0, 1)
                eve_qc = qc.copy()
                eve_qc = self.measure_qubit(eve_qc, eve_basis)
                
                # Simulate Eve's measurement
                transpiled = transpile(eve_qc, self.simulator)
                job = self.simulator.run(transpiled, shots=1)
                eve_result = int(list(job.result().get_counts().keys())[0])
                eve_measurements.append((eve_basis, eve_result))
                
                # Eve prepares new qubit in her measured state and basis
                qc = self.prepare_qubit_state(eve_result, eve_basis)
            else:
                eve_measurements.append(None)
            
            # Add noise (random bit flips)
            if random.random() < noise_level:
                qc.x(0)  # Bit flip error
            
            # Bob measures the qubit
            qc = self.measure_qubit(qc, self.bob_bases[i])
            
            # Simulate Bob's measurement
            transpiled = transpile(qc, self.simulator)
            job = self.simulator.run(transpiled, shots=1)
            result = int(list(job.result().get_counts().keys())[0])
            self.bob_results.append(result)
        
        print(f"Quantum transmission complete!")
        return eve_measurements
    
    def sifting(self) -> Tuple[List[int], List[int]]:
        """
        Perform sifting: keep only bits where Alice and Bob used same basis
        
        Returns:
            Tuple of (Alice's sifted key, Bob's sifted key)
        """
        self.matching_indices = []
        self.sifted_key_alice = []
        self.sifted_key_bob = []
        
        for i in range(self.num_bits):
            if self.alice_bases[i] == self.bob_bases[i]:
                self.matching_indices.append(i)
                self.sifted_key_alice.append(self.alice_bits[i])
                self.sifted_key_bob.append(self.bob_results[i])
        
        print(f"Sifting complete: {len(self.sifted_key_alice)} bits retained out of {self.num_bits}")
        return self.sifted_key_alice, self.sifted_key_bob
    
    def calculate_qber(self, sample_size: int = None) -> float:
        """
        Calculate Quantum Bit Error Rate (QBER)
        
        Args:
            sample_size: Number of bits to sample for error estimation
            
        Returns:
            QBER as a fraction
        """
        if not self.sifted_key_alice:
            raise ValueError("Must perform sifting before calculating QBER")
        
        if sample_size is None:
            sample_size = min(20, len(self.sifted_key_alice) // 2)  # Use up to half for testing
        
        if sample_size > len(self.sifted_key_alice):
            sample_size = len(self.sifted_key_alice)
        
        # Randomly sample indices for error estimation
        test_indices = random.sample(range(len(self.sifted_key_alice)), sample_size)
        
        errors = 0
        for idx in test_indices:
            if self.sifted_key_alice[idx] != self.sifted_key_bob[idx]:
                errors += 1
        
        qber = errors / sample_size if sample_size > 0 else 0
        
        # Remove tested bits from final key (in practice)
        # For demonstration, we'll keep them but report the QBER
        
        print(f"QBER calculation: {errors} errors in {sample_size} test bits")
        print(f"QBER: {qber:.2%}")
        
        return qber
    
    def security_analysis(self, qber: float) -> Dict:
        """
        Analyze security based on QBER
        
        Args:
            qber: Quantum Bit Error Rate
            
        Returns:
            Security analysis dictionary
        """
        # Typical security thresholds
        if qber <= 0.11:  # 11% is theoretical limit for BB84
            security_status = "SECURE"
            recommendation = "Proceed with error correction and privacy amplification"
        elif qber <= 0.15:
            security_status = "MARGINAL"
            recommendation = "Consider environmental factors, possible weak eavesdropping"
        else:
            security_status = "COMPROMISED"
            recommendation = "ABORT - Strong eavesdropping or excessive noise detected"
        
        analysis = {
            'qber': qber,
            'security_status': security_status,
            'recommendation': recommendation,
            'sifted_key_length': len(self.sifted_key_alice),
            'expected_final_key_length': int(len(self.sifted_key_alice) * (1 - qber) * 0.8)  # Rough estimate after error correction
        }
        
        return analysis

def run_bb84_experiment(num_bits: int = 200, noise_levels: List[float] = None, 
                       eavesdropping_scenarios: List[bool] = None) -> Dict:
    """
    Run comprehensive BB84 experiments
    
    Args:
        num_bits: Number of bits to transmit
        noise_levels: List of noise levels to test
        eavesdropping_scenarios: List of eavesdropping scenarios
        
    Returns:
        Experimental results dictionary
    """
    if noise_levels is None:
        noise_levels = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]
    
    if eavesdropping_scenarios is None:
        eavesdropping_scenarios = [False, True]
    
    results = {
        'noise_levels': noise_levels,
        'eavesdropping_scenarios': eavesdropping_scenarios,
        'qber_results': {},
        'key_lengths': {},
        'security_analysis': {}
    }
    
    print("="*50)
    print("BB84 QKD EXPERIMENTAL ANALYSIS")
    print("="*50)
    
    for eaves in eavesdropping_scenarios:
        scenario_name = "With_Eavesdropping" if eaves else "No_Eavesdropping"
        results['qber_results'][scenario_name] = []
        results['key_lengths'][scenario_name] = []
        results['security_analysis'][scenario_name] = []
        
        print(f"\n--- Scenario: {scenario_name.replace('_', ' ')} ---")
        
        for noise in noise_levels:
            print(f"\nTesting noise level: {noise:.2%}")
            
            # Run BB84 protocol
            bb84 = BB84Protocol(num_bits)
            bb84.simulate_transmission(noise_level=noise, eavesdropping=eaves)
            bb84.sifting()
            
            qber = bb84.calculate_qber()
            analysis = bb84.security_analysis(qber)
            
            results['qber_results'][scenario_name].append(qber)
            results['key_lengths'][scenario_name].append(len(bb84.sifted_key_alice))
            results['security_analysis'][scenario_name].append(analysis)
            
            print(f"Final key length: {len(bb84.sifted_key_alice)} bits")
            print(f"Security status: {analysis['security_status']}")
    
    return results

if __name__ == "__main__":
    # Quick demonstration
    print("BB84 QKD Protocol - Quick Demo")
    print("="*30)
    
    # Simple run
    bb84 = BB84Protocol(num_bits=50)
    bb84.simulate_transmission(noise_level=0.05, eavesdropping=False)
    alice_key, bob_key = bb84.sifting()
    qber = bb84.calculate_qber()
    analysis = bb84.security_analysis(qber)
    
    print(f"\nRESULTS:")
    print(f"Alice's key: {''.join(map(str, alice_key[:10]))}..." if len(alice_key) > 10 else f"Alice's key: {''.join(map(str, alice_key))}")
    print(f"Bob's key:   {''.join(map(str, bob_key[:10]))}..." if len(bob_key) > 10 else f"Bob's key:   {''.join(map(str, bob_key))}")
    print(f"QBER: {qber:.2%}")
    print(f"Security: {analysis['security_status']}")