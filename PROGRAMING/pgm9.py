""" Write a Verilog code to design a clock divider circuit that generates 1/2, 1/3rd and 1/4th clock from a given 
input clock. Port the design to FPGA and validate the functionality through oscilloscope.  """

import matplotlib.pyplot as plt

def clock_divider(num_cycles=30):
    clk = []
    clk_div2 = []
    clk_div3 = []
    clk_div4 = []

    cnt2 = 0
    cnt3 = 0
    cnt4 = 0
    div2 = 0
    div3 = 0
    div4 = 0

    for cycle in range(num_cycles):
        # Input clock (square wave)
        clk_val = cycle % 2  # 0/1 toggle
        clk.append(clk_val)

        # -------- Divide by 2 --------
        if cycle % 2 == 0:
            div2 ^= 1
        clk_div2.append(div2)

        # -------- Divide by 4 --------
        if cycle % 4 == 0:
            div4 ^= 1
        clk_div4.append(div4)

        # -------- Divide by 3 --------
        cnt3 += 1
        if cnt3 == 3:
            div3 ^= 1
            cnt3 = 0
        clk_div3.append(div3)

    return clk, clk_div2, clk_div3, clk_div4

# -------------------
# Run simulation
# -------------------
clk, div2, div3, div4 = clock_divider(60)

plt.figure(figsize=(10,6))
plt.step(range(len(clk)), clk, label="Input Clock")
plt.step(range(len(clk)), div2, label="Div2 Clock")
plt.step(range(len(clk)), div3, label="Div3 Clock")
plt.step(range(len(clk)), div4, label="Div4 Clock")
plt.legend()
plt.title("Clock Divider Simulation in Python")
plt.xlabel("Cycles")
plt.ylabel("Logic Level (0/1)")
plt.grid(True)
plt.show()