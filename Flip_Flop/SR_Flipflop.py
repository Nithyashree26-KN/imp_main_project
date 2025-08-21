def sr_flipflop(S, R, Q):
    """
    S = Set input
    R = Reset input
    Q = Previous state of Q
    Returns: (Q, Q')
    """
    if S == 0 and R == 0:
        # No change
        return Q, 1 - Q
    elif S == 1 and R == 0:
        # Set
        return 1, 0
    elif S == 0 and R == 1:
        # Reset
        return 0, 1
    elif S == 1 and R == 1:
        # Invalid state
        return None, None
    
# ---------- Test SR Flip-Flop ----------
Q = 0  # Initial state

print("S R | Q Q'")
print("-------------")
for S in [0, 1]:
    for R in [0, 1]:
        result = sr_flipflop(S, R, Q)
        print(S, R, "|", result)
