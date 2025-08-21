""" Interface a DC motor to FPGA and write Verilog code to change its speed and direction. """

import time

class DCMotor:
    def __init__(self, freq=1000):
        self.freq = freq   # PWM frequency in Hz
        self.speed = 0     # duty cycle 0-255
        self.direction = 0 # 0=forward, 1=reverse

    def set_speed(self, speed):
        """Set motor speed (0-255)."""
        self.speed = max(0, min(255, speed))

    def set_direction(self, direction):
        """Set motor direction (0=forward, 1=reverse)."""
        self.direction = direction

    def run(self, duration=2):
        """Simulate motor running for given duration."""
        period = 1.0 / self.freq
        duty = self.speed / 255.0
        print(f"Motor running: direction={'Forward' if self.direction==0 else 'Reverse'}, "
              f"speed={self.speed}/255 ({duty*100:.1f}%)")
        
        t_end = time.time() + duration
        while time.time() < t_end:
            # PWM high
            if duty > 0:
                print("PWM HIGH")
                time.sleep(period * duty)
            # PWM low
            if duty < 1:
                print("PWM LOW")
                time.sleep(period * (1 - duty))

# ------------------------
# Example usage
# ------------------------
if __name__ == "__main__":
    motor = DCMotor(freq=100)   # simulate 100 Hz PWM

    motor.set_direction(0)      # Forward
    motor.set_speed(128)        # ~50% duty
    motor.run(duration=1)       # Run 1s

    motor.set_direction(1)      # Reverse
    motor.set_speed(200)        # ~78% duty
    motor.run(duration=1)