 # NAND gate truth table using for loop

print("A B | Output")
print("-------------")

# loop through all possible input combinations (0 and 1)
for a in [0, 1]:
    for b in [0, 1]:
        output = 1 - (a & b)   # NAND = NOT(AND)
        print(a, b, "|", output) 


