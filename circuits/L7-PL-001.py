# L7-PL-001: computes L_7
# Model: PL. Gates: 16 (+: 7, -: 2, max: 5, min: 2). Depth: 9
# Credit: Matthew Badger, 2026-11-29 to 2026-11-30. Verified with z3.

def L7(s0, s1, s2, s3, s4, s5, s6):
    # Set the signed offset a0 = s6-s1; construct the two alternatives a3 and a9.
    a0 = s6 - s1
    a1 = s3 + s4
    a2 = a0 + a1
    a3 = max(s2, a2)
    a4 = s0 + a0
    a5 = s3 - s5
    a6 = min(s4, a5)
    a7 = s6 + a6
    a8 = max(a4, s4)
    a9 = max(a8, a7)

    # Take the cheaper alternative, restore offsets, and form the independent cost b4.
    b0 = min(a3, a9)
    b1 = s5 + b0
    b2 = max(s0, b1)
    b3 = s1 + b2
    b4 = s2 + a1

    # Compare the two remaining costs.
    L = max(b4, b3)
    return L
