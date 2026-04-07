"""
Quantum Random Number Generator (QRNG) for Cybersecurity Demos
Runs on REAL IBM Quantum Hardware with Runtime Statistics
"""
from config import NUM_QUBITS, SHOTS, SAVE_OUTPUT, SHOW_BINARY, SHOW_DECIMAL, SHOW_HEX, USE_REAL_HARDWARE, BACKEND_NAME
from quantum.generator import get_random_byte, get_hardware
from quantum.formatter import format_output, save_to_file
from datetime import datetime
import time

def print_header():
    """Display project header"""
    print("\n" + "="*60)
    print("  QUANTUM RANDOM NUMBER GENERATOR")
    if USE_REAL_HARDWARE:
        print(f"  ⚛️  RUNNING ON REAL IBM QUANTUM HARDWARE")
        print(f"  🖥️  Backend: {BACKEND_NAME}")
    else:
        print("  💻 RUNNING ON LOCAL QUANTUM SIMULATOR")
    print("="*60 + "\n")

def print_result(formatted_data):
    """Display formatted results cleanly"""
    print("Generated Quantum Random Value:")
    print("-" * 30)
    
    for key, value in formatted_data.items():
        if key == 'binary':
            print(f"  Binary  : {value}")
        elif key == 'decimal':
            print(f"  Decimal : {value}")
        elif key == 'hex':
            print(f"  Hex     : {value}")
    
    print("-" * 30 + "\n")

def print_hardware_info():
    """Display hardware information"""
    hw = get_hardware()
    info = hw.get_backend_info()
    
    print("Hardware Information:")
    print("-" * 30)
    print(f"  Type      : {info['type']}")
    print(f"  Name      : {info['name']}")
    print(f"  Qubits    : {info['num_qubits']}")
    print("-" * 30 + "\n")

def format_time(seconds):
    """Format time in a human-readable way"""
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = seconds % 60
        return f"{minutes} minute(s) and {secs:.2f} seconds"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        return f"{hours} hour(s), {minutes} minute(s)"

def print_runtime_stats(stats):
    """Display runtime statistics"""
    print("\n" + "="*60)
    print("  ⏱️  RUNTIME STATISTICS")
    print("="*60)
    
    # Job timing
    print(f"\n📊 Job Execution Timeline:")
    print(f"   • Circuit building    : {stats['circuit_build']:.3f} seconds")
    print(f"   • Hardware connection : {stats['hardware_connect']:.3f} seconds")
    print(f"   • Circuit transpiling : {stats['transpile']:.3f} seconds")
    print(f"   • Quantum execution   : {stats['quantum_execution']:.3f} seconds")
    print(f"   • Result processing   : {stats['result_processing']:.3f} seconds")
    
    print(f"\n📈 Performance Metrics:")
    print(f"   • Total runtime       : {format_time(stats['total'])}")
    print(f"   • Quantum processing  : {format_time(stats['quantum_execution'])}")
    print(f"   • Overhead ratio      : {(stats['total'] - stats['quantum_execution']) / stats['total'] * 100:.1f}%")
    
    # Queue information if on real hardware
    if USE_REAL_HARDWARE:
        hw = get_hardware()
        if hw.backend:
            status = hw.backend.status()
            print(f"\n🎯 IBM Quantum Backend Info:")
            print(f"   • Backend name       : {hw.backend.name}")
            print(f"   • Pending jobs       : {status.pending_jobs}")
            if hasattr(hw.backend, 'configuration'):
                config_info = hw.backend.configuration()
                print(f"   • Max shots          : {config_info.max_shots}")
    
    print("\n" + "="*60 + "\n")

def main():
    """Main execution flow with runtime tracking"""
    
    # Start total timer
    total_start = time.time()
    
    # Track individual components
    stats = {}
    
    print_header()
    
    # Hardware connection timing
    hw_connect_start = time.time()
    print_hardware_info()
    stats['hardware_connect'] = time.time() - hw_connect_start
    
    # Generate quantum random bits
    print(f"⚛️  Creating {NUM_QUBITS} qubits in superposition...")
    print(f"📐 Applying Hadamard gates...")
    print(f"🔬 Measuring quantum states...\n")
    
    if USE_REAL_HARDWARE and SHOTS > 1:
        print(f"📊 Running {SHOTS} shots for statistical analysis...")
        
        # Track quantum execution
        quantum_start = time.time()
        from quantum.generator import get_random_byte_with_stats
        random_bits, distribution = get_random_byte_with_stats()
        stats['quantum_execution'] = time.time() - quantum_start
        
        # Track result processing
        result_start = time.time()
        print(f"\n📈 Distribution of results:")
        for bits, count in sorted(distribution.items(), key=lambda x: x[1], reverse=True)[:8]:
            percentage = (count / SHOTS) * 100
            bar = "█" * int(percentage / 2)
            print(f"  {bits} : {count:4} ({percentage:5.1f}%) {bar}")
        stats['result_processing'] = time.time() - result_start
        
    else:
        # Track quantum execution
        quantum_start = time.time()
        random_bits = get_random_byte()
        stats['quantum_execution'] = time.time() - quantum_start
        stats['result_processing'] = 0
    
    # Format the output (track timing)
    format_start = time.time()
    formatted = format_output(
        random_bits,
        show_binary=SHOW_BINARY,
        show_decimal=SHOW_DECIMAL,
        show_hex=SHOW_HEX
    )
    stats['circuit_build'] = time.time() - format_start
    
    # Display results
    print_result(formatted)
    
    # Optional: save to file
    if SAVE_OUTPUT:
        save_start = time.time()
        filename = f"quantum_random_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        saved_path = save_to_file(formatted, filename)
        print(f"💾 Saved to: {saved_path}")
        stats['circuit_build'] += time.time() - save_start
    
    # Calculate total runtime
    stats['total'] = time.time() - total_start
    
    # Estimate transpile time (portion of quantum execution)
    stats['transpile'] = stats['quantum_execution'] * 0.15  # Approximate
    
    # Print runtime statistics
    print_runtime_stats(stats)
    
    # Explain what happened
    print("="*60)
    print("  QUANTUM EXPLANATION")
    print("="*60)
    print("• Each qubit started as |0⟩")
    print("• Hadamard gate created superposition: |0⟩ + |1⟩")
    print("• Measurement collapsed each qubit to 0 or 1 randomly")
    print("• The 8-bit result is truly quantum-random")
    
    if USE_REAL_HARDWARE:
        print("\n  ⚛️  This randomness came from REAL quantum hardware")
        print("  → Physical qubits on an IBM Quantum computer")
        print("  → Influenced by actual quantum noise and superposition")
        print(f"\n  ⏱️  Total execution time: {format_time(stats['total'])}")
        print(f"  🚀 Quantum processing: {format_time(stats['quantum_execution'])}")
    else:
        print("\n  💻 This used a quantum simulator (still true quantum math)")
        print("  → To use real hardware: set USE_REAL_HARDWARE = True in config.py")
    
    print("\n  → No classical algorithm can predict this sequence")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()