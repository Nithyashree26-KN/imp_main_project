""" Verilog 32-bit ALU shown in figure below and verify the functionality of ALU by selecting appropriate 
test patterns. The functionality of the ALU is presented in Table 1.  
a. Write test bench to verify the functionality of the ALU considering all possible input patterns 
b. The enable signal will set the output to required functions if enabled, if disabled all the outputs 
are set to tri-state  
c. The acknowledge signal is set high after every operation is completed  """

def alu_3_continuous(A, B, opcode):
    """
    ALU implementation using continuous assignment logic (first module)
    
    Args:
        A (int): 32-bit input A
        B (int): 32-bit input B  
        opcode (int): 3-bit opcode
    
    Returns:
        int: 33-bit result (32-bit result + carry/overflow bit)
    """
    # Extract individual opcode bits
    op2 = (opcode >> 2) & 1
    op1 = (opcode >> 1) & 1
    op0 = opcode & 1
    
    if op2:
        if op1:
            if op0:
                # A & B
                result = A & B
                carry = 0
            else:
                # A | B
                result = A | B
                carry = 0
        else:
            if op0:
                # ~A
                result = (~A) & 0xFFFFFFFF  # Mask to 32 bits
                carry = 0
            else:
                # A
                result = A
                carry = 0
    else:
        if op1:
            if op0:
                # A - 1
                result = (A - 1) & 0xFFFFFFFF
                carry = 1 if A == 0 else 0  # Underflow detection
            else:
                # A + 1
                result = (A + 1) & 0xFFFFFFFF
                carry = 1 if result == 0 else 0  # Overflow detection
        else:
            if op0:
                # A - B
                result = (A - B) & 0xFFFFFFFF
                carry = 1 if A < B else 0  # Underflow detection
            else:
                # A + B
                result = (A + B) & 0xFFFFFFFF
                carry = 1 if result < A else 0  # Overflow detection
    
    # Combine result and carry into 33-bit value
    return (carry << 32) | result


class ALU3Sequential:
    """
    ALU implementation with enable and acknowledge logic (second module)
    """
    
    def _init_(self):
        self.Y = 0
        self.ack = False
    
    def execute(self, A, B, opcode, en):
        """
        Execute ALU operation based on opcode and enable signal
        
        Args:
            A (int): 32-bit input A
            B (int): 32-bit input B
            opcode (int): 3-bit opcode
            en (bool): Enable signal
        
        Returns:
            tuple: (Y, ack) - 33-bit result and acknowledge signal
        """
        self.ack = False
        
        if en:
            # Mask inputs to 32 bits
            A = A & 0xFFFFFFFF
            B = B & 0xFFFFFFFF
            
            if opcode == 0:  # A + B
                result = (A + B) & 0xFFFFFFFF
                carry = 1 if result < A else 0
                self.Y = (carry << 32) | result
            elif opcode == 1:  # A - B
                result = (A - B) & 0xFFFFFFFF
                carry = 1 if A < B else 0
                self.Y = (carry << 32) | result
            elif opcode == 2:  # A + 1
                result = (A + 1) & 0xFFFFFFFF
                carry = 1 if result == 0 else 0
                self.Y = (carry << 32) | result
            elif opcode == 3:  # A - 1
                result = (A - 1) & 0xFFFFFFFF
                carry = 1 if A == 0 else 0
                self.Y = (carry << 32) | result
            elif opcode == 4:  # A
                self.Y = A
            elif opcode == 5:  # ~A
                self.Y = (~A) & 0xFFFFFFFF
            elif opcode == 6:  # A | B
                self.Y = (A | B) & 0xFFFFFFFF
            elif opcode == 7:  # A & B
                self.Y = (A & B) & 0xFFFFFFFF
            else:  # Default case (undefined)
                self.Y = 0  # Using 0 instead of 'x' for Python
            
            self.ack = True
        else:
            # High impedance state represented as None in Python
            self.Y = None
        
        return self.Y, self.ack


# Example usage and test function
def test_alu():
    """Test function to demonstrate both ALU implementations"""
    
    # Test the continuous assignment version
    print("Testing continuous ALU:")
    A = 0x0000000F
    B = 0x00000001
    
    for opcode in range(8):
        result = alu_3_continuous(A, B, opcode)
        print(f"Opcode {opcode}: A={A:08X}, B={B:08X} -> Result={result:033b}")
    
    print("\nTesting sequential ALU:")
    # Test the sequential version
    alu = ALU3Sequential()
    
    # Test with enable
    for opcode in range(8):
        result, ack = alu.execute(A, B, opcode, True)
        print(f"Opcode {opcode}: A={A:08X}, B={B:08X}, en=1 -> Result={result:033b}, ack={ack}")
    
    # Test without enable
    result, ack = alu.execute(A, B, 0, False)
    print(f"Opcode 0: A={A:08X}, B={B:08X}, en=0 -> Result={result}, ack={ack}")


if __name__ == "__main__":
    test_alu()