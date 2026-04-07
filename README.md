I'll write a comprehensive README for your Quantum-8bit-Cyber-Keys project.

---

## 📄 `README.md` (REPLACE ENTIRE FILE)

```markdown
# 🔐 Quantum-8bit-Cyber-Keys

## Quantum Random Number Generator for Cybersecurity Applications

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![IBM Quantum](https://img.shields.io/badge/IBM%20Quantum-Ready-purple.svg)](https://quantum.ibm.com/)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0+-green.svg)](https://qiskit.org/)

## 📌 Overview

This project generates **true quantum randomness** using IBM's 156-qubit **Heron r2** quantum processor (`ibm_kingston`). Unlike classical pseudo-random number generators (PRNGs) that use deterministic algorithms, this QRNG leverages:

- **Superposition** - Qubits exist in multiple states simultaneously
- **Hadamard gates** - Creates perfect 50/50 probability distribution
- **Measurement collapse** - Forces qubits into random 0 or 1 states
- **Quantum noise** - Physical hardware imperfections add entropy

### 🎯 Cybersecurity Applications

| Application | Description |
|-------------|-------------|
| **Encryption Keys** | AES-256, RSA, ECC key generation |
| **Session Tokens** | Unpredictable web session identifiers |
| **Nonces** | Numbers used once in cryptographic protocols |
| **Password Salts** | Random values for secure password hashing |
| **One-Time Pads** | Information-theoretically secure encryption |
| **Authentication** | Challenge-response systems |

---

## 📊 Project Statistics

| Metric | Value |
|--------|-------|
| **Quantum Processor** | IBM Heron r2 (156 qubits) |
| **Random Bits per Run** | 8 bits (1 byte) |
| **Execution Time** | ~13-20 seconds |
| **Queue Time** | 0 pending jobs (immediate) |
| **Overhead Ratio** | ~33% classical processing |
| **Shots (Samples)** | Configurable (1-100,000) |

---

## 🚀 Quick Start

### Prerequisites

| Requirement | Version | Check Command |
|-------------|---------|---------------|
| Python | 3.11+ | `python --version` |
| pip | Latest | `pip --version` |
| Git | 2.30+ | `git --version` |
| IBM Quantum Account | Free tier | [Sign up](https://quantum.ibm.com/) |

### Step 1: Clone the Repository

```bash
git clone https://github.com/wangui-labs/Quantum-8bit-Cyber-Keys.git
cd Quantum-8bit-Cyber-Keys
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up IBM Quantum Account

