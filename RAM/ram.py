class RAM:
    def __init__(self, size):
        self.memory = [0] * size  # Initialize RAM with 0s
        self.size = size

    def write(self, address, data):
        if 0 <= address < self.size:
            self.memory[address] = data
            print(f"Written {data} at address {address}")
        else:
            print("Error: Address out of range!")

    def read(self, address):
        if 0 <= address < self.size:
            print(f"Data at address {address}: {self.memory[address]}")
            return self.memory[address]
        else:
            print("Error: Address out of range!")
            return None

    def display(self):
        print("RAM Contents:")
        for i, data in enumerate(self.memory):
            print(f"Address {i}: {data}")


# ---------- Test RAM ----------
ram = RAM(8)  # Create RAM with 8 addresses

ram.write(0, 10)
ram.write(3, 25)
ram.write(7, 99)

ram.read(0)
ram.read(3)
ram.read(7)

ram.display()