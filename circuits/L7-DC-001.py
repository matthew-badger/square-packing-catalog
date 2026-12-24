# L7-DC-001: computes L_7
# Model: DC. Gates: 21 (+: 13, -: 1, max: 7, min: 0). Depth: 8
# Credit: Matthew Badger, 2026-12-20 to 2026-12-21. Verified with z3.

def L7(s0, s1, s2, s3, s4, s5, s6):
    # a: Use a0 directly in a4. The shift a1 still enters b0.
    a0 = s4 + s5
    a1 = max(s3, a0)
    a2 = s3 + s4
    a3 = s1 + a2
    a4 = s0 + a0
    a5 = max(a3, a4)
    a6 = s6 + a5
    a7 = s6 + a2
    a8 = s1 + s2
    a9 = max(a7, a8)

    # b: Form denominator b1 and common lower bound b5, then numerator b9.
    b0 = a1 + a9
    b1 = max(a6, b0)
    b2 = max(s0, a0)
    b3 = s1 + b2
    b4 = s2 + a2
    b5 = max(b3, b4)
    b6 = b1 + b5
    b7 = a6 + a9
    b8 = s5 + b7
    b9 = max(b6, b8)

    # output: L = A - B, the only subtraction
    L = b9 - b1
    return L
