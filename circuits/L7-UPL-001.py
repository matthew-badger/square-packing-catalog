# L7-UPL-001: computes L_7
# Model: UPL. Gates: 16 (+: 9, -: 0, max: 5, min: 2). Depth: 7
# Credit: Matthew Badger, 2026-11-29 to 2026-11-30. Verified with z3.

def L7(s0, s1, s2, s3, s4, s5, s6):
    # Build shared sums a0 = s4+s5 and a1 = s3+s4.
    # Compute the first two of the three terms, then prepare the third.
    a0 = s4 + s5
    a1 = s3 + s4
    a2 = s2 + a1
    a3 = max(s0, a0)
    a4 = min(s3, a0)
    a5 = s6 + a4
    a6 = max(a3, a5)
    a7 = s1 + a6
    a8 = s0 + s6
    a9 = s1 + s2

    # Complete the third term b3 and merge the first two in b4.
    b0 = s6 + a1
    b1 = max(a9, b0)
    b2 = min(a8, b1)
    b3 = s5 + b2
    b4 = max(a2, a7)

    # Take the maximum of all three terms.
    L = max(b4, b3)
    return L
