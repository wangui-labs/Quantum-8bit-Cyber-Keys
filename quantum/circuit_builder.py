"""
Builds the quantum circuit for random number generation
"""
from qiskit import QuantumCircuit

def build_random_circuit(num_qubits):
    """
    Creates a quantum circuit that generates random bits.
    
    For each qubit:
    1. Start in |0⟩ state
    2. Apply Hadamard gate (creates superposition)
    3. Measure the qubit (collapses to 0 or 1 randomly)
    
    Args:
        num_qubits (int): Number of qubits in the circuit
        
    Returns:
        QuantumCircuit: Ready-to-run quantum circuit
    """
    # Create circuit with num_qubits qubits and num_qubits classical bits
    circuit = QuantumCircuit(num_qubits, num_qubits)
    
    # Apply Hadamard gate to each qubit (puts into superposition)
    for qubit in range(num_qubits):
        circuit.h(qubit)
    
    # Measure each qubit and store result in corresponding classical bit
    for qubit in range(num_qubits):
        circuit.measure(qubit, qubit)
    
    return circuit

def get_circuit_diagram(circuit):
    """
    Returns a text diagram of the circuit (useful for understanding)
    """
    return circuit.draw(output='text')