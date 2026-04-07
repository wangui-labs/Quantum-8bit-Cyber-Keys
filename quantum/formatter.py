"""
Converts raw quantum bits into usable formats
"""
def binary_to_decimal(bitstring):
    """
    Convert binary string to decimal integer.
    
    Example: '10110010' → 178
    """
    return int(bitstring, 2)

def binary_to_hex(bitstring):
    """
    Convert binary string to hexadecimal.
    
    Example: '10110010' → 'b2'
    """
    decimal_value = binary_to_decimal(bitstring)
    hex_value = hex(decimal_value)[2:]  # Remove '0x' prefix
    return hex_value

def format_output(bitstring, show_binary=True, show_decimal=True, show_hex=True):
    """
    Returns formatted output as dictionary.
    
    Args:
        bitstring (str): Binary string (e.g., '10110010')
        show_binary (bool): Include binary in output
        show_decimal (bool): Include decimal in output
        show_hex (bool): Include hex in output
        
    Returns:
        dict: Formatted results
    """
    result = {}
    
    if show_binary:
        result['binary'] = bitstring
    
    if show_decimal:
        result['decimal'] = binary_to_decimal(bitstring)
    
    if show_hex:
        result['hex'] = binary_to_hex(bitstring)
    
    return result

def save_to_file(output_data, filename="quantum_random.txt"):
    """
    Saves random output to a file.
    
    Args:
        output_data (dict): Formatted output from format_output()
        filename (str): Name of file to save
    """
    import os
    from config import OUTPUT_DIR
    
    # Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    with open(filepath, 'a') as f:  # 'a' = append mode
        f.write("=== Quantum Random Number ===\n")
        for key, value in output_data.items():
            f.write(f"{key.capitalize()}: {value}\n")
        f.write("\n")
    
    return filepath