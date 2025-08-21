""" Interface a DAC to FPGA and write Verilog code to generate Sine wave of frequency F KHz (eg. 200 
KHz) frequency. Modify the code to down sample the frequency to F/2 KHz. Display the Original and 
Down sampled signals by connecting them to an oscilloscope.  """

import numpy as np
import matplotlib.pyplot as plt

# Parameters
LUT_SIZE = 256
STEP_NORMAL = 1
STEP_DOWNSAMPLE = 2
NUM_SAMPLES = 1024  # how many samples to generate
CLK_FREQ = 50e6     # 50 MHz FPGA clock

# Generate sine LUT
sine_LUT = np.array([
    int(128 + 127 * np.sin(2 * np.pi * i / LUT_SIZE))
    for i in range(LUT_SIZE)
], dtype=np.uint8)

# Phase accumulators
phase_acc_norm = 0
phase_acc_down = 0

# Buffers for storing outputs
dac_out = []
dac_out_down = []

for _ in range(NUM_SAMPLES):
    # Normal sine
    phase_acc_norm = (phase_acc_norm + STEP_NORMAL) % (1 << 16)
    dac_out.append(sine_LUT[(phase_acc_norm >> 8) & 0xFF])

    # Downsampled sine
    phase_acc_down = (phase_acc_down + STEP_DOWNSAMPLE) % (1 << 16)
    dac_out_down.append(sine_LUT[(phase_acc_down >> 8) & 0xFF])

# Convert to numpy arrays
dac_out = np.array(dac_out)
dac_out_down = np.array(dac_out_down)

# Plot the signals
plt.figure(figsize=(10,5))
plt.plot(dac_out[:500], label="Original Sine (F kHz)")
plt.plot(dac_out_down[:500], label="Downsampled Sine (F/2 kHz)")
plt.legend()
plt.title("FPGA Sine Wave Simulation in Python")
plt.xlabel("Sample index")
plt.ylabel("DAC output (8-bit)")
plt.grid(True)
plt.show()