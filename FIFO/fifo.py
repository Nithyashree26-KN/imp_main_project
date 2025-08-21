from collections import deque

# Create an empty FIFO queue
fifo = deque()

while True:
    print("\n--- FIFO Queue Operations ---")
    print("1. Enqueue (Insert)")
    print("2. Dequeue (Remove)")
    print("3. Display Queue")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        element = input("Enter element to insert: ")
        fifo.append(element)
        print(f"{element} inserted into FIFO.")

    elif choice == 2:
        if fifo:
            removed = fifo.popleft()
            print(f"Removed element: {removed}")
        else:
            print("FIFO is empty! Cannot dequeue.")

    elif choice == 3:
        if fifo:
            print("Current FIFO Queue:", list(fifo))
        else:
            print("FIFO is empty!")

    elif choice == 4:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")