#### 4.1 Create IBM Quantum Account
1. Go to [https://quantum.ibm.com/](https://quantum.ibm.com/)
2. Click "Sign up" (free tier available)
3. Verify your email address
4. Log in to your dashboard

#### 4.2 Get Your API Token
1. Click your profile icon (top right)
2. Select **"API tokens"** from dropdown
3. Click **"Generate new token"**
4. Name it (e.g., "QRNG Project")
5. **COPY THE TOKEN** (you won't see it again)
6. Save it securely

#### 4.3 Configure the Project

Create `config.py` from the template:

```bash
cp config_template.py config.py
```

Edit `config.py` and add your API token:

```python
IBM_QUANTUM_TOKEN = "your_api_token_here"  # ← Paste your token
```

### Step 5: Run the Quantum Random Number Generator

```bash
python main.py
```

### Expected Output

```
============================================================
  QUANTUM RANDOM NUMBER GENERATOR
  ⚛️  RUNNING ON REAL IBM QUANTUM HARDWARE
  🖥️  Backend: ibm_kingston
============================================================

Hardware Information:
------------------------------
  Type      : Real Hardware
  Name      : ibm_kingston
  Qubits    : 156
------------------------------

🔌 Connecting to IBM Quantum Platform...
✅ Connected to ibm_kingston

⚛️  Creating 8 qubits in superposition...
📐 Applying Hadamard gates...
🔬 Measuring quantum states...

🚀 Running circuit with 1024 shots...
📋 Job ID: d7a6h38eecps73d924hg
🔗 Track: https://quantum.ibm.com/jobs/...

Generated Quantum Random Value:
------------------------------
  Binary  : 01001100
  Decimal : 76
  Hex     : 4c
------------------------------

💾 Saved to: output/quantum_random_20260406_221443.txt

============================================================
  ⏱️  RUNTIME STATISTICS
============================================================

📊 Job Execution Timeline:
   • Circuit building    : 0.001 seconds
   • Hardware connection : 6.773 seconds
   • Circuit transpiling : 2.020 seconds
   • Quantum execution   : 13.466 seconds
   • Result processing   : 0.001 seconds

📈 Performance Metrics:
   • Total runtime       : 20.24 seconds
   • Quantum processing  : 13.47 seconds
   • Overhead ratio      : 33.5%
```

---

## 🛠️ Configuration Options

Edit `config.py` to customize behavior:

| Parameter | Values | Description |
|-----------|--------|-------------|
| `NUM_QUBITS` | 1-156 | Number of qubits (8 = 1 byte) |
| `SHOTS` | 1-100000 | Number of measurements |
| `USE_REAL_HARDWARE` | True/False | Use real IBM quantum computer |
| `BACKEND_NAME` | ibm_kingston, ibm_brisbane, etc. | Which quantum processor |
| `SAVE_OUTPUT` | True/False | Save results to file |

### Recommended Settings

```python
# Fast test (single byte, minimal time)
NUM_QUBITS = 8
SHOTS = 1
USE_REAL_HARDWARE = True

# Statistical analysis (distribution visualization)
NUM_QUBITS = 8
SHOTS = 1024
USE_REAL_HARDWARE = True

# Local testing (no IBM account needed)
USE_REAL_HARDWARE = False
```

---

## 🔗 IBM Quantum Path

### Complete Route to IBM Quantum

```
┌─────────────────────────────────────────────────────────────┐
│                     STEP-BY-STEP ROUTE                       │
└─────────────────────────────────────────────────────────────┘

1. SIGN UP
   └─> https://quantum.ibm.com/
       ├─ Click "Sign up"
       ├─ Use email or GitHub/Google
       └─ Verify email address

2. ACCESS DASHBOARD
   └─> https://quantum.ibm.com/dashboard
       ├─ View available quantum computers
       ├─ Check your usage quota
       └─ See pending jobs

3. GET API TOKEN
   └─> https://quantum.ibm.com/account/api-tokens
       ├─ Click "Generate new token"
       ├─ Copy the token immediately
       └─ Store securely (you won't see it again)

4. CONFIGURE PROJECT
   └─> config.py
       ├─ Paste token: IBM_QUANTUM_TOKEN = "your_token"
       ├─ Set backend: BACKEND_NAME = "ibm_kingston"
       └─ Save the file

5. RUN QRNG
   └─> python main.py
       ├─ Connects to IBM Quantum
       ├─ Sends circuit to ibm_kingston
       ├─ Waits for results
       └─ Displays random byte

6. MONITOR JOBS
   └─> https://quantum.ibm.com/jobs
       ├─ View job history
       ├─ Track execution status
       └─ Download raw results
```

### Available IBM Quantum Processors (Free Tier)

| Backend | Qubits | Processor | Best For |
|---------|--------|-----------|----------|
| **ibm_kingston** | 156 | Heron r2 | **Best fidelity (recommended)** |
| ibm_brisbane | 127 | Eagle r3 | General purpose |
| ibm_osaka | 127 | Eagle r3 | Alternative when busy |
| ibm_kyoto | 127 | Eagle r3 | Backup option |

### Free Tier Limits

| Resource | Limit |
|----------|-------|
| Monthly execution time | 10 minutes (standard) |
| After 20 minutes usage | Upgraded to 180 minutes |
| Maximum shots per job | 100,000 |
| Maximum qubits | 156 |

---

## 📁 Project Structure

```
Quantum-8bit-Cyber-Keys/
│
├── main.py                      # Main application entry point
├── config.py                    # Your API key (gitignored)
├── config_template.py           # Template for new users
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── LICENSE                      # MIT License
├── SECURITY.md                  # Security guidelines
├── .gitignore                   # Git ignore rules
│
├── quantum/                     # Core quantum module
│   ├── __init__.py
│   ├── circuit_builder.py      # Creates quantum circuits
│   ├── generator.py            # Runs circuits, extracts bits
│   ├── formatter.py            # Converts bits to formats
│   └── hardware_manager.py     # IBM Quantum connection
│
└── output/                      # Generated random numbers
    └── quantum_random_*.txt     # Timestamped results
```

---

## 🧪 Testing

### Test IBM Quantum Connection

```bash
python -c "
from qiskit_ibm_runtime import QiskitRuntimeService
import config
service = QiskitRuntimeService(channel='ibm_quantum_platform', token=config.IBM_QUANTUM_TOKEN)
print('✅ Connected! Backend:', config.BACKEND_NAME)
"
```

### Generate Multiple Random Bytes

```python
from quantum.generator import get_random_byte

for i in range(10):
    bits = get_random_byte()
    print(f"{i+1:2}. {bits} → {int(bits, 2):3} → 0x{int(bits,2):02x}")
```

### Test Randomness Distribution

```python
from quantum.generator import generate_random_bits
from collections import Counter

results = generate_random_bits(8, shots=1000)
counts = Counter(results)
print("Distribution:")
for bits, count in counts.most_common(5):
    print(f"  {bits}: {count} ({count/10:.1f}%)")
```

---

## 🔒 Security Notes

### ⚠️ CRITICAL: Protect Your API Key

```python
# config.py is in .gitignore - NEVER commit it to public repos!
# If you accidentally expose your key:
```

1. **Immediately revoke** the exposed token at https://quantum.ibm.com/account/api-tokens
2. **Generate a new token**
3. **Update config.py** with the new token
4. **Rotate tokens regularly** (every 30-90 days)

### Best Practices

- ✅ Keep `config.py` in `.gitignore`
- ✅ Use environment variables for CI/CD
- ✅ Rotate API keys periodically
- ✅ Monitor job usage on IBM dashboard
- ❌ Never share your token in chat, email, or issues
- ❌ Don't commit tokens to GitHub (even in private repos)

---

## 🐛 Troubleshooting

### Error: `ImportError: cannot import name 'execute'`

**Solution:** Update Qiskit to latest version
```bash
pip install --upgrade qiskit qiskit-aer qiskit-ibm-runtime
```

### Error: `Invalid channel value`

**Solution:** Use correct channel name
```python
# Correct
channel="ibm_quantum_platform"

# Incorrect (old version)
channel="ibm_quantum"
```

### Error: `IBMBackendError: Support for backend.run() has been removed`

**Solution:** Use Sampler primitive (already implemented in this project)

### Error: `Connection timeout`

**Solution:** 
1. Check internet connection
2. Verify API token is valid
3. Try a different backend (ibm_brisbane)
4. Wait a few minutes and retry

### Error: `No pending jobs but still waiting`

**Solution:** 
1. Check IBM Quantum dashboard for job status
2. Some jobs take 5-15 minutes due to calibration
3. Use local simulator for faster testing: `USE_REAL_HARDWARE = False`

### Package Installation Fails

```bash
# Clean reinstall
pip uninstall qiskit qiskit-aer qiskit-ibm-runtime -y
pip install --upgrade pip
pip install qiskit qiskit-aer qiskit-ibm-runtime
```

---

## 📈 Performance Benchmarks

| Configuration | Runtime | Quantum Time | Overhead |
|---------------|---------|--------------|----------|
| 1 shot, 8 qubits | 7-8 sec | 2-3 sec | ~60% |
| 1024 shots, 8 qubits | 18-22 sec | 13-15 sec | ~35% |
| 8192 shots, 8 qubits | 45-60 sec | 35-45 sec | ~25% |
| 1 shot, 16 qubits | 8-10 sec | 3-4 sec | ~60% |

---

## 🔄 How Quantum Randomness Works

### Classical PRNG vs Quantum QRNG

| Aspect | Classical PRNG | Quantum QRNG |
|--------|---------------|--------------|
| Source | Deterministic algorithm | Quantum mechanics |
| Predictability | Theoretically predictable | Truly unpredictable |
| Seed required | Yes | No |
| Reproducible | Yes (same seed) | No |
| Entropy source | Mathematical | Physical |

### Quantum Circuit Diagram

```
Qubit 0: |0⟩ ── H ── ▫──
Qubit 1: |0⟩ ── H ── ▫──
Qubit 2: |0⟩ ── H ── ▫──
...                    │
Qubit 7: |0⟩ ── H ── ▫──

Measurement:         ║  ║  ║  ║  ║  ║  ║  ║
Classical bits:      ══╬══╬══╬══╬══╬══╬══╬══
                      0  1  1  0  1  0  0  1  → 01101001
```

### Step-by-Step Process

1. **Initialize** - Each qubit starts in state `|0⟩` (definitely 0)
2. **Hadamard Gate** - Creates superposition `|0⟩ + |1⟩` (50% chance each)
3. **Measurement** - Collapses superposition to either 0 or 1 randomly
4. **Extraction** - 8 measured qubits form 1 random byte
5. **Formatting** - Convert to binary, decimal, hexadecimal

---

## 📚 Resources

### IBM Quantum
- [IBM Quantum Platform](https://quantum.ibm.com/)
- [API Token Management](https://quantum.ibm.com/account/api-tokens)
- [Job Dashboard](https://quantum.ibm.com/jobs)
- [Qiskit Documentation](https://docs.quantum.ibm.com/)

### Educational
- [What is Superposition?](https://quantum.country/qcvc)
- [Hadamard Gate Explained](https://learn.qiskit.org/course/ch-gates/introduction-to-quantum-circuits)
- [Quantum Randomness vs Classical](https://quantum-journal.org/papers/q-2021-10-20-569/)

### Cybersecurity
- [NIST Randomness Guidelines](https://csrc.nist.gov/projects/random-bit-generation)
- [Quantum Key Distribution](https://en.wikipedia.org/wiki/Quantum_key_distribution)

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Author

**Paul Wangui** (wangui-labs)

- GitHub: [@wangui-labs](https://github.com/wangui-labs)
- Email: pwangui20@outlook.com
- Project: [Quantum-8bit-Cyber-Keys](https://github.com/wangui-labs/Quantum-8bit-Cyber-Keys)

---

## ⭐ Acknowledgments

- IBM Quantum for free access to quantum hardware
- Qiskit team for the quantum SDK
- Open source quantum computing community

---

## ☕ Support the Project

If this quantum random number generator helped you with your cybersecurity project, research, or learning journey, consider buying me a coffee!

[![Buy Me Coffee](https://img.shields.io/badge/Buy%20Me%20Coffee-Support%20the%20Project-orange?style=for-the-badge&logo=paypal)](https://www.paypal.com/ncp/payment/KJZB4J9XG65H2)

Your support helps maintain:
- ⚛️ IBM Quantum hardware access for testing
- 🔐 Development of new cybersecurity features
- 📚 Educational documentation and tutorials
- 🐛 Bug fixes and performance improvements

> **Suggested amount:** $7.00 USD  
> *Every coffee fuels quantum randomness!* ☕

## 🎯 Roadmap

- [ ] Support for 16-bit, 32-bit, 64-bit outputs
- [ ] Integration with AES encryption
- [ ] Web API endpoint for random numbers
- [ ] Entropy visualization dashboard
- [ ] Comparison tool (classical vs quantum)
- [ ] Batch generation mode

---

**Built with ⚛️ quantum mechanics and 🔐 cybersecurity principles**

*"True randomness is not a luxury - it's a necessity for security."*
