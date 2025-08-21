# Simple D Flip-Flop Simulation

def d_flipflop(D):
    """
    D = Data input
    Returns: (Q, Q')
    """
    Q = D
    notQ = 1 - D
    return Q, notQ


# ---------- Test D Flip-Flop ----------
print("D | Q Q'")
print("---------")
for D in [0, 1]:
    result = d_flipflop(D)
    print(D, "|", result)
