#8 to 1 multiplexer using case statement and if statements 
"""
Python implementations of the provided Verilog multiplexers / demultiplexer.

Functions:
- mux_1c_if(I, sel): gate-level style implementation (NOT/AND/OR).
- mux_ternary(I, sel): nested ternary (concise) implementation.
- mux_sequential(I, sel): sequential/if-elif implementation (returns 'X' for invalid sel).
- dmux(p, sel): demultiplexer, returns 8-element list with the payload routed to selected index.

Inputs:
- I: sequence of length 8 (ints 0/1 or booleans), e.g. [0,1,0,1, ...]
- sel: either an int (0..7) or iterable of 3 bits [sel0, sel1, sel2] where sel0 is LSB.
- p: single bit (0/1 or bool) for dmux.

Return values:
- MUX functions return 0/1 (int) or None to represent an 'X' (unknown) state.
- dmux returns a list of length 8 with 0/1 or None for unknowns.
"""

from typing import Sequence, Union, List, Optional


def _sel_to_int(sel: Union[int, Sequence[int]]) -> Optional[int]:
    """Convert sel (int or 3-bit sequence [s0,s1,s2]) to integer 0..7.
       Returns None for invalid input.
    """
    if isinstance(sel, int):
        return sel if 0 <= sel <= 7 else None
    try:
        s = list(sel)
    except TypeError:
        return None
    if len(s) != 3:
        return None
    try:
        s0, s1, s2 = (0 if x == 0 else 1 if x == 1 else int(bool(x)) for x in s)
    except Exception:
        return None
    return s0 | (s1 << 1) | (s2 << 2)


def _normalize_I(I: Sequence[int]) -> Optional[List[int]]:
    """Ensure I is length-8 list of 0/1 ints. Return None if invalid."""
    try:
        li = list(I)
    except TypeError:
        return None
    if len(li) != 8:
        return None
    out = []
    for x in li:
        if x in (0, 1):
            out.append(int(x))
        else:
            try:
                out.append(1 if bool(x) else 0)
            except Exception:
                return None
    return out


def mux_1c_if(I: Sequence[int], sel: Union[int, Sequence[int]]) -> Optional[int]:
    """
    Gate-level style multiplexer similar to the first Verilog module.
    Implements NOT/AND/OR combination as boolean logic gates.
    Returns 0 or 1, or None to represent unknown ('X') when sel is invalid.
    """
    I8 = _normalize_I(I)
    s = _sel_to_int(sel)
    if I8 is None or s is None:
        return None

    # Extract individual selection bits (s0 = LSB)
    s0 = (s >> 0) & 1
    s1 = (s >> 1) & 1
    s2 = (s >> 2) & 1

    # NOT gates
    s0b = 0 if s0 else 1
    s1b = 0 if s1 else 1
    s2b = 0 if s2 else 1

    # AND terms (a0..a7)
    a0 = s0b & s1b & s2b & I8[0]
    a1 = s0 & s1b & s2b & I8[1]
    a2 = s0b & s1 & s2b & I8[2]
    a3 = s0 & s1 & s2b & I8[3]
    a4 = s0b & s1b & s2 & I8[4]
    a5 = s0 & s1b & s2 & I8[5]
    # Note: original Verilog had a duplicated sel[1] in a6 (likely a typo).
    # Correct implementation uses s2 for the MSB:
    a6 = s0b & s1 & s2 & I8[6]
    a7 = s0 & s1 & s2 & I8[7]

    # OR all terms
    Y = a0 | a1 | a2 | a3 | a4 | a5 | a6 | a7
    return int(Y)


def mux_ternary(I: Sequence[int], sel: Union[int, Sequence[int]]) -> Optional[int]:
    """
    Nested-ternary style mux (matches the second Verilog module).
    Returns selected bit or None for invalid inputs.
    """
    I8 = _normalize_I(I)
    s = _sel_to_int(sel)
    if I8 is None or s is None:
        return None

    # Expand into nested ternary logic:
    # Equivalent: z = sel2 ? (sel1 ? (sel0 ? i7 : i6) : (sel0 ? i5 : i4))
    #                : (sel1 ? (sel0 ? i3 : i2) : (sel0 ? i1 : i0))
    s0 = (s >> 0) & 1
    s1 = (s >> 1) & 1
    s2 = (s >> 2) & 1

    if s2:
        if s1:
            return I8[7] if s0 else I8[6]
        else:
            return I8[5] if s0 else I8[4]
    else:
        if s1:
            return I8[3] if s0 else I8[2]
        else:
            return I8[1] if s0 else I8[0]


def mux_sequential(I: Sequence[int], sel: Union[int, Sequence[int]]) -> Optional[int]:
    """
    If-elif sequential mux (matches the third Verilog module using 'always' and case-by-case).
    Returns 0/1 or None for invalid sel or I.
    """
    I8 = _normalize_I(I)
    s = _sel_to_int(sel)
    if I8 is None or s is None:
        return None

    if s == 7:
        return I8[7]
    elif s == 6:
        return I8[6]
    elif s == 5:
        return I8[5]
    elif s == 4:
        return I8[4]
    elif s == 3:
        return I8[3]
    elif s == 2:
        return I8[2]
    elif s == 1:
        return I8[1]
    elif s == 0:
        return I8[0]
    # Shouldn't reach here if _sel_to_int validated properly; return None as 'X'
    return None


def dmux(p: Union[int, bool], sel: Union[int, Sequence[int]]) -> Optional[List[Optional[int]]]:
    """
    Demultiplexer: routes input p to one of 8 outputs depending on sel.
    Returns list y[0..7] where only y[sel] == p and others == 0.
    If sel invalid, returns None.
    Prints a message once per call to emulate Verilog's initial $display.
    """
    print("Dmux is present (Python emulation).")  # emulate initial $display

    s = _sel_to_int(sel)
    if s is None:
        return None
    try:
        pv = 1 if int(bool(p)) else 0
    except Exception:
        pv = None

    y = [0] * 8
    y[s] = pv
    return y


# Small demo / self-test
if __name__ == "__main__":
    I = [0, 1, 0, 1, 1, 0, 1, 0]  # example inputs
    for sel in range(8):
        print(f"sel={sel:03b}: mux_1c_if -> {mux_1c_if(I, sel)}; "
              f"mux_ternary -> {mux_ternary(I, sel)}; "
              f"mux_seq -> {mux_sequential(I, sel)}")
    print("dmux with p=1, sel=3 ->", dmux(1, 3))
    print("dmux with p=0, sel=[1,0,1] ->", dmux(0, [1, 0, 1]))
