# OR gate truth table using for loop

print("A B | Output")
print("-------------")

# loop through all possible input combinations (0 and 1)
for a in [0, 1]:
    for b in [0, 1]:
        output = a | b   # OR operation
        print(a, b, "|", output)