"""
BB84 QKD Visualization and Analysis Module
=========================================

This module provides comprehensive visualization and analysis tools for BB84 QKD results,
including QBER analysis, security assessment, and performance comparison charts.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from typing import Dict, List
import pandas as pd
from bb84_qkd import run_bb84_experiment, BB84Protocol

# Set style for better-looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class BB84Visualizer:
    """Visualization and analysis tools for BB84 QKD experiments"""
    
    def __init__(self):
        self.results = None
        
    def plot_qber_analysis(self, results: Dict, save_path: str = None):
        """
        Plot QBER vs noise level for different scenarios
        
        Args:
            results: Results from run_bb84_experiment
            save_path: Optional path to save the plot
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        noise_levels = results['noise_levels']
        
        # Plot 1: QBER vs Noise Level
        for scenario in results['qber_results']:
            qber_values = [qber * 100 for qber in results['qber_results'][scenario]]  # Convert to percentage
            label = scenario.replace('_', ' ')
            ax1.plot(noise_levels, qber_values, marker='o', linewidth=2, markersize=8, label=label)
        
        ax1.axhline(y=11, color='red', linestyle='--', alpha=0.7, label='Security Threshold (11%)')
        ax1.set_xlabel('Channel Noise Level', fontsize=12)
        ax1.set_ylabel('QBER (%)', fontsize=12)
        ax1.set_title('Quantum Bit Error Rate vs Channel Noise', fontsize=14, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        ax1.set_ylim(0, max(max(results['qber_results'][s]) for s in results['qber_results']) * 100 + 5)
        
        # Plot 2: Key Length vs Noise Level
        for scenario in results['key_lengths']:
            key_lengths = results['key_lengths'][scenario]
            label = scenario.replace('_', ' ')
            ax2.plot(noise_levels, key_lengths, marker='s', linewidth=2, markersize=8, label=label)
        
        ax2.set_xlabel('Channel Noise Level', fontsize=12)
        ax2.set_ylabel('Sifted Key Length (bits)', fontsize=12)
        ax2.set_title('Key Length vs Channel Noise', fontsize=14, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"QBER analysis plot saved to: {save_path}")
        
        plt.show()
    
    def plot_security_dashboard(self, results: Dict, save_path: str = None):
        """
        Create a security analysis dashboard
        
        Args:
            results: Results from run_bb84_experiment
            save_path: Optional path to save the plot
        """
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        noise_levels = results['noise_levels']
        
        # Plot 1: Security Status Heatmap
        security_data = []
        scenarios = list(results['security_analysis'].keys())
        
        for scenario in scenarios:
            security_row = []
            for analysis in results['security_analysis'][scenario]:
                if analysis['security_status'] == 'SECURE':
                    security_row.append(1)
                elif analysis['security_status'] == 'MARGINAL':
                    security_row.append(0.5)
                else:
                    security_row.append(0)
            security_data.append(security_row)
        
        sns.heatmap(security_data, 
                   xticklabels=[f"{n:.0%}" for n in noise_levels],
                   yticklabels=[s.replace('_', ' ') for s in scenarios],
                   cmap='RdYlGn', vmin=0, vmax=1,
                   annot=True, fmt='.1f', ax=ax1,
                   cbar_kws={'label': 'Security Level'})
        ax1.set_title('Security Status by Scenario and Noise Level', fontweight='bold')
        ax1.set_xlabel('Noise Level')
        ax1.set_ylabel('Scenario')
        
        # Plot 2: QBER Distribution
        all_qber_no_eaves = [q * 100 for q in results['qber_results']['No_Eavesdropping']]
        all_qber_eaves = [q * 100 for q in results['qber_results']['With_Eavesdropping']]
        
        ax2.hist(all_qber_no_eaves, alpha=0.7, label='No Eavesdropping', bins=10, color='green')
        ax2.hist(all_qber_eaves, alpha=0.7, label='With Eavesdropping', bins=10, color='red')
        ax2.axvline(x=11, color='black', linestyle='--', label='Security Threshold')
        ax2.set_xlabel('QBER (%)')
        ax2.set_ylabel('Frequency')
        ax2.set_title('QBER Distribution', fontweight='bold')
        ax2.legend()
        
        # Plot 3: Expected Final Key Length
        for scenario in results['security_analysis']:
            final_key_lengths = [analysis['expected_final_key_length'] 
                               for analysis in results['security_analysis'][scenario]]
            label = scenario.replace('_', ' ')
            ax3.plot(noise_levels, final_key_lengths, marker='d', linewidth=2, markersize=8, label=label)
        
        ax3.set_xlabel('Channel Noise Level')
        ax3.set_ylabel('Expected Final Key Length (bits)')
        ax3.set_title('Expected Final Key Length (After Error Correction)', fontweight='bold')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # Plot 4: Security Recommendations
        recommendation_counts = {'SECURE': 0, 'MARGINAL': 0, 'COMPROMISED': 0}
        for scenario in results['security_analysis']:
            for analysis in results['security_analysis'][scenario]:
                if analysis['qber'] <= 0.11:
                    recommendation_counts['SECURE'] += 1
                elif analysis['qber'] <= 0.15:
                    recommendation_counts['MARGINAL'] += 1
                else:
                    recommendation_counts['COMPROMISED'] += 1
        
        colors = ['green', 'orange', 'red']
        ax4.pie(recommendation_counts.values(), labels=recommendation_counts.keys(), 
               autopct='%1.1f%%', colors=colors, startangle=90)
        ax4.set_title('Overall Security Assessment Distribution', fontweight='bold')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Security dashboard saved to: {save_path}")
        
        plt.show()
    
    def plot_protocol_demonstration(self, save_path: str = None):
        """
        Create a visual demonstration of the BB84 protocol steps
        
        Args:
            save_path: Optional path to save the plot
        """
        # Run a small example for demonstration
        bb84 = BB84Protocol(num_bits=8)
        bb84.simulate_transmission(noise_level=0.1, eavesdropping=False)
        bb84.sifting()
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 10))
        
        # Plot 1: Alice's preparation
        bit_positions = range(len(bb84.alice_bits))
        colors_bits = ['lightblue' if bit == 0 else 'lightcoral' for bit in bb84.alice_bits]
        colors_bases = ['blue' if basis == 0 else 'red' for basis in bb84.alice_bases]
        
        ax1.bar(bit_positions, [1]*len(bb84.alice_bits), color=colors_bits, alpha=0.7, label='Bits')
        ax1.bar(bit_positions, [0.5]*len(bb84.alice_bases), color=colors_bases, alpha=0.7, label='Bases')
        
        # Add bit values as text
        for i, (bit, basis) in enumerate(zip(bb84.alice_bits, bb84.alice_bases)):
            ax1.text(i, 0.75, str(bit), ha='center', va='center', fontweight='bold')
            ax1.text(i, 0.25, 'Z' if basis == 0 else 'X', ha='center', va='center', fontweight='bold')
        
        ax1.set_title("Alice's Preparation (Bits + Bases)", fontweight='bold')
        ax1.set_xlabel('Qubit Position')
        ax1.set_xticks(bit_positions)
        ax1.set_yticks([0.25, 0.75])
        ax1.set_yticklabels(['Basis', 'Bit'])
        ax1.legend()
        
        # Plot 2: Bob's measurement
        colors_bob_bases = ['blue' if basis == 0 else 'red' for basis in bb84.bob_bases]
        colors_bob_results = ['lightblue' if bit == 0 else 'lightcoral' for bit in bb84.bob_results]
        
        ax2.bar(bit_positions, [0.5]*len(bb84.bob_bases), color=colors_bob_bases, alpha=0.7, label='Measurement Bases')
        ax2.bar(bit_positions, [1]*len(bb84.bob_results), color=colors_bob_results, alpha=0.7, label='Results')
        
        for i, (basis, result) in enumerate(zip(bb84.bob_bases, bb84.bob_results)):
            ax2.text(i, 0.25, 'Z' if basis == 0 else 'X', ha='center', va='center', fontweight='bold')
            ax2.text(i, 0.75, str(result), ha='center', va='center', fontweight='bold')
        
        ax2.set_title("Bob's Measurement (Bases + Results)", fontweight='bold')
        ax2.set_xlabel('Qubit Position')
        ax2.set_xticks(bit_positions)
        ax2.set_yticks([0.25, 0.75])
        ax2.set_yticklabels(['Basis', 'Result'])
        ax2.legend()
        
        # Plot 3: Sifting process
        matching_positions = bb84.matching_indices
        sifted_alice = bb84.sifted_key_alice
        sifted_bob = bb84.sifted_key_bob
        
        if matching_positions:
            ax3.bar(range(len(sifted_alice)), [1]*len(sifted_alice), 
                   color=['lightblue' if bit == 0 else 'lightcoral' for bit in sifted_alice], 
                   alpha=0.7, label="Alice's Sifted Key")
            ax3.bar(range(len(sifted_bob)), [0.5]*len(sifted_bob), 
                   color=['lightblue' if bit == 0 else 'lightcoral' for bit in sifted_bob], 
                   alpha=0.7, label="Bob's Sifted Key")
            
            for i, (a_bit, b_bit) in enumerate(zip(sifted_alice, sifted_bob)):
                ax3.text(i, 0.75, str(a_bit), ha='center', va='center', fontweight='bold')
                ax3.text(i, 0.25, str(b_bit), ha='center', va='center', fontweight='bold')
                # Highlight errors
                if a_bit != b_bit:
                    ax3.add_patch(plt.Rectangle((i-0.4, 0.1), 0.8, 0.8, 
                                              fill=False, edgecolor='red', linewidth=3))
        
        ax3.set_title('Sifted Keys (Matching Bases Only)', fontweight='bold')
        ax3.set_xlabel('Sifted Bit Position')
        ax3.set_yticks([0.25, 0.75])
        ax3.set_yticklabels(['Bob', 'Alice'])
        ax3.legend()
        
        # Plot 4: Error analysis
        if len(sifted_alice) > 0:
            errors = sum(1 for a, b in zip(sifted_alice, sifted_bob) if a != b)
            qber = errors / len(sifted_alice) if len(sifted_alice) > 0 else 0
            
            categories = ['Correct Bits', 'Error Bits']
            values = [len(sifted_alice) - errors, errors]
            colors = ['green', 'red']
            
            ax4.pie(values, labels=categories, autopct='%1.1f%%', colors=colors, startangle=90)
            ax4.set_title(f'Error Analysis\nQBER = {qber:.1%}', fontweight='bold')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Protocol demonstration saved to: {save_path}")
        
        plt.show()

