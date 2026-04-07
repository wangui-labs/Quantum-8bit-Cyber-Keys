# Quantum Random Number Generator (QRNG)

## What is this?
A **real** quantum random number generator using Qiskit.
Creates true randomness via qubit superposition and measurement.

## How it works
1. Create 8 qubits in |0⟩ state
2. Apply Hadamard gate to each (creates superposition)
3. Measure each qubit → collapses randomly to 0 or 1
4. Result: 8 truly random bits

## Installation
```bash
pip install -r requirements.txt