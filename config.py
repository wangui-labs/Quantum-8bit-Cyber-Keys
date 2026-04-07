# Create config template (safe to commit)
@"
"""
Configuration for Quantum Random Number Generator
Copy this file to config.py and add your IBM API key
"""
# ============================================
# IBM QUANTUM API KEY (Get from quantum.ibm.com)
# ============================================
IBM_QUANTUM_TOKEN = "your_api_key_here"

# ============================================
# Quantum circuit settings
# ============================================
NUM_QUBITS = 8
SHOTS = 1024

# ============================================
# Output settings
# ============================================
SAVE_OUTPUT = True
OUTPUT_DIR = "output"

# Display settings
SHOW_BINARY = True
SHOW_DECIMAL = True
SHOW_HEX = True

# ============================================
# IBM Quantum Hardware Settings
# ============================================
USE_REAL_HARDWARE = True
BACKEND_NAME = "ibm_kingston"
"@ | Out-File -FilePath config_template.py -Encoding utf8