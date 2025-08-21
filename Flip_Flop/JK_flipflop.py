# Simple JK Flip-Flop Simulation

def jk_flipflop(J, K, Q):
    """
    J = Set input
    K = Reset input
    Q = Previous state of Q
    Returns: (Q, Q')
    """
    if J == 0 and K == 0:
        # No change
        return Q, 1 - Q
    elif J == 0 and K == 1:
        # Reset
        return 0, 1
    elif J == 1 and K == 0:
        # Set
        return 1, 0
    elif J == 1 and K == 1:
        # Toggle
        return 1 - Q, Q


# ---------- Test JK Flip-Flop ----------
Q = 0  # Initial state

print("J K | Q Q'")
print("-------------")
for J in [0, 1]:
    for K in [0, 1]:
        result = jk_flipflop(J, K, Q)
        print(J, K, "|", result)