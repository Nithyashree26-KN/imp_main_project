# Simple T Flip-Flop Simulation

def t_flipflop(T, Q):
    """
    T = Toggle input
    Q = Previous state
    Returns: (Q, Q')
    """
    if T == 0:
        # No change
        return Q, 1 - Q
    else:
        # Toggle
        return 1 - Q, Q


# ---------- Test T Flip-Flop ----------
Q = 0  # Initial state

print("T | Q Q'")
print("---------")
for T in [0, 1, 1, 0, 1]:
    result = t_flipflop(T, Q)
    print(T, "|", result)
    Q = result[0]  # Update Q for next clock pulse