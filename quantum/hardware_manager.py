"""
Manages connection to IBM Quantum hardware
"""
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_aer import AerSimulator
from qiskit import transpile
import config

class HardwareManager:
    """Handles IBM Quantum hardware or simulator selection"""
    
    def __init__(self):
        self.service = None
        self.backend = None
        self.use_real = config.USE_REAL_HARDWARE
        self.token = config.IBM_QUANTUM_TOKEN
        
    def connect(self):
        """Connect to IBM Quantum or use local simulator"""
        
        if self.use_real:
            print(f"🔌 Connecting to IBM Quantum Platform...")
            try:
                # Connect with token directly (works based on your test)
                self.service = QiskitRuntimeService(
                    channel="ibm_quantum_platform",
                    token=self.token
                )
                print(f"✅ Connected to IBM Quantum")
                
                # Get the specified backend
                self.backend = self.service.backend(config.BACKEND_NAME)
                print(f"🎯 Selected backend: {self.backend.name}")
                print(f"   - Qubits: {self.backend.num_qubits}")
                
                # Get status
                status = self.backend.status()
                print(f"   - Status: {status.status_msg}")
                print(f"   - Pending jobs: {status.pending_jobs}")
                
                return self.backend
                
            except Exception as e:
                print(f"❌ Failed to connect to IBM Quantum: {e}")
                print(f"💡 Falling back to local simulator...")
                return self._get_simulator()
        else:
            print(f"💻 Using local quantum simulator")
            return self._get_simulator()
    
    def _get_simulator(self):
        """Get local Aer simulator"""
        self.backend = AerSimulator()
        print(f"✅ Using AerSimulator (local)")
        return self.backend
    
    def get_backend_info(self):
        """Return backend information for display"""
        if not self.backend:
            return "Not connected"
        
        info = {
            'name': self.backend.name if hasattr(self.backend, 'name') else 'AerSimulator',
            'type': 'Real Hardware' if self.use_real else 'Local Simulator',
            'num_qubits': self.backend.num_qubits if hasattr(self.backend, 'num_qubits') else 'N/A'
        }
        return info