""" Interface a Stepper motor to FPGA and write Verilog code to control the Stepper motor rotation which in 
turn may control a Robotic Arm. External switches to be used for different controls like rotate the Stepper 
motor (i) +N steps if Switch no.1 of a Dip switch is closed (ii) +N/2 steps if Switch no. 2 of a Dip switch 
is closed (iii) –N steps if Switch no. 3 of a Dip switch is closed etc. """
import time

# Stepper motor full-step sequence (A, B, C, D)
STEP_SEQUENCE = [
    [1,0,1,0],
    [0,1,1,0],
    [0,1,0,1],
    [1,0,0,1]
]

LUT_SIZE = len(STEP_SEQUENCE)

def stepper_rotate(steps, direction=1, delay=0.1):
    """
    Simulate stepper motor steps.
    :param steps: number of steps to rotate
    :param direction: +1 for clockwise, -1 for counter-clockwise
    :param delay: time delay between steps
    """
    pos = 0
    for _ in range(abs(steps)):
        pos = (pos + direction) % LUT_SIZE
        print("Step:", STEP_SEQUENCE[pos])  # simulate coil outputs
        time.sleep(delay)

def main():
    # Example DIP switch inputs
    switch1 = 1   # rotate +N steps
    switch2 = 0   # rotate +N/2 steps
    switch3 = 0   # rotate -N steps
    N = 20        # base step count

    if switch1:
        print("Switch1 active: +N steps")
        stepper_rotate(N, direction=1, delay=0.05)

    elif switch2:
        print("Switch2 active: +N/2 steps")
        stepper_rotate(N//2, direction=1, delay=0.05)

    elif switch3:
        print("Switch3 active: -N steps")
        stepper_rotate(N, direction=-1, delay=0.05)

    else:
        print("No switch pressed, motor idle.")

if __name__ == "__main__":
    main()
    

