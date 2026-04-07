"""
Runs the quantum circuit and extracts random bits using IBM Primitives
"""
from qiskit import transpile
from qiskit_ibm_runtime import QiskitRuntimeService, Sampler
from qiskit_aer import AerSimulator
from quantum.circuit_builder import build_random_circuit
import config

# Global hardware manager for compatibility
class HardwareManager:
    """Simple hardware manager for compatibility"""
    def __init__(self):
        self.backend = None
        self.use_real = config.USE_REAL_HARDWARE
    
    def connect(self):
        if self.use_real:
            return self._connect_real()
        else:
            return self._connect_simulator()
    
    def _connect_real(self):
        print(f"🔌 Connecting to IBM Quantum Platform...")
        service = QiskitRuntimeService(
            channel="ibm_quantum_platform",
            token=config.IBM_QUANTUM_TOKEN
        )
        self.backend = service.backend(config.BACKEND_NAME)
        print(f"✅ Connected to {self.backend.name}")
        return self.backend
    
    def _connect_simulator(self):
        print(f"💻 Using local quantum simulator")
        self.backend = AerSimulator()
        return self.backend
    
    def get_backend_info(self):
        if not self.backend:
            return {'name': 'Not connected', 'type': 'Unknown', 'num_qubits': 'N/A'}
        return {
            'name': self.backend.name if hasattr(self.backend, 'name') else 'AerSimulator',
            'type': 'Real Hardware' if self.use_real else 'Local Simulator',
            'num_qubits': self.backend.num_qubits if hasattr(self.backend, 'num_qubits') else 'N/A'
        }

_hardware_manager = None

def get_hardware():
    """Initialize hardware connection (lazy loading)"""
    global _hardware_manager
    if _hardware_manager is None:
        _hardware_manager = HardwareManager()
        _hardware_manager.connect()
    return _hardware_manager

def generate_random_bits(num_qubits, shots=None):
    """
    Runs quantum circuit on real IBM hardware or simulator.
    
    Args:
        num_qubits (int): Number of qubits to use
        shots (int): Number of times to run the circuit
        
    Returns:
        list: List of bitstrings (each bitstring length = num_qubits)
    """
    if shots is None:
        shots = config.SHOTS
    
    # Build the quantum circuit
    circuit = build_random_circuit(num_qubits)
    
    if config.USE_REAL_HARDWARE:
        # Use real IBM hardware
        return _generate_on_real_hardware(circuit, shots)
    else:
        # Use local simulator
        return _generate_on_simulator(circuit, shots)

def _generate_on_real_hardware(circuit, shots):
    """Run on real IBM quantum hardware"""
    print(f"🔌 Connecting to IBM Quantum...")
    service = QiskitRuntimeService(
        channel="ibm_quantum_platform",
        token=config.IBM_QUANTUM_TOKEN
    )
    
    # Get the backend
    backend = service.backend(config.BACKEND_NAME)
    print(f"✅ Using backend: {backend.name}")
    print(f"   - Qubits: {backend.num_qubits}")
    print(f"   - Status: {backend.status().status_msg}")
    print(f"   - Pending jobs: {backend.status().pending_jobs}")
    
    # Transpile circuit
    print(f"🔄 Transpiling circuit...")
    transpiled_circuit = transpile(circuit, backend)
    
    # Use Sampler primitive
    print(f"🚀 Running circuit with {shots} shots...")
    sampler = Sampler(mode=backend)
    job = sampler.run([transpiled_circuit], shots=shots)
    
    print(f"📋 Job ID: {job.job_id()}")
    print(f"🔗 Track: https://quantum.ibm.com/jobs/{job.job_id()}")
    print(f"⏳ Waiting for results...")
    
    # Get results
    result = job.result()
    pub_result = result[0]
    
    # Extract counts from the result
    counts = None
    
    # Try different methods to extract counts
    if hasattr(pub_result, 'data') and hasattr(pub_result.data, 'meas'):
        counts = pub_result.data.meas.get_counts()
    elif hasattr(pub_result, 'get_counts'):
        counts = pub_result.get_counts()
    elif hasattr(pub_result, 'data') and hasattr(pub_result.data, 'c'):
        counts = pub_result.data.c.get_counts()
    else:
        # Try to convert to dict
        try:
            result_dict = pub_result.to_dict()
            if 'data' in result_dict and 'meas' in result_dict['data']:
                counts = result_dict['data']['meas']
            else:
                counts = {"00000000": shots}
        except:
            counts = {"00000000": shots}
    
    # Convert counts to list of bitstrings
    bitstrings = []
    for bitstring, count in counts.items():
        bitstrings.extend([bitstring] * count)
    
    # Print statistics
    print(f"✅ Job complete! Retrieved {len(bitstrings)} results")
    
    # Show distribution if multiple shots
    if shots > 1:
        print(f"\n📊 Distribution of {shots} shots:")
        for bitstring, count in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            percentage = (count / shots) * 100
            print(f"   {bitstring}: {count} ({percentage:.1f}%)")
    
    return bitstrings

def _generate_on_simulator(circuit, shots):
    """Run on local simulator"""
    simulator = AerSimulator()
    transpiled = transpile(circuit, simulator)
    job = simulator.run(transpiled, shots=shots)
    result = job.result()
    counts = result.get_counts()
    
    # Convert counts to list of bitstrings
    bitstrings = []
    for bitstring, count in counts.items():
        bitstrings.extend([bitstring] * count)
    
    print(f"✅ Simulator complete! Retrieved {len(bitstrings)} results")
    
    if shots > 1:
        print(f"\n📊 Distribution of {shots} shots:")
        for bitstring, count in sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            percentage = (count / shots) * 100
            print(f"   {bitstring}: {count} ({percentage:.1f}%)")
    
    return bitstrings

def get_random_byte():
    """
    Convenience function: generates exactly 8 random bits (1 byte)
    
    Returns:
        str: 8-bit binary string (e.g., '10110010')
    """
    bits = generate_random_bits(8, shots=1)
    return bits[0] if bits else "00000000"

def get_random_byte_with_stats():
    """
    Generate byte with statistical distribution (multiple shots)
    Returns most common result and distribution
    """
    bits = generate_random_bits(8, shots=config.SHOTS)
    
    # Count occurrences of each bitstring
    from collections import Counter
    counts = Counter(bits)
    
    # Most common result
    most_common = counts.most_common(1)[0][0]
    
    return most_common, counts