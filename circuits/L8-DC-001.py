# L8-DC-001: computes L_8
# Model: DC. Gates: 106 (+: 70, -: 1, max: 35, min: 0). Depth: 18
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L8(s0, s1, s2, s3, s4, s5, s6, s7):
    # Sums of side lengths: s3+s6, s0+s3+s6, s1+s7, s4+s5, s1+s4+s5+s7, s1+s3, s0+s4, s6+s7.
    # Take maxima of the preceding terms.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a8, a9.
    a0 = s3 + s6
    a1 = s0 + a0
    a2 = s1 + s7
    a3 = s4 + s5
    a4 = a2 + a3
    a5 = max(a1, a4)
    a6 = s1 + s3
    a7 = s0 + s4
    a8 = max(a6, a7)
    a9 = s6 + s7

    # Sums of side lengths: s0+s5, s0+s5+s7, s1+s5, s1+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: b0, b1, b2, b3, b4, b6, b7, b8, b9.
    b0 = a8 + a9
    b1 = max(a5, b0)
    b2 = s0 + s5
    b3 = s7 + b2
    b4 = s1 + s5
    b5 = s6 + b4
    b6 = max(a6, b2)
    b7 = max(b5, b6)
    b8 = max(s1, a9)
    b9 = s0 + b8

    # Sums of side lengths: s1+s2, s1+s2+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: c0, c2, c3, c5, c6, c7, c8, c9.
    c0 = max(b7, b9)
    c1 = max(b3, c0)
    c2 = s3 + c1
    c3 = s1 + s2
    c4 = s6 + c3
    c5 = max(a8, c4)
    c6 = s5 + c5
    c7 = max(b0, c6)
    c8 = max(c2, c7)
    c9 = b1 + c8

    # Sums of side lengths: s0+s5+s6, s2+s3, s2+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: d0, d2, d3, d6, d7, d9.
    d0 = s6 + b2
    d1 = max(c0, d0)
    d2 = s4 + d1
    d3 = s2 + s3
    d4 = s2 + a9
    d5 = max(d3, d4)
    d6 = b9 + d5
    d7 = s3 + b8
    d8 = max(d4, d7)
    d9 = s6 + d8

    # Sums of side lengths: s1+s3+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: e0, e5, e6, e9.
    e0 = max(c3, d7)
    e1 = d9 + e0
    e2 = max(d6, e1)
    e3 = d2 + e2
    e4 = a0 + b4
    e5 = e3 + e4
    e6 = c9 + e5
    e7 = max(c6, d2)
    e8 = b1 + e7
    e9 = e1 + e8

    # Sums of side lengths: s2+s3+s4.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: f0, f4, f8, f9.
    f0 = max(e5, e9)
    f1 = c2 + f0
    f2 = s4 + b7
    f3 = f1 + f2
    f4 = max(e6, f3)
    f5 = s4 + d3
    f6 = max(s0, a3)
    f7 = s1 + f6
    f8 = max(f5, f7)
    f9 = s4 + e0

    # Sums of side lengths: s3+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: g7, g9.
    g0 = max(b9, f9)
    g1 = c3 + c7
    g2 = g0 + g1
    g3 = c5 + g0
    g4 = max(g1, g3)
    g5 = a0 + a3
    g6 = g4 + g5
    g7 = max(g2, g6)
    g8 = d0 + g4
    g9 = max(g7, g8)

    # Sums of side lengths: s2+s4+s5, s1+s4+s7, s1+s3+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: h3, h5, h8, h9.
    h0 = s2 + a3
    h1 = s4 + a2
    h2 = max(h0, h1)
    h3 = max(a2, d3)
    h4 = s7 + h3
    h5 = max(h2, h4)
    h6 = s7 + a6
    h7 = max(d0, h6)
    h8 = h5 + h7
    h9 = d3 + h5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: i6, i7, i8, i9.
    i0 = h8 + h9
    i1 = b6 + h3
    i2 = max(h9, i1)
    i3 = s6 + i2
    i4 = a4 + i3
    i5 = h3 + i4
    i6 = max(i0, i5)
    i7 = a4 + i6
    i8 = g9 + i7
    i9 = h5 + i4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: j3, j8, j9.
    j0 = max(i6, i9)
    j1 = b6 + g7
    j2 = j0 + j1
    j3 = max(i8, j2)
    j4 = f8 + j3
    j5 = s6 + i7
    j6 = j1 + j5
    j7 = max(j4, j6)
    j8 = f4 + j7
    j9 = c8 + f0

    # Sums of side lengths: s0+s1+s3+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # The first convex output is k3 and the second is k4.
    # Used in later blocks: k3, k4.
    k0 = a1 + a4
    k1 = j9 + k0
    k2 = j3 + k1
    k3 = max(j8, k2)
    k4 = f4 + j3

    # output: L = A - B, the only subtraction
    L = k3 - k4
    return L