def create_comprehensive_analysis():
    """Run comprehensive BB84 analysis and create all visualizations"""
    print("🔬 Running Comprehensive BB84 QKD Analysis...")
    print("=" * 50)
    
    # Run experiments with different parameters
    results = run_bb84_experiment(
        num_bits=300,
        noise_levels=[0.0, 0.02, 0.05, 0.08, 0.11, 0.15, 0.20, 0.25],
        eavesdropping_scenarios=[False, True]
    )
    
    # Create visualizer and generate plots
    visualizer = BB84Visualizer()
    
    print("\n📊 Generating QBER Analysis Plots...")
    visualizer.plot_qber_analysis(results, 'bb84_qber_analysis.png')
    
    print("\n🛡️  Generating Security Dashboard...")
    visualizer.plot_security_dashboard(results, 'bb84_security_dashboard.png')
    
    print("\n🔧 Generating Protocol Demonstration...")
    visualizer.plot_protocol_demonstration('bb84_protocol_demo.png')
    
    # Print summary statistics
    print("\n📈 ANALYSIS SUMMARY")
    print("=" * 30)
    
    for scenario in results['qber_results']:
        qber_values = results['qber_results'][scenario]
        print(f"\n{scenario.replace('_', ' ')}:")
        print(f"  Average QBER: {np.mean(qber_values):.2%}")
        print(f"  Max QBER: {np.max(qber_values):.2%}")
        print(f"  Min QBER: {np.min(qber_values):.2%}")
        
        # Count secure scenarios
        secure_count = sum(1 for analysis in results['security_analysis'][scenario] 
                          if analysis['security_status'] == 'SECURE')
        total_scenarios = len(results['security_analysis'][scenario])
        print(f"  Secure scenarios: {secure_count}/{total_scenarios} ({secure_count/total_scenarios:.1%})")
    
    return results

if __name__ == "__main__":
    # Run comprehensive analysis
    results = create_comprehensive_analysis()
    
    print("\n✅ Analysis complete! Check the generated PNG files for detailed visualizations.")