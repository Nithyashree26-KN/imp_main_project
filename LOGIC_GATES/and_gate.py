# AND gate truth table using for loop

print("A B | Output")
print("-------------")

# loop through all possible input combinations (0 and 1)
for a in [0, 0]:
    for b in [0, 0]:
        output = a & b   # AND operation
        print(a, b, "|", output)
