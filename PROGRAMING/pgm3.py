#4-bit binary to gray converter using 1-bit gray to binary converter 1-bit adder and subtractor

def binary_to_gray_4bit(b_in: int) -> int:
    """
    Converts a 4-bit binary integer to a 4-bit Gray code integer.

    This function encapsulates the logic described in all three Verilog modules,
    as they all perform the same standard binary-to-Gray code conversion for 4 bits.
    The conversion formula is G = B ^ (B >> 1).

    Args:
        b_in (int): A 4-bit binary integer (0-15).

    Returns:
        int: The corresponding 4-bit Gray code integer.

    Raises:
        ValueError: If b_in is not within the 4-bit range (0-15).
    """
    if not (0 <= b_in <= 15):
        raise ValueError("Input 'b_in' must be a 4-bit integer (0-15).")

    # The standard formula for binary to Gray code conversion
    # For a 4-bit number 'b_in':
    # g[3] = b[3]
    # g[2] = b[3] ^ b[2]
    # g[1] = b[2] ^ b[1]
    # g[0] = b[1] ^ b[0]
    # This is equivalent to b_in XOR (b_in right-shifted by 1)
    g_out = b_in ^ (b_in >> 1)
    
    # Mask to ensure the output remains within 4 bits, though for 4-bit input,
    # the result of b ^ (b >> 1) will naturally be 4 bits or less.
    return g_out & 0xF

# --- Demonstration and Testing ---
if __name__ == "__main__":
    print("--- 4-bit Binary to Gray Code Converter ---")
    print("  Binary | Gray")
    print("---------|------")
    for i in range(16):
        gray_code = binary_to_gray_4bit(i)
        print(f"  {i:04b} ({i:2d}) | {gray_code:04b} ({gray_code:2d})")

    print("\n--- Error Handling Test ---")
    try:
        print("Attempting to convert 16 (out of 4-bit range):")
        binary_to_gray_4bit(16)
    except ValueError as e:
        print(f"Caught expected error: {e}")

    try:
        print("\nAttempting to convert -1 (out of 4-bit range):")
        binary_to_gray_4bit(-1)
    except ValueError as e:
        print(f"Caught expected error: {e}")
