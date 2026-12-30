# L8-PL-002: computes L_8
# Model: PL. Gates: 61 (+: 17, -: 11, max: 15, min: 18). Depth: 17
# Credit: Matthew Badger, 2026-12-29. Verified with z3.

def L8(s0, s1, s2, s3, s4, s5, s6, s7):
    # Set X = a1 and Y = a6, then U = min(s3, X) and V = min(s4, Y).
    a0 = s5 - s7
    a1 = s4 + a0
    a2 = min(s3, a1)
    a3 = s3 - s7
    a4 = s2 - s1
    a5 = s4 + a4
    a6 = a3 + a5
    a7 = min(s4, a6)
    a8 = s2 - s7
    a9 = a6 - a8

    # Compute H = b7 once. Both b8 and e6 use it.
    b0 = s0 - s1
    b1 = s4 - s6
    b2 = a8 + b1
    b3 = max(b0, b2)
    b4 = max(a9, b3)
    b5 = b0 + b1
    b6 = min(s2, b5)
    b7 = min(b4, b6)
    b8 = min(a7, b7)
    b9 = s3 - s6

    # Combine the first use of H with the two side differences.
    c0 = min(b5, b9)
    c1 = a0 + c0
    c2 = max(b8, c1)
    c3 = b0 + b9
    c4 = s5 + a4
    c5 = min(a8, c4)
    c6 = max(c3, c5)
    c7 = s2 - s6
    c8 = min(s5, a3)
    c9 = min(c7, c8)

    # Finish the first branch d7 and start the reflection with K = d8.
    d0 = b0 + c9
    d1 = b1 + c8
    d2 = max(a5, d1)
    d3 = min(d0, d2)
    d4 = min(c6, d3)
    d5 = min(c2, d4)
    d6 = max(a3, d5)
    d7 = min(a2, d6)
    d8 = s5 + a6
    d9 = d8 - a7

    # Compute M = min(U, K - V), N = K - M and their maximum. Reuse H in e6.
    e0 = min(a2, d9)
    e1 = d8 - e0
    e2 = max(e0, e1)
    e3 = a0 + b0
    e4 = max(c7, a9)
    e5 = a0 + e4
    e6 = max(e5, b7)
    e7 = min(e3, e6)
    e8 = min(e2, e7)
    e9 = s7 + e0

    # Use s7 + M in the third branch. The comparison block ends at f4.
    f0 = min(b9, e9)
    f1 = max(c4, f0)
    f2 = min(c7, f1)
    f3 = max(e8, f2)
    f4 = max(d7, f3)
    f5 = s6 + f4
    f6 = max(a1, a6)
    f7 = max(f5, f6)
    f8 = s7 + f7
    f9 = max(s0, f8)

    # output
    L = s1 + f9
    return L
