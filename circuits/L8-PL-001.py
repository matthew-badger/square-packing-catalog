# L8-PL-001: computes L_8
# Model: PL. Gates: 63 (+: 10, -: 21, max: 15, min: 17). Depth: 19
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L8(s0, s1, s2, s3, s4, s5, s6, s7):
    # Linear forms: s0-s2, s1-s2, s1-s3, s2-s4, s3-s5, s4-s6, s1-s2-s6, s3+s6-s1, s4+s7-s2, s4+s5-s3.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s0 - s2
    a1 = s1 - s2
    a2 = s1 - s3
    a3 = s2 - s4
    a4 = s3 - s5
    a5 = s4 - s6
    a6 = a1 - s6
    a7 = s6 - a2
    a8 = s7 - a3
    a9 = s4 - a4

    # Linear forms: s0+s5-s2-s3, s1+s4-s3-s6, s2+s3+s6-s1, s1+s4+s7-s2-s3, s0+s5+s7-s2-s3, s0+s7-s2-s3, s0+s4+s7-s2-s3-s6.
    # Combine branches by min.
    # Combine values by addition or subtraction.
    # Used in later blocks: b0, b1, b2, b3, b5, b6, b7, b9.
    b0 = a0 - a4
    b1 = a2 + a5
    b2 = s3 - a6
    b3 = a2 + a8
    b4 = s7 + b0
    b5 = b4 - s5
    b6 = a5 + b5
    b7 = min(a0, b4)
    b8 = b5 - b7
    b9 = min(a6, b8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: c0, c1, c5, c6, c8, c9.
    c0 = b3 - b9
    c1 = max(a1, b5)
    c2 = max(a8, b1)
    c3 = max(c1, c2)
    c4 = min(s4, b6)
    c5 = min(c3, c4)
    c6 = min(b3, c5)
    c7 = max(s7, a9)
    c8 = max(c6, c7)
    c9 = a6 + c8

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: d2, d7, d9.
    d0 = max(a4, a7)
    d1 = s7 - d0
    d2 = c8 - s5
    d3 = b3 - d2
    d4 = min(c1, d3)
    d5 = max(c9, d1)
    d6 = max(d4, d5)
    d7 = min(c0, d6)
    d8 = min(a3, a7)
    d9 = s5 - d8

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: e4, e5, e7, e9.
    e0 = a3 + c6
    e1 = min(c8, e0)
    e2 = min(c5, e1)
    e3 = max(d9, e2)
    e4 = min(b0, e3)
    e5 = c0 - s6
    e6 = s5 + b9
    e7 = a5 + e4
    e8 = min(a2, e6)
    e9 = min(e1, e8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: f9.
    f0 = min(c6, c9)
    f1 = f0 - d2
    f2 = max(c6, e9)
    f3 = max(f1, f2)
    f4 = min(b7, e5)
    f5 = min(f3, f4)
    f6 = min(e7, f5)
    f7 = max(a5, e4)
    f8 = max(d7, f7)
    f9 = max(f6, f8)

    # Combine branches by max.
    # Combine values by addition or subtraction.
    # Used in later blocks: g1.
    g0 = b2 + f9
    g1 = max(s0, g0)

    # output
    L = s1 + g1
    return L
