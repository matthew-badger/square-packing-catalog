# L6-UPL-001: computes L_6
# Model: UPL. Gates: 6 (+: 4, -: 0, max: 2, min: 0). Depth: 4
# Credit: Matthew Badger, 2026-12-13. Verified with z3.

def L6(s0, s1, s2, s3, s4, s5):
    # Form the three chain costs, factoring out s4 from the last two.
    a0 = s0 + s1
    a1 = s2 + s3
    a2 = s1 + s5
    a3 = max(a1, a2)
    a4 = s4 + a3

    # Take the maximum of the two remaining costs.
    L = max(a0, a4)
    return L
