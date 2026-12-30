# L11-PL-002: computes L_11
# Model: PL. Gates: 9259 (+: 352, -: 242, max: 3935, min: 4730). Depth: 111
# Credit: Matthew Badger, 2026-12-29. Verified with z3.

def L11(s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10):
    # Linear forms: s8+s9, s6+s10, s3-s4, s4+s7, s9+s10, s7+s8, s4+s9, s6+s9, s7+s10, s4+s8.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s8 + s9
    a1 = s6 + s10
    a2 = s3 - s4
    a3 = s4 + s7
    a4 = s9 + s10
    a5 = s7 + s8
    a6 = s4 + s9
    a7 = s6 + s9
    a8 = s7 + s10
    a9 = s4 + s8

    # Linear forms: s4+s10, s8+s10, s4+s6, s6+s8, s7+s9, s6+s7, s0+s5, s7+s8+s9, s6+s10-s5, s4+s7-s5.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s4 + s10
    b1 = s8 + s10
    b2 = s4 + s6
    b3 = s6 + s8
    b4 = s7 + s9
    b5 = s6 + s7
    b6 = s0 + s5
    b7 = s7 + a0
    b8 = a1 - s5
    b9 = a3 - s5

    # Linear forms: s4+s9+s10, s7+s8-s5, s4+s9-s5, s8+s9-s5, s6+s9+s10, s8+s9+s10, s9+s10-s5, s4+s8-s5, s4+s10-s5, s6+s7+s10.
    # Used in later blocks: c0, c1, c2, c3, c4, c5, c6, c7, c8, c9.
    c0 = s4 + a4
    c1 = a5 - s5
    c2 = a6 - s5
    c3 = a0 - s5
    c4 = s6 + a4
    c5 = s8 + a4
    c6 = a4 - s5
    c7 = a9 - s5
    c8 = b0 - s5
    c9 = s6 + a8

    # Linear forms: s6+s9-s5, s6+s8+s10, s7+s8+s9+s10, s7+s9-s5, s6+s8-s5, s4+s6-s5, s7+s10-s5, s6+s7-s5, s7+s9+s10, s7+s8+s10.
    # Used in later blocks: d0, d1, d2, d3, d4, d5, d6, d7, d8, d9.
    d0 = a7 - s5
    d1 = s6 + b1
    d2 = a0 + a8
    d3 = b4 - s5
    d4 = b3 - s5
    d5 = b2 - s5
    d6 = a8 - s5
    d7 = b5 - s5
    d8 = s7 + a4
    d9 = s7 + b1

    # Linear forms: s7+s8+s9-s0, s3+s6+s10-s5, s3+s7-s5, s4+s9+s10-s0, s3+s7+s8-s5, s3+s9-s5, s2+s8+s9-s5, s6+s9+s10-s0, s4+s7+s8+s9-s5, s2+s9+s10-s5.
    # Used in later blocks: e0, e1, e2, e3, e4, e5, e6, e7, e8, e9.
    e0 = b7 - s0
    e1 = s3 + b8
    e2 = a2 + b9
    e3 = c0 - s0
    e4 = s3 + c1
    e5 = a2 + c2
    e6 = s2 + c3
    e7 = c4 - s0
    e8 = a0 + b9
    e9 = s2 + c6

    # Linear forms: s6+s8+s9+s10-s5, s3+s8-s5, s3+s9+s10-s5, s3+s10-s5, s6+s7+s10-s0, s7+s9+s10-s5, s4+s8+s9+s10-s5, s6+s8+s10-s0, s6+s7+s8+s9+s10-s5, s7+s8+s9+s10-s0.
    # Used in later blocks: f0, f1, f2, f3, f4, f5, f6, f7, f8, f9.
    f0 = a0 + b8
    f1 = a2 + c7
    f2 = s3 + c6
    f3 = a2 + c8
    f4 = c9 - s0
    f5 = s7 + c6
    f6 = a0 + c8
    f7 = d1 - s0
    f8 = b7 + b8
    f9 = d2 - s0

    # Linear forms: s6+s7+s9-s5, s1+s9+s10-s5, s7+s8+s10-s5, s7+s8+s9-s5, s6+s8+s10-s5, s4+s8+s10-s5, s4+s6+s9+s10-s5, s4+s7+s10-s5, s6+s9+s10-s5, s8+s9+s10-s5.
    # Used in later blocks: g0, g1, g2, g3, g4, g5, g6, g7, g8, g9.
    g0 = s6 + d3
    g1 = s1 + c6
    g2 = s8 + d6
    g3 = s7 + c3
    g4 = s8 + b8
    g5 = s8 + c8
    g6 = a1 + c2
    g7 = s4 + d6
    g8 = s6 + c6
    g9 = s8 + c6

    # Linear forms: s4+s7+s8+s10-s5, s4+s7+s9+s10-s5, s6+s7+s10-s5, s4+s6+s10-s5, s4+s9+s10-s5, s6+s8+s9-s5, s3+s6+s9-s5, s3+s6-s5, s4+s6+s9-s5, s6+s7+s9+s10-s5.
    # Used in later blocks: h0, h1, h2, h3, h4, h5, h6, h7, h8, h9.
    h0 = b9 + b1
    h1 = a3 + c6
    h2 = s6 + d6
    h3 = s4 + b8
    h4 = s4 + c6
    h5 = s6 + c3
    h6 = s3 + d0
    h7 = a2 + d5
    h8 = s4 + d0
    h9 = a1 + d3

    # Linear forms: s6+s7+s8+s9-s5, s4+s7+s8-s5, s7+s8+s9+s10-s5, s6+s7+s8-s5, s3+s8+s9-s5, s4+s8+s9-s5, s3+s7+s10-s5, s4+s7+s9-s5.
    # Combine branches by max.
    # Used in later blocks: i0, i1, i2, i3, i4, i5, i6, i7, i8, i9.
    i0 = a0 + d7
    i1 = s4 + c1
    i2 = max(s7, c7)
    i3 = a0 + d6
    i4 = s6 + c1
    i5 = s3 + c3
    i6 = s4 + c3
    i7 = s3 + d6
    i8 = s4 + d3
    i9 = max(c1, d0)

    # Linear forms: s3+s7+s9-s5, s6+s7+s8+s10-s5, s4+s6+s8-s5, s4+s6+s7-s5, s4+s7+s8+s9+s10-s5, s3+s6+s7+s8+s9+s10-s0-s5, s1+s7+s8+s9-s0, s3+s4+s7+s8+s9+s10-s0-s5, s2+s8-s5.
    # Combine branches by min.
    # Used in later blocks: j0, j1, j2, j3, j4, j5, j6, j7, j8, j9.
    j0 = s3 + d3
    j1 = a1 + c1
    j2 = s4 + d4
    j3 = s4 + d7
    j4 = b7 + c8
    j5 = min(b5, b9)
    j6 = e0 + e1
    j7 = s1 + e0
    j8 = e3 + e4
    j9 = e6 - s9

    # Linear forms: s1+s6+s9+s10-s0, s4+s7+s8+s9-s0-s5, s1+s4+s9+s10-s0, s2+s4+s9+s10-s0, s2+s10-s5, s3+s4+s8+s9+s10-s0-s5, s2+s6+s7+s8+s9+s10-s0-s5, s3+s7+s8+s9+s10-s0-s5, s4+s6+s7+s9+s10-s0-s5, s4+s8+s9+s10-s0-s5.
    # Used in later blocks: k0, k1, k2, k3, k4, k5, k6, k7, k8, k9.
    k0 = s1 + e7
    k1 = e8 - s0
    k2 = s1 + e3
    k3 = s2 + e3
    k4 = e9 - s9
    k5 = e3 + f1
    k6 = e6 + f4
    k7 = e0 + f3
    k8 = b9 + e7
    k9 = f6 - s0

    # Linear forms: s6+s7+s8+s9-s0, s2+s9-s5, s6+s7+s9+s10-s0, s6+s7+s8+s10-s0, s3+s7+s8+s9+s10-s0, s6+s8+s9+s10-s0, s1+s10-s5, s1+s9-s5, s4+s6+s8+s9+s10-s0-s5, s6+s7+s8+s9+s10-s0-s5.
    # Used in later blocks: l0, l1, l2, l3, l4, l5, l6, l7, l8, l9.
    l0 = s6 + e0
    l1 = e6 - s8
    l2 = s7 + e7
    l3 = s7 + f7
    l4 = s3 + f9
    l5 = s8 + e7
    l6 = g1 - s9
    l7 = g1 - s10
    l8 = e3 + d4
    l9 = e0 + b8

    # Linear forms: s1+s6+s7+s10-s0, s1+s6+s8+s10-s0, s2+s7+s8+s9-s0, s4+s8+s9+s10-s0, s3+s9+s10-s0, s3+s7+s9+s10-s5, s4+s6+s9+s10-s0-s5, s1+s7+s8+s9+s10-s0.
    # Combine branches by min.
    # Used in later blocks: m0, m1, m2, m3, m4, m5, m6, m7, m8, m9.
    m0 = s1 + f4
    m1 = s1 + f7
    m2 = s2 + e0
    m3 = s8 + e3
    m4 = a2 + e3
    m5 = s3 + f5
    m6 = g6 - s0
    m7 = min(a1, g7)
    m8 = s1 + f9
    m9 = min(d6, g9)

    # Linear forms: s4+s7+s8+s10-s0-s5, s4+s6+s7+s8+s10-s0-s5, s3+s6+s8+s9+s10-s0-s5, s4+s7+s9+s10-s0-s5, s2+s6+s8+s10-s0, s4+s6+s8+s10-s0, s4+s6+s7+s8+s9+s10-s0-s5, s6+s7+s8+s9+s10-s0, s3+s7+s8+s9-s5.
    # Combine branches by max.
    # Used in later blocks: n0, n1, n2, n3, n4, n5, n6, n7, n8, n9.
    n0 = h0 - s0
    n1 = b9 + f7
    n2 = max(f3, c2)
    n3 = e5 + f7
    n4 = h1 - s0
    n5 = s2 + f7
    n6 = s4 + f7
    n7 = e0 + h3
    n8 = s6 + f9
    n9 = s3 + g3

    # Linear forms: s4+s7+s8+s9-s0, s3+s6+s7+s8+s9-s0-s5, s3+s8+s10-s5, s4+s6+s7+s8+s9-s0-s5, s2+s6+s7+s10-s0, s2+s6+s9+s10-s0, s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: o0, o1, o2, o3, o4, o5, o6, o7, o8, o9.
    o0 = s4 + e0
    o1 = e0 + h7
    o2 = s8 + f3
    o3 = max(s7, g8)
    o4 = e0 + d5
    o5 = s2 + f4
    o6 = s2 + e7
    o7 = min(f3, b1)
    o8 = i0 - s0
    o9 = min(f3, h9)

    # Linear forms: s3+s4+s6+s9+s10-s0-s5, s4+s6+s7+s10-s0, s3+s8+s9+s10-s5, s4+s6+s9+s10-s0, s2+s7+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: p0, p1, p2, p3, p4, p5, p6, p7, p8, p9.
    p0 = min(e5, h8)
    p1 = e3 + h7
    p2 = s4 + f4
    p3 = max(s4, h7)
    p4 = s3 + g9
    p5 = min(b5, e2)
    p6 = min(c5, h3)
    p7 = max(e0, h7)
    p8 = s4 + e7
    p9 = s2 + f9

    # Linear forms: s3+s4+s9+s10-s0, s3+s7+s8+s10-s5, s4+s7+s8+s9+s10-s0-s5, s3+s7+s8+s9-s0, s3+s6+s7+s10-s0, s4+s7+s9+s10-s0, s3+s6+s7+s8+s10-s0-s5.
    # Combine branches by min.
    # Used in later blocks: q0, q1, q2, q3, q4, q5, q6, q7, q8, q9.
    q0 = min(a4, h2)
    q1 = min(a6, e5)
    q2 = s3 + e3
    q3 = min(b0, f2)
    q4 = s3 + g2
    q5 = e0 + c8
    q6 = s3 + e0
    q7 = s3 + f4
    q8 = s7 + e3
    q9 = e2 + f7

    # Linear forms: s4+s6+s7+s9+s10-s0, s4+s6+s8+s9+s10-s0, s4+s7+s8+s9+s10-s0, s3+s6+s8+s10-s0, s3+s4+s7+s9+s10-s0-s5, s3+s6+s9+s10-s0, s3+s6+s7+s9+s10-s0-s5, s3+s7+s8+s9+s10-s5, s4+s6+s7+s8+s9-s0.
    # Combine branches by max.
    # Used in later blocks: r0, r1, r2, r3, r4, r5, r6, r7, r8, r9.
    r0 = a3 + e7
    r1 = e3 + b3
    r2 = s4 + f9
    r3 = s3 + f7
    r4 = e2 + e3
    r5 = s3 + e7
    r6 = max(s4, g9)
    r7 = e2 + e7
    r8 = s3 + i3
    r9 = e0 + b2

    # Combine branches by max and min.
    # Used in later blocks: t0, t1, t2, t3, t4, t5, t6, t7, t8, t9.
    t0 = min(c0, j1)
    t1 = min(f2, h3)
    t2 = min(i5, i0)
    t3 = min(f2, g7)
    t4 = min(h7, g5)
    t5 = max(a8, i6)
    t6 = min(b4, i5)
    t7 = min(b7, j2)
    t8 = min(e8, b3)
    t9 = min(f2, e2)

    # Linear forms: s1+s3+s6+s7+s8+s9+s10-s0-s5, s3+s4+s7+s10-s0-s5, s1+s2+s6+s8+s9+s10-s0-s5, s2+s4+s7+s8+s9-s0-s5, s3+s6+s8+s9-s0-s5, s1+s4+s9-s0, s2+s4+s9+s10-s0-s5, s2+s4+s10-s0, s1+s3+s4+s8+s9+s10-s0-s5.
    # Combine branches by max.
    # Used in later blocks: u0, u1, u2, u3, u4, u5, u6, u7, u8, u9.
    u0 = max(s6, e7)
    u1 = s1 + j6
    u2 = j8 - a0
    u3 = j9 + k0
    u4 = s2 + k1
    u5 = j6 - a8
    u6 = k2 - s10
    u7 = k3 - s5
    u8 = k3 - s9
    u9 = s1 + k5

    # Linear forms: s1+s6+s10-s0, s2+s6+s8+s9+s10-s0-s5, s2+s3+s4+s8+s9+s10-s0-s5, s3+s6+s7+s10-s0-s5, s1+s3+s7+s8+s9+s10-s0-s5, s4+s7+s10-s0, s1+s4+s8+s9+s10-s0-s5, s1+s6+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: v0, v1, v2, v3, v4, v5, v6, v7, v8, v9.
    v0 = k0 - s9
    v1 = j9 + e7
    v2 = s2 + k5
    v3 = j6 - a0
    v4 = s1 + k7
    v5 = k8 - d0
    v6 = s1 + k9
    v7 = k0 - s5
    v8 = max(l1, l2)
    v9 = min(j9, l3)

    # Linear forms: s1+s4+s6+s7+s9+s10-s0-s5, s3+s7+s9+s10-s0-s5, s6+s7+s8-s0, s4+s7+s9-s0, s2+s8+s10-s0, s1+s4+s9+s10-s0-s5, s1+s7+s8+s9+s10-s0-s5, s4+s7+s8-s0, s2+s4+s6+s8+s9+s10-s0-s5.
    # Combine branches by min.
    # Used in later blocks: w0, w1, w2, w3, w4, w5, w6, w7, w8, w9.
    w0 = min(s10, l4)
    w1 = s1 + k8
    w2 = j6 - b3
    w3 = j6 - f2
    w4 = k8 - b8
    w5 = k6 - g0
    w6 = k2 - s5
    w7 = e0 + l6
    w8 = j8 - f2
    w9 = s2 + l8

    # Linear forms: s1+s6+s7+s8+s9+s10-s0-s5, s1+s6+s7+s10-s0-s5, s1+s8+s10-s0, s2+s6+s7+s9-s0-s5, s3+s4+s8-s0, s2+s6+s7+s8-s0-s5, s3+s4+s9-s0, s2+s6+s9-s0, s2+s7+s9-s0, s2+s8+s9-s0.
    # Used in later blocks: x0, x1, x2, x3, x4, x5, x6, x7, x8, x9.
    x0 = s1 + l9
    x1 = m0 - s5
    x2 = m1 - s6
    x3 = k6 - b1
    x4 = j8 - f5
    x5 = k6 - a4
    x6 = j8 - g2
    x7 = k6 - g2
    x8 = m2 - s8
    x9 = m2 - s7

    # Linear forms: s2+s6+s8+s9-s0-s5, s1+s6+s9-s0, s1+s4+s8+s9+s10-s0, s4+s6+s10-s0, s2+s3+s7+s8+s9+s10-s0-s5, s4+s6+s7+s9-s0-s5, s3+s7+s8+s10-s0-s5, s1+s4+s7+s8+s9-s0-s5, s4+s8+s10-s0, s1+s3+s9+s10-s0.
    # Used in later blocks: y0, y1, y2, y3, y4, y5, y6, y7, y8, y9.
    y0 = k6 - a8
    y1 = k0 - s10
    y2 = s1 + m3
    y3 = k8 - d3
    y4 = s2 + k7
    y5 = k8 - s10
    y6 = j6 - a7
    y7 = s1 + k1
    y8 = k5 - e5
    y9 = s1 + m4

    # Linear forms: s1+s6+s8-s0, s3+s7+s8+s9-s0-s5, s1+s4+s10-s0, s3+s6+s9+s10-s0-s5, s1+s7+s10-s0, s1+s4+s6+s9+s10-s0-s5, s2+s7+s8+s9+s10-s0-s5, s2+s7+s8+s9-s0-s5.
    # Combine branches by min.
    # Used in later blocks: z0, z1, z2, z3, z4, z5, z6, z7, z8, z9.
    z0 = m1 - s10
    z1 = j6 - a1
    z2 = min(a1, m5)
    z3 = k2 - s9
    z4 = j6 - a5
    z5 = m0 - s6
    z6 = s1 + m6
    z7 = min(k4, m8)
    z8 = e0 + k4
    z9 = k6 - a1

    # Linear forms: s1+s9+s10-s0, s4+s7+s8+s10-s0, s4+s6+s8+s10-s0-s5, s2+s3+s8+s9+s10-s0-s5, s2+s3+s9+s10-s0, s3+s8+s9+s10-s0, s2+s4+s9-s0, s1+s6+s8+s10-s0-s5, s2+s6+s8+s9-s0.
    # Combine branches by max.
    # Used in later blocks: aa0, aa1, aa2, aa3, aa4, aa5, aa6, aa7, aa8, aa9.
    aa0 = k0 - s6
    aa1 = max(c3, m9)
    aa2 = s5 + n0
    aa3 = l8 - s9
    aa4 = j9 + m4
    aa5 = s2 + m4
    aa6 = s8 + m4
    aa7 = k3 - s10
    aa8 = m1 - s5
    aa9 = k6 - d6

    # Linear forms: s2+s3+s6+s8+s9+s10-s0-s5, s1+s4+s7+s9+s10-s0-s5, s1+s4+s6+s8+s9+s10-s0-s5, s3+s6+s7+s8-s0-s5, s4+s6+s8+s9-s0, s2+s7-s5, s2+s6+s9+s10-s0-s5, s3+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: ab0, ab1, ab2, ab3, ab4, ab5, ab6, ab7, ab8, ab9.
    ab0 = s2 + n3
    ab1 = s1 + n4
    ab2 = s1 + l8
    ab3 = j6 - a4
    ab4 = n7 - d6
    ab5 = k6 - l5
    ab6 = k6 - a5
    ab7 = max(l6, m6)
    ab8 = min(l6, n8)
    ab9 = j6 - g9

    # Linear forms: s2+s7+s8+s10-s0, s3+s4+s9+s10-s0-s5, s3+s4+s7+s8-s0-s5, s2+s6+s7+s8-s0, s1+s2+s7+s8+s9+s10-s0-s5, s4+s8+s9-s0, s1+s7+s8+s10-s0.
    # Combine branches by min.
    # Used in later blocks: ac0, ac1, ac2, ac3, ac4, ac5, ac6, ac7, ac8, ac9.
    ac0 = k6 - d0
    ac1 = j8 - a5
    ac2 = j8 - a4
    ac3 = min(k4, c4)
    ac4 = k6 - c6
    ac5 = j7 + k4
    ac6 = min(l1, h5)
    ac7 = min(n9, h6)
    ac8 = k5 - f3
    ac9 = m8 - s9

    # Linear forms: s2+s3+s6+s7+s8+s9-s0-s5, s2+s4+s7+s9+s10-s0-s5, s3+s4-s5, s1+s3+s6+s8+s9+s10-s0-s5, s1+s8+s9-s0, s1+s6+s8+s9+s10-s0, s3+s6+s8+s10-s0-s5.
    # Combine branches by min.
    # Used in later blocks: ad0, ad1, ad2, ad3, ad4, ad5, ad6, ad7, ad8, ad9.
    ad0 = s2 + o1
    ad1 = s2 + n4
    ad2 = j8 - f9
    ad3 = s1 + n3
    ad4 = min(k4, h4)
    ad5 = min(k4, o2)
    ad6 = j7 - s7
    ad7 = s1 + l5
    ad8 = min(f3, o3)
    ad9 = j6 - b4

    # Linear forms: s4+s6+s8+s9-s0-s5, s2+s4+s7+s8+s10-s0-s5, s2+s4+s6+s7+s8+s9-s0-s5, s3+s4+s7+s9-s0-s5, s3+s4+s8+s9-s0-s5, s3+s4+s8+s10-s0-s5, s1+s4+s7+s8+s10-s0-s5, s2+s6+s10-s0.
    # Combine branches by min.
    # Used in later blocks: ae0, ae1, ae2, ae3, ae4, ae5, ae6, ae7, ae8, ae9.
    ae0 = o4 - s7
    ae1 = s2 + n0
    ae2 = s2 + o4
    ae3 = j8 - b1
    ae4 = j8 - a8
    ae5 = min(k4, g7)
    ae6 = j8 - b4
    ae7 = s1 + n0
    ae8 = k6 - g3
    ae9 = min(k4, o6)

    # Linear forms: s2+s6+s7+s8+s9-s0-s5, s3+s4+s6+s7+s8+s9+s10-s0-s5, s4+s6+s7+s10-s0-s5, s2+s8+s9+s10-s0, s4+s6+s7+s8-s0-s5, s1+s7+s8+s9-s0-s5, s2+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: af0, af1, af2, af3, af4, af5, af6, af7, af8, af9.
    af0 = s2 + o8
    af1 = s3 + n7
    af2 = k8 - s9
    af3 = min(c5, k4)
    af4 = k6 - d7
    af5 = max(a9, o9)
    af6 = o4 - s9
    af7 = j7 - s5
    af8 = k6 - a0
    af9 = max(k1, p0)

    # Linear forms: s2+s9+s10-s0, s2+s6+s8+s10-s0-s5, s3+s4+s6+s10-s0-s5, s6+s7+s9-s0, s2+s6+s8-s0, s1+s7+s9-s0, s4+s6+s8-s0, s3+s4+s10-s0, s2+s4+s6+s9+s10-s0-s5.
    # Combine branches by min.
    # Used in later blocks: ag0, ag1, ag2, ag3, ag4, ag5, ag6, ag7, ag8, ag9.
    ag0 = k3 - s4
    ag1 = k6 - b4
    ag2 = p1 - s9
    ag3 = j6 - o2
    ag4 = k6 - f5
    ag5 = j7 - s8
    ag6 = o4 - d3
    ag7 = min(h4, p2)
    ag8 = j8 - g3
    ag9 = s2 + m6

    # Linear forms: s3+s4+s6+s9-s0-s5, s3+s6+s9-s0, s2+s7+s8-s0, s3+s6+s8-s0, s3+s7+s8-s0, s3+s4+s6+s8+s9+s10-s0-s5, s1+s7+s8-s0, s2+s6-s5.
    # Combine branches by max and min.
    # Used in later blocks: ah0, ah1, ah2, ah3, ah4, ah5, ah6, ah7, ah8, ah9.
    ah0 = p1 - s10
    ah1 = min(k3, e4)
    ah2 = j6 - g2
    ah3 = k6 - g8
    ah4 = j6 - f5
    ah5 = j6 - g8
    ah6 = s3 + l8
    ah7 = j7 - s9
    ah8 = k6 - f9
    ah9 = max(l6, f4)

    # Linear forms: s1+s6+s7+s8+s9-s0-s5, s2+s6+s7-s0, s2+s4+s8+s9+s10-s0, s1+s8+s9+s10-s0, s3+s4+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: ai0, ai1, ai2, ai3, ai4, ai5, ai6, ai7, ai8, ai9.
    ai0 = max(c6, m0)
    ai1 = s1 + o8
    ai2 = max(m0, h4)
    ai3 = min(c5, l1)
    ai4 = k6 - g9
    ai5 = s2 + m3
    ai6 = m8 - s7
    ai7 = min(p3, f2)
    ai8 = min(l1, p4)
    ai9 = j8 - g9

    # Linear forms: s2+s6+s7+s8+s9-s0, s3+s6+s8+s9+s10-s0, s6+s8+s9-s0, s2+s7+s9+s10-s0-s5, s3+s7+s10-s0, s2+s6+s8+s9+s10-s0, s1+s3+s6+s7+s8+s9-s0-s5, s2+s6+s7+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: aj0, aj1, aj2, aj3, aj4, aj5, aj6, aj7, aj8, aj9.
    aj0 = s2 + l0
    aj1 = s3 + l5
    aj2 = max(g7, n5)
    aj3 = j6 - i7
    aj4 = k6 - b3
    aj5 = j6 - h5
    aj6 = s2 + l5
    aj7 = s1 + o1
    aj8 = f4 + l1
    aj9 = min(s3, l1)

    # Linear forms: s1+s6+s7+s9+s10-s0, s3+s4+s7+s10-s0, s2+s4+s8+s9+s10-s0-s5, s2+s8+s9+s10-s0-s5, s2+s6+s7+s8+s10-s0-s5, s3+s4+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ak0, ak1, ak2, ak3, ak4, ak5, ak6, ak7, ak8, ak9.
    ak0 = min(f3, m0)
    ak1 = s1 + l2
    ak2 = j8 - c3
    ak3 = s2 + k9
    ak4 = max(e3, l7)
    ak5 = k6 - b5
    ak6 = j9 + f4
    ak7 = max(a0, n2)
    ak8 = max(l6, n4)
    ak9 = j8 - d3

    # Linear forms: s1+s7+s9+s10-s0, s2+s7+s9+s10-s0, s1+s6+s8+s9+s10-s0-s5, s1+s4+s7+s8+s9+s10-s0-s5, s3+s7+s9+s10-s0, s3+s7+s8+s10-s0, s2+s7+s8+s10-s0-s5, s2+s4+s7+s8+s9+s10-s0-s5, s2+s7+s10-s0.
    # Combine branches by min.
    # Used in later blocks: al0, al1, al2, al3, al4, al5, al6, al7, al8, al9.
    al0 = min(l1, i8)
    al1 = m8 - s8
    al2 = k6 - d4
    al3 = f7 + l7
    al4 = s1 + q5
    al5 = s7 + m4
    al6 = j6 - d0
    al7 = k6 - a7
    al8 = s2 + q5
    al9 = k6 - h5

    # Linear forms: s3+s4+s8+s9+s10-s0, s3+s4+s8+s9-s0, s3+s6+s7+s9+s10-s0, s1+s2+s6+s7+s9+s10-s0-s5, s3+s4+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: am0, am1, am2, am3, am4, am5, am6, am7, am8, am9.
    am0 = s3 + m3
    am1 = j8 - d6
    am2 = max(h4, q7)
    am3 = min(c7, j8)
    am4 = s3 + l2
    am5 = min(n2, h4)
    am6 = min(k7, p8)
    am7 = l1 + m0
    am8 = s3 + k1
    am9 = min(f3, j8)

    # Linear forms: s3+s6+s8+s9-s0, s3+s8+s10-s0, s3+s4+s7+s8+s10-s0-s5, s1+s6+s7+s8+s9-s0, s3+s4+s7+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: an0, an1, an2, an3, an4, an5, an6, an7, an8, an9.
    an0 = min(d3, r0)
    an1 = j6 - d6
    an2 = max(k5, g0)
    an3 = j6 - g0
    an4 = s3 + n0
    an5 = min(l6, r5)
    an6 = s1 + l0
    an7 = s3 + o0
    an8 = max(c1, m3)
    an9 = max(j9, g8)

    # Linear forms: s1+s6+s7+s9+s10-s0-s5, s3+s8+s9-s0, s2+s6+s7+s9+s10-s0, s3+s7+s9-s0, s4+s6+s7+s9-s0, s3+s6+s7+s9-s0-s5, s1+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: ao0, ao1, ao2, ao3, ao4, ao5, ao6, ao7, ao8, ao9.
    ao0 = f4 + l7
    ao1 = j6 - h2
    ao2 = min(n5, r4)
    ao3 = s2 + l2
    ao4 = min(g4, q5)
    ao5 = j6 - g4
    ao6 = r0 - s10
    ao7 = j6 - b1
    ao8 = max(g8, o0)
    ao9 = m0 - s10

    # Linear forms: s2+s6+s7+s8+s10-s0, s3+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ap0, ap1, ap2, ap3, ap4, ap5, ap6, ap7, ap8, ap9.
    ap0 = min(i3, o9)
    ap1 = min(f0, q3)
    ap2 = min(m3, r7)
    ap3 = s2 + l3
    ap4 = min(o2, t0)
    ap5 = min(m1, o2)
    ap6 = j6 - b5
    ap7 = min(n3, q8)
    ap8 = max(n5, h4)
    ap9 = max(m2, h8)

    # Linear forms: s4+s6+s7+s8-s0, s3+s4+s7+s8-s0, s3+s6+s7+s8-s0, s3+s4+s6+s7+s9+s10-s0-s5, s3+s4+s6+s7+s8+s9-s0-s5, s3+s6+s7+s8+s9-s0, s3+s4+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: aq0, aq1, aq2, aq3, aq4, aq5, aq6, aq7, aq8, aq9.
    aq0 = n7 - c6
    aq1 = j8 - c6
    aq2 = min(q2, i6)
    aq3 = max(h2, q2)
    aq4 = min(g2, n1)
    aq5 = j6 - c6
    aq6 = s3 + k8
    aq7 = s3 + o4
    aq8 = s3 + l0
    aq9 = s3 + q8

    # Linear forms: s2+s4+s6+s7+s8+s9+s10-s0-s5, s3+s4+s6+s9+s10-s0, s4+s6+s7-s0, s1+s2+s6+s7+s8+s9+s10-s0-s5, s3+s4+s6-s0, s3+s6+s7+s8+s10-s0, s1+s6+s7+s8+s9+s10-s0, s1+s4+s6+s7+s8+s9+s10-s0-s5.
    # Combine branches by min.
    # Used in later blocks: ar0, ar1, ar2, ar3, ar4, ar5, ar6, ar7, ar8, ar9.
    ar0 = s2 + n7
    ar1 = s3 + p8
    ar2 = k8 - c6
    ar3 = s1 + k6
    ar4 = p1 - c6
    ar5 = s3 + l3
    ar6 = s1 + n8
    ar7 = min(m3, n1)
    ar8 = min(b4, t5)
    ar9 = s1 + n7

    # Linear forms: s1+s3+s6+s7+s9+s10-s0-s5, s2+s4+s6+s7+s9+s10-s0-s5, s1+s4+s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: at0, at1, at2, at3, at4, at5, at6, at7, at8, at9.
    at0 = min(k0, i7)
    at1 = max(c5, m8)
    at2 = max(m2, t6)
    at3 = s1 + r7
    at4 = s2 + k8
    at5 = s1 + o4
    at6 = max(b5, r4)
    at7 = max(o8, u0)
    at8 = min(b8, p2)
    at9 = max(d4, q2)

    # Linear forms: s2+s3+s4+s7+s10-s0-s5, s1+s2+s6-s0-s5, s2+s4+s7+s8-s0-s5, s1+s3+s6+s8+s9-s0-s5, s2+s3+s9+s10-s0-s5, s1+s3+s6+s10-s0-s5, s2+s3+s10-s0, s1+s3+s4+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: au0, au1, au2, au3, au4, au5, au6, au7, au8, au9.
    au0 = min(u1, e2)
    au1 = s2 + u2
    au2 = u3 - c5
    au3 = u4 - s9
    au4 = s1 + u5
    au5 = a2 + u7
    au6 = u1 - b7
    au7 = a2 + u8
    au8 = u9 - a0
    au9 = max(f3, v0)

    # Linear forms: s2+s3+s4+s10-s0-s5, s2+s3+s6+s7+s10-s0-s5, s1+s3+s7+s10-s0-s5, s1+s4+s7+s10-s0, s1+s8+s9+s10-s0-s5, s2+s3+s4+s9-s0-s5, s1+s2+s8-s0-s5, s1+s7+s9+s10-s0-s5.
    # Combine branches by max.
    # Used in later blocks: av0, av1, av2, av3, av4, av5, av6, av7, av8, av9.
    av0 = v2 - a0
    av1 = s2 + v3
    av2 = v4 - a0
    av3 = s1 + v5
    av4 = v6 - s4
    av5 = v2 - b1
    av6 = max(v8, v9)
    av7 = u3 - c4
    av8 = max(d0, w0)
    av9 = w1 - b2

    # Linear forms: s2+s3+s4+s8-s0-s5, s2+s4+s6+s10-s0-s5, s1+s6+s7+s8-s0-s5, s1+s2-s0.
    # Combine branches by max and min.
    # Used in later blocks: aw0, aw1, aw2, aw3, aw4, aw5, aw6, aw7, aw8, aw9.
    aw0 = max(w2, w3)
    aw1 = v2 - a4
    aw2 = w9 - a0
    aw3 = x0 - a4
    aw4 = min(v5, x1)
    aw5 = max(d5, x2)
    aw6 = max(x3, x4)
    aw7 = max(x5, x6)
    aw8 = u3 - f0
    aw9 = min(g3, y1)

    # Linear forms: s1+s6+s7+s9-s0-s5, s1+s4+s8+s10-s0-s5, s1+s4+s6+s10-s0, s2+s3+s7+s10-s0-s5, s2+s4+s6+s7+s9-s0-s5, s1+s3+s7+s8+s10-s0-s5, s1+s2+s9-s0-s5, s1+s4+s7+s8-s0-s5, s1+s3+s9+s10-s0-s5.
    # Combine branches by max.
    # Used in later blocks: ax0, ax1, ax2, ax3, ax4, ax5, ax6, ax7, ax8, ax9.
    ax0 = w1 - b0
    ax1 = v6 - s9
    ax2 = s1 + y3
    ax3 = y4 - a0
    ax4 = max(g4, x8)
    ax5 = s2 + y5
    ax6 = s1 + y6
    ax7 = u3 - d1
    ax8 = y7 - s9
    ax9 = a2 + w6

    # Linear forms: s2+s3+s7+s8+s10-s0-s5, s1+s3+s7-s0-s5, s2+s3+s8+s9-s0-s5, s2+s4+s7+s10-s0, s1+s3+s7+s9+s10-s0-s5, s2+s4+s8+s10-s0, s2+s3+s7+s8+s9-s0-s5, s1+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ay0, ay1, ay2, ay3, ay4, ay5, ay6, ay7, ay8, ay9.
    ay0 = s2 + y6
    ay1 = v4 - c5
    ay2 = v2 - b0
    ay3 = s2 + v5
    ay4 = s1 + w2
    ay5 = s2 + y8
    ay6 = min(s8, y9)
    ay7 = max(f5, z0)
    ay8 = s2 + z1
    ay9 = w7 - s9

    # Linear forms: s1+s2+s6+s10-s0-s5, s1+s3+s10-s0, s1+s3+s6+s9+s10-s0-s5, s1+s6+s8+s9-s0-s5, s1+s4+s6+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: az0, az1, az2, az3, az4, az5, az6, az7, az8, az9.
    az0 = min(y4, z2)
    az1 = u3 - a0
    az2 = a2 + z3
    az3 = s1 + z4
    az4 = min(y4, k2)
    az5 = x0 - a8
    az6 = max(v0, m7)
    az7 = max(z9, v7)
    az8 = min(g1, x2)
    az9 = w1 - a8

    # Linear forms: s1+s3+s6+s7-s0-s5, s2+s3+s8-s0, s1+s4+s8+s9-s0-s5, s1+s3+s6-s0-s5, s1+s3-s0, s1+s3+s4-s0-s5, s1+s4+s6+s8+s10-s0-s5, s1+s4+s8+s10-s0, s1+s3+s8+s9-s0-s5.
    # Combine branches by max.
    # Used in later blocks: ba0, ba1, ba2, ba3, ba4, ba5, ba6, ba7, ba8, ba9.
    ba0 = u1 - c5
    ba1 = y4 - f5
    ba2 = v6 - s10
    ba3 = u1 - d2
    ba4 = u1 - f8
    ba5 = u9 - c5
    ba6 = s1 + aa3
    ba7 = s1 + y8
    ba8 = max(s8, aa4)
    ba9 = u1 - c9

    # Linear forms: s2+s3+s4+s9-s0, s2+s3+s8+s9+s10-s0, s1+s3+s7+s9-s0-s5, s2+s3+s9-s0, s2+s3+s6+s10-s0-s5, s1+s4+s6+s8-s0-s5.
    # Combine branches by max.
    # Used in later blocks: bb0, bb1, bb2, bb3, bb4, bb5, bb6, bb7, bb8, bb9.
    bb0 = s2 + x6
    bb1 = s2 + aa6
    bb2 = u1 - d1
    bb3 = a2 + aa7
    bb4 = max(c7, aa0)
    bb5 = max(s7, aa8)
    bb6 = ab0 - a0
    bb7 = ab2 - a4
    bb8 = max(k4, z9)
    bb9 = max(x9, h2)

    # Linear forms: s2+s3+s6+s7+s8-s0-s5, s2+s3+s7+s9-s0-s5, s1+s4+s7+s9-s0-s5, s1+s4+s6+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bc0, bc1, bc2, bc3, bc4, bc5, bc6, bc7, bc8, bc9.
    bc0 = s2 + ab3
    bc1 = y4 - b1
    bc2 = min(ab5, ab6)
    bc3 = min(h4, ab7)
    bc4 = max(l7, w3)
    bc5 = min(e3, ab6)
    bc6 = w1 - a1
    bc7 = w1 - b4
    bc8 = max(c5, ac0)
    bc9 = max(j9, ac1)

    # Linear forms: s1+s2+s10-s0-s5, s1+s4+s7+s10-s0-s5, s2+s3+s6+s9-s0-s5, s1+s3+s4+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bd0, bd1, bd2, bd3, bd4, bd5, bd6, bd7, bd8, bd9.
    bd0 = max(f7, ab5)
    bd1 = max(c2, ac2)
    bd2 = min(e4, ac4)
    bd3 = ac5 - b7
    bd4 = w1 - a7
    bd5 = ad0 - a5
    bd6 = max(aa7, ac6)
    bd7 = min(s9, y9)
    bd8 = max(e5, aa7)
    bd9 = u9 - b1

    # Linear forms: s1+s2+s4+s9+s10-s0-s5, s1+s3+s6+s9-s0-s5, s2+s3+s6+s9+s10-s0-s5, s1+s2+s6+s9-s0-s5, s2+s3+s7+s9+s10-s0-s5, s1+s3+s8+s10-s0-s5, s2+s4+s8-s0, s2+s3+s6+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: be0, be1, be2, be3, be4, be5, be6, be7, be8, be9.
    be0 = s1 + u7
    be1 = ad3 - b1
    be2 = s2 + z4
    be3 = min(b1, ad4)
    be4 = u3 - b1
    be5 = s2 + w2
    be6 = u9 - a6
    be7 = max(f1, u8)
    be8 = u4 - d3
    be9 = ad0 - a0

    # Linear forms: s1+s4+s8+s9-s0, s2+s3+s6+s8+s10-s0-s5, s1+s2+s7+s9-s0-s5, s1+s8-s5, s2+s4+s7-s0, s2+s4+s7+s10-s0-s5, s2+s4+s6+s8-s0-s5, s2+s4+s6+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bf0, bf1, bf2, bf3, bf4, bf5, bf6, bf7, bf8, bf9.
    bf0 = s1 + ac8
    bf1 = max(ab5, u2)
    bf2 = s2 + ad9
    bf3 = ac5 - b1
    bf4 = v6 - e3
    bf5 = u4 - c3
    bf6 = ad1 - s9
    bf7 = w9 - a4
    bf8 = ae2 - a0
    bf9 = min(h5, ae3)

    # Linear forms: s1+s3+s7+s8-s0-s5, s1+s4+s6+s7-s0-s5, s1+s3+s8+s9+s10-s0-s5, s2+s4+s6+s9-s0-s5, s2+s4+s8+s10-s0-s5, s3+s4+s6+s7-s0-s5, s1+s4+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bg0, bg1, bg2, bg3, bg4, bg5, bg6, bg7, bg8, bg9.
    bg0 = max(aa8, ae5)
    bg1 = u1 - c4
    bg2 = w1 - a4
    bg3 = u1 - b5
    bg4 = min(ae8, z8)
    bg5 = w9 - b1
    bg6 = w9 - a7
    bg7 = af1 - c5
    bg8 = min(w6, ad6)
    bg9 = s1 + af2

    # Linear forms: s1+s3+s6+s8-s0-s5, s1+s3+s7+s8+s9-s0-s5, s2+s3+s8+s10-s0-s5, s1+s3+s6+s8+s10-s0-s5, s2+s4+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bh0, bh1, bh2, bh3, bh4, bh5, bh6, bh7, bh8, bh9.
    bh0 = ad3 - a4
    bh1 = min(v4, ae9)
    bh2 = s1 + z1
    bh3 = v2 - a6
    bh4 = s1 + ad9
    bh5 = max(a4, w8)
    bh6 = min(k8, af4)
    bh7 = min(l7, x1)
    bh8 = u4 - s8
    bh9 = min(v7, aa6)

    # Linear forms: s2+s4+s8+s9-s0, s2+s4+s6-s0, s1+s2+s9+s10-s0-s5, s1+s4+s6+s8+s9-s0-s5, s2+s4+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bi0, bi1, bi2, bi3, bi4, bi5, bi6, bi7, bi8, bi9.
    bi0 = min(ab5, ag0)
    bi1 = s2 + ac8
    bi2 = w9 - g9
    bi3 = u3 - b3
    bi4 = max(l6, v3)
    bi5 = s1 + ae0
    bi6 = max(g3, ae8)
    bi7 = u4 - s7
    bi8 = max(j9, ag3)
    bi9 = max(s4, v3)

    # Linear forms: s1+s4+s6+s8-s0, s2+s3+s6+s8+s9-s0-s5, s2+s4+s6+s8+s10-s0-s5, s1+s3+s4-s0, s1+s2+s6+s8-s0-s5, s1+s3+s9-s0.
    # Combine branches by max.
    # Used in later blocks: bj0, bj1, bj2, bj3, bj4, bj5, bj6, bj7, bj8, bj9.
    bj0 = max(w6, ag4)
    bj1 = s1 + ag6
    bj2 = s2 + u5
    bj3 = max(l6, af2)
    bj4 = s2 + aa3
    bj5 = u9 - g9
    bj6 = max(g9, ag8)
    bj7 = u3 - a4
    bj8 = a2 + u6
    bj9 = max(k4, v7)

    # Linear forms: s3+s4+s6+s8-s0-s5, s2+s4+s6+s7+s10-s0-s5, s2+s3+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bk0, bk1, bk2, bk3, bk4, bk5, bk6, bk7, bk8, bk9.
    bk0 = max(ah3, ah0)
    bk1 = ah6 - a4
    bk2 = min(ag2, ah8)
    bk3 = s2 + af2
    bk4 = min(k4, v0)
    bk5 = min(d6, ai0)
    bk6 = max(z3, ai1)
    bk7 = max(b1, ac9)
    bk8 = max(aa7, ab3)
    bk9 = y4 - a4

    # Linear forms: s2+s3+s6+s8-s0-s5, s3+s4+s6+s8+s10-s0-s5, s3+s4+s6+s7+s10-s0-s5, s2+s4+s6+s7+s8-s0-s5, s2+s4+s7+s9-s0, s2+s3+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: bl0, bl1, bl2, bl3, bl4, bl5, bl6, bl7, bl8, bl9.
    bl0 = max(y6, ab8)
    bl1 = ad0 - b4
    bl2 = s3 + aa3
    bl3 = s3 + af2
    bl4 = max(ag4, ae3)
    bl5 = s2 + af6
    bl6 = min(ac4, i6)
    bl7 = max(a4, x5)
    bl8 = s2 + w4
    bl9 = y4 - g9

    # Linear forms: s1+s3+s8-s0-s5, s3+s4+s6+s9-s0, s2+s4+s6+s10-s0, s2+s3+s4+s7-s0, s2+s3+s4+s6+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bm0, bm1, bm2, bm3, bm4, bm5, bm6, bm7, bm8, bm9.
    bm0 = min(f0, ad5)
    bm1 = max(d0, aa6)
    bm2 = min(a3, ai8)
    bm3 = u9 - c0
    bm4 = s4 + ah2
    bm5 = min(u7, n8)
    bm6 = s2 + y3
    bm7 = s2 + ai9
    bm8 = ad2 + ai4
    bm9 = min(i5, aj0)

    # Linear forms: s1+s7-s5, s1+s6+s8+s9-s0, s2+s4+s7+s8-s0, s1+s2+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bn0, bn1, bn2, bn3, bn4, bn5, bn6, bn7, bn8, bn9.
    bn0 = max(a8, ag9)
    bn1 = u1 - aj1
    bn2 = min(z6, aj2)
    bn3 = min(j9, af8)
    bn4 = max(k1, af2)
    bn5 = s1 + aj3
    bn6 = max(ai6, p6)
    bn7 = s2 + w8
    bn8 = min(a1, w7)
    bn9 = ac5 - a0

    # Linear forms: s2+s3+s7+s10-s0, s2+s4+s6+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bo0, bo1, bo2, bo3, bo4, bo5, bo6, bo7, bo8, bo9.
    bo0 = max(aa0, ad2)
    bo1 = max(aj4, p7)
    bo2 = s2 + aj5
    bo3 = min(g1, z5)
    bo4 = min(k4, v6)
    bo5 = max(s4, x5)
    bo6 = min(a1, z6)
    bo7 = min(j9, z0)
    bo8 = min(a5, aj7)
    bo9 = s2 + ae0

    # Linear forms: s1+s2+s7+s8-s0-s5, s1+s6+s7+s9-s0, s3+s4+s6+s10-s0, s2+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: bp0, bp1, bp2, bp3, bp4, bp5, bp6, bp7, bp8, bp9.
    bp0 = min(ad6, aj9)
    bp1 = max(x5, q2)
    bp2 = min(s3, ai5)
    bp3 = ac5 - a4
    bp4 = min(af7, ab3)
    bp5 = s1 + ag3
    bp6 = max(z3, h2)
    bp7 = s3 + y3
    bp8 = max(f1, v1)
    bp9 = s4 + x7

    # Linear forms: s1+s2+s8+s9+s10-s0-s5, s1+s2+s8+s9-s0-s5, s1+s2+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bq0, bq1, bq2, bq3, bq4, bq5, bq6, bq7, bq8, bq9.
    bq0 = min(f3, ah6)
    bq1 = max(z3, o9)
    bq2 = max(f3, ac0)
    bq3 = min(b0, ab8)
    bq4 = s1 + ak5
    bq5 = u3 - a1
    bq6 = max(y8, ab5)
    bq7 = u3 - a7
    bq8 = max(l0, ak6)
    bq9 = min(k4, ab1)

    # Linear forms: s2+s6+s7+s9-s0, s1+s2+s10-s0, s3+s4+s6+s8+s9-s0-s5, s1+s4+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: br0, br1, br2, br3, br4, br5, br6, br7, br8, br9.
    br0 = max(aj3, ak8)
    br1 = max(p1, ah3)
    br2 = max(x3, ak9)
    br3 = max(k7, aj9)
    br4 = s2 + ag3
    br5 = u3 - h5
    br6 = max(k4, w6)
    br7 = s3 + ae0
    br8 = min(u3, d4)
    br9 = w1 - g8

    # Linear forms: s1+s2+s7+s9+s10-s0-s5, s1+s2+s9-s0, s3+s6+s7+s9-s0, s1+s2+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bt0, bt1, bt2, bt3, bt4, bt5, bt6, bt7, bt8, bt9.
    bt0 = min(af7, x6)
    bt1 = min(ai9, x1)
    bt2 = max(ag8, af0)
    bt3 = max(f3, al3)
    bt4 = s1 + aj4
    bt5 = min(l1, al8)
    bt6 = max(l6, aj5)
    bt7 = u3 - g4
    bt8 = s3 + ag3
    bt9 = s1 + x3

    # Linear forms: s3+s4+s6+s8-s0, s3+s4+s6+s7+s8-s0-s5, s3+s4+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bu0, bu1, bu2, bu3, bu4, bu5, bu6, bu7, bu8, bu9.
    bu0 = s3 + ag6
    bu1 = max(c6, ak2)
    bu2 = min(f3, aj1)
    bu3 = max(ai9, y0)
    bu4 = max(l0, aj8)
    bu5 = s3 + af6
    bu6 = s3 + y5
    bu7 = min(g4, am5)
    bu8 = max(aj9, am6)
    bu9 = max(x2, o7)

    # Linear forms: s3+s4+s7+s9-s0, s1+s2+s6+s8+s10-s0-s5, s1+s2+s9+s10-s0, s2+s3+s6-s0, s1+s2+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: bv0, bv1, bv2, bv3, bv4, bv5, bv6, bv7, bv8, bv9.
    bv0 = s3 + w4
    bv1 = max(a1, ab1)
    bv2 = s1 + ag1
    bv3 = max(d7, am8)
    bv4 = s1 + ag0
    bv5 = ad0 - g3
    bv6 = max(g8, am8)
    bv7 = max(ag4, r4)
    bv8 = min(d5, aj3)
    bv9 = s1 + w5

    # Linear forms: s1+s3+s6+s7+s10-s0-s5, s1+s3+s8+s10-s0, s1+s2+s6+s9+s10-s0-s5, s1+s2+s6+s7+s10-s0-s5, s2+s3+s4-s0, s1+s3+s8-s0, s1+s4+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: bw0, bw1, bw2, bw3, bw4, bw5, bw6, bw7, bw8, bw9.
    bw0 = s1 + v3
    bw1 = min(k3, ae5)
    bw2 = s1 + an3
    bw3 = s1 + ab6
    bw4 = s1 + af8
    bw5 = max(aa6, af3)
    bw6 = v2 - g9
    bw7 = min(b8, ai0)
    bw8 = u1 - h9
    bw9 = u9 - f2

    # Linear forms: s2+s3+s4+s9+s10-s0-s5, s2+s3+s4+s7+s9-s0-s5, s2+s3+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: bx0, bx1, bx2, bx3, bx4, bx5, bx6, bx7, bx8, bx9.
    bx0 = s2 + ac1
    bx1 = s2 + ae3
    bx2 = s2 + ao1
    bx3 = min(k4, ao3)
    bx4 = min(f6, ac3)
    bx5 = max(l1, ae0)
    bx6 = min(w6, v0)
    bx7 = max(aa0, af8)
    bx8 = max(v7, al7)
    bx9 = min(o6, an4)

    # Linear forms: s1+s6+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: by0, by1, by2, by3, by4, by5, by6, by7, by8, by9.
    by0 = max(f5, ab4)
    by1 = max(l0, ab5)
    by2 = min(i3, v8)
    by3 = s7 + aa8
    by4 = min(aa5, ap0)
    by5 = min(k4, ao0)
    by6 = max(u8, h7)
    by7 = min(z2, am5)
    by8 = max(a1, v4)
    by9 = max(b3, ao3)

    # Combine branches by max and min.
    # Used in later blocks: bz0, bz1, bz2, bz3, bz4, bz5, bz6, bz7, bz8, bz9.
    bz0 = min(aa6, r7)
    bz1 = max(v0, x9)
    bz2 = max(a8, al1)
    bz3 = max(g2, y1)
    bz4 = max(i6, al1)
    bz5 = min(af4, n7)
    bz6 = min(n3, w3)
    bz7 = max(h7, ak5)
    bz8 = min(ab5, ak5)
    bz9 = max(aj3, ap6)

    # Linear forms: s1+s4+s6+s7+s9-s0-s5, s2+s3+s8+s10-s0, s1+s4+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: ca0, ca1, ca2, ca3, ca4, ca5, ca6, ca7, ca8, ca9.
    ca0 = min(ag3, u5)
    ca1 = min(o1, aa7)
    ca2 = min(q7, ak3)
    ca3 = max(k5, ai4)
    ca4 = s1 + y5
    ca5 = max(g8, ah7)
    ca6 = max(l1, ap7)
    ca7 = s2 + an3
    ca8 = s1 + w4
    ca9 = max(g5, ae7)

    # Linear forms: s1+s2+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cb0, cb1, cb2, cb3, cb4, cb5, cb6, cb7, cb8, cb9.
    cb0 = max(z3, e2)
    cb1 = min(m4, aj4)
    cb2 = min(ag3, y0)
    cb3 = max(b3, am8)
    cb4 = min(ap0, aq3)
    cb5 = max(g0, ai1)
    cb6 = min(l1, al4)
    cb7 = min(h1, aj6)
    cb8 = max(a0, aa9)
    cb9 = s1 + z9

    # Linear forms: s2+s3+s4+s6+s9-s0-s5, s1+s2+s7+s8+s10-s0-s5, s1+s2+s8-s0, s2+s3+s6+s7+s9-s0-s5, s1+s3+s4+s9-s0, s1+s3+s4+s6+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cc0, cc1, cc2, cc3, cc4, cc5, cc6, cc7, cc8, cc9.
    cc0 = s2 + ah0
    cc1 = s1 + al7
    cc2 = u3 - g8
    cc3 = min(g0, al4)
    cc4 = max(a7, ac0)
    cc5 = s2 + ao7
    cc6 = s1 + x6
    cc7 = s1 + ah0
    cc8 = max(j9, ag2)
    cc9 = max(af7, u2)

    # Linear forms: s1+s2+s6+s7-s0-s5, s1+s3+s7-s0, s1+s2+s7-s0, s1+s2+s7-s0-s5, s1+s2+s8+s9-s0, s1+s2+s7+s10-s0, s1+s2+s7+s9-s0, s1+s2+s8+s9+s10-s0, s1+s2+s6+s8+s9-s0-s5.
    # Combine branches by max.
    # Used in later blocks: cd0, cd1, cd2, cd3, cd4, cd5, cd6, cd7, cd8, cd9.
    cd0 = max(ab5, an3)
    cd1 = am7 - a4
    cd2 = u1 - f0
    cd3 = ac5 - g9
    cd4 = ac5 - c5
    cd5 = s1 + x9
    cd6 = s1 + al9
    cd7 = s1 + x8
    cd8 = s1 + af4
    cd9 = s1 + y0

    # Linear forms: s1+s2+s4+s8+s10-s0-s5, s1+s2+s4+s8+s9-s0-s5, s1+s2+s4+s7+s10-s0-s5, s3+s4+s6+s7+s9-s0, s1+s4+s6+s9-s0, s1+s4+s7+s8-s0, s2+s3+s6+s7-s0, s1+s2+s6+s7+s8-s0-s5, s1+s2+s6+s7+s8+s9-s0-s5.
    # Combine branches by max.
    # Used in later blocks: ce0, ce1, ce2, ce3, ce4, ce5, ce6, ce7, ce8, ce9.
    ce0 = j9 + z3
    ce1 = j9 + u6
    ce2 = z3 + ab5
    ce3 = s3 + ao6
    ce4 = s4 + y1
    ce5 = max(u8, ae2)
    ce6 = s1 + w8
    ce7 = s2 + ab9
    ce8 = s1 + x5
    ce9 = s1 + af0

    # Linear forms: s3+s4+s6+s7-s0, s1+s6+s7+s8-s0, s2+s3+s4+s6+s8-s0-s5, s2+s3+s4+s8-s0, s2+s3+s4+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cf0, cf1, cf2, cf3, cf4, cf5, cf6, cf7, cf8, cf9.
    cf0 = min(ac5, ar1)
    cf1 = s3 + ar2
    cf2 = min(b9, ar3)
    cf3 = max(a1, v6)
    cf4 = min(y2, q3)
    cf5 = s1 + w3
    cf6 = j9 + ar4
    cf7 = s2 + x4
    cf8 = min(ad7, ai2)
    cf9 = s2 + ac2

    # Linear forms: s3+s4+s6+s8+s9-s0, s1+s4+s6+s7-s0, s1+s3+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: cg0, cg1, cg2, cg3, cg4, cg5, cg6, cg7, cg8, cg9.
    cg0 = s3 + ab4
    cg1 = s1 + ar2
    cg2 = max(f5, ag4)
    cg3 = min(ag9, t4)
    cg4 = min(w6, ar4)
    cg5 = max(ac9, h4)
    cg6 = min(u8, k0)
    cg7 = s1 + ao1
    cg8 = max(ab5, ar2)
    cg9 = max(u4, a7)

    # Linear forms: s2+s4+s6+s7-s0, s1+s3+s4+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ch0, ch1, ch2, ch3, ch4, ch5, ch6, ch7, ch8, ch9.
    ch0 = s2 + ar2
    ch1 = max(z0, i1)
    ch2 = max(al3, ap1)
    ch3 = max(a5, ad1)
    ch4 = max(ad4, ab8)
    ch5 = min(l1, w9)
    ch6 = max(a6, ao0)
    ch7 = s1 + ac1
    ch8 = max(y7, i6)
    ch9 = max(j9, ao1)

    # Linear forms: s1+s6-s5, s1+s3+s8+s9+s10-s0, s1+s3+s4+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ci0, ci1, ci2, ci3, ci4, ci5, ci6, ci7, ci8, ci9.
    ci0 = u1 - l4
    ci1 = max(i6, al2)
    ci2 = max(v6, t5)
    ci3 = max(g0, af0)
    ci4 = max(u8, n5)
    ci5 = min(ac2, q9)
    ci6 = min(g0, ai6)
    ci7 = min(c8, z3)
    ci8 = s1 + aa6
    ci9 = u9 - a4

    # Linear forms: s1+s3+s6+s7+s8-s0-s5, s1+s4+s6+s7+s8-s0-s5, s1+s4+s6-s0, s2+s3+s4+s8+s9-s0-s5, s2+s4+s6+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: cj0, cj1, cj2, cj3, cj4, cj5, cj6, cj7, cj8, cj9.
    cj0 = min(ad5, d8)
    cj1 = s1 + ab3
    cj2 = min(i5, at5)
    cj3 = s1 + af6
    cj4 = max(y5, l7)
    cj5 = min(m4, ab6)
    cj6 = w1 - f5
    cj7 = s2 + ae4
    cj8 = min(v2, ak1)
    cj9 = s2 + ag6

    # Linear forms: s1+s3+s6+s7+s9-s0-s5, s1+s3+s4+s8+s9-s0-s5, s1+s3+s4+s7+s10-s0-s5, s1+s3+s4+s7+s9-s0-s5, s1+s2+s6-s0, s1+s2+s6+s9-s0, s2+s3+s7+s8-s0, s2+s3+s6+s8-s0, s2+s3+s6+s9-s0.
    # Combine branches by min.
    # Used in later blocks: ck0, ck1, ck2, ck3, ck4, ck5, ck6, ck7, ck8, ck9.
    ck0 = s1 + ao7
    ck1 = s1 + ae4
    ck2 = s1 + u2
    ck3 = s1 + ae3
    ck4 = min(u9, ao3)
    ck5 = u3 - g9
    ck6 = s1 + x7
    ck7 = s2 + ah5
    ck8 = s2 + ah4
    ck9 = s2 + ah2

    # Linear forms: s1+s3+s6-s0, s1+s3+s6+s9-s0, s2+s3+s4+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cl0, cl1, cl2, cl3, cl4, cl5, cl6, cl7, cl8, cl9.
    cl0 = u1 - i3
    cl1 = s1 + ah2
    cl2 = max(z9, ar4)
    cl3 = au1 - s10
    cl4 = max(e5, au2)
    cl5 = min(a7, au4)
    cl6 = min(k4, au7)
    cl7 = min(k4, au8)
    cl8 = max(f2, au9)
    cl9 = min(e9, av0)

    # Linear forms: s1+s2+s4+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cm0, cm1, cm2, cm3, cm4, cm5, cm6, cm7, cm8, cm9.
    cm0 = max(a1, av2)
    cm1 = max(au5, av3)
    cm2 = max(f3, av4)
    cm3 = max(av5, v7)
    cm4 = s4 + av7
    cm5 = max(av9, aw0)
    cm6 = max(l2, aw1)
    cm7 = max(l7, aw2)
    cm8 = min(g1, aw3)
    cm9 = max(l7, aw4)

    # Combine branches by max and min.
    # Used in later blocks: cn0, cn1, cn2, cn3, cn4, cn5, cn6, cn7, cn8, cn9.
    cn0 = min(aw6, aw7)
    cn1 = max(av9, x9)
    cn2 = max(aw8, y0)
    cn3 = min(av9, x3)
    cn4 = min(s4, aw8)
    cn5 = max(k4, av4)
    cn6 = min(w6, ax0)
    cn7 = min(ax1, aw3)
    cn8 = max(u8, av4)
    cn9 = max(s10, av0)

    # Linear forms: s1+s3+s4+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: co0, co1, co2, co3, co4, co5, co6, co7, co8, co9.
    co0 = min(au7, ax2)
    co1 = max(s10, ax3)
    co2 = max(c8, au7)
    co3 = max(ax7, ax8)
    co4 = max(s10, ax9)
    co5 = s4 + ay1
    co6 = max(d4, ay2)
    co7 = min(w9, ay3)
    co8 = min(ay5, ay6)
    co9 = max(f3, ay9)

    # Combine branches by max and min.
    # Used in later blocks: cp0, cp1, cp2, cp3, cp4, cp5, cp6, cp7, cp8, cp9.
    cp0 = min(g5, az1)
    cp1 = min(k4, az2)
    cp2 = max(av0, z5)
    cp3 = min(k4, au6)
    cp4 = max(a8, az5)
    cp5 = min(az6, z7)
    cp6 = min(ax3, e2)
    cp7 = max(av0, az7)
    cp8 = min(f1, az8)
    cp9 = max(ba2, av2)

    # Linear forms: s1+s2+s3+s6-s0-s5, s1+s2+s3-s0, s1+s2+s3+s4-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cq0, cq1, cq2, cq3, cq4, cq5, cq6, cq7, cq8, cq9.
    cq0 = max(au6, u8)
    cq1 = s2 + ba3
    cq2 = s2 + ba4
    cq3 = s2 + ba5
    cq4 = max(aw8, n2)
    cq5 = min(ba8, aa5)
    cq6 = max(x0, bb0)
    cq7 = min(c2, bb1)
    cq8 = min(bb4, bb5)
    cq9 = min(h1, bb8)

    # Combine branches by max and min.
    # Used in later blocks: cr0, cr1, cr2, cr3, cr4, cr5, cr6, cr7, cr8, cr9.
    cr0 = min(au7, bc0)
    cr1 = max(bc1, n6)
    cr2 = max(ax3, ab4)
    cr3 = max(d7, av0)
    cr4 = max(bc2, bc3)
    cr5 = max(g8, ax3)
    cr6 = max(bc4, bc5)
    cr7 = min(av2, z3)
    cr8 = min(bc6, bc1)
    cr9 = min(ay4, bc8)

    # Combine branches by max and min.
    # Used in later blocks: ct0, ct1, ct2, ct3, ct4, ct5, ct6, ct7, ct8, ct9.
    ct0 = max(av4, bc9)
    ct1 = min(bb8, aa4)
    ct2 = max(bd3, ac6)
    ct3 = min(az3, aa9)
    ct4 = min(au8, g9)
    ct5 = max(ba4, ac8)
    ct6 = min(aw8, ac9)
    ct7 = max(bb6, o0)
    ct8 = max(bd5, aa2)
    ct9 = max(az0, ad1)

    # Linear forms: s1+s2+s4-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cu0, cu1, cu2, cu3, cu4, cu5, cu6, cu7, cu8, cu9.
    cu0 = min(ax8, z0)
    cu1 = max(f3, az9)
    cu2 = min(bd8, bd9)
    cu3 = be0 - a4
    cu4 = min(j9, ax8)
    cu5 = max(bd5, be3)
    cu6 = max(a0, bb6)
    cu7 = min(a0, be4)
    cu8 = max(z3, be5)
    cu9 = max(w6, bb6)

    # Combine branches by max and min.
    # Used in later blocks: cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, cv8, cv9.
    cv0 = max(b0, be6)
    cv1 = max(ad6, bc1)
    cv2 = max(s4, be8)
    cv3 = max(bc6, be9)
    cv4 = max(ay2, az9)
    cv5 = max(ax7, bd1)
    cv6 = max(c1, ba1)
    cv7 = max(av9, ad8)
    cv8 = min(g0, bf1)
    cv9 = max(ax0, au0)

    # Combine branches by max and min.
    # Used in later blocks: cw0, cw1, cw2, cw3, cw4, cw5, cw6, cw7, cw8, cw9.
    cw0 = min(f0, be5)
    cw1 = max(k4, bb4)
    cw2 = max(s8, ax9)
    cw3 = max(f1, av7)
    cw4 = max(bf7, h9)
    cw5 = max(bd3, bf8)
    cw6 = max(bb9, ae4)
    cw7 = max(bc7, au5)
    cw8 = min(av0, ay4)
    cw9 = min(bb8, o5)

    # Combine branches by max and min.
    # Used in later blocks: cx0, cx1, cx2, cx3, cx4, cx5, cx6, cx7, cx8, cx9.
    cx0 = min(o5, bg2)
    cx1 = max(s10, bg3)
    cx2 = max(c8, bg4)
    cx3 = max(s3, bg5)
    cx4 = max(a4, aw2)
    cx5 = max(bd5, o7)
    cx6 = max(e5, bg6)
    cx7 = max(av4, bb6)
    cx8 = max(az2, z8)
    cx9 = max(x9, bg7)

    # Combine branches by max and min.
    # Used in later blocks: cy0, cy1, cy2, cy3, cy4, cy5, cy6, cy7, cy8, cy9.
    cy0 = max(av4, aa7)
    cy1 = min(w7, bd4)
    cy2 = max(s3, az5)
    cy3 = max(a4, ax3)
    cy4 = min(a8, bg9)
    cy5 = max(c6, bh2)
    cy6 = max(c3, be5)
    cy7 = min(bh3, af5)
    cy8 = min(aw1, bh4)
    cy9 = min(bb3, n9)

    # Combine branches by max and min.
    # Used in later blocks: cz0, cz1, cz2, cz3, cz4, cz5, cz6, cz7, cz8, cz9.
    cz0 = max(ax9, au3)
    cz1 = max(u8, ax9)
    cz2 = min(bf4, af7)
    cz3 = max(n2, au2)
    cz4 = min(w6, az8)
    cz5 = max(af8, bh7)
    cz6 = min(ax0, bh8)
    cz7 = max(i2, bh9)
    cz8 = max(x1, bf5)
    cz9 = min(aa3, bf4)

    # Linear forms: s1+s2+s3+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: da0, da1, da2, da3, da4, da5, da6, da7, da8, da9.
    da0 = max(j9, av9)
    da1 = min(aw8, bi2)
    da2 = min(au7, bi4)
    da3 = s3 + bd3
    da4 = min(bi5, bi6)
    da5 = min(o4, bi7)
    da6 = min(bi8, ab5)
    da7 = min(g1, ay9)
    da8 = min(bd4, bi9)
    da9 = min(au9, i3)

    # Combine branches by max and min.
    # Used in later blocks: db0, db1, db2, db3, db4, db5, db6, db7, db8, db9.
    db0 = min(ba2, ag5)
    db1 = max(ae8, bi7)
    db2 = min(d5, bj2)
    db3 = max(u8, be6)
    db4 = min(ax6, be2)
    db5 = min(bb8, ah1)
    db6 = min(i5, bj7)
    db7 = min(l1, bj8)
    db8 = max(ah2, au3)
    db9 = max(bh8, ah4)

    # Combine branches by max and min.
    # Used in later blocks: dc0, dc1, dc2, dc3, dc4, dc5, dc6, dc7, dc8, dc9.
    dc0 = max(bg5, ah5)
    dc1 = max(x8, bk1)
    dc2 = min(ah7, bk1)
    dc3 = min(bf1, bg7)
    dc4 = max(l1, ay9)
    dc5 = min(z3, bk3)
    dc6 = min(ad0, bb3)
    dc7 = max(c8, ax9)
    dc8 = max(ad4, bk4)
    dc9 = max(u8, bd5)

    # Combine branches by max and min.
    # Used in later blocks: dd0, dd1, dd2, dd3, dd4, dd5, dd6, dd7, dd8, dd9.
    dd0 = max(bk5, bk6)
    dd1 = max(aa7, bb2)
    dd2 = min(ai2, bk7)
    dd3 = max(j7, be7)
    dd4 = max(u8, bk9)
    dd5 = max(x8, bl2)
    dd6 = min(bb6, ai5)
    dd7 = max(ba2, e5)
    dd8 = max(a8, bi3)
    dd9 = min(bb3, be1)

    # Linear forms: s1+s2+s3+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: de0, de1, de2, de3, de4, de5, de6, de7, de8, de9.
    de0 = max(au7, ba2)
    de1 = min(s3, az2)
    de2 = max(au5, bb9)
    de3 = max(ax3, ai6)
    de4 = max(bd4, ai7)
    de5 = max(ad6, bl9)
    de6 = max(l2, ba9)
    de7 = min(m1, bi3)
    de8 = max(bm1, bm2)
    de9 = s2 + bm3

    # Combine branches by max and min.
    # Used in later blocks: df0, df1, df2, df3, df4, df5, df6, df7, df8, df9.
    df0 = max(av2, bb7)
    df1 = max(ay2, y1)
    df2 = min(s9, bm4)
    df3 = max(e5, bm5)
    df4 = min(e1, bm6)
    df5 = min(j7, bm7)
    df6 = max(i3, bm3)
    df7 = max(c6, ay8)
    df8 = min(y7, bm8)
    df9 = min(bf0, bm9)

    # Linear forms: s1+s2+s3+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dg0, dg1, dg2, dg3, dg4, dg5, dg6, dg7, dg8, dg9.
    dg0 = max(ba4, b9)
    dg1 = max(af7, aw1)
    dg2 = max(e5, aw8)
    dg3 = s3 + ax7
    dg4 = max(bh3, ac0)
    dg5 = max(bn3, bn4)
    dg6 = max(ax1, p5)
    dg7 = min(bd5, bn5)
    dg8 = min(ac9, bl5)
    dg9 = min(ag9, bf7)

    # Combine branches by max and min.
    # Used in later blocks: dh0, dh1, dh2, dh3, dh4, dh5, dh6, dh7, dh8, dh9.
    dh0 = min(af3, bn7)
    dh1 = min(ba1, b1)
    dh2 = max(h4, bn9)
    dh3 = max(ax1, bo1)
    dh4 = max(ax8, b9)
    dh5 = max(ax3, k2)
    dh6 = max(bc6, g5)
    dh7 = max(bc7, be5)
    dh8 = min(ay0, ba7)
    dh9 = max(av2, az9)

    # Combine branches by max and min.
    # Used in later blocks: di0, di1, di2, di3, di4, di5, di6, di7, di8, di9.
    di0 = min(be6, bc7)
    di1 = max(bl9, bo5)
    di2 = max(au5, ba6)
    di3 = max(au5, i6)
    di4 = min(v0, ax0)
    di5 = max(bd3, ad2)
    di6 = max(ba1, q0)
    di7 = max(bc1, ag6)
    di8 = max(ax7, q1)
    di9 = min(ax0, x4)

    # Combine branches by max and min.
    # Used in later blocks: dj0, dj1, dj2, dj3, dj4, dj5, dj6, dj7, dj8, dj9.
    dj0 = max(bp1, be9)
    dj1 = max(bd3, ax8)
    dj2 = max(ba4, bd3)
    dj3 = max(bd5, w8)
    dj4 = max(ax3, av4)
    dj5 = max(y0, bi9)
    dj6 = max(d4, av5)
    dj7 = max(bp7, m9)
    dj8 = min(k4, bg3)
    dj9 = min(au7, be5)

    # Combine branches by max and min.
    # Used in later blocks: dk0, dk1, dk2, dk3, dk4, dk5, dk6, dk7, dk8, dk9.
    dk0 = max(ax9, o5)
    dk1 = min(bp6, q4)
    dk2 = min(v5, bg6)
    dk3 = max(au5, bd4)
    dk4 = min(ax1, be8)
    dk5 = max(x2, bo4)
    dk6 = min(c2, bp1)
    dk7 = min(b1, bq7)
    dk8 = min(ax1, bq8)
    dk9 = min(aj8, bl7)

    # Combine branches by max and min.
    # Used in later blocks: dl0, dl1, dl2, dl3, dl4, dl5, dl6, dl7, dl8, dl9.
    dl0 = max(ba4, bq9)
    dl1 = max(bi8, bf4)
    dl2 = min(bf4, n0)
    dl3 = min(bj9, n1)
    dl4 = max(x9, bl3)
    dl5 = max(o4, au7)
    dl6 = min(bf4, h2)
    dl7 = max(ay9, bb6)
    dl8 = max(au6, b9)
    dl9 = min(av1, bq4)

    # Combine branches by max and min.
    # Used in later blocks: dm0, dm1, dm2, dm3, dm4, dm5, dm6, dm7, dm8, dm9.
    dm0 = min(bj3, bn9)
    dm1 = max(ak2, br7)
    dm2 = max(ba3, av7)
    dm3 = max(aw8, ag8)
    dm4 = max(bk1, al2)
    dm5 = max(v7, bt1)
    dm6 = max(au7, w6)
    dm7 = min(i7, bn9)
    dm8 = min(x6, bt2)
    dm9 = min(av0, g7)

    # Linear forms: s1+s2+s4+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dn0, dn1, dn2, dn3, dn4, dn5, dn6, dn7, dn8, dn9.
    dn0 = min(j9, bh0)
    dn1 = min(bf4, ag8)
    dn2 = min(ax2, al4)
    dn3 = max(bf7, al5)
    dn4 = max(aw2, q6)
    dn5 = max(bb6, o6)
    dn6 = min(s7, bi1)
    dn7 = s4 + bd3
    dn8 = max(ax3, v7)
    dn9 = min(ad6, ax1)

    # Combine branches by max and min.
    # Used in later blocks: do0, do1, do2, do3, do4, do5, do6, do7, do8, do9.
    do0 = min(s9, ba9)
    do1 = max(ak2, az1)
    do2 = max(u4, bo7)
    do3 = max(bh8, ae8)
    do4 = max(ba0, m2)
    do5 = min(f2, bt6)
    do6 = max(b8, bt7)
    do7 = max(bg6, bt8)
    do8 = max(av0, q6)
    do9 = max(am0, bt9)

    # Combine branches by max and min.
    # Used in later blocks: dp0, dp1, dp2, dp3, dp4, dp5, dp6, dp7, dp8, dp9.
    dp0 = min(d7, bu0)
    dp1 = min(ak9, bq4)
    dp2 = min(be0, am1)
    dp3 = min(bi3, ae5)
    dp4 = min(a0, bf3)
    dp5 = min(bd8, bt8)
    dp6 = min(az1, am4)
    dp7 = min(f2, bb9)
    dp8 = min(aa4, bl9)
    dp9 = max(bi3, am1)

    # Linear forms: s1+s2+s4+s9-s0-s5, s1+s2+s3+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dq0, dq1, dq2, dq3, dq4, dq5, dq6, dq7, dq8, dq9.
    dq0 = min(av0, bv1)
    dq1 = max(d3, bv2)
    dq2 = min(p1, bp6)
    dq3 = s4 + ax7
    dq4 = min(s9, bv4)
    dq5 = min(bp7, am9)
    dq6 = max(c3, bm4)
    dq7 = s1 + bh3
    dq8 = min(bl1, p8)
    dq9 = max(br5, am3)

    # Combine branches by max and min.
    # Used in later blocks: dr0, dr1, dr2, dr3, dr4, dr5, dr6, dr7, dr8, dr9.
    dr0 = min(bq7, am5)
    dr1 = max(bh8, r3)
    dr2 = min(ag2, bv8)
    dr3 = max(l8, bl9)
    dr4 = min(g2, bv9)
    dr5 = max(au3, an5)
    dr6 = max(ax9, h2)
    dr7 = min(f5, bl2)
    dr8 = max(am8, bw3)
    dr9 = min(bp7, bv2)

    # Combine branches by max and min.
    # Used in later blocks: dt0, dt1, dt2, dt3, dt4, dt5, dt6, dt7, dt8, dt9.
    dt0 = max(bb7, al1)
    dt1 = max(bn5, bw7)
    dt2 = min(f3, ay0)
    dt3 = max(k0, bi6)
    dt4 = max(bo2, bx2)
    dt5 = min(bb3, bf3)
    dt6 = min(b0, bn9)
    dt7 = min(be2, bx4)
    dt8 = max(av2, ba9)
    dt9 = min(ak9, bv2)

    # Combine branches by max and min.
    # Used in later blocks: du0, du1, du2, du3, du4, du5, du6, du7, du8, du9.
    du0 = min(bb4, w5)
    du1 = min(bd5, bp8)
    du2 = max(bx5, u2)
    du3 = max(w2, au2)
    du4 = min(bi9, aj5)
    du5 = min(bc1, by0)
    du6 = max(bd5, be8)
    du7 = max(az2, bj4)
    du8 = min(b4, by1)
    du9 = min(bd4, ao9)

    # Combine branches by max and min.
    # Used in later blocks: dv0, dv1, dv2, dv3, dv4, dv5, dv6, dv7, dv8, dv9.
    dv0 = max(bb3, bi6)
    dv1 = min(ab2, bd5)
    dv2 = min(bb6, h2)
    dv3 = min(bd5, z6)
    dv4 = min(a8, av2)
    dv5 = min(az5, v0)
    dv6 = min(bf3, am4)
    dv7 = min(f3, bq4)
    dv8 = min(s4, bn7)
    dv9 = min(au7, h9)

    # Combine branches by max and min.
    # Used in later blocks: dw0, dw1, dw2, dw3, dw4, dw5, dw6, dw7, dw8, dw9.
    dw0 = max(be8, ap2)
    dw1 = min(f5, bh8)
    dw2 = max(ax8, bl1)
    dw3 = max(bl1, bo9)
    dw4 = max(u4, be1)
    dw5 = max(bc7, aa9)
    dw6 = max(bb2, bl1)
    dw7 = max(bb2, g5)
    dw8 = max(ba9, al2)
    dw9 = max(b1, br4)

    # Combine branches by max and min.
    # Used in later blocks: dx0, dx1, dx2, dx3, dx4, dx5, dx6, dx7, dx8, dx9.
    dx0 = min(ap3, by9)
    dx1 = max(ba1, c2)
    dx2 = max(bp3, bz0)
    dx3 = max(bf8, bm1)
    dx4 = max(s4, bz1)
    dx5 = max(bb3, af7)
    dx6 = min(d2, bo9)
    dx7 = min(bd3, av3)
    dx8 = min(av2, o5)
    dx9 = max(bo9, bz4)

    # Linear forms: s1+s2+s3+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dy0, dy1, dy2, dy3, dy4, dy5, dy6, dy7, dy8, dy9.
    dy0 = min(az3, i7)
    dy1 = max(r7, be8)
    dy2 = min(d3, bt7)
    dy3 = max(be6, h3)
    dy4 = min(be3, bf2)
    dy5 = max(bb3, ak6)
    dy6 = max(w2, bn1)
    dy7 = min(aw0, bz8)
    dy8 = min(z9, bz9)
    dy9 = s1 + au5

    # Combine branches by max and min.
    # Used in later blocks: dz0, dz1, dz2, dz3, dz4, dz5, dz6, dz7, dz8, dz9.
    dz0 = max(s3, bx5)
    dz1 = max(al0, ca0)
    dz2 = max(q9, ca1)
    dz3 = min(bj3, ca2)
    dz4 = max(p3, bj9)
    dz5 = max(av5, af7)
    dz6 = min(bi5, br4)
    dz7 = min(o2, ba6)
    dz8 = min(i5, ca8)
    dz9 = max(ba6, d8)

    # Combine branches by max and min.
    # Used in later blocks: ea0, ea1, ea2, ea3, ea4, ea5, ea6, ea7, ea8, ea9.
    ea0 = max(be6, bg2)
    ea1 = min(ba1, af7)
    ea2 = min(b4, bb3)
    ea3 = max(au5, aq0)
    ea4 = min(e8, bd5)
    ea5 = max(ax9, z2)
    ea6 = min(b5, bl3)
    ea7 = max(bb6, aq1)
    ea8 = max(m2, bb7)
    ea9 = min(n5, bw9)

    # Combine branches by max and min.
    # Used in later blocks: eb0, eb1, eb2, eb3, eb4, eb5, eb6, eb7, eb8, eb9.
    eb0 = min(ae7, cb7)
    eb1 = min(bl5, bq5)
    eb2 = min(a4, bw8)
    eb3 = min(e4, br9)
    eb4 = max(a8, ax9)
    eb5 = min(y7, br4)
    eb6 = min(bp3, i1)
    eb7 = min(ak9, bv4)
    eb8 = max(m8, cc0)
    eb9 = min(be2, am5)

    # Linear forms: s1+s2+s4-s0, s1+s2+s4+s6-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ec0, ec1, ec2, ec3, ec4, ec5, ec6, ec7, ec8, ec9.
    ec0 = min(ax4, cc2)
    ec1 = max(be1, ak7)
    ec2 = max(ag9, bl9)
    ec3 = min(c2, cc5)
    ec4 = max(az9, bc1)
    ec5 = min(be5, ae7)
    ec6 = max(c1, bg2)
    ec7 = max(au5, ax1)
    ec8 = s4 + aw8
    ec9 = s4 + au2

    # Combine branches by max and min.
    # Used in later blocks: ed0, ed1, ed2, ed3, ed4, ed5, ed6, ed7, ed8, ed9.
    ed0 = max(k6, cc6)
    ed1 = max(p9, cc7)
    ed2 = max(ba2, au0)
    ed3 = max(b3, bg1)
    ed4 = max(bu4, al6)
    ed5 = min(bq5, t2)
    ed6 = min(u8, cc8)
    ed7 = min(ax0, cc9)
    ed8 = min(ax9, bd4)
    ed9 = min(bf5, be9)

    # Combine branches by max and min.
    # Used in later blocks: ee0, ee1, ee2, ee3, ee4, ee5, ee6, ee7, ee8, ee9.
    ee0 = min(b0, bi3)
    ee1 = min(av2, ad4)
    ee2 = max(bo9, al1)
    ee3 = min(az5, bk9)
    ee4 = max(be6, aw2)
    ee5 = min(o0, aw7)
    ee6 = max(k3, cd2)
    ee7 = max(s10, bq4)
    ee8 = min(aa5, cd3)
    ee9 = max(bp1, m9)

    # Linear forms: s1+s2+s3+s7-s0-s5, s1+s2+s4+s7-s0-s5, s2+s3+s4+s6-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ef0, ef1, ef2, ef3, ef4, ef5, ef6, ef7, ef8, ef9.
    ef0 = min(bj9, bp1)
    ef1 = s2 + ay1
    ef2 = max(c6, cd6)
    ef3 = max(bq0, cd7)
    ef4 = min(cd8, aq7)
    ef5 = max(bu0, cb9)
    ef6 = min(bq5, aq8)
    ef7 = max(be0, aq8)
    ef8 = s4 + cd4
    ef9 = bm8 - s7

    # Combine branches by max and min.
    # Used in later blocks: eg0, eg1, eg2, eg3, eg4, eg5, eg6, eg7, eg8, eg9.
    eg0 = max(cd9, aq9)
    eg1 = min(bx2, cc5)
    eg2 = max(s8, ba5)
    eg3 = min(a9, aw1)
    eg4 = min(ce5, ar0)
    eg5 = max(bm8, ao0)
    eg6 = max(ab1, ce7)
    eg7 = min(s10, bw4)
    eg8 = min(bv0, cd5)
    eg9 = min(bp1, bt7)

    # Linear forms: s1+s2+s3+s7+s10-s0-s5, s1+s2+s3+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: eh0, eh1, eh2, eh3, eh4, eh5, eh6, eh7, eh8, eh9.
    eh0 = s1 + ax3
    eh1 = s1 + ay2
    eh2 = max(bh3, x7)
    eh3 = min(ax3, ai4)
    eh4 = min(aw8, be8)
    eh5 = max(bj9, ae3)
    eh6 = min(bb3, bq5)
    eh7 = min(e5, bu6)
    eh8 = min(aj8, bz3)
    eh9 = min(bp1, by4)

    # Combine branches by max and min.
    # Used in later blocks: ei0, ei1, ei2, ei3, ei4, ei5, ei6, ei7, ei8, ei9.
    ei0 = max(ax5, ai6)
    ei1 = min(bf0, bj2)
    ei2 = max(az7, cg4)
    ei3 = max(g9, bc1)
    ei4 = max(h5, bl9)
    ei5 = min(cg5, cg6)
    ei6 = min(bw9, ar9)
    ei7 = min(a5, bp3)
    ei8 = min(aj9, bw9)
    ei9 = min(a3, bg9)

    # Combine branches by max and min.
    # Used in later blocks: ej0, ej1, ej2, ej3, ej4, ej5, ej6, ej7, ej8, ej9.
    ej0 = max(b2, ca9)
    ej1 = max(s4, bg2)
    ej2 = max(bg2, be8)
    ej3 = min(k0, bb3)
    ej4 = min(u4, bn5)
    ej5 = max(bf5, bi9)
    ej6 = min(j7, bl8)
    ej7 = min(b3, ch0)
    ej8 = min(i5, bo9)
    ej9 = min(c5, bn9)

    # Combine branches by max and min.
    # Used in later blocks: ek0, ek1, ek2, ek3, ek4, ek5, ek6, ek7, ek8, ek9.
    ek0 = min(u4, bp5)
    ek1 = min(y9, bw0)
    ek2 = max(ae1, bp5)
    ek3 = min(bl1, ae1)
    ek4 = max(k3, by3)
    ek5 = min(ad9, bz7)
    ek6 = min(be6, al5)
    ek7 = min(a0, cf5)
    ek8 = min(z3, bo4)
    ek9 = max(aa0, bf5)

    # Combine branches by max and min.
    # Used in later blocks: el0, el1, el2, el3, el4, el5, el6, el7, el8, el9.
    el0 = min(ay3, bi1)
    el1 = max(af4, bj5)
    el2 = max(bc7, e2)
    el3 = min(ba0, e4)
    el4 = max(al3, br9)
    el5 = min(k3, bj8)
    el6 = max(g8, bk0)
    el7 = max(p7, ci0)
    el8 = min(v3, bo1)
    el9 = max(ba4, aa3)

    # Combine branches by max and min.
    # Used in later blocks: em0, em1, em2, em3, em4, em5, em6, em7, em8, em9.
    em0 = max(b3, bc1)
    em1 = min(av5, ci1)
    em2 = max(o6, ca9)
    em3 = max(r7, bq7)
    em4 = max(bb3, j1)
    em5 = min(aw3, bg7)
    em6 = max(ay5, bd9)
    em7 = min(al3, ci9)
    em8 = min(bx0, ci9)
    em9 = min(be1, i0)

    # Combine branches by max and min.
    # Used in later blocks: en0, en1, en2, en3, en4, en5, en6, en7, en8, en9.
    en0 = max(ba4, bg2)
    en1 = max(cd4, bp8)
    en2 = min(ai6, by5)
    en3 = max(ay8, i3)
    en4 = min(y7, bc1)
    en5 = min(k1, bv8)
    en6 = min(az1, bu6)
    en7 = max(p1, br5)
    en8 = max(az8, au5)
    en9 = max(bq5, at6)

    # Linear forms: s1+s3+s4+s6-s0-s5, s1+s3+s10-s0-s4-s5, s1+s3+s9-s0-s4-s5.
    # Combine branches by max and min.
    # Used in later blocks: eo0, eo1, eo2, eo3, eo4, eo5, eo6, eo7, eo8, eo9.
    eo0 = min(x4, bu5)
    eo1 = s4 + ba3
    eo2 = min(cd4, k6)
    eo3 = au6 - b2
    eo4 = ax9 - b0
    eo5 = max(d0, ci9)
    eo6 = max(ay3, bh4)
    eo7 = min(aj0, ck1)
    eo8 = min(b8, ck2)
    eo9 = min(ck3, ck4)

    # Combine branches by max and min.
    # Used in later blocks: ep0, ep1, ep2, ep3, ep4, ep5, ep6, ep7, ep8, ep9.
    ep0 = min(ad3, ch0)
    ep1 = max(bn7, au4)
    ep2 = min(cj1, cj9)
    ep3 = max(v4, bp9)
    ep4 = max(k3, bh4)
    ep5 = max(j8, bn7)
    ep6 = max(al4, ck9)
    ep7 = max(ci0, cj6)
    ep8 = max(j7, cl3)
    ep9 = min(cl6, k2)

    # Combine branches by max and min.
    # Used in later blocks: eq0, eq1, eq2, eq3, eq4, eq5, eq6, eq7, eq8, eq9.
    eq0 = min(cl7, cl8)
    eq1 = max(f5, cl9)
    eq2 = min(au6, cm0)
    eq3 = min(cm1, cm2)
    eq4 = min(l0, cm3)
    eq5 = max(cm4, av8)
    eq6 = min(l3, cm5)
    eq7 = min(w7, cm6)
    eq8 = min(cm7, cm8)
    eq9 = min(x8, cn1)

    # Combine branches by max and min.
    # Used in later blocks: er0, er1, er2, er3, er4, er5, er6, er7, er8, er9.
    er0 = min(cn2, aw9)
    er1 = max(cn4, cn5)
    er2 = min(cn9, y2)
    er3 = max(co1, ax4)
    er4 = max(co2, ax5)
    er5 = min(w7, co3)
    er6 = min(ay0, co5)
    er7 = max(k3, co6)
    er8 = max(d0, co8)
    er9 = min(co9, az0)

    # Combine branches by max and min.
    # Used in later blocks: et0, et1, et2, et3, et4, et5, et6, et7, et8, et9.
    et0 = min(az0, cp0)
    et1 = min(cp1, az3)
    et2 = min(cp3, az4)
    et3 = min(l7, cp4)
    et4 = max(g8, cp6)
    et5 = max(cp8, aa0)
    et6 = max(cp9, cq0)
    et7 = max(aa2, cq1)
    et8 = max(n1, cq2)
    et9 = min(co1, g9)

    # Combine branches by max and min.
    # Used in later blocks: eu0, eu1, eu2, eu3, eu4, eu5, eu6, eu7, eu8, eu9.
    eu0 = min(ba7, cq5)
    eu1 = min(s9, cq6)
    eu2 = max(ax9, cq7)
    eu3 = max(bb3, cq8)
    eu4 = max(z3, cp6)
    eu5 = max(g9, cr0)
    eu6 = max(cn8, cr3)
    eu7 = min(l0, cr6)
    eu8 = min(cl9, g6)
    eu9 = min(cr8, ba9)

    # Combine branches by max and min.
    # Used in later blocks: ev0, ev1, ev2, ev3, ev4, ev5, ev6, ev7, ev8, ev9.
    ev0 = max(bc7, cp6)
    ev1 = max(ct0, bd0)
    ev2 = max(w4, ct4)
    ev3 = max(bd4, ct5)
    ev4 = min(ct7, ct8)
    ev5 = min(g8, cu1)
    ev6 = max(bd7, cu2)
    ev7 = min(l1, cu3)
    ev8 = min(co9, aa4)
    ev9 = min(be2, cu5)

    # Combine branches by max and min.
    # Used in later blocks: ew0, ew1, ew2, ew3, ew4, ew5, ew6, ew7, ew8, ew9.
    ew0 = max(z3, cu7)
    ew1 = min(ad5, cu8)
    ew2 = min(cu9, cv0)
    ew3 = max(cv1, cv2)
    ew4 = max(h8, cv4)
    ew5 = min(a8, cl6)
    ew6 = min(a4, cw1)
    ew7 = min(a4, cw2)
    ew8 = max(bf5, cv5)
    ew9 = max(bf6, cw3)

    # Combine branches by max and min.
    # Used in later blocks: ex0, ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9.
    ex0 = max(b1, cp3)
    ex1 = min(au6, ct1)
    ex2 = max(cq9, bf4)
    ex3 = min(cw8, cw9)
    ex4 = max(cv4, bg1)
    ex5 = max(bb6, cx2)
    ex6 = max(cv6, cw5)
    ex7 = min(o4, cx3)
    ex8 = max(bd4, cx7)
    ex9 = min(bc7, cu0)

    # Combine branches by max and min.
    # Used in later blocks: ey0, ey1, ey2, ey3, ey4, ey5, ey6, ey7, ey8, ey9.
    ey0 = min(f3, cx8)
    ey1 = max(cx9, bg8)
    ey2 = max(cn1, cy0)
    ey3 = min(cq4, aa4)
    ey4 = min(h3, cy2)
    ey5 = max(cy3, cy4)
    ey6 = max(ay5, cy7)
    ey7 = max(af6, cy9)
    ey8 = max(w7, cw8)
    ey9 = max(f3, cw9)

    # Combine branches by max and min.
    # Used in later blocks: ez0, ez1, ez2, ez3, ez4, ez5, ez6, ez7, ez8, ez9.
    ez0 = max(n5, cz0)
    ez1 = max(x3, cz4)
    ez2 = min(cn1, cz6)
    ez3 = min(cq8, cz7)
    ez4 = max(cz2, bi0)
    ez5 = min(w6, cz8)
    ez6 = min(l6, da0)
    ez7 = max(v7, da1)
    ez8 = min(bi3, da2)
    ez9 = max(ag2, da4)

    # Linear forms: s1+s2+s3-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: fa0, fa1, fa2, fa3, fa4, fa5, fa6, fa7, fa8, fa9.
    fa0 = max(au2, da5)
    fa1 = min(ct2, x7)
    fa2 = min(da9, db0)
    fa3 = min(bj1, db2)
    fa4 = a2 + cu3
    fa5 = max(ag9, db4)
    fa6 = min(cq4, bj4)
    fa7 = min(cx1, bj5)
    fa8 = max(cv2, i4)
    fa9 = max(co1, ac0)

    # Combine branches by max and min.
    # Used in later blocks: fb0, fb1, fb2, fb3, fb4, fb5, fb6, fb7, fb8, fb9.
    fb0 = min(db3, cq9)
    fb1 = max(ad1, db6)
    fb2 = max(cw3, db7)
    fb3 = min(db8, bk0)
    fb4 = min(dc0, dc1)
    fb5 = max(z5, db0)
    fb6 = max(bf6, cx6)
    fb7 = min(a7, da0)
    fb8 = max(w6, dc6)
    fb9 = max(bb2, dc8)

    # Combine branches by max and min.
    # Used in later blocks: fc0, fc1, fc2, fc3, fc4, fc5, fc6, fc7, fc8, fc9.
    fc0 = max(a0, dc9)
    fc1 = min(ay4, db5)
    fc2 = min(cl7, w7)
    fc3 = min(m7, dd2)
    fc4 = min(bk8, dd3)
    fc5 = max(e2, dd4)
    fc6 = min(da6, bl0)
    fc7 = min(db8, cn0)
    fc8 = max(v1, cp1)
    fc9 = max(au6, dd9)

    # Combine branches by max and min.
    # Used in later blocks: fd0, fd1, fd2, fd3, fd4, fd5, fd6, fd7, fd8, fd9.
    fd0 = max(de0, cq7)
    fd1 = max(ct2, de1)
    fd2 = min(dd7, be1)
    fd3 = min(db7, bl7)
    fd4 = min(cw7, ac4)
    fd5 = min(cy2, de5)
    fd6 = max(cl5, de6)
    fd7 = min(a1, de7)
    fd8 = min(db3, co2)
    fd9 = max(co2, bg1)

    # Combine branches by max and min.
    # Used in later blocks: fe0, fe1, fe2, fe3, fe4, fe5, fe6, fe7, fe8, fe9.
    fe0 = max(df1, df2)
    fe1 = min(az3, df4)
    fe2 = max(ai1, df5)
    fe3 = min(df6, df7)
    fe4 = max(co1, co6)
    fe5 = min(y1, dd7)
    fe6 = max(cv1, dg1)
    fe7 = min(ae2, dg2)
    fe8 = max(b1, cw7)
    fe9 = min(av0, cp3)

    # Combine branches by max and min.
    # Used in later blocks: ff0, ff1, ff2, ff3, ff4, ff5, ff6, ff7, ff8, ff9.
    ff0 = max(da9, dg6)
    ff1 = max(ae1, dg7)
    ff2 = max(ad1, cp3)
    ff3 = min(ae5, dh2)
    ff4 = max(bb6, cy0)
    ff5 = min(z5, ct2)
    ff6 = min(bo0, dh3)
    ff7 = max(aw5, cv9)
    ff8 = min(cu3, p8)
    ff9 = max(dh7, dh8)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: fg0, fg1, fg2, fg3, fg4, fg5, fg6, fg7, fg8, fg9.
    fg0 = max(au6, cr8)
    fg1 = min(cp1, cw7)
    fg2 = min(p9, di2)
    fg3 = min(s10, cq2)
    fg4 = max(ay2, cl5)
    fg5 = min(bf5, di6)
    fg6 = max(g9, di7)
    fg7 = u1 - cm0
    fg8 = max(ay9, di9)
    fg9 = min(x2, db8)

    # Combine branches by max and min.
    # Used in later blocks: fh0, fh1, fh2, fh3, fh4, fh5, fh6, fh7, fh8, fh9.
    fh0 = min(y7, cu1)
    fh1 = min(k0, dg7)
    fh2 = min(dc6, m8)
    fh3 = min(n5, dj2)
    fh4 = min(bh2, dj3)
    fh5 = min(df9, bp5)
    fh6 = max(dj4, dj5)
    fh7 = min(dh5, ak1)
    fh8 = min(cy4, ba7)
    fh9 = max(e2, dc0)

    # Combine branches by max and min.
    # Used in later blocks: fi0, fi1, fi2, fi3, fi4, fi5, fi6, fi7, fi8, fi9.
    fi0 = min(y0, dj7)
    fi1 = max(bh0, dj9)
    fi2 = min(a1, cl6)
    fi3 = min(bc6, di0)
    fi4 = min(cx1, bq2)
    fi5 = min(cp9, bb8)
    fi6 = max(w6, de1)
    fi7 = min(bq6, dk2)
    fi8 = min(ax3, dk3)
    fi9 = min(v1, dk5)

    # Combine branches by max and min.
    # Used in later blocks: fj0, fj1, fj2, fj3, fj4, fj5, fj6, fj7, fj8, fj9.
    fj0 = max(dk6, dk7)
    fj1 = max(dk8, dk9)
    fj2 = min(bc4, dl1)
    fj3 = max(da6, dl2)
    fj4 = max(dc6, dl3)
    fj5 = min(dd5, br1)
    fj6 = min(dl4, br2)
    fj7 = min(dl4, dl5)
    fj8 = min(cr1, bk9)
    fj9 = min(cp3, h4)

    # Combine branches by max and min.
    # Used in later blocks: fk0, fk1, fk2, fk3, fk4, fk5, fk6, fk7, fk8, fk9.
    fk0 = max(cv1, br4)
    fk1 = min(bj9, dl7)
    fk2 = min(br5, dl9)
    fk3 = max(bl1, dm1)
    fk4 = max(br9, dm2)
    fk5 = max(bt0, dm3)
    fk6 = max(o5, dm6)
    fk7 = min(bi3, dm7)
    fk8 = min(k0, co2)
    fk9 = max(dn0, dn1)

    # Combine branches by max and min.
    # Used in later blocks: fl0, fl1, fl2, fl3, fl4, fl5, fl6, fl7, fl8, fl9.
    fl0 = max(cl7, az5)
    fl1 = max(m1, dd2)
    fl2 = min(be2, dn2)
    fl3 = min(dn3, al6)
    fl4 = max(ac2, dn5)
    fl5 = min(dn7, bt4)
    fl6 = min(cr3, cl3)
    fl7 = min(dk7, dj8)
    fl8 = max(do0, i9)
    fl9 = min(cl6, ag9)

    # Combine branches by max and min.
    # Used in later blocks: fm0, fm1, fm2, fm3, fm4, fm5, fm6, fm7, fm8, fm9.
    fm0 = min(co1, do1)
    fm1 = min(bc7, cx7)
    fm2 = min(az3, db5)
    fm3 = max(co1, bo0)
    fm4 = max(x7, cv5)
    fm5 = min(aw2, do3)
    fm6 = min(j9, do4)
    fm7 = max(av0, cy3)
    fm8 = max(ax1, dm6)
    fm9 = max(bj7, do8)

    # Combine branches by max and min.
    # Used in later blocks: fn0, fn1, fn2, fn3, fn4, fn5, fn6, fn7, fn8, fn9.
    fn0 = min(q8, dm7)
    fn1 = max(q7, dp2)
    fn2 = max(a5, dk3)
    fn3 = min(g5, dp3)
    fn4 = max(dk6, bu5)
    fn5 = min(dp6, bu7)
    fn6 = max(cw5, dp7)
    fn7 = max(cv5, bu8)
    fn8 = min(au9, dq0)
    fn9 = min(c1, dq1)

    # Combine branches by max and min.
    # Used in later blocks: fo0, fo1, fo2, fo3, fo4, fo5, fo6, fo7, fo8, fo9.
    fo0 = max(dq3, dq4)
    fo1 = min(bq0, do1)
    fo2 = min(dn7, dq5)
    fo3 = min(d0, dq6)
    fo4 = min(cq1, bu0)
    fo5 = max(q8, dq8)
    fo6 = max(de9, r2)
    fo7 = max(an1, dr0)
    fo8 = max(bi4, dr2)
    fo9 = min(k8, dr3)

    # Combine branches by max and min.
    # Used in later blocks: fp0, fp1, fp2, fp3, fp4, fp5, fp6, fp7, fp8, fp9.
    fp0 = min(dc4, am8)
    fp1 = min(af3, dr6)
    fp2 = max(g9, cx9)
    fp3 = max(s9, dr7)
    fp4 = min(dg0, r4)
    fp5 = min(cw2, an6)
    fp6 = min(j8, cx2)
    fp7 = max(av9, cx5)
    fp8 = min(dk7, an9)
    fp9 = min(ad7, dt1)

    # Combine branches by max and min.
    # Used in later blocks: fq0, fq1, fq2, fq3, fq4, fq5, fq6, fq7, fq8, fq9.
    fq0 = min(bw8, dt2)
    fq1 = min(bp5, dt3)
    fq2 = max(cn0, dt5)
    fq3 = min(cl7, ai6)
    fq4 = max(bj2, dt6)
    fq5 = min(dh7, bx3)
    fq6 = max(w7, cz1)
    fq7 = max(df3, dr4)
    fq8 = max(ag9, dt8)
    fq9 = min(cu3, i3)

    # Combine branches by max and min.
    # Used in later blocks: fr0, fr1, fr2, fr3, fr4, fr5, fr6, fr7, fr8, fr9.
    fr0 = min(df9, ax7)
    fr1 = min(x1, cw2)
    fr2 = min(cx6, am0)
    fr3 = min(g1, da9)
    fr4 = min(s1, du2)
    fr5 = max(cn4, du3)
    fr6 = min(cz2, bl0)
    fr7 = min(bi9, cm9)
    fr8 = max(bb4, dc0)
    fr9 = min(cq7, bt7)

    # Combine branches by max and min.
    # Used in later blocks: ft0, ft1, ft2, ft3, ft4, ft5, ft6, ft7, ft8, ft9.
    ft0 = min(du6, r6)
    ft1 = min(da9, du7)
    ft2 = min(s3, cr7)
    ft3 = min(bf0, dv0)
    ft4 = max(aa0, df3)
    ft5 = min(db7, dj6)
    ft6 = max(cr7, di3)
    ft7 = max(f3, ct6)
    ft8 = min(ae5, dl8)
    ft9 = min(dh7, al3)

    # Combine branches by max and min.
    # Used in later blocks: fu0, fu1, fu2, fu3, fu4, fu5, fu6, fu7, fu8, fu9.
    fu0 = max(ae4, dv4)
    fu1 = min(dc7, da9)
    fu2 = max(f5, dv2)
    fu3 = max(k4, dv5)
    fu4 = min(cp3, ap1)
    fu5 = max(b0, co6)
    fu6 = min(h9, dd6)
    fu7 = max(cn2, dw1)
    fu8 = min(cq0, by6)
    fu9 = min(au6, dd8)

    # Combine branches by max and min.
    # Used in later blocks: fv0, fv1, fv2, fv3, fv4, fv5, fv6, fv7, fv8, fv9.
    fv0 = min(dw9, j0)
    fv1 = min(cp3, i7)
    fv2 = max(o2, dw7)
    fv3 = max(cp9, ak3)
    fv4 = max(dx2, dx3)
    fv5 = max(de9, r9)
    fv6 = min(bk3, cz1)
    fv7 = min(dc4, dx5)
    fv8 = max(bk3, dk0)
    fv9 = min(br9, dx8)

    # Combine branches by max and min.
    # Used in later blocks: fw0, fw1, fw2, fw3, fw4, fw5, fw6, fw7, fw8, fw9.
    fw0 = min(bx5, dx9)
    fw1 = max(bf8, cr0)
    fw2 = min(o5, ct1)
    fw3 = min(dx3, dy1)
    fw4 = max(dg0, aw2)
    fw5 = max(n5, dm6)
    fw6 = min(be5, dy3)
    fw7 = max(dl0, dy4)
    fw8 = min(cl6, k6)
    fw9 = min(k2, ct1)

    # Combine branches by max and min.
    # Used in later blocks: fx0, fx1, fx2, fx3, fx4, fx5, fx6, fx7, fx8, fx9.
    fx0 = max(bc7, dm6)
    fx1 = min(cl9, bn8)
    fx2 = max(dy7, dy8)
    fx3 = max(ac0, dm6)
    fx4 = min(ac8, dz0)
    fx5 = min(z1, ct5)
    fx6 = min(ah8, dz4)
    fx7 = min(au7, ct9)
    fx8 = max(ay4, dw3)
    fx9 = min(dh5, ca7)

    # Combine branches by max and min.
    # Used in later blocks: fy0, fy1, fy2, fy3, fy4, fy5, fy6, fy7, fy8, fy9.
    fy0 = min(a1, dh5)
    fy1 = max(cq9, ae7)
    fy2 = min(dd1, dz8)
    fy3 = min(h3, dm7)
    fy4 = min(cx7, dz9)
    fy5 = max(af7, dc8)
    fy6 = min(dg4, d8)
    fy7 = max(ae9, dt8)
    fy8 = min(cl6, dc9)
    fy9 = max(u8, dk0)

    # Combine branches by max and min.
    # Used in later blocks: fz0, fz1, fz2, fz3, fz4, fz5, fz6, fz7, fz8, fz9.
    fz0 = max(cz5, ba9)
    fz1 = min(ay8, dw4)
    fz2 = min(cp1, cb0)
    fz3 = max(ba9, dj8)
    fz4 = min(cr2, ea3)
    fz5 = max(a4, cu9)
    fz6 = min(bq5, ea4)
    fz7 = max(bi3, ea6)
    fz8 = min(dm7, ea7)
    fz9 = min(ae7, eb4)

    # Combine branches by max and min.
    # Used in later blocks: ga0, ga1, ga2, ga3, ga4, ga5, ga6, ga7, ga8, ga9.
    ga0 = max(cw7, de1)
    ga1 = max(du8, dm6)
    ga2 = max(x4, eb6)
    ga3 = max(d0, eb7)
    ga4 = min(dl4, am0)
    ga5 = min(bn2, ec5)
    ga6 = max(cx0, g5)
    ga7 = max(bk9, ec6)
    ga8 = max(av2, dz5)
    ga9 = max(ae9, di3)

    # Combine branches by max and min.
    # Used in later blocks: gb0, gb1, gb2, gb3, gb4, gb5, gb6, gb7, gb8, gb9.
    gb0 = max(q9, ec8)
    gb1 = max(al6, ec9)
    gb2 = min(g9, ed1)
    gb3 = max(ax5, db7)
    gb4 = max(ak7, ea8)
    gb5 = max(b3, ct5)
    gb6 = min(bb2, ed5)
    gb7 = min(cy2, ed6)
    gb8 = max(s3, ed7)
    gb9 = min(bu4, db9)

    # Combine branches by max and min.
    # Used in later blocks: gc0, gc1, gc2, gc3, gc4, gc5, gc6, gc7, gc8, gc9.
    gc0 = max(be8, ed8)
    gc1 = min(dj8, j1)
    gc2 = max(h2, ee0)
    gc3 = max(bd5, ee1)
    gc4 = min(be6, dc8)
    gc5 = max(cu6, bf3)
    gc6 = min(df5, ee2)
    gc7 = max(dn8, ee3)
    gc8 = min(s9, co7)
    gc9 = min(ak9, ec8)

    # Combine branches by max and min.
    # Used in later blocks: gd0, gd1, gd2, gd3, gd4, gd5, gd6, gd7, gd8, gd9.
    gd0 = max(ee8, ee9)
    gd1 = max(aq0, ef1)
    gd2 = min(bu5, ec9)
    gd3 = max(ac4, dk3)
    gd4 = max(cd4, dg0)
    gd5 = min(b8, dj7)
    gd6 = min(aq6, ef2)
    gd7 = min(ef3, ef4)
    gd8 = min(cd9, ef5)
    gd9 = max(df7, ce2)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: ge0, ge1, ge2, ge3, ge4, ge5, ge6, ge7, ge8, ge9.
    ge0 = min(u3, eg0)
    ge1 = min(an1, dr6)
    ge2 = max(db3, bb3)
    ge3 = a2 + eg4
    ge4 = max(bo6, eb4)
    ge5 = max(ak2, dr8)
    ge6 = max(j8, eg7)
    ge7 = min(cd8, eg7)
    ge8 = max(cu3, eg2)
    ge9 = max(ef5, cf0)

    # Combine branches by max and min.
    # Used in later blocks: gf0, gf1, gf2, gf3, gf4, gf5, gf6, gf7, gf8, gf9.
    gf0 = max(dx2, dq6)
    gf1 = min(di3, cb9)
    gf2 = max(dh7, ba6)
    gf3 = max(ax4, eg9)
    gf4 = max(di7, dr0)
    gf5 = min(df3, aq8)
    gf6 = min(r9, eh1)
    gf7 = min(ax3, co6)
    gf8 = min(da9, ag5)
    gf9 = min(ag4, eh2)

    # Combine branches by max and min.
    # Used in later blocks: gg0, gg1, gg2, gg3, gg4, gg5, gg6, gg7, gg8, gg9.
    gg0 = min(cz5, bk1)
    gg1 = max(aw2, dc1)
    gg2 = min(dx2, eh8)
    gg3 = min(bn5, ei0)
    gg4 = max(ct6, d8)
    gg5 = max(c5, dw7)
    gg6 = max(df1, di3)
    gg7 = max(cn5, ab3)
    gg8 = min(cq0, m1)
    gg9 = max(cx7, ei3)

    # Combine branches by max and min.
    # Used in later blocks: gh0, gh1, gh2, gh3, gh4, gh5, gh6, gh7, gh8, gh9.
    gh0 = min(bf7, dn0)
    gh1 = max(ah3, dt8)
    gh2 = max(cn4, r7)
    gh3 = max(ar7, ea2)
    gh4 = max(ak7, ei7)
    gh5 = max(dg8, ei0)
    gh6 = max(cn8, aw6)
    gh7 = max(db4, dn5)
    gh8 = min(co0, be2)
    gh9 = max(dg7, dv2)

    # Combine branches by max and min.
    # Used in later blocks: gi0, gi1, gi2, gi3, gi4, gi5, gi6, gi7, gi8, gi9.
    gi0 = max(bf5, cw5)
    gi1 = max(c8, dc6)
    gi2 = max(ax1, cx7)
    gi3 = min(cl6, ai0)
    gi4 = max(dg7, ak0)
    gi5 = max(h8, cz1)
    gi6 = max(a0, dc0)
    gi7 = min(cr0, dy4)
    gi8 = max(ab3, dv9)
    gi9 = max(ct1, ai0)

    # Combine branches by max and min.
    # Used in later blocks: gj0, gj1, gj2, gj3, gj4, gj5, gj6, gj7, gj8, gj9.
    gj0 = min(bt5, ek2)
    gj1 = min(cz1, dc9)
    gj2 = min(ad1, ec4)
    gj3 = max(ek6, ch5)
    gj4 = max(di7, ek7)
    gj5 = max(co1, ek8)
    gj6 = max(j0, ei5)
    gj7 = min(cl4, bi1)
    gj8 = min(ch7, el0)
    gj9 = max(x1, cy2)

    # Combine branches by max and min.
    # Used in later blocks: gk0, gk1, gk2, gk3, gk4, gk5, gk6, gk7, gk8, gk9.
    gk0 = max(ar8, dn0)
    gk1 = min(ax4, ct2)
    gk2 = min(y8, el9)
    gk3 = max(cl4, ag0)
    gk4 = min(cx6, az8)
    gk5 = min(da6, aj4)
    gk6 = min(aw1, dn0)
    gk7 = min(ao3, dm9)
    gk8 = max(l0, di0)
    gk9 = min(n5, em2)

    # Combine branches by max and min.
    # Used in later blocks: gl0, gl1, gl2, gl3, gl4, gl5, gl6, gl7, gl8, gl9.
    gl0 = max(ct5, bi7)
    gl1 = max(dc9, aq1)
    gl2 = min(g2, dc1)
    gl3 = min(em3, at4)
    gl4 = min(bm0, dk0)
    gl5 = min(l1, dt8)
    gl6 = max(ed2, ej5)
    gl7 = max(aj0, cw2)
    gl8 = min(cm3, ci6)
    gl9 = min(ao4, ed6)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: gm0, gm1, gm2, gm3, gm4, gm5, gm6, gm7, gm8, gm9.
    gm0 = s5 + dt8
    gm1 = max(s2, em5)
    gm2 = max(av1, eg1)
    gm3 = max(bn5, ef9)
    gm4 = min(cz3, cf3)
    gm5 = min(dt2, en2)
    gm6 = max(dv0, ek1)
    gm7 = max(n5, en4)
    gm8 = max(b9, en5)
    gm9 = min(ea2, aq1)

    # Combine branches by max and min.
    # Used in later blocks: gn0, gn1, gn2, gn3, gn4, gn5, gn6, gn7, gn8, gn9.
    gn0 = max(p1, dp4)
    gn1 = min(h7, en9)
    gn2 = min(da7, ae6)
    gn3 = max(by6, dm4)
    gn4 = max(cp7, ar4)
    gn5 = max(bx5, dg0)
    gn6 = max(cq2, at8)
    gn7 = max(ab4, cq1)
    gn8 = max(dg1, z7)
    gn9 = min(u4, dw8)

    # Combine branches by max and min.
    # Used in later blocks: go0, go1, go2, go3, go4, go5, go6, go7, go8, go9.
    go0 = min(eg3, ch7)
    go1 = min(dc7, ab1)
    go2 = max(cl3, cf5)
    go3 = min(ar6, eo3)
    go4 = min(an6, eo4)
    go5 = max(co7, dw3)
    go6 = max(g0, co6)
    go7 = min(cr5, ao0)
    go8 = max(cv6, bw8)
    go9 = max(ch7, eo7)

    # Combine branches by max and min.
    # Used in later blocks: gp0, gp1, gp2, gp3, gp4, gp5, gp6, gp7, gp8, gp9.
    gp0 = max(c6, eo8)
    gp1 = max(aj6, eo9)
    gp2 = max(ck6, ep5)
    gp3 = max(cv6, eh7)
    gp4 = max(ef9, ep7)
    gp5 = min(au0, ep8)
    gp6 = min(au6, ep9)
    gp7 = max(eq0, v1)
    gp8 = min(eq1, av1)
    gp9 = max(k4, eq4)

    # Combine branches by max and min.
    # Used in later blocks: gq0, gq1, gq2, gq3, gq4, gq5, gq6, gq7, gq8, gq9.
    gq0 = min(f8, eq5)
    gq1 = min(cl3, eq7)
    gq2 = min(w8, eq8)
    gq3 = max(cl4, eq9)
    gq4 = max(cn3, er1)
    gq5 = min(au6, er2)
    gq6 = min(cl7, er3)
    gq7 = max(er5, co4)
    gq8 = min(er8, ay7)
    gq9 = max(ay8, er9)

    # Combine branches by max and min.
    # Used in later blocks: gr0, gr1, gr2, gr3, gr4, gr5, gr6, gr7, gr8, gr9.
    gr0 = min(et1, cp2)
    gr1 = min(co9, et3)
    gr2 = max(cp7, et5)
    gr3 = min(et8, cq3)
    gr4 = max(u6, et9)
    gr5 = max(ba9, eu1)
    gr6 = min(bb2, eu3)
    gr7 = min(co2, eu5)
    gr8 = min(eu6, cr4)
    gr9 = max(cl9, eu7)

    # Combine branches by max and min.
    # Used in later blocks: gt0, gt1, gt2, gt3, gt4, gt5, gt6, gt7, gt8, gt9.
    gt0 = max(g9, eu8)
    gt1 = min(cr7, eu9)
    gt2 = max(ab9, ev0)
    gt3 = max(et3, ct2)
    gt4 = max(ax7, ev2)
    gt5 = min(av2, ev3)
    gt6 = max(ct6, ev4)
    gt7 = max(ev7, eq3)
    gt8 = max(az9, ev8)
    gt9 = min(ev9, cu6)

    # Combine branches by max and min.
    # Used in later blocks: gu0, gu1, gu2, gu3, gu4, gu5, gu6, gu7, gu8, gu9.
    gu0 = max(be7, ew3)
    gu1 = min(av5, ew4)
    gu2 = max(et6, ad7)
    gu3 = min(u4, ev7)
    gu4 = max(aw3, ew7)
    gu5 = max(ae1, ew8)
    gu6 = min(ex0, cw4)
    gu7 = min(cu9, ex1)
    gu8 = min(ae3, ex2)
    gu9 = min(cw7, ex3)

    # Combine branches by max and min.
    # Used in later blocks: gv0, gv1, gv2, gv3, gv4, gv5, gv6, gv7, gv8, gv9.
    gv0 = min(ct0, ex4)
    gv1 = max(ex7, cx4)
    gv2 = max(ex8, ex9)
    gv3 = min(ey1, ey2)
    gv4 = max(az0, ey3)
    gv5 = min(ey6, cy8)
    gv6 = min(bh5, ey7)
    gv7 = max(n5, ey8)
    gv8 = min(az2, ey9)
    gv9 = max(b4, ez0)

    # Combine branches by max and min.
    # Used in later blocks: gw0, gw1, gw2, gw3, gw4, gw5, gw6, gw7, gw8, gw9.
    gw0 = max(cz5, ez2)
    gw1 = min(ez4, ez5)
    gw2 = max(cz9, ez6)
    gw3 = max(ew8, da3)
    gw4 = min(bb5, eq8)
    gw5 = min(cx6, fa0)
    gw6 = min(da8, fa2)
    gw7 = max(e0, fa4)
    gw8 = min(bj3, eq8)
    gw9 = min(db5, fa7)

    # Combine branches by max and min.
    # Used in later blocks: gx0, gx1, gx2, gx3, gx4, gx5, gx6, gx7, gx8, gx9.
    gx0 = min(af3, fa9)
    gx1 = max(i5, fb0)
    gx2 = max(bg0, fb3)
    gx3 = max(fa0, ab9)
    gx4 = min(cx9, fb4)
    gx5 = min(z3, fb5)
    gx6 = min(fb7, dc4)
    gx7 = min(eq1, ah9)
    gx8 = min(fb8, dc7)
    gx9 = max(au7, fc2)

    # Combine branches by max and min.
    # Used in later blocks: gy0, gy1, gy2, gy3, gy4, gy5, gy6, gy7, gy8, gy9.
    gy0 = max(fc4, fc5)
    gy1 = max(bl3, ex6)
    gy2 = min(et1, g5)
    gy3 = max(a8, et2)
    gy4 = min(v6, et1)
    gy5 = max(fc9, fd0)
    gy6 = min(eq0, de3)
    gy7 = max(bk9, et9)
    gy8 = min(h4, fd7)
    gy9 = min(ay5, eq0)

    # Combine branches by max and min.
    # Used in later blocks: gz0, gz1, gz2, gz3, gz4, gz5, gz6, gz7, gz8, gz9.
    gz0 = min(ag9, et2)
    gz1 = min(ey8, eq3)
    gz2 = min(bg1, ex1)
    gz3 = min(eq0, fe1)
    gz4 = max(fe3, df8)
    gz5 = max(ax8, fe4)
    gz6 = min(z3, fe6)
    gz7 = max(dg4, fe8)
    gz8 = min(ff2, dh0)
    gz9 = min(fa4, dh1)

    # Combine branches by max and min.
    # Used in later blocks: ha0, ha1, ha2, ha3, ha4, ha5, ha6, ha7, ha8, ha9.
    ha0 = min(h2, fc9)
    ha1 = min(ff3, az4)
    ha2 = max(ad2, ff5)
    ha3 = min(ff7, dh4)
    ha4 = max(bo4, ey9)
    ha5 = min(ff9, fg0)
    ha6 = max(fg1, bb2)
    ha7 = max(g3, fg1)
    ha8 = max(be4, fg3)
    ha9 = min(eq1, m7)

    # Combine branches by max and min.
    # Used in later blocks: hb0, hb1, hb2, hb3, hb4, hb5, hb6, hb7, hb8, hb9.
    hb0 = min(b7, fg4)
    hb1 = min(be1, fg7)
    hb2 = min(fe5, x6)
    hb3 = max(bh8, fg9)
    hb4 = max(ay2, ez7)
    hb5 = max(et4, bp4)
    hb6 = min(ag9, ex5)
    hb7 = max(eu0, ak0)
    hb8 = max(av9, fh6)
    hb9 = min(fe9, bp6)

    # Combine branches by max and min.
    # Used in later blocks: hc0, hc1, hc2, hc3, hc4, hc5, hc6, hc7, hc8, hc9.
    hc0 = max(ak2, fi0)
    hc1 = min(de1, fi2)
    hc2 = max(s6, er2)
    hc3 = max(i5, fi4)
    hc4 = min(a4, fi6)
    hc5 = max(fi8, dk4)
    hc6 = max(bd4, fi9)
    hc7 = min(fj0, fj1)
    hc8 = max(bf7, fi8)
    hc9 = max(k9, fj2)

    # Combine branches by max and min.
    # Used in later blocks: hd0, hd1, hd2, hd3, hd4, hd5, hd6, hd7, hd8, hd9.
    hd0 = min(w3, fj3)
    hd1 = min(bp1, fj6)
    hd2 = max(w6, fh6)
    hd3 = max(p8, fj8)
    hd4 = max(fj9, fk0)
    hd5 = max(bl3, fk2)
    hd6 = min(bf4, fh9)
    hd7 = min(al1, fk4)
    hd8 = min(fb0, ac0)
    hd9 = max(fb7, di9)

    # Combine branches by max and min.
    # Used in later blocks: he0, he1, he2, he3, he4, he5, he6, he7, he8, he9.
    he0 = min(et3, dm4)
    he1 = min(eq8, aw6)
    he2 = min(eu6, fk7)
    he3 = min(fl0, bt3)
    he4 = min(ew5, fl1)
    he5 = max(bg5, fl3)
    he6 = min(fl5, fl6)
    he7 = min(fa1, dn9)
    he8 = max(be8, fm1)
    he9 = min(et3, fm3)

    # Combine branches by max and min.
    # Used in later blocks: hf0, hf1, hf2, hf3, hf4, hf5, hf6, hf7, hf8, hf9.
    hf0 = min(bt5, fk1)
    hf1 = min(fe5, ah0)
    hf2 = min(fb6, bh8)
    hf3 = max(fe7, fm5)
    hf4 = min(fm7, do5)
    hf5 = max(bm4, et9)
    hf6 = min(bt8, fn1)
    hf7 = min(ey8, am2)
    hf8 = min(am3, fn4)
    hf9 = max(bp7, fg6)

    # Combine branches by max and min.
    # Used in later blocks: hg0, hg1, hg2, hg3, hg4, hg5, hg6, hg7, hg8, hg9.
    hg0 = min(eq3, bp1)
    hg1 = max(bo7, fn8)
    hg2 = max(ak9, fn9)
    hg3 = min(bv3, fo0)
    hg4 = max(g4, fo1)
    hg5 = min(bv4, fo2)
    hg6 = min(dq7, fo4)
    hg7 = min(fi9, fo5)
    hg8 = max(bc1, ew6)
    hg9 = min(f2, fo8)

    # Combine branches by max and min.
    # Used in later blocks: hh0, hh1, hh2, hh3, hh4, hh5, hh6, hh7, hh8, hh9.
    hh0 = min(m3, fo9)
    hh1 = min(di6, fo1)
    hh2 = min(l0, fm4)
    hh3 = min(ew7, dr4)
    hh4 = max(db8, fi9)
    hh5 = max(n3, ew8)
    hh6 = max(cu7, fp4)
    hh7 = min(fp5, an7)
    hh8 = min(bm0, ex8)
    hh9 = min(d0, fp9)

    # Combine branches by max and min.
    # Used in later blocks: hi0, hi1, hi2, hi3, hi4, hi5, hi6, hi7, hi8, hi9.
    hi0 = min(a4, fi1)
    hi1 = min(et9, bx0)
    hi2 = max(bf0, er2)
    hi3 = max(l1, fn0)
    hi4 = min(i6, fq4)
    hi5 = max(cp9, fq6)
    hi6 = min(b1, fq7)
    hi7 = min(eq0, fq9)
    hi8 = max(bd3, fr0)
    hi9 = min(fb6, dd7)

    # Combine branches by max and min.
    # Used in later blocks: hj0, hj1, hj2, hj3, hj4, hj5, hj6, hj7, hj8, hj9.
    hj0 = max(fa0, fr1)
    hj1 = min(f4, eq8)
    hj2 = min(fe5, ak4)
    hj3 = max(u8, ev2)
    hj4 = min(bh5, fr8)
    hj5 = max(eu5, ao5)
    hj6 = min(s3, fe7)
    hj7 = min(g9, fj0)
    hj8 = max(ac5, fe0)
    hj9 = max(ao6, fr9)

    # Combine branches by max and min.
    # Used in later blocks: hk0, hk1, hk2, hk3, hk4, hk5, hk6, hk7, hk8, hk9.
    hk0 = max(ao7, ft0)
    hk1 = max(au2, ew7)
    hk2 = max(ft2, du9)
    hk3 = max(b8, eu8)
    hk4 = max(ex5, ft4)
    hk5 = min(ft5, dv1)
    hk6 = min(et1, be2)
    hk7 = min(ft4, dp4)
    hk8 = min(cp1, fc1)
    hk9 = min(ft8, ft9)

    # Combine branches by max and min.
    # Used in later blocks: hl0, hl1, hl2, hl3, hl4, hl5, hl6, hl7, hl8, hl9.
    hl0 = min(fq5, by3)
    hl1 = max(et2, fu1)
    hl2 = min(fu2, fu3)
    hl3 = max(ev2, dc6)
    hl4 = max(ft3, dv9)
    hl5 = min(cz3, fu6)
    hl6 = min(i8, fr0)
    hl7 = min(ev4, cz1)
    hl8 = max(ae1, fu8)
    hl9 = min(ew5, be5)

    # Combine branches by max and min.
    # Used in later blocks: hm0, hm1, hm2, hm3, hm4, hm5, hm6, hm7, hm8, hm9.
    hm0 = min(a1, er7)
    hm1 = max(a7, fn3)
    hm2 = min(cv4, fu9)
    hm3 = min(az0, et1)
    hm4 = min(er9, i3)
    hm5 = max(ax6, er7)
    hm6 = max(aa9, fv0)
    hm7 = min(n9, fd6)
    hm8 = max(ba4, fg1)
    hm9 = min(fv2, dx0)

    # Combine branches by max and min.
    # Used in later blocks: hn0, hn1, hn2, hn3, hn4, hn5, hn6, hn7, hn8, hn9.
    hn0 = min(al1, fv3)
    hn1 = min(fv4, fv5)
    hn2 = max(av2, fv6)
    hn3 = min(az5, fu9)
    hn4 = max(fm6, aa6)
    hn5 = min(aa6, fo9)
    hn6 = max(al0, ey7)
    hn7 = max(eu2, fv9)
    hn8 = min(eq3, dv9)
    hn9 = min(fb8, fw0)

    # Combine branches by max and min.
    # Used in later blocks: ho0, ho1, ho2, ho3, ho4, ho5, ho6, ho7, ho8, ho9.
    ho0 = max(cz4, fw0)
    ho1 = min(fj6, fw3)
    ho2 = max(ev2, cv2)
    ho3 = min(dr6, fw8)
    ho4 = max(az0, fv9)
    ho5 = min(ak4, fx1)
    ho6 = min(fj2, dy6)
    ho7 = min(ae1, fx3)
    ho8 = min(eu6, dp6)
    ho9 = max(l0, eu2)

    # Combine branches by max and min.
    # Used in later blocks: hp0, hp1, hp2, hp3, hp4, hp5, hp6, hp7, hp8, hp9.
    hp0 = max(l6, fx4)
    hp1 = max(g4, ez8)
    hp2 = min(fc5, fx7)
    hp3 = min(ca6, fx8)
    hp4 = max(ad6, fq3)
    hp5 = min(ba6, fx9)
    hp6 = min(ct1, fy0)
    hp7 = max(bo6, fk4)
    hp8 = min(ey8, dz7)
    hp9 = min(aa4, fy1)

    # Combine branches by max and min.
    # Used in later blocks: hq0, hq1, hq2, hq3, hq4, hq5, hq6, hq7, hq8, hq9.
    hq0 = max(ey0, dw5)
    hq1 = max(ba6, fd3)
    hq2 = max(ax9, fy5)
    hq3 = min(g6, fk1)
    hq4 = min(ax2, eq0)
    hq5 = max(h3, fy6)
    hq6 = max(bo4, fy4)
    hq7 = max(fh9, fy8)
    hq8 = min(ff4, dn5)
    hq9 = min(a9, fz0)

    # Combine branches by max and min.
    # Used in later blocks: hr0, hr1, hr2, hr3, hr4, hr5, hr6, hr7, hr8, hr9.
    hr0 = min(fd8, bo6)
    hr1 = min(bp9, fv7)
    hr2 = max(bk9, fk4)
    hr3 = min(ba9, fw0)
    hr4 = max(ad6, fz2)
    hr5 = min(bn9, fz3)
    hr6 = max(cy1, fi2)
    hr7 = min(ev4, fz5)
    hr8 = min(am9, fz7)
    hr9 = max(fz8, aq2)

    # Combine branches by max and min.
    # Used in later blocks: ht0, ht1, ht2, ht3, ht4, ht5, ht6, ht7, ht8, ht9.
    ht0 = max(bi1, fv8)
    ht1 = max(ex3, fy5)
    ht2 = min(dd8, ga1)
    ht3 = min(fu1, al4)
    ht4 = min(bu2, fm0)
    ht5 = min(eu1, eb8)
    ht6 = min(ah6, ex5)
    ht7 = max(fz3, br4)
    ht8 = min(h0, ez0)
    ht9 = max(cp7, fi1)

    # Combine branches by max and min.
    # Used in later blocks: hu0, hu1, hu2, hu3, hu4, hu5, hu6, hu7, hu8, hu9.
    hu0 = min(b1, fz3)
    hu1 = max(a4, fz9)
    hu2 = max(a0, fw7)
    hu3 = min(cl3, fg7)
    hu4 = min(cy2, fi1)
    hu5 = max(av1, et9)
    hu6 = max(m2, ey2)
    hu7 = max(fo9, fb2)
    hu8 = max(dg1, fn6)
    hu9 = min(eu5, ca7)

    # Combine branches by max and min.
    # Used in later blocks: hv0, hv1, hv2, hv3, hv4, hv5, hv6, hv7, hv8, hv9.
    hv0 = min(ay5, fi4)
    hv1 = min(fm3, by5)
    hv2 = min(gb0, gb1)
    hv3 = min(ed0, gb2)
    hv4 = max(ax5, fz3)
    hv5 = min(fm4, ed4)
    hv6 = max(dk8, gb9)
    hv7 = min(bf5, gc0)
    hv8 = min(y1, eu7)
    hv9 = min(fq8, gc1)

    # Combine branches by max and min.
    # Used in later blocks: hw0, hw1, hw2, hw3, hw4, hw5, hw6, hw7, hw8, hw9.
    hw0 = min(av2, fv8)
    hw1 = max(dz6, gc3)
    hw2 = min(fr0, a6)
    hw3 = min(y1, fi3)
    hw4 = min(fq5, fd8)
    hw5 = max(ex6, t3)
    hw6 = max(du6, gc4)
    hw7 = max(aj6, fu6)
    hw8 = max(ac9, gc6)
    hw9 = min(bn1, ez7)

    # Combine branches by max and min.
    # Used in later blocks: hx0, hx1, hx2, hx3, hx4, hx5, hx6, hx7, hx8, hx9.
    hx0 = max(ew5, fz9)
    hx1 = max(cm6, gc8)
    hx2 = min(ee7, gd0)
    hx3 = max(aq5, gd2)
    hx4 = max(er8, fe1)
    hx5 = min(fd0, dr8)
    hx6 = min(gd5, gd6)
    hx7 = min(am4, gd5)
    hx8 = min(eu2, ef9)
    hx9 = max(do8, ge1)

    # Combine branches by max and min.
    # Used in later blocks: hy0, hy1, hy2, hy3, hy4, hy5, hy6, hy7, hy8, hy9.
    hy0 = max(be4, ga7)
    hy1 = max(gc6, eg5)
    hy2 = max(fa3, ce6)
    hy3 = min(bv4, ge5)
    hy4 = max(g3, fu1)
    hy5 = min(ey3, fl1)
    hy6 = min(cf3, gf2)
    hy7 = min(fo2, gf3)
    hy8 = min(bu2, et0)
    hy9 = min(fp5, cf7)

    # Combine branches by max and min.
    # Used in later blocks: hz0, hz1, hz2, hz3, hz4, hz5, hz6, hz7, hz8, hz9.
    hz0 = min(eq3, cf8)
    hz1 = min(gd5, eh0)
    hz2 = max(aa8, fh6)
    hz3 = min(di0, gf8)
    hz4 = min(bd8, ep9)
    hz5 = min(f5, fz7)
    hz6 = min(bf5, fw1)
    hz7 = min(h3, fl4)
    hz8 = min(bq7, et0)
    hz9 = max(ez8, i6)

    # Combine branches by max and min.
    # Used in later blocks: ia0, ia1, ia2, ia3, ia4, ia5, ia6, ia7, ia8, ia9.
    ia0 = max(ey3, cd1)
    ia1 = max(k0, ft6)
    ia2 = max(dc9, fl4)
    ia3 = min(ev0, fu2)
    ia4 = min(u8, gh1)
    ia5 = max(bh8, et9)
    ia6 = max(fl7, gh3)
    ia7 = min(l7, fb8)
    ia8 = max(ax3, fk8)
    ia9 = max(ga7, ei6)

    # Combine branches by max and min.
    # Used in later blocks: ib0, ib1, ib2, ib3, ib4, ib5, ib6, ib7, ib8, ib9.
    ib0 = min(cy3, ev8)
    ib1 = min(fb2, gh6)
    ib2 = max(di7, gh0)
    ib3 = min(fe8, gh7)
    ib4 = max(bh2, fy5)
    ib5 = max(ff1, fi4)
    ib6 = min(gi3, ch2)
    ib7 = max(ad2, fd8)
    ib8 = min(fp9, gi3)
    ib9 = min(ew5, et6)

    # Combine branches by max and min.
    # Used in later blocks: ic0, ic1, ic2, ic3, ic4, ic5, ic6, ic7, ic8, ic9.
    ic0 = max(ff4, bg2)
    ic1 = min(ey5, ca9)
    ic2 = min(er9, ff9)
    ic3 = min(m0, gb7)
    ic4 = max(fm3, gj1)
    ic5 = min(fz3, gj3)
    ic6 = min(fe9, cu8)
    ic7 = max(o5, gj8)
    ic8 = min(fg3, el1)
    ic9 = max(af2, fr6)

    # Combine branches by max and min.
    # Used in later blocks: id0, id1, id2, id3, id4, id5, id6, id7, id8, id9.
    id0 = min(el6, gk1)
    id1 = min(g7, fv3)
    id2 = min(fa0, dv3)
    id3 = min(h9, ez0)
    id4 = max(fn3, ar8)
    id5 = min(de6, gk8)
    id6 = min(cz1, fw7)
    id7 = min(dp3, fy9)
    id8 = min(h2, fx0)
    id9 = max(au7, fl4)

    # Combine branches by max and min.
    # Used in later blocks: ie0, ie1, ie2, ie3, ie4, ie5, ie6, ie7, ie8, ie9.
    ie0 = max(ah8, gl2)
    ie1 = max(ei4, gl4)
    ie2 = max(ew8, ap7)
    ie3 = min(x2, ez8)
    ie4 = max(dd0, gm0)
    ie5 = max(k2, fq0)
    ie6 = min(er2, ba7)
    ie7 = min(ft3, em9)
    ie8 = max(ax8, gb5)
    ie9 = min(f0, fn8)

    # Combine branches by max and min.
    # Used in later blocks: if0, if1, if2, if3, if4, if5, if6, if7, if8, if9.
    if0 = min(be7, gb5)
    if1 = min(fg2, ej2)
    if2 = min(s9, gm6)
    if3 = max(ae9, eq3)
    if4 = min(x2, eu5)
    if5 = min(bj3, fx1)
    if6 = min(fe9, j2)
    if7 = max(bh3, ft8)
    if8 = min(eu7, di7)
    if9 = max(aj0, fj9)

    # Combine branches by max and min.
    # Used in later blocks: ig0, ig1, ig2, ig3, ig4, ig5, ig6, ig7, ig8, ig9.
    ig0 = max(ao4, fb2)
    ig1 = min(aw7, ey1)
    ig2 = min(fm0, r1)
    ig3 = min(ac6, fa3)
    ig4 = max(bd3, gn9)
    ig5 = max(d0, fx9)
    ig6 = max(fp9, go2)
    ig7 = max(cf5, go4)
    ig8 = max(fe0, fj9)
    ig9 = max(p5, gd4)

    # Combine branches by max and min.
    # Used in later blocks: ih0, ih1, ih2, ih3, ih4, ih5, ih6, ih7, ih8, ih9.
    ih0 = min(ey0, p9)
    ih1 = max(cv5, fi1)
    ih2 = min(y9, go5)
    ih3 = max(et6, al3)
    ih4 = min(fg0, go7)
    ih5 = min(gp0, gp1)
    ih6 = max(fo7, ec9)
    ih7 = min(ba7, ex5)
    ih8 = min(eu2, ep6)
    ih9 = max(ag9, fg7)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: ii0, ii1, ii2, ii3, ii4, ii5, ii6, ii7, ii8, ii9.
    ii0 = min(g3, fg6)
    ii1 = gp4 - s6
    ii2 = min(b9, gp7)
    ii3 = min(gp8, eq2)
    ii4 = min(gp9, av6)
    ii5 = min(l1, gq0)
    ii6 = max(l5, gq1)
    ii7 = min(x7, gq3)
    ii8 = max(co0, gq6)
    ii9 = max(gq7, er6)

    # Combine branches by max and min.
    # Used in later blocks: ij0, ij1, ij2, ij3, ij4, ij5, ij6, ij7, ij8, ij9.
    ij0 = max(ay4, gq8)
    ij1 = min(gr0, z6)
    ij2 = max(z5, gr1)
    ij3 = min(z8, gr2)
    ij4 = min(et7, gr3)
    ij5 = min(ba8, gr7)
    ij6 = max(gr8, cr5)
    ij7 = min(gt0, ab8)
    ij8 = min(ba2, gt2)
    ij9 = max(gt3, ct3)

    # Combine branches by max and min.
    # Used in later blocks: ik0, ik1, ik2, ik3, ik4, ik5, ik6, ik7, ik8, ik9.
    ik0 = min(gt4, ac7)
    ik1 = min(gt6, ct9)
    ik2 = min(be1, gt8)
    ik3 = max(gt9, ew0)
    ik4 = min(e8, gu1)
    ik5 = min(ew5, gu2)
    ik6 = max(gu3, cv7)
    ik7 = min(gu5, ew9)
    ik8 = max(gt7, cw5)
    ik9 = max(b1, gu8)

    # Combine branches by max and min.
    # Used in later blocks: il0, il1, il2, il3, il4, il5, il6, il7, il8, il9.
    il0 = max(ba4, gv0)
    il1 = max(ae9, gv1)
    il2 = min(af0, gv3)
    il3 = max(z5, gr5)
    il4 = min(k4, gv4)
    il5 = min(gt2, cx0)
    il6 = max(a4, gq5)
    il7 = max(d7, gv5)
    il8 = max(gv6, bh0)
    il9 = min(c5, gv8)

    # Combine branches by max and min.
    # Used in later blocks: im0, im1, im2, im3, im4, im5, im6, im7, im8, im9.
    im0 = min(ax6, gv9)
    im1 = min(ez1, gw0)
    im2 = min(af9, gw1)
    im3 = max(ad9, gw2)
    im4 = min(gw3, ez9)
    im5 = max(l1, gw4)
    im6 = max(av9, gw5)
    im7 = max(cn1, gw6)
    im8 = max(fa3, gw7)
    im9 = min(gv6, cr9)

    # Combine branches by max and min.
    # Used in later blocks: in0, in1, in2, in3, in4, in5, in6, in7, in8, in9.
    in0 = max(u8, gt1)
    in1 = max(aa7, gw9)
    in2 = min(l7, gx1)
    in3 = min(gx3, db9)
    in4 = min(gx5, dc3)
    in5 = min(fb6, gq9)
    in6 = min(gx7, dc5)
    in7 = min(fc1, gx9)
    in8 = min(ev2, gq7)
    in9 = max(gv6, dd5)

    # Combine branches by max and min.
    # Used in later blocks: io0, io1, io2, io3, io4, io5, io6, io7, io8, io9.
    io0 = min(gr1, gy1)
    io1 = min(gw4, ag4)
    io2 = max(u6, gy2)
    io3 = max(bb6, gr8)
    io4 = min(fc8, gy3)
    io5 = max(bl5, gy5)
    io6 = max(ey0, gy7)
    io7 = max(cv5, gy8)
    io8 = min(fd8, gy9)
    io9 = min(bm0, gz0)

    # Combine branches by max and min.
    # Used in later blocks: ip0, ip1, ip2, ip3, ip4, ip5, ip6, ip7, ip8, ip9.
    ip0 = min(gz1, de9)
    ip1 = max(cw7, gz2)
    ip2 = max(b2, gz3)
    ip3 = max(fe2, gz4)
    ip4 = max(av2, gr6)
    ip5 = min(gx7, af4)
    ip6 = max(k3, ha0)
    ip7 = min(cy1, ha3)
    ip8 = max(gq7, cl3)
    ip9 = min(ha4, dh6)

    # Combine branches by max and min.
    # Used in later blocks: iq0, iq1, iq2, iq3, iq4, iq5, iq6, iq7, iq8, iq9.
    iq0 = min(dh9, ha6)
    iq1 = min(gt0, az1)
    iq2 = min(ha7, aj6)
    iq3 = min(gy5, bo7)
    iq4 = min(di3, ha8)
    iq5 = min(y9, ha9)
    iq6 = max(ct2, hb0)
    iq7 = min(bo9, hb1)
    iq8 = min(hb3, bp0)
    iq9 = min(gr7, dj0)

    # Combine branches by max and min.
    # Used in later blocks: ir0, ir1, ir2, ir3, ir4, ir5, ir6, ir7, ir8, ir9.
    ir0 = min(u4, gt4)
    ir1 = min(gt4, ai1)
    ir2 = min(ex5, hb5)
    ir3 = max(fh4, hb6)
    ir4 = max(fh5, hb7)
    ir5 = max(gu4, di6)
    ir6 = min(hb8, fh7)
    ir7 = min(aj6, hb9)
    ir8 = max(bc7, ha4)
    ir9 = min(v1, hc0)

    # Combine branches by max and min.
    # Used in later blocks: it0, it1, it2, it3, it4, it5, it6, it7, it8, it9.
    it0 = max(gz3, dk0)
    it1 = min(gt0, fi3)
    it2 = min(cx8, hc2)
    it3 = min(hc4, fi7)
    it4 = min(hc6, hc7)
    it5 = min(ak7, hc8)
    it6 = max(hd0, br0)
    it7 = min(fj5, hd1)
    it8 = min(z8, hd3)
    it9 = min(br3, hd4)

    # Combine branches by max and min.
    # Used in later blocks: iu0, iu1, iu2, iu3, iu4, iu5, iu6, iu7, iu8, iu9.
    iu0 = min(dl8, hd5)
    iu1 = min(br6, gr2)
    iu2 = min(gw4, ah8)
    iu3 = min(hd9, he1)
    iu4 = min(fk6, he2)
    iu5 = max(gr8, fk8)
    iu6 = max(he3, he4)
    iu7 = min(he5, dn4)
    iu8 = max(b8, he6)
    iu9 = min(gr1, dn8)

    # Combine branches by max and min.
    # Used in later blocks: iv0, iv1, iv2, iv3, iv4, iv5, iv6, iv7, iv8, iv9.
    iv0 = max(d5, he7)
    iv1 = min(fm2, he9)
    iv2 = max(hf0, do2)
    iv3 = max(ah3, hf1)
    iv4 = max(ag4, hf2)
    iv5 = max(x8, gz1)
    iv6 = min(hf4, fm8)
    iv7 = min(do6, hf5)
    iv8 = max(dp1, hf6)
    iv9 = max(g2, hf7)

    # Combine branches by max and min.
    # Used in later blocks: iw0, iw1, iw2, iw3, iw4, iw5, iw6, iw7, iw8, iw9.
    iw0 = min(az1, hf9)
    iw1 = max(bq5, hg0)
    iw2 = max(dj8, hg1)
    iw3 = min(g9, hg2)
    iw4 = min(hg4, hg5)
    iw5 = max(hg6, an0)
    iw6 = min(hc0, hg8)
    iw7 = max(fm6, hg9)
    iw8 = max(e5, hh0)
    iw9 = max(br7, hh1)

    # Combine branches by max and min.
    # Used in later blocks: ix0, ix1, ix2, ix3, ix4, ix5, ix6, ix7, ix8, ix9.
    ix0 = max(x7, hh2)
    ix1 = min(gw8, cx2)
    ix2 = min(hh5, dn3)
    ix3 = min(z8, hc0)
    ix4 = max(gz9, hh6)
    ix5 = max(hh7, dr8)
    ix6 = min(i1, gy7)
    ix7 = max(hh3, bv4)
    ix8 = max(co1, hh8)
    ix9 = max(k0, gz5)

    # Combine branches by max and min.
    # Used in later blocks: iy0, iy1, iy2, iy3, iy4, iy5, iy6, iy7, iy8, iy9.
    iy0 = max(bw6, hh9)
    iy1 = max(ah5, hi0)
    iy2 = max(ai0, hi1)
    iy3 = max(be1, hf7)
    iy4 = max(fq3, gy4)
    iy5 = min(hi3, hi4)
    iy6 = min(v6, hi5)
    iy7 = min(l9, hi6)
    iy8 = max(gr1, x7)
    iy9 = max(au2, gw4)

    # Combine branches by max and min.
    # Used in later blocks: iz0, iz1, iz2, iz3, iz4, iz5, iz6, iz7, iz8, iz9.
    iz0 = min(gw1, du0)
    iz1 = max(ae3, hg1)
    iz2 = min(hj3, hj4)
    iz3 = min(et3, hj5)
    iz4 = min(bf4, hj6)
    iz5 = max(dj3, hj7)
    iz6 = max(hk3, ft3)
    iz7 = min(eu5, hk4)
    iz8 = max(g0, gr4)
    iz9 = max(gz7, dv3)

    # Combine branches by max and min.
    # Used in later blocks: ja0, ja1, ja2, ja3, ja4, ja5, ja6, ja7, ja8, ja9.
    ja0 = max(hk7, ft7)
    ja1 = min(ha7, by2)
    ja2 = min(cv1, hk8)
    ja3 = max(gx7, hf4)
    ja4 = max(az5, hk9)
    ja5 = max(co9, hl0)
    ja6 = min(fn8, hl1)
    ja7 = min(gq7, hl2)
    ja8 = min(a6, hl4)
    ja9 = max(gv8, dc9)

    # Combine branches by max and min.
    # Used in later blocks: jb0, jb1, jb2, jb3, jb4, jb5, jb6, jb7, jb8, jb9.
    jb0 = max(gt4, bg2)
    jb1 = max(hl6, dw0)
    jb2 = min(fo5, hl7)
    jb3 = min(g4, gz3)
    jb4 = min(hl8, hl9)
    jb5 = max(gq7, dw3)
    jb6 = max(gz9, fq8)
    jb7 = min(di3, hm1)
    jb8 = max(aa7, gr5)
    jb9 = min(ba9, hm2)

    # Combine branches by max and min.
    # Used in later blocks: jc0, jc1, jc2, jc3, jc4, jc5, jc6, jc7, jc8, jc9.
    jc0 = min(hm3, dm9)
    jc1 = max(bk3, gv6)
    jc2 = min(ay5, hm5)
    jc3 = min(gp5, dw7)
    jc4 = min(o5, hk3)
    jc5 = min(hm8, hm9)
    jc6 = max(ff6, gx5)
    jc7 = max(gr7, fu2)
    jc8 = min(ha7, hn1)
    jc9 = min(eq0, gx9)

    # Combine branches by max and min.
    # Used in later blocks: jd0, jd1, jd2, jd3, jd4, jd5, jd6, jd7, jd8, jd9.
    jd0 = max(f1, hn2)
    jd1 = min(gp6, hn7)
    jd2 = max(z6, hn8)
    jd3 = min(g2, hf4)
    jd4 = min(ho0, bz5)
    jd5 = max(fh1, ho2)
    jd6 = max(bt2, ho3)
    jd7 = min(gv8, fw9)
    jd8 = min(gr8, by6)
    jd9 = max(ho6, fx2)

    # Combine branches by max and min.
    # Used in later blocks: je0, je1, je2, je3, je4, je5, je6, je7, je8, je9.
    je0 = min(he2, ho7)
    je1 = min(hf4, dz3)
    je2 = max(fx5, hp1)
    je3 = max(ev6, hp2)
    je4 = max(gr4, by3)
    je5 = max(ae7, hp6)
    je6 = min(f6, hp7)
    je7 = min(gu1, dn2)
    je8 = max(z6, hp8)
    je9 = min(hk8, hp8)

    # Combine branches by max and min.
    # Used in later blocks: jf0, jf1, jf2, jf3, jf4, jf5, jf6, jf7, jf8, jf9.
    jf0 = min(ad2, gr4)
    jf1 = max(y7, ha7)
    jf2 = max(gz6, fy4)
    jf3 = min(hq5, fy7)
    jf4 = min(hq7, hq8)
    jf5 = min(gz0, fw5)
    jf6 = max(fc2, hr1)
    jf7 = max(bw9, gy5)
    jf8 = max(an8, hr3)
    jf9 = min(bq7, hk8)

    # Combine branches by max and min.
    # Used in later blocks: jg0, jg1, jg2, jg3, jg4, jg5, jg6, jg7, jg8, jg9.
    jg0 = min(cr3, hr5)
    jg1 = min(hc9, fz4)
    jg2 = min(au7, hn2)
    jg3 = min(gt0, hf4)
    jg4 = max(bb3, hr9)
    jg5 = max(ay3, ht0)
    jg6 = max(bu4, gr5)
    jg7 = min(ca7, ht3)
    jg8 = min(v1, gt6)
    jg9 = min(fe4, ht5)

    # Combine branches by max and min.
    # Used in later blocks: jh0, jh1, jh2, jh3, jh4, jh5, jh6, jh7, jh8, jh9.
    jh0 = max(gq7, cc1)
    jh1 = max(hd1, dv0)
    jh2 = max(o6, ht8)
    jh3 = min(cw8, hu1)
    jh4 = min(hu2, hu3)
    jh5 = max(ax8, gp5)
    jh6 = min(hq1, hu0)
    jh7 = min(gr0, ga6)
    jh8 = min(hu7, hu8)
    jh9 = min(ac3, hn2)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: ji0, ji1, ji2, ji3, ji4, ji5, ji6, ji7, ji8, ji9.
    ji0 = min(by3, hq3)
    ji1 = max(br4, hv0)
    ji2 = min(hd2, hv1)
    ji3 = min(hc4, hv1)
    ji4 = min(gv6, hd2)
    ji5 = s9 + hv2
    ji6 = min(ht0, gb3)
    ji7 = max(gv6, de4)
    ji8 = max(hm8, ed2)
    ji9 = max(dm6, hv5)

    # Combine branches by max and min.
    # Used in later blocks: jj0, jj1, jj2, jj3, jj4, jj5, jj6, jj7, jj8, jj9.
    jj0 = max(gx6, fe5)
    jj1 = min(db8, hv6)
    jj2 = max(gr8, hv8)
    jj3 = max(dc6, hw1)
    jj4 = min(gq6, al1)
    jj5 = max(aw2, hw3)
    jj6 = min(bj4, gw9)
    jj7 = max(a7, hw4)
    jj8 = max(dc8, gy2)
    jj9 = max(cp9, hk8)

    # Combine branches by max and min.
    # Used in later blocks: jk0, jk1, jk2, jk3, jk4, jk5, jk6, jk7, jk8, jk9.
    jk0 = max(aa9, hw6)
    jk1 = min(ew5, hw7)
    jk2 = max(gw2, hj6)
    jk3 = min(fo0, hx1)
    jk4 = min(ha8, ef0)
    jk5 = min(hl2, bv4)
    jk6 = min(bh4, hx4)
    jk7 = min(hc2, fp6)
    jk8 = max(cd5, hx6)
    jk9 = min(gd9, hx7)

    # Combine branches by max and min.
    # Used in later blocks: jl0, jl1, jl2, jl3, jl4, jl5, jl6, jl7, jl8, jl9.
    jl0 = min(co1, hg3)
    jl1 = min(l4, hx9)
    jl2 = min(h8, hy0)
    jl3 = max(ha7, eg3)
    jl4 = min(hy2, eg6)
    jl5 = max(gq9, bj1)
    jl6 = min(hy3, ge6)
    jl7 = max(gw4, ar4)
    jl8 = max(d7, hy8)
    jl9 = min(dj9, hz0)

    # Combine branches by max and min.
    # Used in later blocks: jm0, jm1, jm2, jm3, jm4, jm5, jm6, jm7, jm8, jm9.
    jm0 = max(c6, hz1)
    jm1 = max(gw4, db8)
    jm2 = max(x8, hz3)
    jm3 = min(ax0, hz3)
    jm4 = min(aw3, ht3)
    jm5 = min(hd5, eh9)
    jm6 = max(am1, hz5)
    jm7 = min(l1, hl3)
    jm8 = max(fu6, hz6)
    jm9 = max(fb0, hz7)

    # Combine branches by max and min.
    # Used in later blocks: jn0, jn1, jn2, jn3, jn4, jn5, jn6, jn7, jn8, jn9.
    jn0 = min(hw1, gg5)
    jn1 = min(ar8, hz9)
    jn2 = min(bq4, ia0)
    jn3 = min(di5, ia1)
    jn4 = min(gx7, ia3)
    jn5 = min(gr1, n1)
    jn6 = max(au2, hj1)
    jn7 = min(bk3, hf4)
    jn8 = min(gq7, fy5)
    jn9 = min(gz3, bi3)

    # Combine branches by max and min.
    # Used in later blocks: jo0, jo1, jo2, jo3, jo4, jo5, jo6, jo7, jo8, jo9.
    jo0 = min(fu2, he3)
    jo1 = max(hq1, ei9)
    jo2 = min(ib2, cg8)
    jo3 = max(aw2, ho9)
    jo4 = max(bb2, hb6)
    jo5 = max(hu6, gi0)
    jo6 = min(fq3, ib7)
    jo7 = max(ib8, ib9)
    jo8 = max(a5, hg8)
    jo9 = min(hk8, ic1)

    # Combine branches by max and min.
    # Used in later blocks: jp0, jp1, jp2, jp3, jp4, jp5, jp6, jp7, jp8, jp9.
    jp0 = max(bi5, hl2)
    jp1 = max(ha7, cg9)
    jp2 = min(gr5, gg9)
    jp3 = max(hd6, ek5)
    jp4 = max(gy7, fl9)
    jp5 = max(gr5, gj5)
    jp6 = max(a9, he3)
    jp7 = min(k0, hh8)
    jp8 = min(fj9, hr4)
    jp9 = min(ay3, gu7)

    # Combine branches by max and min.
    # Used in later blocks: jq0, jq1, jq2, jq3, jq4, jq5, jq6, jq7, jq8, jq9.
    jq0 = min(cb7, ic7)
    jq1 = max(s4, id0)
    jq2 = max(t8, id1)
    jq3 = max(gz5, id2)
    jq4 = min(gv9, ci2)
    jq5 = max(ea5, id3)
    jq6 = max(ha0, em1)
    jq7 = min(ai3, hj6)
    jq8 = max(gt9, dx2)
    jq9 = min(ad6, ho9)

    # Combine branches by max and min.
    # Used in later blocks: jr0, jr1, jr2, jr3, jr4, jr5, jr6, jr7, jr8, jr9.
    jr0 = min(n3, hj1)
    jr1 = min(id9, hv9)
    jr2 = min(hv9, gl3)
    jr3 = max(gt3, i0)
    jr4 = min(ci8, ie4)
    jr5 = min(gu4, hp5)
    jr6 = max(eu4, hy6)
    jr7 = min(hp5, gm4)
    jr8 = max(av7, if0)
    jr9 = max(ci9, if2)

    # Combine branches by max and min.
    # Used in later blocks: jt0, jt1, jt2, jt3, jt4, jt5, jt6, jt7, jt8, jt9.
    jt0 = max(ca4, ie6)
    jt1 = max(x9, if4)
    jt2 = min(eu4, ha9)
    jt3 = max(af7, if5)
    jt4 = min(fd7, hb9)
    jt5 = min(ft8, hr5)
    jt6 = min(bo4, if7)
    jt7 = max(ht9, ea8)
    jt8 = min(o1, gv3)
    jt9 = min(aq7, ig0)

    # Combine branches by max and min.
    # Used in later blocks: ju0, ju1, ju2, ju3, ju4, ju5, ju6, ju7, ju8, ju9.
    ju0 = max(bx7, ig1)
    ju1 = min(gn6, ig2)
    ju2 = min(d0, hq0)
    ju3 = min(hl2, eg2)
    ju4 = max(go3, ig7)
    ju5 = max(ha3, cj6)
    ju6 = max(ah7, ih4)
    ju7 = min(gr7, eo6)
    ju8 = max(bl5, gw9)
    ju9 = min(hc2, ep4)

    # Combine branches by max and min.
    # Used in later blocks: jv0, jv1, jv2, jv3, jv4, jv5, jv6, jv7, jv8, jv9.
    jv0 = min(fo9, gx2)
    jv1 = max(gv6, bj7)
    jv2 = max(bl3, hm2)
    jv3 = max(bu0, ii0)
    jv4 = max(au7, ii2)
    jv5 = min(k6, ii3)
    jv6 = min(ii4, ii5)
    jv7 = min(w6, ii6)
    jv8 = max(s3, ii7)
    jv9 = min(ii8, er4)

    # Combine branches by max and min.
    # Used in later blocks: jw0, jw1, jw2, jw3, jw4, jw5, jw6, jw7, jw8, jw9.
    jw0 = min(ii9, er7)
    jw1 = min(co7, ij0)
    jw2 = max(ij1, et2)
    jw3 = max(ij2, cp5)
    jw4 = max(l3, ij4)
    jw5 = min(n5, ij1)
    jw6 = max(bb9, ij5)
    jw7 = min(cr2, ij6)
    jw8 = min(gr9, ij7)
    jw9 = min(ij9, ik0)

    # Combine branches by max and min.
    # Used in later blocks: jx0, jx1, jx2, jx3, jx4, jx5, jx6, jx7, jx8, jx9.
    jx0 = min(v7, ik1)
    jx1 = min(g2, ii8)
    jx2 = min(gt7, ik2)
    jx3 = min(z6, ik3)
    jx4 = max(gt3, ik4)
    jx5 = max(bf0, ik5)
    jx6 = max(cv6, ik6)
    jx7 = min(ij2, cw0)
    jx8 = min(ii9, ay7)
    jx9 = min(x1, ik7)

    # Combine branches by max and min.
    # Used in later blocks: jy0, jy1, jy2, jy3, jy4, jy5, jy6, jy7, jy8, jy9.
    jy0 = min(ik8, gu7)
    jy1 = max(il0, ae6)
    jy2 = min(au8, ij2)
    jy3 = max(cy1, il3)
    jy4 = min(be6, il4)
    jy5 = max(ey5, il5)
    jy6 = min(il6, bh1)
    jy7 = min(ay3, il7)
    jy8 = max(o6, il8)
    jy9 = min(il9, im0)

    # Combine branches by max and min.
    # Used in later blocks: jz0, jz1, jz2, jz3, jz4, jz5, jz6, jz7, jz8, jz9.
    jz0 = min(im1, ez3)
    jz1 = max(co9, im2)
    jz2 = min(im3, ez7)
    jz3 = max(av2, im4)
    jz4 = min(il0, ag4)
    jz5 = max(im7, db1)
    jz6 = max(fa6, im9)
    jz7 = min(in2, fb1)
    jz8 = min(in3, gx4)
    jz9 = max(in4, bk2)

    # Combine branches by max and min.
    # Used in later blocks: ka0, ka1, ka2, ka3, ka4, ka5, ka6, ka7, ka8, ka9.
    ka0 = min(in6, gx8)
    ka1 = min(ij2, dd0)
    ka2 = min(in7, fc3)
    ka3 = max(in8, gy0)
    ka4 = max(ij9, bl1)
    ka5 = min(cv7, ik8)
    ka6 = max(s3, io1)
    ka7 = min(io3, dd8)
    ka8 = min(io5, fd1)
    ka9 = min(io6, fd3)

    # Combine branches by max and min.
    # Used in later blocks: kb0, kb1, kb2, kb3, kb4, kb5, kb6, kb7, kb8, kb9.
    kb0 = min(fd6, io7)
    kb1 = max(io9, de8)
    kb2 = max(c8, ip0)
    kb3 = min(df0, ip1)
    kb4 = min(s6, ik2)
    kb5 = min(df9, ip4)
    kb6 = min(cp7, ip5)
    kb7 = min(cp1, il8)
    kb8 = min(ii9, dg9)
    kb9 = min(be1, ik3)

    # Combine branches by max and min.
    # Used in later blocks: kc0, kc1, kc2, kc3, kc4, kc5, kc6, kc7, kc8, kc9.
    kc0 = max(ff6, ip7)
    kc1 = min(dh5, ip8)
    kc2 = min(ik7, au3)
    kc3 = min(ip9, ha5)
    kc4 = min(ae1, iq1)
    kc5 = max(bc6, iq3)
    kc6 = max(bd4, iq5)
    kc7 = min(ik8, bo4)
    kc8 = min(ax7, iq6)
    kc9 = max(et5, iq8)

    # Combine branches by max and min.
    # Used in later blocks: kd0, kd1, kd2, kd3, kd4, kd5, kd6, kd7, kd8, kd9.
    kd0 = min(ij2, ad6)
    kd1 = max(in4, dd6)
    kd2 = max(dj2, ir1)
    kd3 = min(ax7, ir3)
    kd4 = max(ba7, ir4)
    kd5 = min(ha2, ir5)
    kd6 = min(ij5, ir6)
    kd7 = max(ac4, ir7)
    kd8 = min(ir8, ir9)
    kd9 = max(il4, ax1)

    # Combine branches by max and min.
    # Used in later blocks: ke0, ke1, ke2, ke3, ke4, ke5, ke6, ke7, ke8, ke9.
    ke0 = max(l0, it4)
    ke1 = max(bn1, it6)
    ke2 = max(gp5, it7)
    ke3 = min(cr2, it8)
    ke4 = min(iu0, dm0)
    ke5 = min(ab1, iu1)
    ke6 = max(fc5, iq4)
    ke7 = max(ay9, iu2)
    ke8 = min(iu1, fl2)
    ke9 = max(gp5, iu7)

    # Combine branches by max and min.
    # Used in later blocks: kf0, kf1, kf2, kf3, kf4, kf5, kf6, kf7, kf8, kf9.
    kf0 = min(d1, iu8)
    kf1 = max(al7, iu9)
    kf2 = min(iu6, iv1)
    kf3 = min(ff4, iv2)
    kf4 = max(al9, in2)
    kf5 = max(fm6, iv6)
    kf6 = min(l3, ii6)
    kf7 = min(iv9, bu2)
    kf8 = max(am1, io0)
    kf9 = max(al0, ik6)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: kg0, kg1, kg2, kg3, kg4, kg5, kg6, kg7, kg8, kg9.
    kg0 = min(bi3, iw2)
    kg1 = max(bt8, iw3)
    kg2 = min(iv7, iw5)
    kg3 = cq2 + iw3
    kg4 = max(in5, hg7)
    kg5 = max(bv6, iw6)
    kg6 = min(iu7, iw7)
    kg7 = min(iw9, an2)
    kg8 = max(gw1, ix1)
    kg9 = min(hh4, ix2)

    # Combine branches by max and min.
    # Used in later blocks: kh0, kh1, kh2, kh3, kh4, kh5, kh6, kh7, kh8, kh9.
    kh0 = max(cx2, ij5)
    kh1 = min(ix5, dr9)
    kh2 = max(ix6, bw4)
    kh3 = min(fp6, ix7)
    kh4 = min(bl1, iu1)
    kh5 = min(in6, bw5)
    kh6 = min(ii9, il8)
    kh7 = min(iy2, bx1)
    kh8 = min(h2, iy4)
    kh9 = max(iy5, fq5)

    # Combine branches by max and min.
    # Used in later blocks: ki0, ki1, ki2, ki3, ki4, ki5, ki6, ki7, ki8, ki9.
    ki0 = max(p3, iu2)
    ki1 = min(aw6, in3)
    ki2 = max(cz6, iy9)
    ki3 = min(ax1, im7)
    ki4 = min(bc3, ir8)
    ki5 = min(ip6, fk1)
    ki6 = min(il6, dt9)
    ki7 = min(bd0, iz0)
    ki8 = min(ac2, iz1)
    ki9 = max(iq3, fr4)

    # Combine branches by max and min.
    # Used in later blocks: kj0, kj1, kj2, kj3, kj4, kj5, kj6, kj7, kj8, kj9.
    kj0 = max(iz3, du4)
    kj1 = min(iw3, hj8)
    kj2 = min(dc7, iz6)
    kj3 = max(de7, iz8)
    kj4 = min(it2, iz9)
    kj5 = min(n3, ja0)
    kj6 = min(o5, ja3)
    kj7 = max(ay8, ja6)
    kj8 = min(iu4, fu4)
    kj9 = min(by5, jb0)

    # Combine branches by max and min.
    # Used in later blocks: kk0, kk1, kk2, kk3, kk4, kk5, kk6, kk7, kk8, kk9.
    kk0 = max(bd5, jb2)
    kk1 = max(a0, jb4)
    kk2 = min(ip4, h2)
    kk3 = max(il8, be8)
    kk4 = max(ax3, jb8)
    kk5 = max(cw7, jb9)
    kk6 = min(jc1, jc2)
    kk7 = max(av2, il1)
    kk8 = min(dw6, jc3)
    kk9 = min(o5, ir7)

    # Combine branches by max and min.
    # Used in later blocks: kl0, kl1, kl2, kl3, kl4, kl5, kl6, kl7, kl8, kl9.
    kl0 = min(cl6, iw2)
    kl1 = min(ax5, jc6)
    kl2 = min(dl5, ja0)
    kl3 = min(jc7, hn0)
    kl4 = min(im1, hh0)
    kl5 = max(jd0, hn3)
    kl6 = max(dh8, jd2)
    kl7 = max(ip5, cx9)
    kl8 = min(jd4, ho1)
    kl9 = max(io2, fh1)

    # Combine branches by max and min.
    # Used in later blocks: km0, km1, km2, km3, km4, km5, km6, km7, km8, km9.
    km0 = min(ij9, fw7)
    km1 = min(ii3, jd7)
    km2 = max(dg0, jd8)
    km3 = max(al2, iv6)
    km4 = max(cn4, im3)
    km5 = max(y8, in2)
    km6 = max(bi7, je1)
    km7 = min(x0, je4)
    km8 = min(it2, ap8)
    km9 = max(bg2, je6)

    # Combine branches by max and min.
    # Used in later blocks: kn0, kn1, kn2, kn3, kn4, kn5, kn6, kn7, kn8, kn9.
    kn0 = max(ax3, ij1)
    kn1 = max(il1, bk9)
    kn2 = min(je8, hp9)
    kn3 = min(ij1, hn2)
    kn4 = min(o6, iq7)
    kn5 = max(hn2, jf0)
    kn6 = min(aa9, jf1)
    kn7 = min(ij1, cx0)
    kn8 = min(c5, jf3)
    kn9 = min(hq6, jf3)

    # Combine branches by max and min.
    # Used in later blocks: ko0, ko1, ko2, ko3, ko4, ko5, ko6, ko7, ko8, ko9.
    ko0 = min(cq9, jf4)
    ko1 = max(hr0, jf6)
    ko2 = min(jf7, fz1)
    ko3 = max(ex2, ix1)
    ko4 = max(bb2, jf9)
    ko5 = max(a7, jg1)
    ko6 = min(hr7, jg2)
    ko7 = min(ea5, jg3)
    ko8 = min(ag1, iq1)
    ko9 = min(ad1, jg3)

    # Combine branches by max and min.
    # Used in later blocks: kp0, kp1, kp2, kp3, kp4, kp5, kp6, kp7, kp8, kp9.
    kp0 = min(bh6, ja5)
    kp1 = min(jg4, cb4)
    kp2 = max(bg9, jf1)
    kp3 = min(z2, iq1)
    kp4 = max(il9, iy3)
    kp5 = max(jg6, br9)
    kp6 = max(ik0, fn6)
    kp7 = min(dr4, ir2)
    kp8 = min(hl2, jg8)
    kp9 = max(dr4, jc7)

    # Combine branches by max and min.
    # Used in later blocks: kq0, kq1, kq2, kq3, kq4, kq5, kq6, kq7, kq8, kq9.
    kq0 = max(iw6, fz7)
    kq1 = min(ga3, jh0)
    kq2 = max(in9, fz7)
    kq3 = min(iw8, dv0)
    kq4 = max(im4, ht9)
    kq5 = min(hu0, jh3)
    kq6 = max(iq7, ec2)
    kq7 = min(il9, cc4)
    kq8 = min(it0, dw9)
    kq9 = min(gz1, jh6)

    # Combine branches by max and min.
    # Used in later blocks: kr0, kr1, kr2, kr3, kr4, kr5, kr6, kr7, kr8, kr9.
    kr0 = min(io4, ea0)
    kr1 = min(ir8, ga5)
    kr2 = max(ja2, ga8)
    kr3 = min(il4, jh9)
    kr4 = min(iq0, fv3)
    kr5 = min(in2, bi9)
    kr6 = max(bi2, ji2)
    kr7 = max(fp7, ji4)
    kr8 = max(ij5, hv4)
    kr9 = min(ez8, ji7)

    # Combine branches by max and min.
    # Used in later blocks: kt0, kt1, kt2, kt3, kt4, kt5, kt6, kt7, kt8, kt9.
    kt0 = max(il0, dm4)
    kt1 = max(cu9, jj1)
    kt2 = min(ev4, jj2)
    kt3 = max(bb2, io9)
    kt4 = min(fy3, jj6)
    kt5 = min(c4, jj7)
    kt6 = max(bb3, jj8)
    kt7 = min(fz3, jj9)
    kt8 = min(jk0, gc5)
    kt9 = max(ik3, iq4)

    # Combine branches by max and min.
    # Used in later blocks: ku0, ku1, ku2, ku3, ku4, ku5, ku6, ku7, ku8, ku9.
    ku0 = max(ik3, fz9)
    ku1 = max(m4, iz0)
    ku2 = min(jk2, hw9)
    ku3 = min(fo6, jk4)
    ku4 = max(dg1, jk5)
    ku5 = min(ak7, iw1)
    ku6 = max(cm4, iw1)
    ku7 = min(jk8, gd7)
    ku8 = max(ja7, hx8)
    ku9 = min(l0, iz5)

    # Combine branches by max and min.
    # Used in later blocks: kv0, kv1, kv2, kv3, kv4, kv5, kv6, kv7, kv8, kv9.
    kv0 = min(bc0, jl3)
    kv1 = min(hy1, jl4)
    kv2 = max(bt9, iz5)
    kv3 = min(ij9, i1)
    kv4 = min(iq1, am5)
    kv5 = min(cz2, jl7)
    kv6 = max(be4, ir2)
    kv7 = min(an1, iv7)
    kv8 = min(ii4, cf4)
    kv9 = min(iw6, hr7)

    # Combine branches by max and min.
    # Used in later blocks: kw0, kw1, kw2, kw3, kw4, kw5, kw6, kw7, kw8, kw9.
    kw0 = max(fp9, jl9)
    kw1 = max(ix5, bx0)
    kw2 = min(jm1, gf7)
    kw3 = min(ba9, jm2)
    kw4 = max(dj5, jm3)
    kw5 = max(bo5, jm4)
    kw6 = max(aw6, jm5)
    kw7 = min(in7, ap5)
    kw8 = min(jm8, gg4)
    kw9 = max(dg0, jd3)

    # Combine branches by max and min.
    # Used in later blocks: kx0, kx1, kx2, kx3, kx4, kx5, kx6, kx7, kx8, kx9.
    kx0 = max(al0, ik3)
    kx1 = max(hz8, jn1)
    kx2 = max(fd3, iv0)
    kx3 = max(in5, ez7)
    kx4 = min(h3, iy3)
    kx5 = max(co6, iv0)
    kx6 = min(jo1, ej0)
    kx7 = max(co6, jo2)
    kx8 = min(eq8, in3)
    kx9 = max(dl0, jj2)

    # Combine branches by max and min.
    # Used in later blocks: ky0, ky1, ky2, ky3, ky4, ky5, ky6, ky7, ky8, ky9.
    ky0 = min(gh8, jj8)
    ky1 = min(eq0, jg2)
    ky2 = min(hf0, jh9)
    ky3 = max(jo6, gi4)
    ky4 = min(gi5, jm7)
    ky5 = max(ic0, jo9)
    ky6 = min(w6, ij2)
    ky7 = max(bf7, jp2)
    ky8 = min(eu5, jo6)
    ky9 = min(jo6, ic4)

    # Combine branches by max and min.
    # Used in later blocks: kz0, kz1, kz2, kz3, kz4, kz5, kz6, kz7, kz8, kz9.
    kz0 = min(t0, jl3)
    kz1 = min(jm9, ch4)
    kz2 = min(i7, jp4)
    kz3 = min(gx9, jj6)
    kz4 = min(jp6, jp7)
    kz5 = min(ja5, jg5)
    kz6 = max(ag9, ja9)
    kz7 = min(jm9, d9)
    kz8 = max(io7, bc0)
    kz9 = min(iv9, jq0)

    # Combine branches by max and min.
    # Used in later blocks: la0, la1, la2, la3, la4, la5, la6, la7, la8, la9.
    la0 = min(de4, jc6)
    la1 = max(jb3, el5)
    la2 = min(jp3, gk2)
    la3 = min(jq3, gk3)
    la4 = max(fa0, ij3)
    la5 = max(jq6, gk6)
    la6 = min(w1, il9)
    la7 = min(jj6, gk9)
    la8 = min(hk8, jh6)
    la9 = min(iw1, jr2)

    # Combine branches by max and min.
    # Used in later blocks: lb0, lb1, lb2, lb3, lb4, lb5, lb6, lb7, lb8, lb9.
    lb0 = min(il0, ae6)
    lb1 = min(z5, in4)
    lb2 = min(ip9, id3)
    lb3 = min(hu7, jq6)
    lb4 = max(fl4, iv6)
    lb5 = max(dg1, iq5)
    lb6 = max(ip6, em8)
    lb7 = min(ja7, hz0)
    lb8 = min(iq5, ie5)
    lb9 = max(bo6, jh4)

    # Combine branches by max and min.
    # Used in later blocks: lc0, lc1, lc2, lc3, lc4, lc5, lc6, lc7, lc8, lc9.
    lc0 = min(io4, ie9)
    lc1 = min(iw1, em1)
    lc2 = min(ij1, gm4)
    lc3 = min(jb8, gm7)
    lc4 = min(hk6, jr7)
    lc5 = min(eu3, ja0)
    lc6 = max(iz5, gm9)
    lc7 = min(jt3, cj4)
    lc8 = max(t8, jt4)
    lc9 = min(jr6, jt5)

    # Combine branches by max and min.
    # Used in later blocks: ld0, ld1, ld2, ld3, ld4, ld5, ld6, ld7, ld8, ld9.
    ld0 = min(be3, il7)
    ld1 = min(ir8, dq0)
    ld2 = max(eb5, jt6)
    ld3 = max(gt2, ij3)
    ld4 = min(bk0, ju0)
    ld5 = max(im1, w5)
    ld6 = max(jh3, ig3)
    ld7 = max(ik7, je3)
    ld8 = min(ig5, ju3)
    ld9 = min(iv7, cj8)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: le0, le1, le2, le3, le4, le5, le6, le7, le8, le9.
    le0 = s4 + ju4
    le1 = max(ij9, ig8)
    le2 = min(de4, ip9)
    le3 = max(ag5, jj4)
    le4 = max(cf5, ju5)
    le5 = max(bw8, ju7)
    le6 = min(jg6, bv3)
    le7 = min(io0, aq3)
    le8 = min(f0, jv4)
    le9 = max(jv7, gq2)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: lf0, lf1, lf2, lf3, lf4, lf5, lf6, lf7, lf8, lf9.
    lf0 = min(jv8, er0)
    lf1 = max(ax6, jw0)
    lf2 = min(et0, jw2)
    lf3 = min(jw3, et4)
    lf4 = s9 + jw4
    lf5 = min(bb7, jw5)
    lf6 = max(z4, jw8)
    lf7 = max(bd2, jw9)
    lf8 = max(jx0, bd6)
    lf9 = min(jx1, ad2)

    # Combine branches by max and min.
    # Used in later blocks: lg0, lg1, lg2, lg3, lg4, lg5, lg6, lg7, lg8, lg9.
    lg0 = min(ev6, jx2)
    lg1 = min(jx3, ew1)
    lg2 = min(jx4, cv5)
    lg3 = min(jx5, jx6)
    lg4 = max(bf2, jx8)
    lg5 = max(a0, jx9)
    lg6 = max(ey0, jy2)
    lg7 = max(jy4, cw9)
    lg8 = max(jy6, cy5)
    lg9 = min(a5, jy7)

    # Combine branches by max and min.
    # Used in later blocks: lh0, lh1, lh2, lh3, lh4, lh5, lh6, lh7, lh8, lh9.
    lh0 = min(c5, jz1)
    lh1 = min(ez8, jz3)
    lh2 = max(eu7, jw8)
    lh3 = min(jz5, bj0)
    lh4 = min(fa5, jz6)
    lh5 = min(gx2, jz8)
    lh6 = min(jy1, dc2)
    lh7 = min(jv4, cp8)
    lh8 = max(k4, ka0)
    lh9 = max(j7, ka1)

    # Combine branches by max and min.
    # Used in later blocks: li0, li1, li2, li3, li4, li5, li6, li7, li8, li9.
    li0 = max(dd1, ka2)
    li1 = min(ai3, ka3)
    li2 = min(da9, ka4)
    li3 = min(ii4, ka5)
    li4 = min(ka7, io4)
    li5 = max(ka8, bl6)
    li6 = min(jx4, de2)
    li7 = max(fd2, ka9)
    li8 = max(kb0, io8)
    li9 = min(kb2, fd9)

    # Combine branches by max and min.
    # Used in later blocks: lj0, lj1, lj2, lj3, lj4, lj5, lj6, lj7, lj8, lj9.
    lj0 = max(kb3, fe0)
    lj1 = max(be3, jx3)
    lj2 = max(bc6, jy4)
    lj3 = max(de0, kb5)
    lj4 = max(fe9, kb6)
    lj5 = min(kb2, gp8)
    lj6 = max(ff1, kb7)
    lj7 = max(be5, kb8)
    lj8 = max(gz9, kb9)
    lj9 = min(jx7, ip6)

    # Combine branches by max and min.
    # Used in later blocks: lk0, lk1, lk2, lk3, lk4, lk5, lk6, lk7, lk8, lk9.
    lk0 = min(ha2, kc0)
    lk1 = min(kb2, bo2)
    lk2 = max(b1, jy5)
    lk3 = min(kb3, iq0)
    lk4 = max(jy4, ax0)
    lk5 = max(kc4, fg2)
    lk6 = max(iq4, kc6)
    lk7 = max(ey7, kc7)
    lk8 = max(kc8, bo8)
    lk9 = max(kd0, kd1)

    # Combine branches by max and min.
    # Used in later blocks: ll0, ll1, ll2, ll3, ll4, ll5, ll6, ll7, ll8, ll9.
    ll0 = max(ir2, kd3)
    ll1 = min(kd4, kd5)
    ll2 = max(ah7, kd6)
    ll3 = max(jy4, ag5)
    ll4 = max(l0, kd8)
    ll5 = min(kb6, bi7)
    ll6 = min(bh3, kd9)
    ll7 = min(dc7, jz1)
    ll8 = min(ke0, it5)
    ll9 = min(k1, ke1)

    # Combine branches by max and min.
    # Used in later blocks: lm0, lm1, lm2, lm3, lm4, lm5, lm6, lm7, lm8, lm9.
    lm0 = min(fj4, ke2)
    lm1 = min(hd2, ke3)
    lm2 = min(fk1, ke4)
    lm3 = max(dj3, ke5)
    lm4 = min(bf3, ke6)
    lm5 = min(hd9, ke7)
    lm6 = min(ac0, jw8)
    lm7 = min(jy5, ke8)
    lm8 = min(hc9, ke9)
    lm9 = max(dn6, kf0)

    # Combine branches by max and min.
    # Used in later blocks: ln0, ln1, ln2, ln3, ln4, ln5, ln6, ln7, ln8, ln9.
    ln0 = max(kf1, iv0)
    ln1 = max(cx0, kd2)
    ln2 = max(kf2, kf3)
    ln3 = min(fm4, jz8)
    ln4 = min(ij2, kf4)
    ln5 = min(kd9, it8)
    ln6 = max(gu1, kf6)
    ln7 = min(bu4, ka7)
    ln8 = max(dp4, kf8)
    ln9 = min(g0, kf9)

    # Combine branches by max and min.
    # Used in later blocks: lo0, lo1, lo2, lo3, lo4, lo5, lo6, lo7, lo8, lo9.
    lo0 = max(cn0, kg0)
    lo1 = max(fo3, kg2)
    lo2 = max(kg3, r1)
    lo3 = min(kg5, fo6)
    lo4 = min(jw6, dq9)
    lo5 = min(bv7, kg6)
    lo6 = min(iw8, kg7)
    lo7 = max(be3, kg8)
    lo8 = min(kg9, ix3)
    lo9 = min(dn7, kh0)

    # Combine branches by max and min.
    # Used in later blocks: lp0, lp1, lp2, lp3, lp4, lp5, lp6, lp7, lp8, lp9.
    lp0 = min(kh2, kh3)
    lp1 = max(fp7, kh4)
    lp2 = min(jx0, fo5)
    lp3 = min(kh5, iu4)
    lp4 = max(fk8, kh6)
    lp5 = max(fq1, kh7)
    lp6 = min(kd4, hi2)
    lp7 = min(jw8, ao2)
    lp8 = max(ba2, kh8)
    lp9 = min(f6, kh9)

    # Combine branches by max and min.
    # Used in later blocks: lq0, lq1, lq2, lq3, lq4, lq5, lq6, lq7, lq8, lq9.
    lq0 = min(jv4, fq8)
    lq1 = min(kg8, iy8)
    lq2 = min(bx6, ki0)
    lq3 = max(ki1, bx7)
    lq4 = min(ki2, hj0)
    lq5 = max(x8, ki3)
    lq6 = max(gp5, ki4)
    lq7 = min(e9, kf1)
    lq8 = min(aw1, ki6)
    lq9 = min(jx1, fr3)

    # Combine branches by max and min.
    # Used in later blocks: lr0, lr1, lr2, lr3, lr4, lr5, lr6, lr7, lr8, lr9.
    lr0 = min(kj0, iy1)
    lr1 = max(kj1, hj9)
    lr2 = min(kj2, iz7)
    lr3 = max(ki5, dv2)
    lr4 = min(jy4, ft6)
    lr5 = max(ax6, kg5)
    lr6 = min(fd2, kj7)
    lr7 = max(fu5, kj9)
    lr8 = max(kk2, hm0)
    lr9 = min(bc1, kk4)

    # Combine branches by max and min.
    # Used in later blocks: lt0, lt1, lt2, lt3, lt4, lt5, lt6, lt7, lt8, lt9.
    lt0 = min(db4, kk6)
    lt1 = min(jv4, by7)
    lt2 = min(ax5, kb1)
    lt3 = min(eu6, kk7)
    lt4 = min(db4, kk9)
    lt5 = max(v6, kl0)
    lt6 = min(jc7, kl2)
    lt7 = min(fj7, kl7)
    lt8 = min(jw8, dl5)
    lt9 = max(ap5, km0)

    # Combine branches by max and min.
    # Used in later blocks: lu0, lu1, lu2, lu3, lu4, lu5, lu6, lu7, lu8, lu9.
    lu0 = max(co6, km1)
    lu1 = min(km3, je0)
    lu2 = min(km4, km5)
    lu3 = min(km6, ca3)
    lu4 = min(cu8, km7)
    lu5 = min(km8, hp5)
    lu6 = min(n5, km9)
    lu7 = min(dn5, kn1)
    lu8 = max(kn7, hq2)
    lu9 = min(bf0, ko2)

    # Combine branches by max and min.
    # Used in later blocks: lv0, lv1, lv2, lv3, lv4, lv5, lv6, lv7, lv8, lv9.
    lv0 = min(kf9, hr4)
    lv1 = min(ko4, jg0)
    lv2 = min(jb8, ko5)
    lv3 = max(o4, ko6)
    lv4 = max(iu4, ko7)
    lv5 = max(ko8, cb2)
    lv6 = max(db9, ko9)
    lv7 = max(df3, kp0)
    lv8 = max(g3, kj2)
    lv9 = min(kp4, cb6)

    # Combine branches by max and min.
    # Used in later blocks: lw0, lw1, lw2, lw3, lw4, lw5, lw6, lw7, lw8, lw9.
    lw0 = min(io4, ke8)
    lw1 = min(kb3, ht1)
    lw2 = min(jy5, eb0)
    lw3 = min(bo9, kp6)
    lw4 = max(aw2, kg6)
    lw5 = min(cl7, kh0)
    lw6 = max(gt9, kp7)
    lw7 = max(bf8, jw3)
    lw8 = min(kq1, kq2)
    lw9 = min(ki6, ec0)

    # Combine branches by max and min.
    # Used in later blocks: lx0, lx1, lx2, lx3, lx4, lx5, lx6, lx7, lx8, lx9.
    lx0 = max(kg9, gr4)
    lx1 = min(kq4, cc3)
    lx2 = min(dc6, kj3)
    lx3 = max(jv4, kh9)
    lx4 = max(dm4, kr0)
    lx5 = max(ap5, ko7)
    lx6 = min(bb7, kn6)
    lx7 = max(kl1, kr4)
    lx8 = max(df1, kr5)
    lx9 = min(bg2, kj7)

    # Combine branches by max and min.
    # Used in later blocks: ly0, ly1, ly2, ly3, ly4, ly5, ly6, ly7, ly8, ly9.
    ly0 = max(di8, kr9)
    ly1 = min(jv6, gc2)
    ly2 = min(aa6, kd2)
    ly3 = min(p3, kt3)
    ly4 = max(jg6, kt7)
    ly5 = max(bo9, kr7)
    ly6 = max(bd5, kn5)
    ly7 = min(ku1, cd0)
    ly8 = min(fl6, kq0)
    ly9 = max(ku3, gd1)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: lz0, lz1, lz2, lz3, lz4, lz5, lz6, lz7, lz8, lz9.
    lz0 = min(dp9, ku5)
    lz1 = min(bx0, kp7)
    lz2 = max(bv4, ku7)
    lz3 = max(cn8, ku5)
    lz4 = kg3 - a2
    lz5 = max(bq4, kh1)
    lz6 = max(ka7, ku9)
    lz7 = min(kp9, ge7)
    lz8 = max(ka8, kv3)
    lz9 = min(kh1, hy7)

    # Combine branches by max and min.
    # Used in later blocks: ma0, ma1, ma2, ma3, ma4, ma5, ma6, ma7, ma8, ma9.
    ma0 = max(kv4, gf5)
    ma1 = min(ay0, kl2)
    ma2 = min(ij6, ke3)
    ma3 = min(dj7, kv8)
    ma4 = min(ke3, kv9)
    ma5 = max(kw0, cf9)
    ma6 = min(cg0, kw1)
    ma7 = min(dc1, kw2)
    ma8 = min(x3, kw2)
    ma9 = min(jx7, eh3)

    # Combine branches by max and min.
    # Used in later blocks: mb0, mb1, mb2, mb3, mb4, mb5, mb6, mb7, mb8, mb9.
    mb0 = min(bf7, kg0)
    mb1 = min(km4, iy9)
    mb2 = max(ji0, kw8)
    mb3 = min(kw9, cg2)
    mb4 = min(f6, kx0)
    mb5 = min(kx1, jn2)
    mb6 = min(ke6, bz4)
    mb7 = min(kj5, jn4)
    mb8 = max(kb2, ad2)
    mb9 = min(ko2, jo0)

    # Combine branches by max and min.
    # Used in later blocks: mc0, mc1, mc2, mc3, mc4, mc5, mc6, mc7, mc8, mc9.
    mc0 = max(jl3, kx6)
    mc1 = max(kf9, ko8)
    mc2 = min(kx7, kx8)
    mc3 = min(km8, ib3)
    mc4 = min(j0, kl9)
    mc5 = max(ew8, ky1)
    mc6 = max(ky2, cg9)
    mc7 = max(kv8, eb4)
    mc8 = min(kw7, gi2)
    mc9 = min(ki5, ib6)

    # Combine branches by max and min.
    # Used in later blocks: md0, md1, md2, md3, md4, md5, md6, md7, md8, md9.
    md0 = max(jz6, hn2)
    md1 = max(y0, ky6)
    md2 = min(df9, kx7)
    md3 = max(kz0, ek4)
    md4 = max(jy3, hb6)
    md5 = max(di7, kz4)
    md6 = min(ii5, kz6)
    md7 = min(eg4, kz8)
    md8 = max(kf2, fr5)
    md9 = min(ia7, kw0)

    # Combine branches by max and min.
    # Used in later blocks: me0, me1, me2, me3, me4, me5, me6, me7, me8, me9.
    me0 = max(kk1, fp9)
    me1 = max(x9, kb6)
    me2 = min(km4, ic9)
    me3 = max(jv9, fi1)
    me4 = min(kh5, hw0)
    me5 = max(kd2, gk4)
    me6 = min(kj7, la5)
    me7 = max(jw5, ki5)
    me8 = min(bb4, jw8)
    me9 = min(km6, id8)

    # Combine branches by max and min.
    # Used in later blocks: mf0, mf1, mf2, mf3, mf4, mf5, mf6, mf7, mf8, mf9.
    mf0 = max(jx2, cu4)
    mf1 = min(kv8, dx8)
    mf2 = min(ai8, kt3)
    mf3 = max(ka8, lb0)
    mf4 = min(am8, ko7)
    mf5 = min(jw7, aq4)
    mf6 = max(bl1, kk0)
    mf7 = min(kv8, lb4)
    mf8 = max(aa5, lb6)
    mf9 = min(iy2, lb7)

    # Combine branches by max and min.
    # Used in later blocks: mg0, mg1, mg2, mg3, mg4, mg5, mg6, mg7, mg8, mg9.
    mg0 = min(kb2, jr6)
    mg1 = min(o6, ko7)
    mg2 = min(au6, la4)
    mg3 = max(bl9, lc0)
    mg4 = max(au2, kr3)
    mg5 = max(gb5, lc3)
    mg6 = max(dj3, lc4)
    mg7 = max(w6, la9)
    mg8 = min(ke4, jt2)
    mg9 = min(dn0, lc8)

    # Combine branches by max and min.
    # Used in later blocks: mh0, mh1, mh2, mh3, mh4, mh5, mh6, mh7, mh8, mh9.
    mh0 = max(jy3, lc9)
    mh1 = min(jr6, ld0)
    mh2 = min(gt2, kc6)
    mh3 = max(er9, km0)
    mh4 = max(ij6, kk3)
    mh5 = min(jw8, ld3)
    mh6 = min(af7, kx9)
    mh7 = min(iq5, km6)
    mh8 = max(kg9, hc8)
    mh9 = min(jd6, ld7)

    # Combine branches by max and min.
    # Used in later blocks: mi0, mi1, mi2, mi3, mi4, mi5, mi6, mi7, mi8, mi9.
    mi0 = max(ld8, go1)
    mi1 = min(jt6, le2)
    mi2 = max(o5, la5)
    mi3 = min(le3, ju6)
    mi4 = min(fr8, le5)
    mi5 = max(kf2, ju8)
    mi6 = min(kq1, ju3)
    mi7 = max(df7, le6)
    mi8 = min(eu5, ku8)
    mi9 = min(hc2, kk5)

    # Combine branches by max and min.
    # Used in later blocks: mj0, mj1, mj2, mj3, mj4, mj5, mj6, mj7, mj8, mj9.
    mj0 = max(jx2, eg2)
    mj1 = min(jx7, le7)
    mj2 = max(i0, ku3)
    mj3 = max(le8, jv5)
    mj4 = min(le9, cm9)
    mj5 = max(lf0, gq4)
    mj6 = min(lf1, jw1)
    mj7 = max(gq9, lf2)
    mj8 = min(lf3, ij3)
    mj9 = min(aa1, lf4)

    # Combine branches by max and min.
    # Used in later blocks: mk0, mk1, mk2, mk3, mk4, mk5, mk6, mk7, mk8, mk9.
    mk0 = max(ab1, lf5)
    mk1 = min(jw7, lf6)
    mk2 = min(lf7, gt5)
    mk3 = min(bc6, lf8)
    mk4 = min(ev5, lf9)
    mk5 = min(lg1, ew2)
    mk6 = min(ij9, lg2)
    mk7 = min(ba4, lg3)
    mk8 = min(ew6, lg4)
    mk9 = min(bf4, lg5)

    # Combine branches by max and min.
    # Used in later blocks: ml0, ml1, ml2, ml3, ml4, ml5, ml6, ml7, ml8, ml9.
    ml0 = max(lf5, ex3)
    ml1 = max(ex5, lg6)
    ml2 = min(lg7, ey4)
    ml3 = min(l1, lg8)
    ml4 = max(lg9, jy8)
    ml5 = min(ag1, lh1)
    ml6 = max(l1, lh2)
    ml7 = min(ag8, lh4)
    ml8 = max(bj9, lh5)
    ml9 = max(lh6, jz9)

    # Combine branches by max and min.
    # Used in later blocks: mm0, mm1, mm2, mm3, mm4, mm5, mm6, mm7, mm8, mm9.
    mm0 = max(lh7, gx6)
    mm1 = max(bf4, lh8)
    mm2 = min(m8, lh9)
    mm3 = min(li0, li1)
    mm4 = min(li2, in9)
    mm5 = max(li3, ka6)
    mm6 = min(cx4, li4)
    mm7 = min(av2, li5)
    mm8 = min(li6, gy6)
    mm9 = max(de4, li7)

    # Combine branches by max and min.
    # Used in later blocks: mn0, mn1, mn2, mn3, mn4, mn5, mn6, mn7, mn8, mn9.
    mn0 = max(lg6, fd5)
    mn1 = min(li9, lj0)
    mn2 = max(y1, li9)
    mn3 = min(cp9, lj2)
    mn4 = min(li2, bn0)
    mn5 = min(ac3, lj4)
    mn6 = min(bn6, lj7)
    mn7 = min(l5, le9)
    mn8 = max(cy2, lk0)
    mn9 = min(lk1, kc1)

    # Combine branches by max and min.
    # Used in later blocks: mo0, mo1, mo2, mo3, mo4, mo5, mo6, mo7, mo8, mo9.
    mo0 = min(kc3, lk3)
    mo1 = min(bo6, lk5)
    mo2 = min(lk8, fg5)
    mo3 = min(fh1, lk9)
    mo4 = min(kd2, ll0)
    mo5 = min(f5, lk1)
    mo6 = min(bi7, ll4)
    mo7 = max(n5, ll6)
    mo8 = max(ll7, bp9)
    mo9 = min(et2, lk4)

    # Combine branches by max and min.
    # Used in later blocks: mp0, mp1, mp2, mp3, mp4, mp5, mp6, mp7, mp8, mp9.
    mp0 = max(av9, ll6)
    mp1 = min(lm0, fj7)
    mp2 = max(s3, lm1)
    mp3 = min(cl6, lh4)
    mp4 = max(fk5, lm5)
    mp5 = max(ah0, lm6)
    mp6 = min(lh8, iu5)
    mp7 = min(dc7, lm9)
    mp8 = min(fm0, ln1)
    mp9 = min(in1, ln2)

    # Combine branches by max and min.
    # Used in later blocks: mq0, mq1, mq2, mq3, mq4, mq5, mq6, mq7, mq8, mq9.
    mq0 = max(ez2, ln3)
    mq1 = max(cx6, ln5)
    mq2 = min(do7, ln6)
    mq3 = min(lm3, ln7)
    mq4 = min(bu6, ln8)
    mq5 = max(w5, ln9)
    mq6 = max(lo0, q9)
    mq7 = min(lo1, lo2)
    mq8 = min(lo3, lo4)
    mq9 = max(le9, ix0)

    # Combine branches by max and min.
    # Used in later blocks: mr0, mr1, mr2, mr3, mr4, mr5, mr6, mr7, mr8, mr9.
    mr0 = min(lo7, lo8)
    mr1 = min(ll7, fp1)
    mr2 = max(br7, lo9)
    mr3 = max(lf8, ix8)
    mr4 = max(lp3, fp8)
    mr5 = min(lk7, ao0)
    mr6 = min(kf9, lp8)
    mr7 = max(lp9, dt7)
    mr8 = max(gz9, lq0)
    mr9 = max(ik8, lq1)

    # Combine branches by max and min.
    # Used in later blocks: mt0, mt1, mt2, mt3, mt4, mt5, mt6, mt7, mt8, mt9.
    mt0 = max(ah3, lq2)
    mt1 = max(bg6, lq4)
    mt2 = min(lq6, ki5)
    mt3 = max(y5, lq7)
    mt4 = min(cn8, lq9)
    mt5 = min(lm3, hj2)
    mt6 = min(lm0, lr0)
    mt7 = min(lr1, du5)
    mt8 = max(lf3, hk2)
    mt9 = max(dc0, lr2)

    # Combine branches by max and min.
    # Used in later blocks: mu0, mu1, mu2, mu3, mu4, mu5, mu6, mu7, mu8, mu9.
    mu0 = max(al0, lr4)
    mu1 = min(lk2, hk6)
    mu2 = min(k5, ln6)
    mu3 = min(li6, by4)
    mu4 = min(dd1, lr6)
    mu5 = min(lr7, hl5)
    mu6 = max(lf3, dw2)
    mu7 = max(cy3, lr8)
    mu8 = max(a1, lj2)
    mu9 = max(db3, lr9)

    # Combine branches by max and min.
    # Used in later blocks: mv0, mv1, mv2, mv3, mv4, mv5, mv6, mv7, mv8, mv9.
    mv0 = min(lh4, hm4)
    mv1 = min(lt0, lt1)
    mv2 = max(lj4, hb1)
    mv3 = max(lt3, kk8)
    mv4 = max(lt4, hm6)
    mv5 = max(ha7, lr8)
    mv6 = min(lt6, kh5)
    mv7 = max(lf9, fk8)
    mv8 = max(lh4, bz2)
    mv9 = min(lj4, fv8)

    # Combine branches by max and min.
    # Used in later blocks: mw0, mw1, mw2, mw3, mw4, mw5, mw6, mw7, mw8, mw9.
    mw0 = min(lf7, ex6)
    mw1 = max(ab5, lt7)
    mw2 = min(lf3, iu6)
    mw3 = min(iu5, lt8)
    mw4 = min(li2, fw4)
    mw5 = min(ep9, lt0)
    mw6 = min(lu0, dy5)
    mw7 = min(lf6, fx0)
    mw8 = max(eu7, lu1)
    mw9 = max(bi8, lu2)

    # Combine branches by max and min.
    # Used in later blocks: mx0, mx1, mx2, mx3, mx4, mx5, mx6, mx7, mx8, mx9.
    mx0 = max(v6, lu5)
    mx1 = max(fg6, lu6)
    mx2 = min(ha4, lt3)
    mx3 = max(a1, lu7)
    mx4 = max(lj1, d9)
    mx5 = max(u5, lq9)
    mx6 = min(aw2, lq9)
    mx7 = min(cp7, lq1)
    mx8 = min(lv1, hr6)
    mx9 = max(lv3, fz6)

    # Combine branches by max and min.
    # Used in later blocks: my0, my1, my2, my3, my4, my5, my6, my7, my8, my9.
    my0 = min(ao1, lv5)
    my1 = min(lm2, hr8)
    my2 = min(g3, lv7)
    my3 = max(lv8, d9)
    my4 = max(ha3, lw1)
    my5 = min(lg7, lw2)
    my6 = max(eb3, lw3)
    my7 = max(a0, lj2)
    my8 = min(lt8, lw4)
    my9 = min(ad1, lw5)

    # Combine branches by max and min.
    # Used in later blocks: mz0, mz1, mz2, mz3, mz4, mz5, mz6, mz7, mz8, mz9.
    mz0 = min(lw8, eb9)
    mz1 = max(lw8, jh1)
    mz2 = min(lx0, ht7)
    mz3 = min(il8, lh4)
    mz4 = min(cq7, lx3)
    mz5 = max(lk7, hu5)
    mz6 = min(lx4, kr1)
    mz7 = min(lj1, fv0)
    mz8 = min(ll0, hu6)
    mz9 = max(k0, lx5)

    # Combine branches by max and min.
    # Used in later blocks: na0, na1, na2, na3, na4, na5, na6, na7, na8, na9.
    na0 = max(bp6, lx6)
    na1 = max(lw1, ga8)
    na2 = min(lj4, il1)
    na3 = max(k2, li6)
    na4 = min(hk4, lx7)
    na5 = min(dx6, ly0)
    na6 = max(du8, lo0)
    na7 = min(ly1, hw0)
    na8 = max(ly2, ly3)
    na9 = max(bb3, lj2)

    # Combine branches by max and min.
    # Used in later blocks: nb0, nb1, nb2, nb3, nb4, nb5, nb6, nb7, nb8, nb9.
    nb0 = min(av1, ly4)
    nb1 = min(li2, db5)
    nb2 = max(gc6, ly6)
    nb3 = max(lt6, kt9)
    nb4 = min(bc1, lr2)
    nb5 = min(lr5, ke8)
    nb6 = max(le8, jd1)
    nb7 = max(cq1, ly9)
    nb8 = min(ly4, lz0)
    nb9 = min(ku6, lz1)

    # Combine branches by max and min.
    # Used in later blocks: nc0, nc1, nc2, nc3, nc4, nc5, nc6, nc7, nc8, nc9.
    nc0 = min(lv8, gd8)
    nc1 = max(lo0, ef6)
    nc2 = max(lz3, jk9)
    nc3 = max(bu2, lz4)
    nc4 = min(lz5, jl0)
    nc5 = min(fi2, lz6)
    nc6 = max(cd9, lz7)
    nc7 = min(ij6, lz8)
    nc8 = max(bv6, lw9)
    nc9 = min(km6, ma2)

    # Combine branches by max and min.
    # Used in later blocks: nd0, nd1, nd2, nd3, nd4, nd5, nd6, nd7, nd8, nd9.
    nd0 = min(ar6, ma5)
    nd1 = max(bt4, ma6)
    nd2 = min(cz5, lm7)
    nd3 = max(jv8, ma7)
    nd4 = max(bx7, ma8)
    nd5 = max(gf9, ma9)
    nd6 = min(le8, kw4)
    nd7 = min(bq5, ma0)
    nd8 = min(lw7, gg2)
    nd9 = max(ew5, lt6)

    # Combine branches by max and min.
    # Used in later blocks: ne0, ne1, ne2, ne3, ne4, ne5, ne6, ne7, ne8, ne9.
    ne0 = min(cv9, lt0)
    ne1 = min(lk8, mb5)
    ne2 = max(t6, lz3)
    ne3 = max(u5, mb7)
    ne4 = min(ll2, ia4)
    ne5 = min(lt6, gh2)
    ne6 = min(lf9, fn3)
    ne7 = max(lv8, ia9)
    ne8 = min(h7, mc0)
    ne9 = max(ew6, mc2)

    # Combine branches by max and min.
    # Used in later blocks: nf0, nf1, nf2, nf3, nf4, nf5, nf6, nf7, nf8, nf9.
    nf0 = min(ly1, jo3)
    nf1 = max(ae1, mc4)
    nf2 = max(u6, lw5)
    nf3 = min(fl9, lx5)
    nf4 = max(bi2, lg9)
    nf5 = min(ly6, mc6)
    nf6 = min(mc7, mc8)
    nf7 = max(lf8, mc9)
    nf8 = min(k0, lg1)
    nf9 = max(fe0, ll2)

    # Combine branches by max and min.
    # Used in later blocks: ng0, ng1, ng2, ng3, ng4, ng5, ng6, ng7, ng8, ng9.
    ng0 = min(gh8, md0)
    ng1 = min(lq4, gi8)
    ng2 = max(bw9, lt3)
    ng3 = min(kr7, lv3)
    ng4 = max(fm4, md1)
    ng5 = max(ly4, mb6)
    ng6 = min(fc4, lz3)
    ng7 = min(lx6, ek3)
    ng8 = min(gq6, md3)
    ng9 = max(bp8, lx6)

    # Combine branches by max and min.
    # Used in later blocks: nh0, nh1, nh2, nh3, nh4, nh5, nh6, nh7, nh8, nh9.
    nh0 = min(ev2, lj2)
    nh1 = min(lv1, kz7)
    nh2 = min(jb0, mb9)
    nh3 = min(kh9, lt3)
    nh4 = min(me3, la1)
    nh5 = min(aw0, me5)
    nh6 = min(ev4, lz6)
    nh7 = max(me9, gl0)
    nh8 = min(hu7, mf0)
    nh9 = max(gp5, lm3)

    # Combine branches by max and min.
    # Used in later blocks: ni0, ni1, ni2, ni3, ni4, ni5, ni6, ni7, ni8, ni9.
    ni0 = min(lv1, jr1)
    ni1 = min(lx3, la9)
    ni2 = max(bf0, mf1)
    ni3 = min(iw3, mf3)
    ni4 = min(me5, ie3)
    ni5 = max(lh6, lb1)
    ni6 = max(dc6, mf5)
    ni7 = min(v6, lf5)
    ni8 = max(dt5, lx6)
    ni9 = max(mf9, gm3)

    # Combine branches by max and min.
    # Used in later blocks: nj0, nj1, nj2, nj3, nj4, nj5, nj6, nj7, nj8, nj9.
    nj0 = max(bf0, mg0)
    nj1 = min(fq5, lu5)
    nj2 = max(lx4, cj0)
    nj3 = min(li2, lb8)
    nj4 = max(kb0, lk8)
    nj5 = max(av7, mb5)
    nj6 = min(gq9, mg6)
    nj7 = min(lh4, lg6)
    nj8 = max(o1, lh1)
    nj9 = max(aw1, lv0)

    # Combine branches by max and min.
    # Used in later blocks: nk0, nk1, nk2, nk3, nk4, nk5, nk6, nk7, nk8, nk9.
    nk0 = max(ae4, mg8)
    nk1 = max(dp4, mh1)
    nk2 = max(db8, mh2)
    nk3 = min(ax3, mh3)
    nk4 = min(lq6, if5)
    nk5 = min(v1, mh8)
    nk6 = min(dv5, md1)
    nk7 = max(z9, lq1)
    nk8 = min(fz9, mi0)
    nk9 = max(lk8, ju5)

    # Combine branches by max and min.
    # Used in later blocks: nl0, nl1, nl2, nl3, nl4, nl5, nl6, nl7, nl8, nl9.
    nl0 = max(dx6, lw5)
    nl1 = max(lj2, ct1)
    nl2 = max(cl3, mi4)
    nl3 = max(bi1, le8)
    nl4 = max(bt4, mi6)
    nl5 = min(il0, mj0)
    nl6 = min(gq0, mj2)
    nl7 = max(mj5, cn6)
    nl8 = min(jv9, mj6)
    nl9 = max(gp5, mj8)

    # Combine branches by max and min.
    # Used in later blocks: nm0, nm1, nm2, nm3, nm4, nm5, nm6, nm7, nm8, nm9.
    nm0 = max(gq7, mk0)
    nm1 = min(cr1, mk1)
    nm2 = max(co9, mk2)
    nm3 = max(mk5, gu0)
    nm4 = max(f5, mk7)
    nm5 = max(mk8, bf3)
    nm6 = max(a4, mk9)
    nm7 = min(ae7, ml0)
    nm8 = min(cx6, mk9)
    nm9 = min(ml1, il2)

    # Combine branches by max and min.
    # Used in later blocks: nn0, nn1, nn2, nn3, nn4, nn5, nn6, nn7, nn8, nn9.
    nn0 = min(ij1, ml2)
    nn1 = min(ml3, cy6)
    nn2 = min(ml4, gv7)
    nn3 = min(bi1, ml3)
    nn4 = min(ab5, ml5)
    nn5 = min(av5, ml6)
    nn6 = max(u7, mk7)
    nn7 = min(mj5, lh3)
    nn8 = max(ba2, ml7)
    nn9 = min(fb2, ml8)

    # Combine branches by max and min.
    # Used in later blocks: no0, no1, no2, no3, no4, no5, no6, no7, no8, no9.
    no0 = max(bf4, mm0)
    no1 = min(cm3, mm1)
    no2 = max(av2, mm2)
    no3 = min(mm5, ai4)
    no4 = max(bb2, mm6)
    no5 = min(gy4, mm7)
    no6 = max(g7, mm8)
    no7 = min(bl8, mn0)
    no8 = max(s9, mn1)
    no9 = max(bd5, mn3)

    # Combine branches by max and min.
    # Used in later blocks: np0, np1, np2, np3, np4, np5, np6, np7, np8, np9.
    np0 = max(g3, mn4)
    np1 = max(gz7, mn5)
    np2 = max(dg8, mn6)
    np3 = min(b1, mn8)
    np4 = min(mn9, lk2)
    np5 = max(ay2, mo0)
    np6 = min(fc2, mo1)
    np7 = max(di5, mo2)
    np8 = max(bi1, mn2)
    np9 = max(mn9, fh3)

    # Combine branches by max and min.
    # Used in later blocks: nq0, nq1, nq2, nq3, nq4, nq5, nq6, nq7, nq8, nq9.
    nq0 = max(ez7, mo4)
    nq1 = max(ir8, mo6)
    nq2 = max(mo6, ex8)
    nq3 = min(mo8, it0)
    nq4 = min(dj4, mp0)
    nq5 = min(lf3, mp1)
    nq6 = min(mp2, it9)
    nq7 = min(ae1, mp3)
    nq8 = min(mp4, he0)
    nq9 = min(iu4, mp5)

    # Combine branches by max and min.
    # Used in later blocks: nr0, nr1, nr2, nr3, nr4, nr5, nr6, nr7, nr8, nr9.
    nr0 = min(a4, mp6)
    nr1 = min(mm0, ev1)
    nr2 = max(mp8, he8)
    nr3 = min(g0, mq1)
    nr4 = max(q7, mq2)
    nr5 = max(av1, mn9)
    nr6 = min(mp6, mq3)
    nr7 = max(n5, mm7)
    nr8 = max(ak9, mq4)
    nr9 = min(ae1, mk8)

    # Combine branches by max and min.
    # Used in later blocks: nt0, nt1, nt2, nt3, nt4, nt5, nt6, nt7, nt8, nt9.
    nt0 = max(mq5, bu9)
    nt1 = min(f6, mp0)
    nt2 = min(bv5, mq7)
    nt3 = max(df7, mq8)
    nt4 = max(mq9, hh3)
    nt5 = min(mn2, bt5)
    nt6 = min(an8, mr4)
    nt7 = max(v7, mr6)
    nt8 = min(mr7, iy6)
    nt9 = min(mm5, ah7)

    # Combine branches by max and min.
    # Used in later blocks: nu0, nu1, nu2, nu3, nu4, nu5, nu6, nu7, nu8, nu9.
    nu0 = max(w3, mt2)
    nu1 = min(mp6, bx9)
    nu2 = max(mt5, ki9)
    nu3 = min(mr3, iz2)
    nu4 = max(cn8, mt7)
    nu5 = max(mt8, ke0)
    nu6 = max(au2, mj4)
    nu7 = min(mt9, iu7)
    nu8 = min(lh2, mq2)
    nu9 = max(di8, mu2)

    # Combine branches by max and min.
    # Used in later blocks: nv0, nv1, nv2, nv3, nv4, nv5, nv6, nv7, nv8, nv9.
    nv0 = min(mr9, ja5)
    nv1 = min(lr5, mu3)
    nv2 = max(mq4, ja7)
    nv3 = max(mq6, dv6)
    nv4 = max(lq6, mu5)
    nv5 = min(mr3, mu6)
    nv6 = max(ay0, mo1)
    nv7 = min(p9, mu8)
    nv8 = max(b3, mu9)
    nv9 = max(g3, mv0)

    # Combine branches by max and min.
    # Used in later blocks: nw0, nw1, nw2, nw3, nw4, nw5, nw6, nw7, nw8, nw9.
    nw0 = max(c2, mv1)
    nw1 = max(dm7, mv3)
    nw2 = max(ip4, mv6)
    nw3 = min(mv8, jc9)
    nw4 = max(mw0, hn5)
    nw5 = max(dc6, mw2)
    nw6 = min(lh1, mw4)
    nw7 = min(mw7, km2)
    nw8 = min(jd9, mw8)
    nw9 = min(mw9, hp0)

    # Combine branches by max and min.
    # Used in later blocks: nx0, nx1, nx2, nx3, nx4, nx5, nx6, nx7, nx8, nx9.
    nx0 = min(fq6, mw2)
    nx1 = min(mk8, lu3)
    nx2 = max(mr1, ca4)
    nx3 = min(mp6, al2)
    nx4 = min(fo9, mj4)
    nx5 = max(mn3, gy4)
    nx6 = max(h1, mk0)
    nx7 = min(mx1, kn0)
    nx8 = min(ml2, je9)
    nx9 = min(n5, mu8)

    # Combine branches by max and min.
    # Used in later blocks: ny0, ny1, ny2, ny3, ny4, ny5, ny6, ny7, ny8, ny9.
    ny0 = min(jf2, mx3)
    ny1 = min(ea0, mx4)
    ny2 = max(mu8, fv9)
    ny3 = max(ea2, mx7)
    ny4 = max(mo1, je0)
    ny5 = max(mx8, lv2)
    ny6 = max(mv5, j1)
    ny7 = min(eu2, mu1)
    ny8 = min(av3, mu7)
    ny9 = max(mn5, af3)

    # Combine branches by max and min.
    # Used in later blocks: nz0, nz1, nz2, nz3, nz4, nz5, nz6, nz7, nz8, nz9.
    nz0 = min(my8, ht2)
    nz1 = min(mm8, cr5)
    nz2 = max(cv5, mz0)
    nz3 = min(mm4, mz0)
    nz4 = max(mn5, ec1)
    nz5 = max(mz3, kq6)
    nz6 = min(ka8, my7)
    nz7 = max(ba5, mz4)
    nz8 = min(mz5, kq9)
    nz9 = min(mu9, dw8)

    # Combine branches by max and min.
    # Used in later blocks: oa0, oa1, oa2, oa3, oa4, oa5, oa6, oa7, oa8, oa9.
    oa0 = max(ec4, mz6)
    oa1 = max(co3, mw2)
    oa2 = max(ga7, mz8)
    oa3 = min(mz9, kr3)
    oa4 = max(bb7, na2)
    oa5 = min(mr7, ga9)
    oa6 = max(fe0, na4)
    oa7 = min(mj9, ji5)
    oa8 = max(ac4, mr6)
    oa9 = max(ba0, na6)

    # Combine branches by max and min.
    # Used in later blocks: ob0, ob1, ob2, ob3, ob4, ob5, ob6, ob7, ob8, ob9.
    ob0 = min(ff0, mn1)
    ob1 = max(t2, na7)
    ob2 = min(na9, kt5)
    ob3 = max(bk3, nb0)
    ob4 = min(jw3, mp3)
    ob5 = min(lf3, nb4)
    ob6 = min(nb6, hx0)
    ob7 = min(nb7, hx3)
    ob8 = max(co5, mw0)
    ob9 = min(mq7, ce1)

    # Combine branches by max and min.
    # Used in later blocks: oc0, oc1, oc2, oc3, oc4, oc5, oc6, oc7, oc8, oc9.
    oc0 = min(gq0, nc3)
    oc1 = max(bt7, nc4)
    oc2 = max(kc8, nc5)
    oc3 = min(dl0, mr1)
    oc4 = max(bj8, my2)
    oc5 = min(nc4, hy3)
    oc6 = min(fo2, mq8)
    oc7 = max(mm2, cf6)
    oc8 = min(nd3, kw3)
    oc9 = max(mp0, nd4)

    # Combine branches by max and min.
    # Used in later blocks: od0, od1, od2, od3, od4, od5, od6, od7, od8, od9.
    od0 = min(bo5, nd5)
    od1 = max(cn0, nd6)
    od2 = min(m3, nd8)
    od3 = max(be3, mm5)
    od4 = min(ne2, mb6)
    od5 = max(mp3, ia6)
    od6 = max(ax7, ne6)
    od7 = max(mp7, cg7)
    od8 = min(cv5, ne7)
    od9 = min(na4, jd2)

    # Combine branches by max and min.
    # Used in later blocks: oe0, oe1, oe2, oe3, oe4, oe5, oe6, oe7, oe8, oe9.
    oe0 = min(aa7, ne2)
    oe1 = min(jd7, mv8)
    oe2 = min(ku2, ne9)
    oe3 = max(lt2, nf0)
    oe4 = min(mk5, le8)
    oe5 = min(jw0, ml1)
    oe6 = min(mu1, mc3)
    oe7 = min(mu1, kx9)
    oe8 = min(a8, mv6)
    oe9 = max(ml2, kn5)

    # Combine branches by max and min.
    # Used in later blocks: of0, of1, of2, of3, of4, of5, of6, of7, of8, of9.
    of0 = min(nf1, nf2)
    of1 = max(ev6, nf6)
    of2 = min(nf7, ky3)
    of3 = min(mn6, jo7)
    of4 = max(u4, mt9)
    of5 = min(cq0, mm6)
    of6 = max(ey2, ng1)
    of7 = min(ky5, ng2)
    of8 = min(mr6, ji8)
    of9 = min(ki1, ng4)

    # Combine branches by max and min.
    # Used in later blocks: og0, og1, og2, og3, og4, og5, og6, og7, og8, og9.
    og0 = max(ad1, my7)
    og1 = max(jb0, ng6)
    og2 = min(mp6, ic3)
    og3 = max(dc7, ng7)
    og4 = min(ey6, ng8)
    og5 = max(ki5, nh0)
    og6 = min(mu5, ng8)
    og7 = min(mu5, kz5)
    og8 = min(nb0, nh1)
    og9 = max(ea2, nh2)

    # Combine branches by max and min.
    # Used in later blocks: oh0, oh1, oh2, oh3, oh4, oh5, oh6, oh7, oh8, oh9.
    oh0 = min(mn8, gy5)
    oh1 = min(ij9, nh3)
    oh2 = min(mq5, me1)
    oh3 = min(mj4, el8)
    oh4 = max(nh5, gk5)
    oh5 = min(mv3, gk7)
    oh6 = max(ab5, mq9)
    oh7 = min(mr7, id4)
    oh8 = min(dp7, mw3)
    oh9 = max(iq7, nf0)

    # Combine branches by max and min.
    # Used in later blocks: oi0, oi1, oi2, oi3, oi4, oi5, oi6, oi7, oi8, oi9.
    oi0 = min(id9, my8)
    oi1 = max(l0, mw3)
    oi2 = min(mk1, n1)
    oi3 = max(i0, nf0)
    oi4 = min(ni2, mf2)
    oi5 = min(bi3, mt8)
    oi6 = max(ao9, ni3)
    oi7 = min(mq2, gl8)
    oi8 = min(ay7, ni6)
    oi9 = min(d0, ni9)

    # Combine branches by max and min.
    # Used in later blocks: oj0, oj1, oj2, oj3, oj4, oj5, oj6, oj7, oj8, oj9.
    oj0 = min(de1, nj0)
    oj1 = min(n5, nj2)
    oj2 = max(mo1, nb4)
    oj3 = min(mr7, ft6)
    oj4 = min(bw8, nj4)
    oj5 = max(gr4, nj6)
    oj6 = min(nk0, lc7)
    oj7 = max(ay2, nk3)
    oj8 = min(mk1, nk4)
    oj9 = min(mj3, km6)

    # Combine branches by max and min.
    # Used in later blocks: ok0, ok1, ok2, ok3, ok4, ok5, ok6, ok7, ok8, ok9.
    ok0 = max(al9, nk6)
    ok1 = min(nk7, ld5)
    ok2 = max(mn9, go0)
    ok3 = min(ab0, mp7)
    ok4 = min(ml1, kk6)
    ok5 = min(jw6, ml1)
    ok6 = min(li5, nl1)
    ok7 = min(mr6, ih3)
    ok8 = max(mp8, en4)
    ok9 = max(mm8, ai1)

    # Combine branches by max and min.
    # Used in later blocks: ol0, ol1, ol2, ol3, ol4, ol5, ol6, ol7, ol8, ol9.
    ol0 = min(et6, mw2)
    ol1 = min(ip8, mp7)
    ol2 = min(fo1, nl4)
    ol3 = min(co1, mu3)
    ol4 = max(nl7, aw6)
    ol5 = min(gq5, nl8)
    ol6 = min(mj7, nl9)
    ol7 = min(ax1, nm1)
    ol8 = min(ac3, nm2)
    ol9 = min(cu4, nm3)

    # Combine branches by max and min.
    # Used in later blocks: om0, om1, om2, om3, om4, om5, om6, om7, om8, om9.
    om0 = max(g8, nm4)
    om1 = min(eu0, nm5)
    om2 = max(ae0, nm6)
    om3 = max(cu9, nm7)
    om4 = max(nm8, gv2)
    om5 = max(n2, nm9)
    om6 = min(nm0, i1)
    om7 = max(bh0, nn1)
    om8 = min(nn2, jy9)
    om9 = min(d5, nl7)

    # Combine branches by max and min.
    # Used in later blocks: on0, on1, on2, on3, on4, on5, on6, on7, on8, on9.
    on0 = max(jz2, nn4)
    on1 = max(eq6, nn5)
    on2 = min(nn6, da6)
    on3 = max(nn8, in0)
    on4 = max(nn9, ml9)
    on5 = max(ad9, no0)
    on6 = max(ae4, no3)
    on7 = min(io2, no4)
    on8 = min(f6, no6)
    on9 = max(bj4, no8)

    # Combine branches by max and min.
    # Used in later blocks: oo0, oo1, oo2, oo3, oo4, oo5, oo6, oo7, oo8, oo9.
    oo0 = max(af4, no6)
    oo1 = min(no8, mn2)
    oo2 = max(no9, lj3)
    oo3 = min(ay0, np1)
    oo4 = max(ae9, no6)
    oo5 = max(nm0, bn2)
    oo6 = min(np2, gz8)
    oo7 = max(ff4, np3)
    oo8 = max(aw3, nn6)
    oo9 = min(np8, bp2)

    # Combine branches by max and min.
    # Used in later blocks: op0, op1, op2, op3, op4, op5, op6, op7, op8, op9.
    op0 = min(np7, ll3)
    op1 = max(z3, nq1)
    op2 = min(mo7, nq3)
    op3 = max(nm8, ak4)
    op4 = max(i2, nq5)
    op5 = max(nq8, iu3)
    op6 = min(fc6, nr0)
    op7 = min(nn8, lk0)
    op8 = max(nr1, mp7)
    op9 = max(jy3, nr0)

    # Combine branches by max and min.
    # Used in later blocks: oq0, oq1, oq2, oq3, oq4, oq5, oq6, oq7, oq8, oq9.
    oq0 = min(nr2, mp9)
    oq1 = min(ax4, nr4)
    oq2 = min(br5, nr5)
    oq3 = min(a8, nr7)
    oq4 = min(no9, fn2)
    oq5 = min(nr8, hf8)
    oq6 = max(be4, nr9)
    oq7 = max(nm4, br7)
    oq8 = min(kg4, nt3)
    oq9 = min(nt5, bw2)

    # Combine branches by max and min.
    # Used in later blocks: or0, or1, or2, or3, or4, or5, or6, or7, or8, or9.
    or0 = min(fh6, nt6)
    or1 = min(no8, lp5)
    or2 = max(cv6, nn8)
    or3 = max(nn8, bn9)
    or4 = min(nt7, nt8)
    or5 = min(nm4, jx1)
    or6 = max(x5, nt9)
    or7 = min(nu0, mt3)
    or8 = max(bt7, nr8)
    or9 = min(l8, nu0)

    # Combine branches by max and min.
    # Used in later blocks: ot0, ot1, ot2, ot3, ot4, ot5, ot6, ot7, ot8, ot9.
    ot0 = min(bx6, nu1)
    ot1 = min(no0, mq9)
    ot2 = max(no0, ml5)
    ot3 = min(gq4, nu3)
    ot4 = min(ew6, nu4)
    ot5 = min(du8, nu5)
    ot6 = min(nu6, nu7)
    ot7 = max(nt0, lr3)
    ot8 = min(p8, nu8)
    ot9 = min(nu9, kj6)

    # Combine branches by max and min.
    # Used in later blocks: ou0, ou1, ou2, ou3, ou4, ou5, ou6, ou7, ou8, ou9.
    ou0 = max(jz7, nv0)
    ou1 = min(dp9, nv2)
    ou2 = max(g5, nv3)
    ou3 = min(nu9, ja8)
    ou4 = min(ja9, nv4)
    ou5 = max(no7, jb5)
    ou6 = min(ij9, nv7)
    ou7 = max(nv8, kk5)
    ou8 = min(nv9, nw0)
    ou9 = max(nn3, ex5)

    # Combine branches by max and min.
    # Used in later blocks: ov0, ov1, ov2, ov3, ov4, ov5, ov6, ov7, ov8, ov9.
    ov0 = min(nw2, kl3)
    ov1 = max(nw4, hn6)
    ov2 = min(nw5, hn9)
    ov3 = max(aw9, nw6)
    ov4 = min(nm3, jd5)
    ov5 = min(nw7, ho5)
    ov6 = max(dg0, nx1)
    ov7 = min(je2, nx2)
    ov8 = max(nq9, iv3)
    ov9 = max(dc1, nx3)

    # Combine branches by max and min.
    # Used in later blocks: ow0, ow1, ow2, ow3, ow4, ow5, ow6, ow7, ow8, ow9.
    ow0 = min(je3, nr3)
    ow1 = max(ba1, nx4)
    ow2 = min(nx5, hp4)
    ow3 = min(je5, nx6)
    ow4 = max(no6, ca9)
    ow5 = max(bc1, nx9)
    ow6 = max(br4, nt1)
    ow7 = min(bq2, ny0)
    ow8 = min(fg2, ny2)
    ow9 = min(no9, jy3)

    # Combine branches by max and min.
    # Used in later blocks: ox0, ox1, ox2, ox3, ox4, ox5, ox6, ox7, ox8, ox9.
    ox0 = min(nm2, gr0)
    ox1 = min(lv0, ny4)
    ox2 = min(ny5, mx9)
    ox3 = min(nw9, my0)
    ox4 = max(il1, nv7)
    ox5 = min(gy9, ny6)
    ox6 = min(ir8, nr7)
    ox7 = max(jc4, ny7)
    ox8 = min(cb7, ny9)
    ox9 = max(nm2, dg1)

    # Combine branches by max and min.
    # Used in later blocks: oy0, oy1, oy2, oy3, oy4, oy5, oy6, oy7, oy8, oy9.
    oy0 = max(my9, nz1)
    oy1 = max(bd5, nz3)
    oy2 = min(nz4, mz2)
    oy3 = min(nz5, nz6)
    oy4 = min(nn2, kk9)
    oy5 = max(nn2, ea5)
    oy6 = max(nz8, ec3)
    oy7 = max(kj2, oa3)
    oy8 = max(g5, oa5)
    oy9 = min(oa6, by5)

    # Combine branches by max and min.
    # Used in later blocks: oz0, oz1, oz2, oz3, oz4, oz5, oz6, oz7, oz8, oz9.
    oz0 = max(nt9, kr6)
    oz1 = min(np0, ji3)
    oz2 = max(no6, gp6)
    oz3 = min(oa6, na5)
    oz4 = min(oa8, oa9)
    oz5 = min(aa9, nz4)
    oz6 = min(g3, nt4)
    oz7 = max(nr6, aw6)
    oz8 = min(ob1, na8)
    oz9 = min(ob3, nb1)

    # Combine branches by max and min.
    # Used in later blocks: pa0, pa1, pa2, pa3, pa4, pa5, pa6, pa7, pa8, pa9.
    pa0 = min(nn3, na6)
    pa1 = max(ob4, hw8)
    pa2 = min(na3, ob6)
    pa3 = max(mj9, ob7)
    pa4 = min(aq5, ob8)
    pa5 = max(ob9, nc2)
    pa6 = min(ku8, oc1)
    pa7 = max(s7, nz7)
    pa8 = max(eg8, oc5)
    pa9 = max(hg3, oc6)

    # Combine branches by max and min.
    # Used in later blocks: pb0, pb1, pb2, pb3, pb4, pb5, pb6, pb7, pb8, pb9.
    pb0 = min(f3, no6)
    pb1 = min(nr1, ht1)
    pb2 = min(nm8, kv6)
    pb3 = min(nu9, kv7)
    pb4 = min(oc7, hy9)
    pb5 = max(jz4, od0)
    pb6 = min(nt9, fu1)
    pb7 = max(cd4, nu9)
    pb8 = max(eh7, od2)
    pb9 = min(oa3, nd9)

    # Combine branches by max and min.
    # Used in later blocks: pc0, pc1, pc2, pc3, pc4, pc5, pc6, pc7, pc8, pc9.
    pc0 = min(oa3, mb2)
    pc1 = min(od3, mb3)
    pc2 = min(a8, ob3)
    pc3 = min(oc9, jn5)
    pc4 = max(hh0, od6)
    pc5 = min(od7, od8)
    pc6 = min(r6, od3)
    pc7 = min(ko4, oe3)
    pc8 = max(oc2, dn2)
    pc9 = max(ej2, oe7)

    # Combine branches by max and min.
    # Used in later blocks: pd0, pd1, pd2, pd3, pd4, pd5, pd6, pd7, pd8, pd9.
    pd0 = min(oa6, j3)
    pd1 = min(oe9, of0)
    pd2 = max(gq9, of5)
    pd3 = min(nn2, jh7)
    pd4 = max(no6, jo3)
    pd5 = max(ai1, og4)
    pd6 = max(nz9, gj2)
    pd7 = min(gg9, og1)
    pd8 = max(nn3, og6)
    pd9 = min(o1, nv3)

    # Combine branches by max and min.
    # Used in later blocks: pe0, pe1, pe2, pe3, pe4, pe5, pe6, pe7, pe8, pe9.
    pe0 = min(ad6, nr1)
    pe1 = min(nl8, cg5)
    pe2 = max(ch8, oh1)
    pe3 = min(cz1, nx5)
    pe4 = min(y3, nw7)
    pe5 = min(nq1, nq2)
    pe6 = max(nx9, jq5)
    pe7 = max(np9, em0)
    pe8 = min(b7, oh6)
    pe9 = min(dk7, nu5)

    # Combine branches by max and min.
    # Used in later blocks: pf0, pf1, pf2, pf3, pf4, pf5, pf6, pf7, pf8, pf9.
    pf0 = min(nn6, me8)
    pf1 = max(cr2, nx8)
    pf2 = max(nm6, id7)
    pf3 = min(no4, ne2)
    pf4 = max(oh8, jq9)
    pf5 = max(ey7, oi2)
    pf6 = min(oi3, em4)
    pf7 = min(lh2, oi6)
    pf8 = max(nw4, hw2)
    pf9 = max(oi7, ni4)

    # Combine branches by max and min.
    # Used in later blocks: pg0, pg1, pg2, pg3, pg4, pg5, pg6, pg7, pg8, pg9.
    pg0 = max(nt0, ni5)
    pg1 = min(nm4, dm6)
    pg2 = max(fh9, oi0)
    pg3 = min(dd4, nv8)
    pg4 = max(g2, oj0)
    pg5 = max(be9, oc4)
    pg6 = max(t6, oj1)
    pg7 = max(ny6, jd6)
    pg8 = max(fd7, nu9)
    pg9 = min(nv6, nj6)

    # Combine branches by max and min.
    # Used in later blocks: ph0, ph1, ph2, ph3, ph4, ph5, ph6, ph7, ph8, ph9.
    ph0 = max(nq8, nj8)
    ph1 = max(od0, en8)
    ph2 = min(nu9, oj6)
    ph3 = min(dh7, nx5)
    ph4 = max(od9, if6)
    ph5 = min(nm1, gn3)
    ph6 = max(gx3, oj9)
    ph7 = max(f5, nn8)
    ph8 = min(nl7, nk5)
    ph9 = min(ok0, ld4)

    # Combine branches by max and min.
    # Used in later blocks: pi0, pi1, pi2, pi3, pi4, pi5, pi6, pi7, pi8, pi9.
    pi0 = max(bx2, ok3)
    pi1 = max(ed2, ok6)
    pi2 = max(ah7, ol0)
    pi3 = max(u4, ok5)
    pi4 = max(ob8, ih5)
    pi5 = min(ol1, ol2)
    pi6 = min(mj6, ol1)
    pi7 = max(nt5, cl1)
    pi8 = min(fr5, od6)
    pi9 = max(ol3, jv3)

    # Combine branches by max and min.
    # Used in later blocks: pj0, pj1, pj2, pj3, pj4, pj5, pj6, pj7, pj8, pj9.
    pj0 = min(ol4, cn7)
    pj1 = max(cn8, ol5)
    pj2 = max(ol7, gt1)
    pj3 = max(ol8, mk3)
    pj4 = max(lg0, ol9)
    pj5 = max(jx7, om1)
    pj6 = min(gu4, om2)
    pj7 = max(cv4, om4)
    pj8 = max(be8, om5)
    pj9 = min(nn0, om6)

    # Combine branches by max and min.
    # Used in later blocks: pk0, pk1, pk2, pk3, pk4, pk5, pk6, pk7, pk8, pk9.
    pk0 = max(ay4, om7)
    pk1 = max(f1, om9)
    pk2 = min(l7, on1)
    pk3 = max(c7, on2)
    pk4 = min(z5, ol7)
    pk5 = min(ag7, on3)
    pk6 = min(h4, on4)
    pk7 = min(on5, no1)
    pk8 = min(on6, bl4)
    pk9 = min(on6, fc7)

    # Combine branches by max and min.
    # Used in later blocks: pl0, pl1, pl2, pl3, pl4, pl5, pl6, pl7, pl8, pl9.
    pl0 = min(on7, no5)
    pl1 = min(nm2, on8)
    pl2 = max(ol8, no7)
    pl3 = min(co2, on9)
    pl4 = min(om7, ip3)
    pl5 = min(bn1, oo4)
    pl6 = min(oo5, lj5)
    pl7 = max(oo6, lj8)
    pl8 = min(ha1, oo7)
    pl9 = min(ik7, oo8)

    # Combine branches by max and min.
    # Used in later blocks: pm0, pm1, pm2, pm3, pm4, pm5, pm6, pm7, pm8, pm9.
    pm0 = min(bo8, oo9)
    pm1 = min(mn5, op2)
    pm2 = min(op3, nq4)
    pm3 = min(lh8, op4)
    pm4 = min(ba2, op5)
    pm5 = max(op6, fk9)
    pm6 = max(oo8, lm7)
    pm7 = min(fl4, op8)
    pm8 = max(op9, fl7)
    pm9 = max(oq1, fm9)

    # Combine branches by max and min.
    # Used in later blocks: pn0, pn1, pn2, pn3, pn4, pn5, pn6, pn7, pn8, pn9.
    pn0 = max(d6, oq2)
    pn1 = max(oq3, oq4)
    pn2 = max(oq5, iw0)
    pn3 = min(jz7, oq6)
    pn4 = max(bp7, oq7)
    pn5 = min(op1, dr5)
    pn6 = max(be9, or0)
    pn7 = max(bw9, or1)
    pn8 = min(j9, or2)
    pn9 = min(fl9, or3)

    # Combine branches by max and min.
    # Used in later blocks: po0, po1, po2, po3, po4, po5, po6, po7, po8, po9.
    po0 = max(au2, or4)
    po1 = max(or5, hi8)
    po2 = min(or8, fr2)
    po3 = min(or9, mt4)
    po4 = max(ot0, ki8)
    po5 = min(kb0, ot2)
    po6 = max(iz5, ot4)
    po7 = max(cz1, ot5)
    po8 = min(or5, bo4)
    po9 = min(om7, kj4)

    # Combine branches by max and min.
    # Used in later blocks: pp0, pp1, pp2, pp3, pp4, pp5, pp6, pp7, pp8, pp9.
    pp0 = max(ae4, ot9)
    pp1 = max(bi5, ou0)
    pp2 = min(ou2, dv7)
    pp3 = max(kj8, ou3)
    pp4 = min(ha2, ou5)
    pp5 = min(oo7, kk3)
    pp6 = min(lp9, ou7)
    pp7 = max(iq3, ov0)
    pp8 = min(im4, om4)
    pp9 = min(hn4, ov1)

    # Combine branches by max and min.
    # Used in later blocks: pq0, pq1, pq2, pq3, pq4, pq5, pq6, pq7, pq8, pq9.
    pq0 = max(ff3, on8)
    pq1 = min(o2, on9)
    pq2 = min(bz7, ov5)
    pq3 = min(ov9, ca5)
    pq4 = max(ow0, ow1)
    pq5 = max(v6, op8)
    pq6 = min(bb9, ow2)
    pq7 = min(c9, ow4)
    pq8 = min(be1, ow6)
    pq9 = max(hq1, ow7)

    # Combine branches by max and min.
    # Used in later blocks: pr0, pr1, pr2, pr3, pr4, pr5, pr6, pr7, pr8, pr9.
    pr0 = min(op0, hq4)
    pr1 = min(ny1, ow8)
    pr2 = max(bb5, ow9)
    pr3 = max(ox0, jf8)
    pr4 = max(i1, ox2)
    pr5 = min(ow7, kp2)
    pr6 = min(ox4, hq1)
    pr7 = min(d8, ox6)
    pr8 = min(op9, my7)
    pr9 = max(ai9, oq7)

    # Combine branches by max and min.
    # Used in later blocks: pt0, pt1, pt2, pt3, pt4, pt5, pt6, pt7, pt8, pt9.
    pt0 = max(b9, oy3)
    pt1 = min(oy5, kq7)
    pt2 = max(bi5, oy7)
    pt3 = max(z0, oy9)
    pt4 = min(f2, oo5)
    pt5 = max(fh1, oz1)
    pt6 = min(bk3, oz2)
    pt7 = max(i4, op9)
    pt8 = min(ii3, ot9)
    pt9 = max(fi4, ow7)

    # Combine branches by max and min.
    # Used in later blocks: pu0, pu1, pu2, pu3, pu4, pu5, pu6, pu7, pu8, pu9.
    pu0 = min(kk9, oy5)
    pu1 = max(ox7, gb6)
    pu2 = max(hi6, oz6)
    pu3 = min(oz7, kt1)
    pu4 = min(il3, op0)
    pu5 = max(pa0, jk1)
    pu6 = min(e5, op9)
    pu7 = max(gt9, om1)
    pu8 = min(eu2, pa7)
    pu9 = max(co6, pb0)

    # Combine branches by max and min.
    # Used in later blocks: pv0, pv1, pv2, pv3, pv4, pv5, pv6, pv7, pv8, pv9.
    pv0 = min(ew6, oo3)
    pv1 = max(pb2, ma1)
    pv2 = max(cl3, pb3)
    pv3 = min(pb1, ma3)
    pv4 = min(dj5, pb5)
    pv5 = min(j6, om5)
    pv6 = min(m8, oy7)
    pv7 = max(fg4, pc0)
    pv8 = max(j7, on9)
    pv9 = max(y6, pc3)

    # Combine branches by max and min.
    # Used in later blocks: pw0, pw1, pw2, pw3, pw4, pw5, pw6, pw7, pw8, pw9.
    pw0 = min(pc4, jn8)
    pw1 = min(cl4, or9)
    pw2 = min(pc8, pc9)
    pw3 = min(ou0, jo4)
    pw4 = max(op2, nf4)
    pw5 = min(fk4, pc8)
    pw6 = max(pa1, t7)
    pw7 = max(m1, om7)
    pw8 = min(ov7, ky9)
    pw9 = min(lr9, pd5)

    # Combine branches by max and min.
    # Used in later blocks: px0, px1, px2, px3, px4, px5, px6, px7, px8, px9.
    px0 = min(pd6, pd7)
    px1 = max(ja8, pd5)
    px2 = min(md5, pd8)
    px3 = max(or3, pd9)
    px4 = max(oo6, he3)
    px5 = max(dx6, pe1)
    px6 = max(pe4, el7)
    px7 = max(ab9, pe5)
    px8 = min(ow5, la4)
    px9 = min(et2, pe6)

    # Combine branches by max and min.
    # Used in later blocks: py0, py1, py2, py3, py4, py5, py6, py7, py8, py9.
    py0 = min(pe7, me6)
    py1 = max(i6, ox6)
    py2 = min(op8, lt8)
    py3 = min(lm2, pc0)
    py4 = max(pe8, ci5)
    py5 = max(di8, pf0)
    py6 = min(pf1, la7)
    py7 = min(pf2, jq7)
    py8 = min(pf4, nh7)
    py9 = min(oi1, pf5)

    # Combine branches by max and min.
    # Used in later blocks: pz0, pz1, pz2, pz3, pz4, pz5, pz6, pz7, pz8, pz9.
    pz0 = min(ot9, oi5)
    pz1 = min(om3, nt0)
    pz2 = max(ou3, eg3)
    pz3 = min(oo8, gc7)
    pz4 = min(lt7, pf9)
    pz5 = max(bf7, pg1)
    pz6 = max(az2, ov7)
    pz7 = min(dn0, pg5)
    pz8 = max(pg6, oj2)
    pz9 = min(pg7, mg2)

    # Combine branches by max and min.
    # Used in later blocks: qa0, qa1, qa2, qa3, qa4, qa5, qa6, qa7, qa8, qa9.
    qa0 = max(ol8, iq6)
    qa1 = max(om7, if1)
    qa2 = max(bf0, oq7)
    qa3 = max(om1, ca4)
    qa4 = min(kg6, ph0)
    qa5 = min(pc6, ph1)
    qa6 = max(ph5, if8)
    qa7 = max(ac0, pg3)
    qa8 = min(ix6, pe7)
    qa9 = min(bf4, ph6)

    # Combine branches by max and min.
    # Used in later blocks: qb0, qb1, qb2, qb3, qb4, qb5, qb6, qb7, qb8, qb9.
    qb0 = min(iu7, or3)
    qb1 = max(az7, ph9)
    qb2 = min(om7, ok4)
    qb3 = max(mx9, ow2)
    qb4 = min(oq9, ju9)
    qb5 = max(az2, pa7)
    qb6 = max(on1, jy7)
    qb7 = max(s8, pi8)
    qb8 = max(om5, jk4)
    qb9 = min(pi9, nl6)

    # Combine branches by max and min.
    # Used in later blocks: qc0, qc1, qc2, qc3, qc4, qc5, qc6, qc7, qc8, qc9.
    qc0 = max(cn0, pj0)
    qc1 = min(e9, pj1)
    qc2 = min(pj2, ij8)
    qc3 = max(pj3, cu0)
    qc4 = min(b1, pj5)
    qc5 = min(cx5, pj7)
    qc6 = max(pj8, jy3)
    qc7 = max(af4, pj9)
    qc8 = min(pk0, om8)
    qc9 = min(cz3, pk1)

    # Combine branches by max and min.
    # Used in later blocks: qd0, qd1, qd2, qd3, qd4, qd5, qd6, qd7, qd8, qd9.
    qd0 = min(pk2, im5)
    qd1 = max(pk1, da7)
    qd2 = max(pk4, fa1)
    qd3 = min(db3, pk5)
    qd4 = min(in5, pk7)
    qd5 = max(io0, pk8)
    qd6 = max(dd7, pl0)
    qd7 = max(i6, pl1)
    qd8 = min(e5, pl2)
    qd9 = max(ax7, pl3)

    # Combine branches by max and min.
    # Used in later blocks: qe0, qe1, qe2, qe3, qe4, qe5, qe6, qe7, qe8, qe9.
    qe0 = min(oo3, pl5)
    qe1 = min(lj6, pl7)
    qe2 = min(dc6, pl8)
    qe3 = max(ax0, pl9)
    qe4 = min(pm1, dk1)
    qe5 = max(ay2, pk3)
    qe6 = max(pk3, pm2)
    qe7 = max(pm4, dm5)
    qe8 = max(j9, pm7)
    qe9 = min(be7, pm8)

    # Combine branches by max and min.
    # Used in later blocks: qf0, qf1, qf2, qf3, qf4, qf5, qf6, qf7, qf8, qf9.
    qf0 = min(iv7, pm9)
    qf1 = min(pn0, do9)
    qf2 = max(gz9, pn1)
    qf3 = max(hf8, pn2)
    qf4 = min(cu8, pl1)
    qf5 = min(h5, pn3)
    qf6 = min(pn4, lo6)
    qf7 = min(pn5, mr0)
    qf8 = min(pl8, fq0)
    qf9 = max(o4, pn9)

    # Combine branches by max and min.
    # Used in later blocks: qg0, qg1, qg2, qg3, qg4, qg5, qg6, qg7, qg8, qg9.
    qg0 = max(pk2, da7)
    qg1 = max(az5, pl9)
    qg2 = max(pk2, lq8)
    qg3 = min(pm3, ki7)
    qg4 = max(m3, po2)
    qg5 = min(po4, nu2)
    qg6 = min(pj8, ot1)
    qg7 = min(ey7, po6)
    qg8 = min(hk1, po7)
    qg9 = min(pp1, nv1)

    # Combine branches by max and min.
    # Used in later blocks: qh0, qh1, qh2, qh3, qh4, qh5, qh6, qh7, qh8, qh9.
    qh0 = min(pk1, mu4)
    qh1 = min(fg6, po6)
    qh2 = max(ij5, pp2)
    qh3 = min(pp3, ou4)
    qh4 = max(jb3, pj3)
    qh5 = max(ad6, pp4)
    qh6 = min(pp7, mv7)
    qh7 = min(bi9, pn8)
    qh8 = max(gr4, pn8)
    qh9 = max(ag9, pq1)

    # Combine branches by max and min.
    # Used in later blocks: qi0, qi1, qi2, qi3, qi4, qi5, qi6, qi7, qi8, qi9.
    qi0 = min(pq1, fw5)
    qi1 = min(pq1, fw6)
    qi2 = max(bz6, pq2)
    qi3 = min(dt6, pp2)
    qi4 = min(pn5, dm6)
    qi5 = min(ov8, pq3)
    qi6 = min(dz5, pq5)
    qi7 = max(po1, bb7)
    qi8 = min(pq6, lu4)
    qi9 = max(et3, po9)

    # Combine branches by max and min.
    # Used in later blocks: qj0, qj1, qj2, qj3, qj4, qj5, qj6, qj7, qj8, qj9.
    qj0 = min(pq7, kn3)
    qj1 = max(pq7, kn4)
    qj2 = min(po9, lu8)
    qj3 = max(fg2, pr0)
    qj4 = min(pr3, mx6)
    qj5 = min(ko3, pr4)
    qj6 = max(a7, pm1)
    qj7 = min(pr6, my3)
    qj8 = max(pr7, lv9)
    qj9 = max(po1, eb2)

    # Combine branches by max and min.
    # Used in later blocks: qk0, qk1, qk2, qk3, qk4, qk5, qk6, qk7, qk8, qk9.
    qk0 = min(pr8, ny8)
    qk1 = max(pk1, ga0)
    qk2 = max(pr9, lw9)
    qk3 = min(pt0, jh4)
    qk4 = min(jh7, pr6)
    qk5 = min(nx8, pt4)
    qk6 = min(oz0, pt5)
    qk7 = min(lt6, pt6)
    qk8 = max(ae4, pt8)
    qk9 = max(oz5, pu0)

    # Combine branches by max and min.
    # Used in later blocks: ql0, ql1, ql2, ql3, ql4, ql5, ql6, ql7, ql8, ql9.
    ql0 = min(by6, pu1)
    ql1 = min(s2, pj8)
    ql2 = min(pk1, i4)
    ql3 = min(ly1, pr0)
    ql4 = min(cp4, pl2)
    ql5 = max(pk1, pu4)
    ql6 = min(pk2, hx5)
    ql7 = max(pr8, gd3)
    ql8 = max(hg2, pp2)
    ql9 = min(pp2, hr9)

    # Combine branches by max and min.
    # Used in later blocks: qm0, qm1, qm2, qm3, qm4, qm5, qm6, qm7, qm8, qm9.
    qm0 = min(iq1, pp2)
    qm1 = max(pl6, eg1)
    qm2 = max(gd0, pu7)
    qm3 = max(pl6, no8)
    qm4 = min(pr8, nb3)
    qm5 = max(pl4, kv1)
    qm6 = min(a0, pt7)
    qm7 = min(pk5, jd0)
    qm8 = max(et0, pv0)
    qm9 = max(ba5, pv3)

    # Combine branches by max and min.
    # Used in later blocks: qn0, qn1, qn2, qn3, qn4, qn5, qn6, qn7, qn8, qn9.
    qn0 = min(pm3, ma4)
    qn1 = min(pl4, nd1)
    qn2 = max(oc9, pv4)
    qn3 = max(pv5, pb7)
    qn4 = max(pu1, jm9)
    qn5 = max(fc2, pr3)
    qn6 = min(gg3, pv8)
    qn7 = max(pk1, ei2)
    qn8 = min(pl6, bl0)
    qn9 = max(pk1, gh0)

    # Combine branches by max and min.
    # Used in later blocks: qo0, qo1, qo2, qo3, qo4, qo5, qo6, qo7, qo8, qo9.
    qo0 = min(pq4, ei4)
    qo1 = min(bi7, pu2)
    qo2 = min(pn6, ne5)
    qo3 = min(pm1, jn9)
    qo4 = min(pk2, lq9)
    qo5 = min(z7, pt6)
    qo6 = max(pq6, gh9)
    qo7 = max(pu9, jo5)
    qo8 = max(bi5, pr5)
    qo9 = max(cx3, pw8)

    # Combine branches by max and min.
    # Used in later blocks: qp0, qp1, qp2, qp3, qp4, qp5, qp6, qp7, qp8, qp9.
    qp0 = min(px1, px2)
    qp1 = min(hp6, px3)
    qp2 = max(pp3, ly0)
    qp3 = min(bg1, pp9)
    qp4 = max(pn1, ci1)
    qp5 = max(px9, ci3)
    qp6 = min(ly4, py1)
    qp7 = min(lk7, py5)
    qp8 = max(jb8, py6)
    qp9 = max(nt6, py7)

    # Combine branches by max and min.
    # Used in later blocks: qq0, qq1, qq2, qq3, qq4, qq5, qq6, qq7, qq8, qq9.
    qq0 = max(a8, py8)
    qq1 = min(bt2, pu9)
    qq2 = min(pf8, pz2)
    qq3 = min(py9, py8)
    qq4 = min(eu6, pz5)
    qq5 = max(pu2, ho9)
    qq6 = min(pt3, gm1)
    qq7 = max(bi5, pj5)
    qq8 = min(lg1, pz8)
    qq9 = max(pq7, ci2)

    # Combine branches by max and min.
    # Used in later blocks: qr0, qr1, qr2, qr3, qr4, qr5, qr6, qr7, qr8, qr9.
    qr0 = min(en3, qa2)
    qr1 = min(hi2, qa3)
    qr2 = max(d5, pv9)
    qr3 = max(a5, pr9)
    qr4 = max(av5, pv9)
    qr5 = min(po9, ht1)
    qr6 = min(pl5, lm7)
    qr7 = min(po9, pv0)
    qr8 = min(aa6, pv5)
    qr9 = max(c7, qb0)

    # Combine branches by max and min.
    # Used in later blocks: qt0, qt1, qt2, qt3, qt4, qt5, qt6, qt7, qt8, qt9.
    qt0 = min(px4, ph8)
    qt1 = max(pj8, nv0)
    qt2 = min(qb1, ok1)
    qt3 = max(bt2, pr0)
    qt4 = min(aa5, pt4)
    qt5 = max(qb2, ih1)
    qt6 = min(ot7, qb3)
    qt7 = min(jh4, qb6)
    qt8 = max(bo2, pr6)
    qt9 = max(pr2, mi9)

    # Combine branches by max and min.
    # Used in later blocks: qu0, qu1, qu2, qu3, qu4, qu5, qu6, qu7, qu8, qu9.
    qu0 = min(aw5, qc0)
    qu1 = max(av9, qc1)
    qu2 = max(co1, qc2)
    qu3 = min(qc3, mk4)
    qu4 = max(cv9, qc4)
    qu5 = min(il1, qc5)
    qu6 = min(af3, qc7)
    qu7 = max(qc9, jz0)
    qu8 = max(ag1, qd0)
    qu9 = max(qd1, jz4)

    # Combine branches by max and min.
    # Used in later blocks: qv0, qv1, qv2, qv3, qv4, qv5, qv6, qv7, qv8, qv9.
    qv0 = min(gw8, qd3)
    qv1 = max(qd4, jw3)
    qv2 = max(pk4, qd5)
    qv3 = min(qd7, mm9)
    qv4 = max(qd9, df3)
    qv5 = max(ew6, qe0)
    qv6 = min(qe1, lj9)
    qv7 = max(qe2, ff8)
    qv8 = min(qe3, hb2)
    qv9 = min(qd9, ir0)

    # Combine branches by max and min.
    # Used in later blocks: qw0, qw1, qw2, qw3, qw4, qw5, qw6, qw7, qw8, qw9.
    qw0 = max(qd9, nq2)
    qw1 = max(fi1, qe4)
    qw2 = max(al0, qe0)
    qw3 = min(qe5, fk3)
    qw4 = min(et3, qe7)
    qw5 = max(br4, qe9)
    qw6 = min(qd5, mq0)
    qw7 = min(qc1, ln4)
    qw8 = max(qf1, dp0)
    qw9 = min(qf1, bu1)

    # Combine branches by max and min.
    # Used in later blocks: qx0, qx1, qx2, qx3, qx4, qx5, qx6, qx7, qx8, qx9.
    qx0 = min(ha4, qf2)
    qx1 = max(fn3, qf3)
    qx2 = max(q7, qf5)
    qx3 = min(qd7, fn7)
    qx4 = max(qf1, iu0)
    qx5 = max(g9, qc0)
    qx6 = min(cv5, qf6)
    qx7 = min(af7, qc5)
    qx8 = max(qf8, lp4)
    qx9 = min(qf9, fq2)

    # Combine branches by max and min.
    # Used in later blocks: qy0, qy1, qy2, qy3, qy4, qy5, qy6, qy7, qy8, qy9.
    qy0 = min(po1, qd9)
    qy1 = min(mt1, qg1)
    qy2 = min(a7, qg2)
    qy3 = max(qd4, cp6)
    qy4 = min(du1, qg4)
    qy5 = min(qg7, hk0)
    qy6 = min(ft1, qg8)
    qy7 = max(az9, qd4)
    qy8 = max(y7, qg9)
    qy9 = max(bb4, qh0)

    # Combine branches by max and min.
    # Used in later blocks: qz0, qz1, qz2, qz3, qz4, qz5, qz6, qz7, qz8, qz9.
    qz0 = max(co3, qh3)
    qz1 = min(qh4, lp8)
    qz2 = min(kk1, qh5)
    qz3 = max(d8, qh6)
    qz4 = max(qh7, kl5)
    qz5 = max(aj8, qh8)
    qz6 = min(qf1, bt4)
    qz7 = min(qe1, lt9)
    qz8 = max(bp7, qi3)
    qz9 = min(bp3, qe8)

    # Combine branches by max and min.
    # Used in later blocks: ra0, ra1, ra2, ra3, ra4, ra5, ra6, ra7, ra8, ra9.
    ra0 = min(dd0, qi7)
    ra1 = min(qi9, kn1)
    ra2 = max(fy2, qj0)
    ra3 = min(nx8, qj1)
    ra4 = min(qi9, ow5)
    ra5 = min(pq9, qj2)
    ra6 = min(hq3, qj3)
    ra7 = max(a6, qi0)
    ra8 = max(ct5, qj4)
    ra9 = min(aw0, qj5)

    # Combine branches by max and min.
    # Used in later blocks: rb0, rb1, rb2, rb3, rb4, rb5, rb6, rb7, rb8, rb9.
    rb0 = min(bi3, qj9)
    rb1 = max(lw2, qk0)
    rb2 = min(gz6, qk1)
    rb3 = min(nz2, qk2)
    rb4 = min(fe1, qc8)
    rb5 = max(ex5, qk3)
    rb6 = min(nv6, qk4)
    rb7 = min(qd6, jh8)
    rb8 = max(nr2, qk5)
    rb9 = min(ay5, qh5)

    # Combine branches by max and min.
    # Used in later blocks: rc0, rc1, rc2, rc3, rc4, rc5, rc6, rc7, rc8, rc9.
    rc0 = max(qk7, qj9)
    rc1 = min(qk9, kt0)
    rc2 = max(ql1, gb7)
    rc3 = max(ql3, hw2)
    rc4 = max(h7, ql4)
    rc5 = min(qk1, hw5)
    rc6 = max(cw8, qh6)
    rc7 = max(lm3, qf8)
    rc8 = min(am4, ql9)
    rc9 = min(mz5, qm2)

    # Combine branches by max and min.
    # Used in later blocks: rd0, rd1, rd2, rd3, rd4, rd5, rd6, rd7, rd8, rd9.
    rd0 = max(gd5, qm5)
    rd1 = max(oc3, qm6)
    rd2 = max(pu9, qm7)
    rd3 = min(qe5, gf1)
    rd4 = min(qe0, hy6)
    rd5 = min(ad8, qf3)
    rd6 = min(kf8, qf3)
    rd7 = min(nu8, qm9)
    rd8 = min(pb1, qn0)
    rd9 = max(qn1, cg1)

    # Combine branches by max and min.
    # Used in later blocks: re0, re1, re2, re3, re4, re5, re6, re7, re8, re9.
    re0 = max(qd1, bk0)
    re1 = min(qd1, mb1)
    re2 = min(qn3, nd7)
    re3 = min(qn4, jn0)
    re4 = max(pc2, qn6)
    re5 = max(ll0, qn7)
    re6 = max(e2, qn8)
    re7 = max(jn6, qn9)
    re8 = min(lp7, qo0)
    re9 = max(fi2, qn5)

    # Combine branches by max and min.
    # Used in later blocks: rf0, rf1, rf2, rf3, rf4, rf5, rf6, rf7, rf8, rf9.
    rf0 = min(e5, qj6)
    rf1 = max(pc5, qo3)
    rf2 = max(nw9, qo4)
    rf3 = min(qk7, oe1)
    rf4 = min(ou4, qo6)
    rf5 = max(qd9, pw4)
    rf6 = min(qo8, of1)
    rf7 = max(qc9, ia7)
    rf8 = min(fc0, qo9)
    rf9 = max(fa8, qp0)

    # Combine branches by max and min.
    # Used in later blocks: rg0, rg1, rg2, rg3, rg4, rg5, rg6, rg7, rg8, rg9.
    rg0 = max(mp0, qp1)
    rg1 = max(h9, qh6)
    rg2 = max(eu5, qg7)
    rg3 = min(qp4, jq4)
    rg4 = max(nr0, qp7)
    rg5 = min(aa9, qp8)
    rg6 = min(co3, qq1)
    rg7 = min(j2, qo7)
    rg8 = max(h7, qq2)
    rg9 = min(pz4, qq3)

    # Combine branches by max and min.
    # Used in later blocks: rh0, rh1, rh2, rh3, rh4, rh5, rh6, rh7, rh8, rh9.
    rh0 = max(qi3, jr3)
    rh1 = max(qi3, aq5)
    rh2 = min(mf4, qq5)
    rh3 = max(qi0, ni8)
    rh4 = min(qd3, mf6)
    rh5 = min(qh5, fx9)
    rh6 = min(mf8, qq7)
    rh7 = max(at2, qq8)
    rh8 = max(qe5, om7)
    rh9 = max(qh8, mg3)

    # Combine branches by max and min.
    # Used in later blocks: ri0, ri1, ri2, ri3, ri4, ri5, ri6, ri7, ri8, ri9.
    ri0 = max(qd4, gm5)
    ri1 = max(oj0, qr0)
    ri2 = min(qo8, oj5)
    ri3 = min(iq9, ql9)
    ri4 = max(qr3, en6)
    ri5 = max(qq1, aq7)
    ri6 = min(qr4, ph2)
    ri7 = min(qe0, ld1)
    ri8 = max(lr6, qr7)
    ri9 = min(bp3, qr9)

    # Combine branches by max and min.
    # Used in later blocks: rj0, rj1, rj2, rj3, rj4, rj5, rj6, rj7, rj8, rj9.
    rj0 = min(nd8, qt1)
    rj1 = max(ad2, qt2)
    rj2 = min(qt3, eo2)
    rj3 = min(qn3, mh9)
    rj4 = min(c1, qm5)
    rj5 = min(pt0, qt5)
    rj6 = min(qi8, pi2)
    rj7 = max(qf0, ec8)
    rj8 = max(er7, qt7)
    rj9 = min(qt8, mi8)

    # Combine branches by max and min.
    # Used in later blocks: rk0, rk1, rk2, rk3, rk4, rk5, rk6, rk7, rk8, rk9.
    rk0 = min(qf1, jv1)
    rk1 = min(mj4, qu0)
    rk2 = min(jw6, qu2)
    rk3 = max(u8, qu3)
    rk4 = min(qu4, pj6)
    rk5 = max(qu5, qc6)
    rk6 = max(jy5, qu6)
    rk7 = min(qu7, lh0)
    rk8 = min(j9, qu8)
    rk9 = max(pk3, qu9)

    # Combine branches by max and min.
    # Used in later blocks: rl0, rl1, rl2, rl3, rl4, rl5, rl6, rl7, rl8, rl9.
    rl0 = max(bd5, qu5)
    rl1 = min(qv1, fb9)
    rl2 = min(qv2, pk9)
    rl3 = max(qv3, fd4)
    rl4 = min(f0, qv4)
    rl5 = max(h5, qv6)
    rl6 = max(u8, qv8)
    rl7 = max(qw0, ll5)
    rl8 = min(ak3, qw1)
    rl9 = min(qw2, nq6)

    # Combine branches by max and min.
    # Used in later blocks: rm0, rm1, rm2, rm3, rm4, rm5, rm6, rm7, rm8, rm9.
    rm0 = max(qw3, br8)
    rm1 = max(im5, qw4)
    rm2 = max(qu1, dm9)
    rm3 = min(qu8, ln0)
    rm4 = max(z7, qw6)
    rm5 = min(ll7, qw8)
    rm6 = min(qw9, kf7)
    rm7 = max(hd5, qx0)
    rm8 = max(qw9, af0)
    rm9 = min(qx1, qf4)

    # Combine branches by max and min.
    # Used in later blocks: rn0, rn1, rn2, rn3, rn4, rn5, rn6, rn7, rn8, rn9.
    rn0 = min(qx2, dp5)
    rn1 = min(cv1, qx3)
    rn2 = min(qu4, mo8)
    rn3 = min(pn4, qx4)
    rn4 = min(qw9, am7)
    rn5 = min(mq6, qx5)
    rn6 = min(i3, qw0)
    rn7 = min(g4, qu5)
    rn8 = max(dl7, qx7)
    rn9 = max(n1, qx9)

    # Combine branches by max and min.
    # Used in later blocks: ro0, ro1, ro2, ro3, ro4, ro5, ro6, ro7, ro8, ro9.
    ro0 = max(ao4, qy0)
    ro1 = min(s4, qw7)
    ro2 = max(x1, qy1)
    ro3 = min(qg0, qy2)
    ro4 = min(hj1, qy4)
    ro5 = max(jx1, qy7)
    ro6 = min(qz0, jb1)
    ro7 = max(qy7, df7)
    ro8 = min(ft7, qz3)
    ro9 = min(qz4, bz3)

    # Combine branches by max and min.
    # Used in later blocks: rp0, rp1, rp2, rp3, rp4, rp5, rp6, rp7, rp8, rp9.
    rp0 = min(qz5, fw2)
    rp1 = max(dy2, qz6)
    rp2 = min(qv3, ho8)
    rp3 = max(qz9, fx6)
    rp4 = max(lf5, ra1)
    rp5 = max(ra2, ra3)
    rp6 = max(b1, ra4)
    rp7 = max(j2, ra5)
    rp8 = min(ra6, pr1)
    rp9 = min(dc4, ra7)

    # Combine branches by max and min.
    # Used in later blocks: rq0, rq1, rq2, rq3, rq4, rq5, rq6, rq7, rq8, rq9.
    rq0 = min(mx5, ra8)
    rq1 = max(qu1, ea1)
    rq2 = max(qy7, kb6)
    rq3 = max(kh5, rb0)
    rq4 = max(rb2, ox9)
    rq5 = min(qw0, nz0)
    rq6 = min(qu1, aq4)
    rq7 = min(rb5, lx2)
    rq8 = max(gu7, rb2)
    rq9 = max(et2, rb6)

    # Combine branches by max and min.
    # Used in later blocks: rr0, rr1, rr2, rr3, rr4, rr5, rr6, rr7, rr8, rr9.
    rr0 = min(cv4, qu8)
    rr1 = min(qy7, ji1)
    rr2 = max(rb9, ji6)
    rr3 = min(nl8, rc0)
    rr4 = max(dg0, qx0)
    rr5 = min(aw2, rc2)
    rr6 = min(fq7, ra7)
    rr7 = min(op9, rc3)
    rr8 = min(rc4, kt6)
    rr9 = max(gq6, qv7)

    # Combine branches by max and min.
    # Used in later blocks: rt0, rt1, rt2, rt3, rt4, rt5, rt6, rt7, rt8, rt9.
    rt0 = min(rc7, pa2)
    rt1 = max(qy2, ly8)
    rt2 = max(qw9, bw4)
    rt3 = min(ht3, rc9)
    rt4 = min(rd1, jl5)
    rt5 = min(ao6, rd2)
    rt6 = max(qe0, rd5)
    rt7 = max(ay8, rd5)
    rt8 = max(bb3, rd5)
    rt9 = max(qv4, kv5)

    # Combine branches by max and min.
    # Used in later blocks: ru0, ru1, ru2, ru3, ru4, ru5, ru6, ru7, ru8, ru9.
    ru0 = max(cu3, rd8)
    ru1 = min(re0, gg0)
    ru2 = max(ae4, re1)
    ru3 = max(re0, pb6)
    ru4 = max(qz9, ia2)
    ru5 = min(pv9, re6)
    ru6 = max(l1, re8)
    ru7 = min(fz3, re9)
    ru8 = max(nw3, rb7)
    ru9 = max(z0, qu1)

    # Combine branches by max and min.
    # Used in later blocks: rv0, rv1, rv2, rv3, rv4, rv5, rv6, rv7, rv8, rv9.
    rv0 = max(rf0, rf1)
    rv1 = min(u5, rf2)
    rv2 = min(fc2, qz4)
    rv3 = max(ed5, re9)
    rv4 = min(gc6, rf5)
    rv5 = min(rf6, of2)
    rv6 = min(qz7, pw7)
    rv7 = min(rb1, pd3)
    rv8 = min(rf7, ng3)
    rv9 = min(rg1, jp9)

    # Combine branches by max and min.
    # Used in later blocks: rw0, rw1, rw2, rw3, rw4, rw5, rw6, rw7, rw8, rw9.
    rw0 = max(nu9, rf5)
    rw1 = max(bb2, qu5)
    rw2 = max(qy7, gy2)
    rw3 = min(an3, re1)
    rw4 = max(id6, rg5)
    rw5 = min(in2, qu6)
    rw6 = min(ra2, pf6)
    rw7 = max(bd3, rg6)
    rw8 = max(ea8, rg7)
    rw9 = min(qy1, qv2)

    # Combine branches by max and min.
    # Used in later blocks: rx0, rx1, rx2, rx3, rx4, rx5, rx6, rx7, rx8, rx9.
    rx0 = min(qp7, rh0)
    rx1 = min(re8, qq4)
    rx2 = max(dg7, rh4)
    rx3 = max(rh5, gm2)
    rx4 = min(bf0, rg4)
    rx5 = min(ra4, nj1)
    rx6 = min(aj6, rh7)
    rx7 = min(qa0, rh8)
    rx8 = min(jf1, rh9)
    rx9 = min(ri1, qr1)

    # Combine branches by max and min.
    # Used in later blocks: ry0, ry1, ry2, ry3, ry4, ry5, ry6, ry7, ry8, ry9.
    ry0 = max(nc1, ri3)
    ry1 = min(qu7, pr9)
    ry2 = min(ri5, gn1)
    ry3 = min(rd4, gk7)
    ry4 = min(aa4, ri7)
    ry5 = min(qu2, mh7)
    ry6 = max(kj5, ri9)
    ry7 = max(rb5, jt9)
    ry8 = min(pg7, rj2)
    ry9 = min(ov7, ra6)

    # Combine branches by max and min.
    # Used in later blocks: rz0, rz1, rz2, rz3, rz4, rz5, rz6, rz7, rz8, rz9.
    rz0 = max(cv1, rj6)
    rz1 = min(fn1, rj7)
    rz2 = max(an4, rk0)
    rz3 = max(w5, rk1)
    rz4 = max(eu4, rk2)
    rz5 = min(ct1, rk3)
    rz6 = max(cr3, rk4)
    rz7 = min(rk4, ik9)
    rz8 = min(ex6, rk5)
    rz9 = max(nn0, rk6)

    # Combine branches by max and min.
    # Used in later blocks: ta0, ta1, ta2, ta3, ta4, ta5, ta6, ta7, ta8, ta9.
    ta0 = max(rk7, nn3)
    ta1 = min(im6, rk9)
    ta2 = min(i0, rl0)
    ta3 = max(ag9, rl1)
    ta4 = min(qd6, rl3)
    ta5 = max(kb1, rl4)
    ta6 = min(rk7, li6)
    ta7 = min(ag5, rl5)
    ta8 = min(rk4, lk4)
    ta9 = max(av9, rl6)

    # Combine branches by max and min.
    # Used in later blocks: tb0, tb1, tb2, tb3, tb4, tb5, tb6, tb7, tb8, tb9.
    tb0 = min(op1, rl7)
    tb1 = max(bp8, rl8)
    tb2 = min(ii8, rl9)
    tb3 = max(h3, rm0)
    tb4 = min(qc0, rm1)
    tb5 = min(ak6, rm2)
    tb6 = max(iq4, rm5)
    tb7 = max(rm6, bu3)
    tb8 = min(bp1, rm7)
    tb9 = max(cm6, rn0)

    # Combine branches by max and min.
    # Used in later blocks: tc0, tc1, tc2, tc3, tc4, tc5, tc6, tc7, tc8, tc9.
    tc0 = max(ev6, rn1)
    tc1 = min(ev5, rn3)
    tc2 = max(dp9, rn4)
    tc3 = max(rn5, kg1)
    tc4 = max(rm0, dq2)
    tc5 = max(iv7, rn6)
    tc6 = min(rm0, kh1)
    tc7 = min(br5, rn7)
    tc8 = min(rn8, lp1)
    tc9 = min(mr9, ro0)

    # Combine branches by max and min.
    # Used in later blocks: td0, td1, td2, td3, td4, td5, td6, td7, td8, td9.
    td0 = max(rk1, or6)
    td1 = max(ro1, bi7)
    td2 = min(lq3, ro2)
    td3 = min(ro3, qy3)
    td4 = max(bf4, ro4)
    td5 = max(rl6, ao8)
    td6 = min(ro5, ja1)
    td7 = min(rn9, qh1)
    td8 = min(rn9, fo5)
    td9 = min(ro7, pp6)

    # Combine branches by max and min.
    # Used in later blocks: te0, te1, te2, te3, te4, te5, te6, te7, te8, te9.
    te0 = max(rk2, dw5)
    te1 = max(ro8, kl4)
    te2 = min(rm0, jc8)
    te3 = min(ro8, mv9)
    te4 = min(cm0, rp0)
    te5 = min(rp1, pq0)
    te6 = max(rl6, dz2)
    te7 = min(iv6, rp3)
    te8 = min(rp0, ow3)
    te9 = max(rp6, fy3)

    # Combine branches by max and min.
    # Used in later blocks: tf0, tf1, tf2, tf3, tf4, tf5, tf6, tf7, tf8, tf9.
    tf0 = min(rp7, rp8)
    tf1 = max(nq9, rp9)
    tf2 = max(l7, rq0)
    tf3 = min(rq1, ny3)
    tf4 = min(da6, rq4)
    tf5 = max(eu7, rq5)
    tf6 = max(ey7, rq6)
    tf7 = max(fx0, rq7)
    tf8 = min(ha9, rq9)
    tf9 = max(rr1, rb8)

    # Combine branches by max and min.
    # Used in later blocks: tg0, tg1, tg2, tg3, tg4, tg5, tg6, tg7, tg8, tg9.
    tg0 = min(rr2, kr8)
    tg1 = max(rr5, gb8)
    tg2 = max(dg0, rk5)
    tg3 = min(rr9, nb5)
    tg4 = max(h5, rt0)
    tg5 = max(dg1, rt1)
    tg6 = min(rr2, jk6)
    tg7 = min(rm5, ql8)
    tg8 = min(do6, rm5)
    tg9 = max(y7, rt3)

    # Combine branches by max and min.
    # Used in later blocks: th0, th1, th2, th3, th4, th5, th6, th7, th8, th9.
    th0 = min(rd0, rt4)
    th1 = min(rm0, nc6)
    th2 = min(dj0, rn3)
    th3 = min(rt6, lz9)
    th4 = min(rt9, pv1)
    th5 = min(ru3, kw5)
    th6 = min(rm2, pc1)
    th7 = min(rn8, ne3)
    th8 = min(kv8, ru5)
    th9 = max(aw8, ru7)

    # Combine branches by max and min.
    # Used in later blocks: ti0, ti1, ti2, ti3, ti4, ti5, ti6, ti7, ti8, ti9.
    ti0 = min(ru9, ia8)
    ti1 = max(rk4, fr1)
    ti2 = max(bd2, rv0)
    ti3 = min(fm1, rq6)
    ti4 = min(ae8, rq6)
    ti5 = min(m2, rr0)
    ti6 = max(gt3, rk5)
    ti7 = max(dz5, rv2)
    ti8 = min(po0, rv3)
    ti9 = min(iy6, ru8)

    # Combine branches by max and min.
    # Used in later blocks: tj0, tj1, tj2, tj3, tj4, tj5, tj6, tj7, tj8, tj9.
    tj0 = max(h8, ru7)
    tj1 = min(rq1, nf3)
    tj2 = max(h8, rv4)
    tj3 = max(ej4, rv6)
    tj4 = max(kn6, rv7)
    tj5 = max(cv2, ro0)
    tj6 = max(lt3, rt9)
    tj7 = min(gc3, rw1)
    tj8 = min(hp3, rw1)
    tj9 = max(b4, rr1)

    # Combine branches by max and min.
    # Used in later blocks: tk0, tk1, tk2, tk3, tk4, tk5, tk6, tk7, tk8, tk9.
    tk0 = min(mv6, rq1)
    tk1 = max(rk4, rb0)
    tk2 = min(hp6, rp6)
    tk3 = max(ff7, rk5)
    tk4 = min(hw6, rw4)
    tk5 = min(rk6, dk0)
    tk6 = min(dq0, rl8)
    tk7 = max(rw6, nb6)
    tk8 = min(rm2, pz0)
    tk9 = max(bb3, rk2)

    # Combine branches by max and min.
    # Used in later blocks: tl0, tl1, tl2, tl3, tl4, tl5, tl6, tl7, tl8, tl9.
    tl0 = min(eh6, rx0)
    tl1 = min(pn8, rq4)
    tl2 = min(ru6, rh3)
    tl3 = min(dy1, rx2)
    tl4 = min(ku8, rx3)
    tl5 = max(oy7, rx4)
    tl6 = max(bc1, rx5)
    tl7 = min(rl5, oq8)
    tl8 = min(fd7, rl6)
    tl9 = min(ry0, lc6)

    # Combine branches by max and min.
    # Used in later blocks: tm0, tm1, tm2, tm3, tm4, tm5, tm6, tm7, tm8, tm9.
    tm0 = min(rn5, qa5)
    tm1 = max(ro3, nh2)
    tm2 = max(i8, ry4)
    tm3 = min(rv0, oj7)
    tm4 = min(rw7, nk2)
    tm5 = min(w3, ru5)
    tm6 = min(pk7, ro3)
    tm7 = max(bi7, ry5)
    tm8 = min(ry6, qt0)
    tm9 = max(ba3, rx0)

    # Combine branches by max and min.
    # Used in later blocks: tn0, tn1, tn2, tn3, tn4, tn5, tn6, tn7, tn8, tn9.
    tn0 = max(cx6, ry8)
    tn1 = min(rt1, nk8)
    tn2 = max(ry9, nk9)
    tn3 = max(rl5, hm4)
    tn4 = min(rl5, ji3)
    tn5 = min(ok9, rz0)
    tn6 = min(rr2, nl3)
    tn7 = min(pn2, rn7)
    tn8 = min(rz2, mj1)
    tn9 = max(rn3, cf1)

    # Combine branches by max and min.
    # Used in later blocks: to0, to1, to2, to3, to4, to5, to6, to7, to8, to9.
    to0 = min(rz3, qu1)
    to1 = min(cq9, rz4)
    to2 = max(rz5, pj4)
    to3 = min(rz6, gu6)
    to4 = max(ex5, rz8)
    to5 = min(rz9, qc8)
    to6 = min(cz2, ta0)
    to7 = max(ta1, qd2)
    to8 = max(ta2, fa8)
    to9 = min(ta3, fc0)

    # Combine branches by max and min.
    # Used in later blocks: tp0, tp1, tp2, tp3, tp4, tp5, tp6, tp7, tp8, tp9.
    tp0 = max(nm0, ta4)
    tp1 = min(ta5, ip2)
    tp2 = min(ta6, qv5)
    tp3 = min(ta6, be5)
    tp4 = max(g4, ta7)
    tp5 = max(ta8, di1)
    tp6 = min(ta9, kc9)
    tp7 = min(co2, ta3)
    tp8 = min(dj8, tb1)
    tp9 = min(rz4, dj8)

    # Combine branches by max and min.
    # Used in later blocks: tq0, tq1, tq2, tq3, tq4, tq5, tq6, tq7, tq8, tq9.
    tq0 = min(ta5, bq1)
    tq1 = min(az8, tb2)
    tq2 = max(tb3, hd7)
    tq3 = max(dm8, tb5)
    tq4 = min(ta1, di5)
    tq5 = min(gq9, tb6)
    tq6 = min(iv8, tb7)
    tq7 = min(mq1, tb9)
    tq8 = max(nt1, tc3)
    tq9 = min(tb0, bw1)

    # Combine branches by max and min.
    # Used in later blocks: tr0, tr1, tr2, tr3, tr4, tr5, tr6, tr7, tr8, tr9.
    tr0 = max(tc4, ix4)
    tr1 = max(ak2, tc6)
    tr2 = max(fh4, tc7)
    tr3 = max(ba4, tc8)
    tr4 = max(n2, tc9)
    tr5 = min(mt0, td0)
    tr6 = max(s3, td2)
    tr7 = max(bx5, td3)
    tr8 = max(y5, ta1)
    tr9 = min(td4, po3)

    # Combine branches by max and min.
    # Used in later blocks: tt0, tt1, tt2, tt3, tt4, tt5, tt6, tt7, tt8, tt9.
    tt0 = min(gv1, td5)
    tt1 = min(tb0, pp0)
    tt2 = max(lk7, td8)
    tt3 = min(td9, jc0)
    tt4 = min(iq7, te0)
    tt5 = min(ll7, te1)
    tt6 = max(te2, dx4)
    tt7 = min(fw1, te4)
    tt8 = max(ir4, tb3)
    tt9 = max(tc2, qz8)

    # Combine branches by max and min.
    # Used in later blocks: tu0, tu1, tu2, tu3, tu4, tu5, tu6, tu7, tu8, tu9.
    tu0 = max(y7, td5)
    tu1 = min(te6, ov6)
    tu2 = max(mq0, te7)
    tu3 = max(td6, dy1)
    tu4 = min(te8, nx7)
    tu5 = min(n5, te9)
    tu6 = max(tf0, ap9)
    tu7 = min(ta6, hp8)
    tu8 = min(fm4, tf2)
    tu9 = max(td4, ox3)

    # Combine branches by max and min.
    # Used in later blocks: tv0, tv1, tv2, tv3, tv4, tv5, tv6, tv7, tv8, tv9.
    tv0 = max(mq4, tc3)
    tv1 = max(b3, te0)
    tv2 = min(bz1, tf6)
    tv3 = min(tf8, lu8)
    tv4 = min(ta4, kr2)
    tv5 = min(lf9, tf9)
    tv6 = max(rz5, lx8)
    tv7 = min(po9, te4)
    tv8 = min(rz4, ox4)
    tv9 = min(tg1, jj0)

    # Combine branches by max and min.
    # Used in later blocks: tw0, tw1, tw2, tw3, tw4, tw5, tw6, tw7, tw8, tw9.
    tw0 = min(te6, kt2)
    tw1 = min(te9, km8)
    tw2 = min(rb5, tg4)
    tw3 = min(dq3, tg5)
    tw4 = max(d4, tg6)
    tw5 = max(dq6, tg7)
    tw6 = max(bv3, tg9)
    tw7 = max(th1, pa8)
    tw8 = min(lr1, tc2)
    tw9 = max(th2, ce9)

    # Combine branches by max and min.
    # Used in later blocks: tx0, tx1, tx2, tx3, tx4, tx5, tx6, tx7, tx8, tx9.
    tx0 = max(db6, te5)
    tx1 = min(do6, tb6)
    tx2 = max(bv3, th3)
    tx3 = min(rt8, th4)
    tx4 = max(au5, th5)
    tx5 = min(td2, ar7)
    tx6 = max(x7, th6)
    tx7 = max(da6, te6)
    tx8 = max(th7, re5)
    tx9 = max(fr5, th8)

    # Combine branches by max and min.
    # Used in later blocks: ty0, ty1, ty2, ty3, ty4, ty5, ty6, ty7, ty8, ty9.
    ty0 = min(bk3, ti0)
    ty1 = min(nq8, ti1)
    ty2 = max(ql3, ti2)
    ty3 = max(rv1, ti4)
    ty4 = max(bb7, ti5)
    ty5 = min(rz4, qo5)
    ty6 = max(tf1, qo5)
    ty7 = min(ti7, pc7)
    ty8 = min(ta0, tf9)
    ty9 = max(rz9, mb4)

    # Combine branches by max and min.
    # Used in later blocks: tz0, tz1, tz2, tz3, tz4, tz5, tz6, tz7, tz8, tz9.
    tz0 = max(ej6, tj1)
    tz1 = min(ln2, tj3)
    tz2 = min(rz4, gi3)
    tz3 = min(oo6, ti0)
    tz4 = min(tj4, of7)
    tz5 = min(hp2, tj6)
    tz6 = min(te5, ic6)
    tz7 = max(td2, kd0)
    tz8 = min(rw2, tj8)
    tz9 = max(ch9, tk0)

    # Combine branches by max and min.
    # Used in later blocks: ua0, ua1, ua2, ua3, ua4, ua5, ua6, ua7, ua8, ua9.
    ua0 = max(d5, th7)
    ua1 = min(fd6, te0)
    ua2 = min(rz4, eb4)
    ua3 = min(tk3, tk4)
    ua4 = max(lx6, tk5)
    ua5 = max(ae4, tk8)
    ua6 = min(tb0, km6)
    ua7 = min(tk9, rg9)
    ua8 = max(i4, tl0)
    ua9 = min(fo7, tb6)

    # Combine branches by max and min.
    # Used in later blocks: ub0, ub1, ub2, ub3, ub4, ub5, ub6, ub7, ub8, ub9.
    ub0 = max(ni7, tl1)
    ub1 = min(tl5, pz6)
    ub2 = min(tf8, qa1)
    ub3 = max(mg3, tl7)
    ub4 = max(te9, gn0)
    ub5 = max(x3, tm0)
    ub6 = max(tb2, jt7)
    ub7 = min(ro3, tj6)
    ub8 = max(dk3, tm4)
    ub9 = max(tm5, oj8)

    # Combine branches by max and min.
    # Used in later blocks: uc0, uc1, uc2, uc3, uc4, uc5, uc6, uc7, uc8, uc9.
    uc0 = min(bg2, rz4)
    uc1 = max(u5, tm6)
    uc2 = min(te6, ph7)
    uc3 = max(cd4, tk6)
    uc4 = min(ii5, tn0)
    uc5 = min(pm6, tk7)
    uc6 = max(tn4, ok8)
    uc7 = max(tn6, qb5)
    uc8 = max(tn7, gp3)
    uc9 = max(am1, tc1)

    # Combine branches by max and min.
    # Used in later blocks: ud0, ud1, ud2, ud3, ud4, ud5, ud6, ud7, ud8, ud9.
    ud0 = min(th2, tn8)
    ud1 = min(te2, hy0)
    ud2 = max(w4, to0)
    ud3 = min(nm0, to1)
    ud4 = max(to2, cv3)
    ud5 = min(to3, jy0)
    ud6 = min(cx1, to4)
    ud7 = max(z4, to6)
    ud8 = min(to7, nn7)
    ud9 = min(cw3, to8)

    # Combine branches by max and min.
    # Used in later blocks: ue0, ue1, ue2, ue3, ue4, ue5, ue6, ue7, ue8, ue9.
    ue0 = max(to9, no2)
    ue1 = min(tp0, qd8)
    ue2 = max(tp1, pl4)
    ue3 = max(tp2, tp3)
    ue4 = min(tp4, bn8)
    ue5 = min(tp5, np6)
    ue6 = max(cw3, tp6)
    ue7 = min(ai2, tp7)
    ue8 = min(to8, nq0)
    ue9 = max(tp8, hc1)

    # Combine branches by max and min.
    # Used in later blocks: uf0, uf1, uf2, uf3, uf4, uf5, uf6, uf7, uf8, uf9.
    uf0 = min(bq0, tp9)
    uf1 = min(ag9, tq0)
    uf2 = max(e1, tq2)
    uf3 = min(q2, tq3)
    uf4 = max(on6, tq4)
    uf5 = max(tq7, fn5)
    uf6 = min(tp3, tc2)
    uf7 = min(bm0, tq8)
    uf8 = min(tp2, iw4)
    uf9 = min(tp4, fj5)

    # Combine branches by max and min.
    # Used in later blocks: ug0, ug1, ug2, ug3, ug4, ug5, ug6, ug7, ug8, ug9.
    ug0 = min(to3, fm0)
    ug1 = max(bw0, tq9)
    ug2 = min(mr2, tr0)
    ug3 = min(tr1, lp0)
    ug4 = min(tr3, lp2)
    ug5 = max(be1, to1)
    ug6 = min(eu2, tr4)
    ug7 = max(u7, tr5)
    ug8 = min(im7, tp6)
    ug9 = min(tr6, lq5)

    # Combine branches by max and min.
    # Used in later blocks: uh0, uh1, uh2, uh3, uh4, uh5, uh6, uh7, uh8, uh9.
    uh0 = min(cy3, tp7)
    uh1 = min(tt0, qy6)
    uh2 = max(kb1, tt1)
    uh3 = min(to3, qh2)
    uh4 = min(tt2, hl3)
    uh5 = max(lt2, tt4)
    uh6 = min(tq0, fv1)
    uh7 = max(dx1, tt5)
    uh8 = min(di5, tt6)
    uh9 = min(tq2, te3)

    # Combine branches by max and min.
    # Used in later blocks: ui0, ui1, ui2, ui3, ui4, ui5, ui6, ui7, ui8, ui9.
    ui0 = max(al5, to1)
    ui1 = min(ai8, tt8)
    ui2 = min(tt9, dy9)
    ui3 = min(ey2, tu0)
    ui4 = max(db9, tu2)
    ui5 = min(hp3, tu3)
    ui6 = min(tp0, mx2)
    ui7 = min(hk5, tu6)
    ui8 = max(bb2, tu7)
    ui9 = max(tp8, fy9)

    # Combine branches by max and min.
    # Used in later blocks: uj0, uj1, uj2, uj3, uj4, uj5, uj6, uj7, uj8, uj9.
    uj0 = min(gy4, to2)
    uj1 = max(kg6, tu8)
    uj2 = min(tu9, lv6)
    uj3 = min(eq0, tv1)
    uj4 = min(tt6, fk1)
    uj5 = min(to1, rb1)
    uj6 = min(pk2, tt1)
    uj7 = min(tq8, ht4)
    uj8 = min(tv3, mz7)
    uj9 = max(tq0, tv4)

    # Combine branches by max and min.
    # Used in later blocks: uk0, uk1, uk2, uk3, uk4, uk5, uk6, uk7, uk8, uk9.
    uk0 = max(tu0, ny8)
    uk1 = max(au6, tt4)
    uk2 = min(to3, na3)
    uk3 = max(bh2, tq9)
    uk4 = max(ji0, tv5)
    uk5 = min(ay7, tv6)
    uk6 = min(ij1, tv8)
    uk7 = max(ag8, tv9)
    uk8 = min(to4, oz9)
    uk9 = max(kt8, tw1)

    # Combine branches by max and min.
    # Used in later blocks: ul0, ul1, ul2, ul3, ul4, ul5, ul6, ul7, ul8, ul9.
    ul0 = min(to6, ku2)
    ul1 = max(tw3, gc9)
    ul2 = max(ik7, tq3)
    ul3 = max(dr4, tw5)
    ul4 = max(tw5, ce0)
    ul5 = min(tw5, ge0)
    ul6 = min(tw6, pu8)
    ul7 = min(tq0, fz3)
    ul8 = min(tw7, kv2)
    ul9 = max(tw8, ce8)

    # Combine branches by max and min.
    # Used in later blocks: um0, um1, um2, um3, um4, um5, um6, um7, um8, um9.
    um0 = min(tw9, ge9)
    um1 = min(am5, tt9)
    um2 = min(tx0, tx1)
    um3 = min(to1, ke4)
    um4 = min(tx3, ar5)
    um5 = min(gr7, tr1)
    um6 = min(bi6, tx6)
    um7 = max(ex1, tp8)
    um8 = max(al1, tr3)
    um9 = min(tv6, jn3)

    # Combine branches by max and min.
    # Used in later blocks: un0, un1, un2, un3, un4, un5, un6, un7, un8, un9.
    un0 = min(tx7, ru4)
    un1 = min(tx8, gg9)
    un2 = min(tt0, pt3)
    un3 = max(ii6, ty1)
    un4 = max(to2, gh4)
    un5 = min(tu3, ti6)
    un6 = max(j7, ty5)
    un7 = max(tq6, ta9)
    un8 = min(ty6, ty7)
    un9 = min(tv2, oe8)

    # Combine branches by max and min.
    # Used in later blocks: uo0, uo1, uo2, uo3, uo4, uo5, uo6, uo7, uo8, uo9.
    uo0 = max(oy7, ty9)
    uo1 = max(tv9, oy0)
    uo2 = max(be1, tz1)
    uo3 = max(tz3, jo8)
    uo4 = max(to9, dy3)
    uo5 = max(bb2, tz4)
    uo6 = min(tq6, of9)
    uo7 = min(ko2, tx8)
    uo8 = max(jp8, tz6)
    uo9 = min(cy0, tz7)

    # Combine branches by max and min.
    # Used in later blocks: up0, up1, up2, up3, up4, up5, up6, up7, up8, up9.
    up0 = max(tp0, ek2)
    up1 = min(ti7, tv4)
    up2 = min(tv4, tz8)
    up3 = max(bw9, tp7)
    up4 = min(tp4, pq6)
    up5 = max(ak6, ua1)
    up6 = min(ua2, la6)
    up7 = max(ff4, ty4)
    up8 = min(to3, ni0)
    up9 = min(ua5, pf7)

    # Combine branches by max and min.
    # Used in later blocks: uq0, uq1, uq2, uq3, uq4, uq5, uq6, uq7, uq8, uq9.
    uq0 = max(ab9, ua6)
    uq1 = max(ab5, tu2)
    uq2 = min(qo0, ua8)
    uq3 = max(bu5, tx3)
    uq4 = min(kw9, tu2)
    uq5 = max(nu1, tu8)
    uq6 = min(tu9, pg2)
    uq7 = max(cp3, ub1)
    uq8 = max(tv8, ua2)
    uq9 = min(tp9, ny9)

    # Combine branches by max and min.
    # Used in later blocks: ur0, ur1, ur2, ur3, ur4, ur5, ur6, ur7, ur8, ur9.
    ur0 = max(ro3, ua1)
    ur1 = min(bw8, ub3)
    ur2 = max(tx3, qr2)
    ur3 = min(kp1, ub4)
    ur4 = min(qn2, ub5)
    ur5 = min(tu4, ph4)
    ur6 = min(qx3, ub6)
    ur7 = max(z8, uc0)
    ur8 = min(uc1, mh6)
    ur9 = max(ak6, tq3)

    # Combine branches by max and min.
    # Used in later blocks: ut0, ut1, ut2, ut3, ut4, ut5, ut6, ut7, ut8, ut9.
    ut0 = min(g3, tv0)
    ut1 = min(dy9, tw8)
    ut2 = min(jd6, uc3)
    ut3 = min(ub1, uc5)
    ut4 = min(tp3, nj7)
    ut5 = min(oa1, uc6)
    ut6 = max(ax5, to3)
    ut7 = max(jv0, uc8)
    ut8 = min(qg4, uc9)
    ut9 = max(bp1, tx3)

    # Combine branches by max and min.
    # Used in later blocks: uu0, uu1, uu2, uu3, uu4, uu5, uu6, uu7, uu8, uu9.
    uu0 = max(ud1, tn9)
    uu1 = min(eq6, ud2)
    uu2 = max(bb6, ud3)
    uu3 = min(ud4, mk6)
    uu4 = max(cv8, ud5)
    uu5 = max(cx0, ud6)
    uu6 = min(bh6, ud7)
    uu7 = max(in1, ud9)
    uu8 = min(ue0, mm3)
    uu9 = max(ue1, li8)

    # Combine branches by max and min.
    # Used in later blocks: uv0, uv1, uv2, uv3, uv4, uv5, uv6, uv7, uv8, uv9.
    uv0 = min(dg3, ue3)
    uv1 = max(f1, ue5)
    uv2 = min(fg8, ue6)
    uv3 = max(j7, ue7)
    uv4 = min(tb0, ue9)
    uv5 = max(qe5, uf0)
    uv6 = min(uf1, it2)
    uv7 = min(d8, uf2)
    uv8 = min(iv4, uf4)
    uv9 = max(a0, uf6)

    # Combine branches by max and min.
    # Used in later blocks: uw0, uw1, uw2, uw3, uw4, uw5, uw6, uw7, uw8, uw9.
    uw0 = max(bv0, uf7)
    uw1 = max(hg3, uf8)
    uw2 = max(am1, ug0)
    uw3 = min(ug1, oq9)
    uw4 = max(et9, ug2)
    uw5 = max(gy7, ug4)
    uw6 = max(hi7, ug6)
    uw7 = max(ug8, hi9)
    uw8 = min(v0, uh0)
    uw9 = max(o4, uh1)

    # Combine branches by max and min.
    # Used in later blocks: ux0, ux1, ux2, ux3, ux4, ux5, ux6, ux7, ux8, ux9.
    ux0 = min(uh2, ja4)
    ux1 = max(ug2, ou1)
    ux2 = max(ay8, uh0)
    ux3 = min(lt5, uh6)
    ux4 = max(kl1, uh7)
    ux5 = max(uh8, pp8)
    ux6 = min(qi0, ui0)
    ux7 = max(jv4, ug2)
    ux8 = min(ui2, rp2)
    ux9 = max(ui3, nx0)

    # Combine branches by max and min.
    # Used in later blocks: uy0, uy1, uy2, uy3, uy4, uy5, uy6, uy7, uy8, uy9.
    uy0 = min(ui4, qi5)
    uy1 = min(ui5, ra0)
    uy2 = min(ui9, kn9)
    uy3 = max(bd5, uj0)
    uy4 = min(uj1, tf3)
    uy5 = max(pr5, uj3)
    uy6 = max(cb5, uj4)
    uy7 = max(uf0, jd7)
    uy8 = max(ai4, uj6)
    uy9 = min(uh8, lw7)

    # Combine branches by min.
    # Used in later blocks: uz0, uz1, uz2, uz3, uz4, uz5, uz6, uz7, uz8, uz9.
    uz0 = min(kk5, uj7)
    uz1 = min(iv8, uh0)
    uz2 = min(fw7, uj8)
    uz3 = min(rb7, uj9)
    uz4 = min(uk0, pt2)
    uz5 = min(uk1, oa4)
    uz6 = min(fv7, uk3)
    uz7 = min(pt3, uk4)
    uz8 = min(ud3, dw7)
    uz9 = min(gp9, uh2)

    # Combine branches by max and min.
    # Used in later blocks: va0, va1, va2, va3, va4, va5, va6, va7, va8, va9.
    va0 = min(ii3, uh6)
    va1 = max(az9, uk6)
    va2 = min(rn5, uk7)
    va3 = max(kc4, ue9)
    va4 = max(ue9, ko5)
    va5 = max(g3, uk8)
    va6 = min(uk9, pu5)
    va7 = min(ue9, rc6)
    va8 = max(m6, ul0)
    va9 = min(ug1, ja7)

    # Combine branches by max and min.
    # Used in later blocks: vb0, vb1, vb2, vb3, vb4, vb5, vb6, vb7, vb8, vb9.
    vb0 = min(ul3, lz2)
    vb1 = min(ul4, pa5)
    vb2 = max(w7, ul6)
    vb3 = max(jg6, ul7)
    vb4 = max(uh0, ge2)
    vb5 = min(ul9, um0)
    vb6 = max(um2, gf0)
    vb7 = max(bq5, um3)
    vb8 = max(gu1, um4)
    vb9 = max(cc2, um5)

    # Combine branches by max and min.
    # Used in later blocks: vc0, vc1, vc2, vc3, vc4, vc5, vc6, vc7, vc8, vc9.
    vc0 = max(r0, ui2)
    vc1 = min(uh7, jm6)
    vc2 = max(h8, uj4)
    vc3 = min(ac9, um7)
    vc4 = max(hj6, un1)
    vc5 = min(dl9, ui9)
    vc6 = min(um7, ty0)
    vc7 = min(bb7, un4)
    vc8 = min(gy5, ug5)
    vc9 = min(qn7, un7)

    # Combine branches by max and min.
    # Used in later blocks: vd0, vd1, vd2, vd3, vd4, vd5, vd6, vd7, vd8, vd9.
    vd0 = max(uo1, pw5)
    vd1 = max(uj4, pw6)
    vd2 = min(uo2, ky4)
    vd3 = min(f2, uo4)
    vd4 = min(jc3, uo5)
    vd5 = min(ui5, of8)
    vd6 = max(fa3, uo6)
    vd7 = max(io6, uo7)
    vd8 = max(gf1, uo8)
    vd9 = max(ta2, uj4)

    # Combine branches by max and min.
    # Used in later blocks: ve0, ve1, ve2, ve3, ve4, ve5, ve6, ve7, ve8, ve9.
    ve0 = max(j3, un6)
    ve1 = min(of4, up0)
    ve2 = min(up3, px5)
    ve3 = min(uo5, pe2)
    ve4 = min(ud7, me2)
    ve5 = min(up5, px8)
    ve6 = max(ud3, hp7)
    ve7 = min(b0, ui6)
    ve8 = max(h7, up9)
    ve9 = min(uq0, ua7)

    # Combine branches by max and min.
    # Used in later blocks: vf0, vf1, vf2, vf3, vf4, vf5, vf6, vf7, vf8, vf9.
    vf0 = min(uq1, uq2)
    vf1 = max(hp7, uk2)
    vf2 = min(uq5, oi8)
    vf3 = min(uf1, mf7)
    vf4 = min(uq7, pg4)
    vf5 = max(uj8, pz7)
    vf6 = min(ko7, uq8)
    vf7 = max(cd1, um7)
    vf8 = min(uj3, pz9)
    vf9 = min(uk2, jr7)

    # Combine branches by max and min.
    # Used in later blocks: vg0, vg1, vg2, vg3, vg4, vg5, vg6, vg7, vg8, vg9.
    vg0 = max(up8, gm4)
    vg1 = max(ur4, ry2)
    vg2 = min(tk3, ur6)
    vg3 = min(ug5, em0)
    vg4 = min(ub9, ur7)
    vg5 = min(ur8, gn4)
    vg6 = min(ur9, uc2)
    vg7 = min(un7, rj1)
    vg8 = max(p2, ut1)
    vg9 = min(up7, rj3)

    # Combine branches by max and min.
    # Used in later blocks: vh0, vh1, vh2, vh3, vh4, vh5, vh6, vh7, vh8, vh9.
    vh0 = max(bc6, uo8)
    vh1 = min(uf1, ok5)
    vh2 = max(ou4, ut4)
    vh3 = max(uk1, nl2)
    vh4 = min(uj7, rz1)
    vh5 = max(uh7, gm5)
    vh6 = max(be9, ut8)
    vh7 = min(ix4, ut9)
    vh8 = min(uf0, jv2)
    vh9 = max(jv6, uu1)

    # Combine branches by max and min.
    # Used in later blocks: vi0, vi1, vi2, vi3, vi4, vi5, vi6, vi7, vi8, vi9.
    vi0 = max(uu3, om0)
    vi1 = max(uu4, bf9)
    vi2 = min(ik3, uu5)
    vi3 = max(bc2, uu6)
    vi4 = min(uu7, gx0)
    vi5 = max(mk8, uu8)
    vi6 = min(uu9, ue2)
    vi7 = min(uv0, pl6)
    vi8 = max(di0, uv1)
    vi9 = max(uv2, iq9)

    # Combine branches by max and min.
    # Used in later blocks: vj0, vj1, vj2, vj3, vj4, vj5, vj6, vj7, vj8, vj9.
    vj0 = min(uv3, fh2)
    vj1 = max(cz3, uv4)
    vj2 = min(uv7, nq7)
    vj3 = max(nr6, uv2)
    vj4 = min(f0, uv0)
    vj5 = max(uu4, ak3)
    vj6 = min(uv9, bv0)
    vj7 = min(bi3, uw0)
    vj8 = min(tc4, uw1)
    vj9 = min(tc5, uw2)

    # Combine branches by max and min.
    # Used in later blocks: vk0, vk1, vk2, vk3, vk4, vk5, vk6, vk7, vk8, vk9.
    vk0 = min(nt4, uw3)
    vk1 = min(lo3, uw4)
    vk2 = min(uw5, pn6)
    vk3 = min(td1, uw7)
    vk4 = max(ez4, uw8)
    vk5 = min(uw9, ot6)
    vk6 = min(uu4, hk5)
    vk7 = max(ja2, ux0)
    vk8 = min(nr8, ux1)
    vk9 = min(ux2, qz2)

    # Combine branches by max and min.
    # Used in later blocks: vl0, vl1, vl2, vl3, vl4, vl5, vl6, vl7, vl8, vl9.
    vl0 = min(ux3, jc5)
    vl1 = min(mv5, ux4)
    vl2 = min(ft1, ux5)
    vl3 = max(bf8, ux3)
    vl4 = min(q7, ux8)
    vl5 = min(l1, ux9)
    vl6 = min(uy1, qi8)
    vl7 = min(uu2, kn8)
    vl8 = max(dz6, uy2)
    vl9 = max(ab5, uy4)

    # Combine branches by max and min.
    # Used in later blocks: vm0, vm1, vm2, vm3, vm4, vm5, vm6, vm7, vm8, vm9.
    vm0 = min(uy5, qj7)
    vm1 = max(cy7, uy6)
    vm2 = min(mk0, uy7)
    vm3 = max(uz0, ga2)
    vm4 = max(uz1, ga4)
    vm5 = max(fw1, uz3)
    vm6 = max(bb2, uz5)
    vm7 = min(bo9, uz6)
    vm8 = min(db7, uy6)
    vm9 = max(uz7, uk5)

    # Combine branches by max and min.
    # Used in later blocks: vn0, vn1, vn2, vn3, vn4, vn5, vn6, vn7, vn8, vn9.
    vn0 = max(mw7, uz9)
    vn1 = min(va1, gb5)
    vn2 = max(fz3, va2)
    vn3 = min(uv7, kt4)
    vn4 = min(va4, ob2)
    vn5 = min(uz6, ly5)
    vn6 = max(be8, va6)
    vn7 = max(lt0, va7)
    vn8 = max(ab5, va8)
    vn9 = max(va9, tw4)

    # Combine branches by min.
    # Used in later blocks: vo0, vo1, vo2, vo3, vo4, vo5, vo6, vo7, vo8, vo9.
    vo0 = min(vb1, oc0)
    vo1 = min(vb0, vb1)
    vo2 = min(am5, vb2)
    vo3 = min(vb3, vb4)
    vo4 = min(vb6, rd3)
    vo5 = min(vb7, gf4)
    vo6 = min(ma0, vb8)
    vo7 = min(c7, vb9)
    vo8 = min(vc0, jm0)
    vo9 = min(va3, gg7)

    # Combine branches by max and min.
    # Used in later blocks: vp0, vp1, vp2, vp3, vp4, vp5, vp6, vp7, vp8, vp9.
    vp0 = min(ru6, uy1)
    vp1 = max(bb8, va8)
    vp2 = min(ux9, jf4)
    vp3 = max(vc7, mb9)
    vp4 = max(tp7, vc9)
    vp5 = max(vc7, rf4)
    vp6 = min(vd0, nf5)
    vp7 = max(bp5, uv4)
    vp8 = max(of4, vd3)
    vp9 = min(uw3, ek1)

    # Combine branches by max and min.
    # Used in later blocks: vq0, vq1, vq2, vq3, vq4, vq5, vq6, vq7, vq8, vq9.
    vq0 = min(vb4, ky8)
    vq1 = min(hk5, vc2)
    vq2 = min(az3, vd8)
    vq3 = min(vd9, gj7)
    vq4 = min(bl5, ve0)
    vq5 = min(ta0, uu9)
    vq6 = min(uu7, ve1)
    vq7 = max(ip4, ve2)
    vq8 = max(te8, ve4)
    vq9 = min(uu4, jq2)

    # Combine branches by max and min.
    # Used in later blocks: vr0, vr1, vr2, vr3, vr4, vr5, vr6, vr7, vr8, vr9.
    vr0 = min(nw1, vd4)
    vr1 = min(uw0, kg4)
    vr2 = min(uu4, hw0)
    vr3 = max(ja8, ve7)
    vr4 = min(ie1, ve8)
    vr5 = min(vb3, gl5)
    vr6 = min(uy3, rf6)
    vr7 = max(av0, ux9)
    vr8 = max(he5, vf3)
    vr9 = min(uv0, em7)

    # Combine branches by max and min.
    # Used in later blocks: vt0, vt1, vt2, vt3, vt4, vt5, vt6, vt7, vt8, vt9.
    vt0 = min(ex6, vf5)
    vt1 = min(pg6, vf7)
    vt2 = max(pq4, vf9)
    vt3 = min(jd2, vg0)
    vt4 = min(vf5, ub2)
    vt5 = min(dc0, vd6)
    vt6 = max(bg6, uv8)
    vt7 = max(vg4, vg5)
    vt8 = min(uw7, qr8)
    vt9 = min(vg8, ju1)

    # Combine branches by max and min.
    # Used in later blocks: vu0, vu1, vu2, vu3, vu4, vu5, vu6, vu7, vu8, vu9.
    vu0 = max(cx0, vb7)
    vu1 = min(lr6, ux4)
    vu2 = max(c7, vh1)
    vu3 = min(uv0, ih2)
    vu4 = min(kb2, vh1)
    vu5 = max(cg7, va9)
    vu6 = min(va9, ep0)
    vu7 = min(uw3, lb6)
    vu8 = max(vh4, ih6)
    vu9 = max(az1, vh7)

    # Combine branches by max and min.
    # Used in later blocks: vv0, vv1, vv2, vv3, vv4, vv5, vv6, vv7, vv8, vv9.
    vv0 = max(et0, ux7)
    vv1 = max(qr3, vh8)
    vv2 = min(eq3, vh9)
    vv3 = min(g4, vi0)
    vv4 = max(b4, vi2)
    vv5 = min(vi3, on0)
    vv6 = min(vi4, bj6)
    vv7 = max(vi5, fc6)
    vv8 = max(co7, vi6)
    vv9 = max(vi7, dg5)

    # Combine branches by max and min.
    # Used in later blocks: vw0, vw1, vw2, vw3, vw4, vw5, vw6, vw7, vw8, vw9.
    vw0 = max(vi8, iq2)
    vw1 = min(aj8, vi9)
    vw2 = min(vj0, np9)
    vw3 = max(vi3, fi5)
    vw4 = max(au6, vj2)
    vw5 = min(vi8, nq9)
    vw6 = min(kd8, vj3)
    vw7 = max(vj5, dp8)
    vw8 = max(tc1, vj6)
    vw9 = max(vj8, nt2)

    # Combine branches by max and min.
    # Used in later blocks: vx0, vx1, vx2, vx3, vx4, vx5, vx6, vx7, vx8, vx9.
    vx0 = max(s9, vk0)
    vx1 = max(al9, vk3)
    vx2 = min(vk4, mt6)
    vx3 = max(po8, vk6)
    vx4 = min(vk8, uh3)
    vx5 = max(hm7, vl0)
    vx6 = min(no7, vl2)
    vx7 = min(ux7, vl4)
    vx8 = min(vi0, qi4)
    vx9 = min(cp4, vk7)

    # Combine branches by max and min.
    # Used in later blocks: vy0, vy1, vy2, vy3, vy4, vy5, vy6, vy7, vy8, vy9.
    vy0 = max(cu4, vl5)
    vy1 = max(qi6, vl6)
    vy2 = min(ny0, vm0)
    vy3 = max(a1, vm1)
    vy4 = max(az9, vm2)
    vy5 = min(na1, vm6)
    vy6 = min(x0, vm8)
    vy7 = min(vm9, qk6)
    vy8 = max(fv0, vm0)
    vy9 = min(vn0, qk8)

    # Combine branches by max and min.
    # Used in later blocks: vz0, vz1, vz2, vz3, vz4, vz5, vz6, vz7, vz8, vz9.
    vz0 = max(ji8, vn1)
    vz1 = min(vn2, pu3)
    vz2 = min(hr6, vn3)
    vz3 = min(vl1, rc5)
    vz4 = min(vk8, ku4)
    vz5 = min(q2, vn9)
    vz6 = max(vo0, qm0)
    vz7 = max(bu5, vo1)
    vz8 = max(vj0, eg2)
    vz9 = max(td1, vo4)

    # Combine branches by max and min.
    # Used in later blocks: wa0, wa1, wa2, wa3, wa4, wa5, wa6, wa7, wa8, wa9.
    wa0 = min(vk8, nc8)
    wa1 = max(bu0, vo5)
    wa2 = max(vo7, jl8)
    wa3 = max(vo8, gf6)
    wa4 = min(vh9, um6)
    wa5 = min(fq8, vo9)
    wa6 = min(vp1, vc5)
    wa7 = min(vp3, un5)
    wa8 = min(cz5, vo9)
    wa9 = max(bq7, vo5)

    # Combine branches by max and min.
    # Used in later blocks: wb0, wb1, wb2, wb3, wb4, wb5, wb6, wb7, wb8, wb9.
    wb0 = max(vo5, ej1)
    wb1 = min(vi5, ti9)
    wb2 = min(vi0, va1)
    wb3 = min(jm7, vp7)
    wb4 = min(vp8, ib5)
    wb5 = max(vp9, vd7)
    wb6 = min(vj2, mu9)
    wb7 = max(vq1, kz1)
    wb8 = max(bd3, vq5)
    wb9 = min(nw5, vq7)

    # Combine branches by max and min.
    # Used in later blocks: wc0, wc1, wc2, wc3, wc4, wc5, wc6, wc7, wc8, wc9.
    wc0 = min(vh9, pq6)
    wc1 = min(ij3, vq8)
    wc2 = max(bl8, vj7)
    wc3 = max(aa9, vr0)
    wc4 = min(vn3, me7)
    wc5 = min(av7, vm3)
    wc6 = max(tq6, vm3)
    wc7 = min(gc2, vr2)
    wc8 = min(ta5, vr2)
    wc9 = max(ga7, vr6)

    # Combine branches by max and min.
    # Used in later blocks: wd0, wd1, wd2, wd3, wd4, wd5, wd6, wd7, wd8, wd9.
    wd0 = min(vr7, tl3)
    wd1 = max(kp7, vr9)
    wd2 = max(pr5, vt1)
    wd3 = min(vt2, rx7)
    wd4 = max(m2, vt4)
    wd5 = max(cw1, vt5)
    wd6 = min(lo0, vt6)
    wd7 = max(dm1, vj7)
    wd8 = min(vq3, en7)
    wd9 = min(vt7, tm7)

    # Combine branches by max and min.
    # Used in later blocks: we0, we1, we2, we3, we4, we5, we6, we7, we8, we9.
    we0 = max(cw5, vt8)
    we1 = max(vt9, gn7)
    we2 = min(rl9, vu0)
    we3 = max(c7, vu1)
    we4 = min(ew8, vj5)
    we5 = max(jr9, vu4)
    we6 = min(vu5, ck0)
    we7 = min(gd5, vu6)
    we8 = min(vn9, qb4)
    we9 = max(au4, vu6)

    # Combine branches by max and min.
    # Used in later blocks: wf0, wf1, wf2, wf3, wf4, wf5, wf6, wf7, wf8, wf9.
    wf0 = min(vu9, ud0)
    wf1 = min(cc2, vv1)
    wf2 = max(mj3, vv2)
    wf3 = max(vv3, vi1)
    wf4 = min(vv4, to5)
    wf5 = max(vv5, rk8)
    wf6 = max(ah0, vv6)
    wf7 = max(bk1, vv7)
    wf8 = min(vv8, oo0)
    wf9 = max(fe7, vv9)

    # Combine branches by max and min.
    # Used in later blocks: wg0, wg1, wg2, wg3, wg4, wg5, wg6, wg7, wg8, wg9.
    wg0 = min(np5, vw0)
    wg1 = min(aa0, vw1)
    wg2 = max(bd5, vw2)
    wg3 = min(h9, vw3)
    wg4 = min(pm3, vv7)
    wg5 = max(lm3, vw4)
    wg6 = max(x6, vw5)
    wg7 = max(z1, vv9)
    wg8 = max(tq6, vw6)
    wg9 = min(vw7, rn2)

    # Combine branches by max and min.
    # Used in later blocks: wh0, wh1, wh2, wh3, wh4, wh5, wh6, wh7, wh8, wh9.
    wh0 = max(vj7, vw9)
    wh1 = max(vx0, an4)
    wh2 = min(vx1, ug9)
    wh3 = min(vx3, ot7)
    wh4 = max(td7, vx4)
    wh5 = max(ad2, vx6)
    wh6 = min(dt8, vx7)
    wh7 = max(bh8, vw2)
    wh8 = max(be7, vx9)
    wh9 = min(vv3, tu1)

    # Combine branches by max and min.
    # Used in later blocks: wi0, wi1, wi2, wi3, wi4, wi5, wi6, wi7, wi8, wi9.
    wi0 = min(vv4, ko0)
    wi1 = max(ea8, vy2)
    wi2 = min(x0, vy3)
    wi3 = max(ay2, vy7)
    wi4 = max(vw3, pt7)
    wi5 = max(dn0, vy9)
    wi6 = max(ba9, vz2)
    wi7 = min(uv1, vz3)
    wi8 = max(kh1, vz5)
    wi9 = max(vw1, vz1)

    # Combine branches by max and min.
    # Used in later blocks: wj0, wj1, wj2, wj3, wj4, wj5, wj6, wj7, wj8, wj9.
    wj0 = min(vz8, qm4)
    wj1 = max(vz9, cf1)
    wj2 = max(iy1, wa0)
    wj3 = min(wa1, vo6)
    wj4 = min(mq7, wa3)
    wj5 = max(vx3, jm7)
    wj6 = max(nx0, wa4)
    wj7 = max(wa5, ne0)
    wj8 = min(vz8, re4)
    wj9 = min(vy4, vp0)

    # Combine branches by max and min.
    # Used in later blocks: wk0, wk1, wk2, wk3, wk4, wk5, wk6, wk7, wk8, wk9.
    wk0 = max(vv2, ty3)
    wk1 = max(oe0, wa7)
    wk2 = min(dt6, wa9)
    wk3 = max(hj6, wb1)
    wk4 = min(ki5, vy3)
    wk5 = min(bn0, vw4)
    wk6 = min(wb3, uo3)
    wk7 = min(wa5, ng5)
    wk8 = min(wb5, tj5)
    wk9 = max(b4, wb6)

    # Combine branches by max and min.
    # Used in later blocks: wl0, wl1, wl2, wl3, wl4, wl5, wl6, wl7, wl8, wl9.
    wl0 = min(be8, wb3)
    wl1 = max(ja8, wb7)
    wl2 = min(ay5, vy3)
    wl3 = max(vw3, iy9)
    wl4 = max(pj8, wb8)
    wl5 = max(mt2, wb5)
    wl6 = min(wa9, mx1)
    wl7 = min(vz1, tk1)
    wl8 = max(pj8, wc4)
    wl9 = min(wc6, gl1)

    # Combine branches by max and min.
    # Used in later blocks: wm0, wm1, wm2, wm3, wm4, wm5, wm6, wm7, wm8, wm9.
    wm0 = max(jo3, wc7)
    wm1 = min(vy5, oi4)
    wm2 = min(nm3, wc9)
    wm3 = max(vx7, ua9)
    wm4 = min(bp8, wa4)
    wm5 = min(vx0, bv3)
    wm6 = min(wd2, uq9)
    wm7 = min(mx2, vy2)
    wm8 = max(cv6, vv5)
    wm9 = min(ca1, wd5)

    # Combine branches by max and min.
    # Used in later blocks: wn0, wn1, wn2, wn3, wn4, wn5, wn6, wn7, wn8, wn9.
    wn0 = max(vv6, fb4)
    wn1 = min(mu5, wd7)
    wn2 = max(qy4, wd8)
    wn3 = min(wd7, ry1)
    wn4 = min(we0, vg6)
    wn5 = min(wd5, tm8)
    wn6 = max(bn8, vz8)
    wn7 = max(jr8, we2)
    wn8 = max(we4, vh2)
    wn9 = min(vy6, tn5)

    # Combine branches by max and min.
    # Used in later blocks: wo0, wo1, wo2, wo3, wo4, wo5, wo6, wo7, wo8, wo9.
    wo0 = min(we5, we6)
    wo1 = max(pk0, we7)
    wo2 = min(pc5, we9)
    wo3 = max(h5, wf0)
    wo4 = min(gp6, wf2)
    wo5 = min(wf3, cw6)
    wo6 = min(om3, wf4)
    wo7 = min(wf5, ud8)
    wo8 = min(ad6, wf7)
    wo9 = max(dd6, wf8)

    # Combine branches by max and min.
    # Used in later blocks: wp0, wp1, wp2, wp3, wp4, wp5, wp6, wp7, wp8, wp9.
    wp0 = max(ai9, wf9)
    wp1 = max(wg0, kc5)
    wp2 = max(di8, wg1)
    wp3 = max(bp3, wg2)
    wp4 = max(bq5, wg3)
    wp5 = max(wg4, dl6)
    wp6 = min(wg5, hd8)
    wp7 = min(wg6, uf3)
    wp8 = min(bn1, wf9)
    wp9 = max(al9, wg7)

    # Combine branches by max and min.
    # Used in later blocks: wq0, wq1, wq2, wq3, wq4, wq5, wq6, wq7, wq8, wq9.
    wq0 = min(fn0, wg8)
    wq1 = min(wh0, oq8)
    wq2 = min(dd5, wh1)
    wq3 = min(az3, wf8)
    wq4 = max(ta1, wh2)
    wq5 = max(wg7, ll0)
    wq6 = min(kj3, wh3)
    wq7 = min(wh5, nw3)
    wq8 = min(ho9, wh7)
    wq9 = min(ev3, wh8)

    # Combine branches by max and min.
    # Used in later blocks: wr0, wr1, wr2, wr3, wr4, wr5, wr6, wr7, wr8, wr9.
    wr0 = max(dg9, wi0)
    wr1 = min(fr5, wi1)
    wr2 = max(fk8, wi2)
    wr3 = min(qi7, wi3)
    wr4 = min(wh5, tg0)
    wr5 = min(wi4, rr4)
    wr6 = min(wi6, vn4)
    wr7 = min(wi7, ql5)
    wr8 = min(wi8, jk7)
    wr9 = min(wi9, ul2)

    # Combine branches by max and min.
    # Used in later blocks: wt0, wt1, wt2, wt3, wt4, wt5, wt6, wt7, wt8, wt9.
    wt0 = min(wi4, vo3)
    wt1 = min(e2, wj1)
    wt2 = max(ly9, wj4)
    wt3 = min(ad7, wj5)
    wt4 = min(ay7, wj6)
    wt5 = max(qn5, wj8)
    wt6 = max(aw8, wf5)
    wt7 = min(mj5, wk1)
    wt8 = min(wf5, mc1)
    wt9 = max(v3, wf9)

    # Combine branches by max and min.
    # Used in later blocks: wu0, wu1, wu2, wu3, wu4, wu5, wu6, wu7, wu8, wu9.
    wu0 = min(wk2, oe4)
    wu1 = min(wh3, vp5)
    wu2 = max(cb5, wk4)
    wu3 = min(wk5, of3)
    wu4 = max(wf8, iv2)
    wu5 = max(wf9, ij3)
    wu6 = max(wl1, ng9)
    wu7 = max(nv5, wi2)
    wu8 = min(hp6, wk2)
    wu9 = max(wl2, ch6)

    # Combine branches by max and min.
    # Used in later blocks: wv0, wv1, wv2, wv3, wv4, wv5, wv6, wv7, wv8, wv9.
    wv0 = min(wl4, wl5)
    wv1 = min(ev4, wg8)
    wv2 = min(lw5, wk5)
    wv3 = min(wk2, vq9)
    wv4 = max(fo7, wl9)
    wv5 = min(py9, wm0)
    wv6 = min(im4, wf6)
    wv7 = max(bg2, wm2)
    wv8 = max(wf6, pg0)
    wv9 = max(wm6, ur0)

    # Combine branches by max and min.
    # Used in later blocks: ww0, ww1, ww2, ww3, ww4, ww5, ww6, ww7, ww8, ww9.
    ww0 = max(bo8, wm7)
    ww1 = max(wm7, cj2)
    ww2 = min(ur2, wm8)
    ww3 = min(aw6, wn0)
    ww4 = max(am1, wn1)
    ww5 = max(bl9, wn3)
    ww6 = min(wi5, nk2)
    ww7 = max(ai9, wn5)
    ww8 = min(lk7, wn6)
    ww9 = min(tp4, wh8)

    # Combine branches by max and min.
    # Used in later blocks: wx0, wx1, wx2, wx3, wx4, wx5, wx6, wx7, wx8, wx9.
    wx0 = min(wg2, je3)
    wx1 = max(wo1, ep1)
    wx2 = min(wo1, ep3)
    wx3 = min(wh9, qb8)
    wx4 = min(vh6, wo3)
    wx5 = min(au5, wo4)
    wx6 = max(a0, wo5)
    wx7 = max(jy1, wo6)
    wx8 = max(wo7, im8)
    wx9 = max(ac1, wo8)

    # Combine branches by max and min.
    # Used in later blocks: wy0, wy1, wy2, wy3, wy4, wy5, wy6, wy7, wy8, wy9.
    wy0 = min(wo9, lj1)
    wy1 = min(bc7, wp0)
    wy2 = min(wp1, lk6)
    wy3 = min(bl1, wp3)
    wy4 = min(bq4, wp4)
    wy5 = min(wp5, tq1)
    wy6 = max(i8, wp6)
    wy7 = min(qw4, wp7)
    wy8 = min(wp0, pm6)
    wy9 = max(m6, wp8)

    # Combine branches by max and min.
    # Used in later blocks: wz0, wz1, wz2, wz3, wz4, wz5, wz6, wz7, wz8, wz9.
    wz0 = min(qw7, wp9)
    wz1 = max(p0, wq0)
    wz2 = min(wq2, qf7)
    wz3 = min(ba6, wq3)
    wz4 = min(ug7, wq4)
    wz5 = min(wq7, ro9)
    wz6 = min(o5, wo4)
    wz7 = max(ax4, wq8)
    wz8 = min(wq7, tu5)
    wz9 = min(kn9, wr0)

    # Combine branches by max and min.
    # Used in later blocks: xa0, xa1, xa2, xa3, xa4, xa5, xa6, xa7, xa8, xa9.
    xa0 = max(ba1, wr1)
    xa1 = min(bb6, wr2)
    xa2 = min(wo8, tv2)
    xa3 = min(vy6, wr3)
    xa4 = min(ac0, wo9)
    xa5 = max(wr5, oz4)
    xa6 = max(cl6, wr6)
    xa7 = max(e2, wr7)
    xa8 = min(wr4, tg2)
    xa9 = min(wo9, vn7)

    # Combine branches by max and min.
    # Used in later blocks: xb0, xb1, xb2, xb3, xb4, xb5, xb6, xb7, xb8, xb9.
    xb0 = max(pu6, wr9)
    xb1 = max(um1, wt1)
    xb2 = min(rd9, wt2)
    xb3 = max(wq3, dt3)
    xb4 = min(mb5, wt3)
    xb5 = min(wt8, vp4)
    xb6 = min(wt9, wa8)
    xb7 = max(wu0, wb0)
    xb8 = max(y1, wq7)
    xb9 = min(kw7, wu1)

    # Combine branches by max and min.
    # Used in later blocks: xc0, xc1, xc2, xc3, xc4, xc5, xc6, xc7, xc8, xc9.
    xc0 = max(z1, wt8)
    xc1 = min(wu4, tz2)
    xc2 = max(bb7, wq6)
    xc3 = min(wr0, wk7)
    xc4 = min(wu6, ic5)
    xc5 = min(md4, wu7)
    xc6 = max(bd3, wv0)
    xc7 = max(qx3, wt3)
    xc8 = max(da6, wv1)
    xc9 = max(b4, wv2)

    # Combine branches by max and min.
    # Used in later blocks: xd0, xd1, xd2, xd3, xd4, xd5, xd6, xd7, xd8, xd9.
    xd0 = min(tq2, wv2)
    xd1 = max(ej5, wu1)
    xd2 = max(rr0, wv3)
    xd3 = min(wv1, qq0)
    xd4 = min(hb9, wq3)
    xd5 = max(wv6, ie0)
    xd6 = min(wo5, nh9)
    xd7 = min(ah8, wv7)
    xd8 = min(hd3, wv8)
    xd9 = min(wv9, rx6)

    # Combine branches by max and min.
    # Used in later blocks: xe0, xe1, xe2, xe3, xe4, xe5, xe6, xe7, xe8, xe9.
    xe0 = min(wo4, ea5)
    xe1 = max(wo4, qo5)
    xe2 = max(e5, wr1)
    xe3 = min(aw1, ww1)
    xe4 = min(ww4, wn2)
    xe5 = min(ww5, vg1)
    xe6 = max(j9, ww6)
    xe7 = min(ww7, rj0)
    xe8 = max(k1, wt8)
    xe9 = max(tl7, ww9)

    # Combine branches by max and min.
    # Used in later blocks: xf0, xf1, xf2, xf3, xf4, xf5, xf6, xf7, xf8, xf9.
    xf0 = min(wx1, ep2)
    xf1 = max(wq2, iu8)
    xf2 = min(wr4, rj8)
    xf3 = max(oq5, wx3)
    xf4 = min(ut7, wx4)
    xf5 = max(u6, wx5)
    xf6 = min(bd1, wx6)
    xf7 = min(wx8, qv0)
    xf8 = max(pk6, wx9)
    xf9 = max(bh3, wy1)

    # Combine branches by max and min.
    # Used in later blocks: xg0, xg1, xg2, xg3, xg4, xg5, xg6, xg7, xg8, xg9.
    xg0 = min(n2, wy2)
    xg1 = max(wy1, wp2)
    xg2 = min(wy3, qv9)
    xg3 = min(aj9, wy4)
    xg4 = min(wy6, lm4)
    xg5 = max(wy7, pm5)
    xg6 = min(wy8, op7)
    xg7 = min(k7, wz1)
    xg8 = min(wx6, nt0)
    xg9 = max(iy1, wz3)

    # Combine branches by max and min.
    # Used in later blocks: xh0, xh1, xh2, xh3, xh4, xh5, xh6, xh7, xh8, xh9.
    xh0 = max(df3, wz5)
    xh1 = max(jd6, wz6)
    xh2 = min(wy3, rp4)
    xh3 = max(jy6, wy6)
    xh4 = max(qy7, wz8)
    xh5 = max(bg2, wz9)
    xh6 = min(xa1, ox5)
    xh7 = max(bf5, xa3)
    xh8 = max(ba9, xa4)
    xh9 = max(g2, wz5)

    # Combine branches by max and min.
    # Used in later blocks: xi0, xi1, xi2, xi3, xi4, xi5, xi6, xi7, xi8, xi9.
    xi0 = min(xa6, rr8)
    xi1 = min(xa7, xa8)
    xi2 = min(xb0, nb8)
    xi3 = max(li2, wy1)
    xi4 = min(ik1, xb3)
    xi5 = max(qo2, xb4)
    xi6 = min(f9, xb5)
    xi7 = min(xb7, wk3)
    xi8 = min(xb8, ej3)
    xi9 = max(xa1, gh9)

    # Combine branches by max and min.
    # Used in later blocks: xj0, xj1, xj2, xj3, xj4, xj5, xj6, xj7, xj8, xj9.
    xj0 = max(xb9, wu2)
    xj1 = min(cp9, xb9)
    xj2 = max(wy3, ch3)
    xj3 = min(xc6, vq6)
    xj4 = min(na6, xc9)
    xj5 = max(xd0, og9)
    xj6 = min(xc7, xd1)
    xj7 = min(xd2, la3)
    xj8 = max(wz7, pe9)
    xj9 = max(wy4, py3)

    # Combine branches by max and min.
    # Used in later blocks: xk0, xk1, xk2, xk3, xk4, xk5, xk6, xk7, xk8, xk9.
    xk0 = min(wy3, gh4)
    xk1 = max(wz8, pz1)
    xk2 = max(au5, xd7)
    xk3 = min(wy5, gl9)
    xk4 = min(wu5, xd9)
    xk5 = max(wx6, il9)
    xk6 = min(b7, xe2)
    xk7 = max(wy2, oz4)
    xk8 = min(ty1, wy8)
    xk9 = min(xe2, ri2)

    # Combine branches by max and min.
    # Used in later blocks: xl0, xl1, xl2, xl3, xl4, xl5, xl6, xl7, xl8, xl9.
    xl0 = max(i4, xe4)
    xl1 = min(il9, wz3)
    xl2 = min(wx8, vg7)
    xl3 = min(xc9, qt6)
    xl4 = max(xf0, wx2)
    xl5 = max(xf5, ol6)
    xl6 = min(xf6, rz7)
    xl7 = max(cl4, xf7)
    xl8 = min(jz7, xf8)
    xl9 = max(gz6, xf9)

    # Combine branches by max and min.
    # Used in later blocks: xm0, xm1, xm2, xm3, xm4, xm5, xm6, xm7, xm8, xm9.
    xm0 = min(xg1, fh0)
    xm1 = max(bo7, xg2)
    xm2 = min(bb2, xf5)
    xm3 = max(bq3, xg3)
    xm4 = max(ai9, xg4)
    xm5 = max(iu6, xg6)
    xm6 = max(xg7, fl5)
    xm7 = max(qf1, xg7)
    xm8 = min(xg8, wg9)
    xm9 = min(xg9, qx8)

    # Combine branches by max and min.
    # Used in later blocks: xn0, xn1, xn2, xn3, xn4, xn5, xn6, xn7, xn8, xn9.
    xn0 = min(vl1, xh0)
    xn1 = min(xh1, mw6)
    xn2 = max(dm4, xh2)
    xn3 = max(tu0, xh3)
    xn4 = min(xh4, hq0)
    xn5 = max(xf6, ui8)
    xn6 = min(xh5, vl8)
    xn7 = min(xf9, qj6)
    xn8 = min(eq0, xf9)
    xn9 = max(qy7, xh6)

    # Combine branches by max and min.
    # Used in later blocks: xo0, xo1, xo2, xo3, xo4, xo5, xo6, xo7, xo8, xo9.
    xo0 = max(il0, xh7)
    xo1 = max(xg4, kr7)
    xo2 = max(pk3, xi0)
    xo3 = max(aw8, xi2)
    xo4 = max(fa4, xg7)
    xo5 = min(va7, xi4)
    xo6 = min(xi5, od5)
    xo7 = min(mp3, xh5)
    xo8 = max(cn4, xi6)
    xo9 = max(n3, xg3)

    # Combine branches by max and min.
    # Used in later blocks: xp0, xp1, xp2, xp3, xp4, xp5, xp6, xp7, xp8, xp9.
    xp0 = min(xj0, pw3)
    xp1 = max(fg5, xj1)
    xp2 = min(xj2, rf8)
    xp3 = min(kl0, xi4)
    xp4 = max(nr1, xi4)
    xp5 = max(xg4, ug5)
    xp6 = min(mm8, xh9)
    xp7 = min(dt7, xg8)
    xp8 = min(xj5, xj6)
    xp9 = max(i4, xj7)

    # Combine branches by max and min.
    # Used in later blocks: xq0, xq1, xq2, xq3, xq4, xq5, xq6, xq7, xq8, xq9.
    xq0 = min(xj8, wl7)
    xq1 = min(wb7, xj9)
    xq2 = max(ac1, xg3)
    xq3 = min(gl4, xk1)
    xq4 = max(xg8, vt0)
    xq5 = min(lb9, xk5)
    xq6 = max(cw3, xf5)
    xq7 = min(xg1, lc5)
    xq8 = min(kh9, xh3)
    xq9 = min(xe8, xl2)

    # Combine branches by max and min.
    # Used in later blocks: xr0, xr1, xr2, xr3, xr4, xr5, xr6, xr7, xr8, xr9.
    xr0 = max(oc9, xl3)
    xr1 = max(n2, xi6)
    xr2 = min(cl5, xl5)
    xr3 = max(ev1, xl6)
    xr4 = min(xl8, mm4)
    xr5 = max(az5, xl9)
    xr6 = min(bj3, xl7)
    xr7 = max(xm0, dj1)
    xr8 = min(xm1, ue8)
    xr9 = max(xm2, kd7)

    # Combine branches by max and min.
    # Used in later blocks: xt0, xt1, xt2, xt3, xt4, xt5, xt6, xt7, xt8, xt9.
    xt0 = min(b7, xm3)
    xt1 = min(io0, xm4)
    xt2 = min(xg5, xm5)
    xt3 = min(f3, xm6)
    xt4 = min(xm7, vj4)
    xt5 = max(aj1, xm4)
    xt6 = min(mk8, xm7)
    xt7 = min(da3, xm6)
    xt8 = min(xm9, mr5)
    xt9 = min(eq0, xl9)

    # Combine branches by max and min.
    # Used in later blocks: xu0, xu1, xu2, xu3, xu4, xu5, xu6, xu7, xu8, xu9.
    xu0 = max(ba7, xn0)
    xu1 = max(xn1, ho4)
    xu2 = min(tu4, xn2)
    xu3 = min(xn3, rp5)
    xu4 = max(ae7, xn4)
    xu5 = max(xn5, vl7)
    xu6 = max(xn6, pr2)
    xu7 = max(dm6, xn7)
    xu8 = max(ev6, xn8)
    xu9 = max(mj3, xn9)

    # Combine branches by max and min.
    # Used in later blocks: xv0, xv1, xv2, xv3, xv4, xv5, xv6, xv7, xv8, xv9.
    xv0 = min(xn7, jh2)
    xv1 = max(xm2, ob0)
    xv2 = max(bw9, xn1)
    xv3 = min(xm3, jj3)
    xv4 = min(xo2, xi1)
    xv5 = max(xm2, uv9)
    xv6 = min(ql7, xo3)
    xv7 = min(xm7, jl1)
    xv8 = min(jx7, xo4)
    xv9 = max(be5, xl8)

    # Combine branches by max and min.
    # Used in later blocks: xw0, xw1, xw2, xw3, xw4, xw5, xw6, xw7, xw8, xw9.
    xw0 = min(mb4, xo5)
    xw1 = max(qe4, xn9)
    xw2 = max(mx1, xo7)
    xw3 = min(xo8, oe2)
    xw4 = min(un8, xo9)
    xw5 = min(xi9, xp0)
    xw6 = min(al0, xp4)
    xw7 = max(fw0, xo5)
    xw8 = min(qc5, xn4)
    xw9 = max(xm9, qz9)

    # Combine branches by max and min.
    # Used in later blocks: xx0, xx1, xx2, xx3, xx4, xx5, xx6, xx7, xx8, xx9.
    xx0 = max(e5, xp6)
    xx1 = min(vl2, xp7)
    xx2 = min(he4, xm9)
    xx3 = min(xn4, oh5)
    xx4 = min(wl1, xq2)
    xx5 = max(h5, xq3)
    xx6 = max(xl8, xk3)
    xx7 = max(be9, xq5)
    xx8 = max(xn5, ie6)
    xx9 = min(xq6, xk7)

    # Combine branches by max and min.
    # Used in later blocks: xy0, xy1, xy2, xy3, xy4, xy5, xy6, xy7, xy8, xy9.
    xy0 = max(xn5, cj1)
    xy1 = min(xl7, eu2)
    xy2 = min(xp7, ur3)
    xy3 = min(xl5, mh0)
    xy4 = min(cp4, xr3)
    xy5 = min(ax1, xr4)
    xy6 = min(fe5, xr5)
    xy7 = max(j9, xr6)
    xy8 = max(iq7, xr7)
    xy9 = min(xr9, vj1)

    # Combine branches by max and min.
    # Used in later blocks: xz0, xz1, xz2, xz3, xz4, xz5, xz6, xz7, xz8, xz9.
    xz0 = max(p1, xt1)
    xz1 = min(xt3, tb8)
    xz2 = max(h5, xt4)
    xz3 = min(qd4, xt5)
    xz4 = max(xt4, vj9)
    xz5 = max(bh8, xt6)
    xz6 = min(xt7, wz2)
    xz7 = max(xt8, pn7)
    xz8 = max(fc4, xr8)
    xz9 = min(bw0, xt9)

    # Combine branches by max and min.
    # Used in later blocks: ya0, ya1, ya2, ya3, ya4, ya5, ya6, ya7, ya8, ya9.
    ya0 = min(xr7, ro6)
    ya1 = max(xt9, br4)
    ya2 = min(xu0, ap4)
    ya3 = min(p9, xu1)
    ya4 = max(qd4, xu2)
    ya5 = min(xu4, pq8)
    ya6 = min(xu5, xu6)
    ya7 = min(xu7, lv4)
    ya8 = min(xu8, xu9)
    ya9 = min(xt3, kp9)

    # Combine branches by max and min.
    # Used in later blocks: yb0, yb1, yb2, yb3, yb4, yb5, yb6, yb7, yb8, yb9.
    yb0 = max(y7, xv0)
    yb1 = min(xr7, oa1)
    yb2 = max(bw9, xr7)
    yb3 = max(fg4, xv1)
    yb4 = max(dg1, xr5)
    yb5 = min(xv4, va5)
    yb6 = min(xv6, gd4)
    yb7 = max(xv7, jl2)
    yb8 = min(xt7, xv8)
    yb9 = min(qm8, xv9)

    # Combine branches by max and min.
    # Used in later blocks: yc0, yc1, yc2, yc3, yc4, yc5, yc6, yc7, yc8, yc9.
    yc0 = max(jh5, xv4)
    yc1 = max(xw0, gg6)
    yc2 = min(xw2, vc6)
    yc3 = min(xw4, ti8)
    yc4 = max(xw5, xp1)
    yc5 = max(xw5, og5)
    yc6 = max(xp3, xw6)
    yc7 = min(vn5, xw7)
    yc8 = min(xr2, vq2)
    yc9 = min(kr2, xw4)

    # Combine branches by max and min.
    # Used in later blocks: yd0, yd1, yd2, yd3, yd4, yd5, yd6, yd7, yd8, yd9.
    yd0 = min(pw7, xw9)
    yd1 = max(xr8, ca5)
    yd2 = max(ko2, xx2)
    yd3 = max(jb8, xx3)
    yd4 = min(bp3, xr9)
    yd5 = min(xx7, pg8)
    yd6 = min(rk5, xx8)
    yd7 = min(xu0, nt1)
    yd8 = min(xy0, oj4)
    yd9 = min(cw2, xt9)

    # Combine branches by max and min.
    # Used in later blocks: ye0, ye1, ye2, ye3, ye4, ye5, ye6, ye7, ye8, ye9.
    ye0 = max(bb7, xv1)
    ye1 = max(xr4, vv0)
    ye2 = min(xy4, bg0)
    ye3 = max(wf6, xy5)
    ye4 = max(xy6, ff0)
    ye5 = min(xy7, mn7)
    ye6 = max(xy8, pm0)
    ye7 = max(q3, xy9)
    ye8 = min(hd1, xz0)
    ye9 = min(cz5, xy7)

    # Combine branches by max and min.
    # Used in later blocks: yf0, yf1, yf2, yf3, yf4, yf5, yf6, yf7, yf8, yf9.
    yf0 = max(xg4, xz1)
    yf1 = min(bl1, xz2)
    yf2 = max(fo7, xz3)
    yf3 = min(xz5, lo5)
    yf4 = max(qx6, xz6)
    yf5 = min(xz4, fp3)
    yf6 = min(mr3, xz2)
    yf7 = min(xz7, lp6)
    yf8 = max(dm4, xz5)
    yf9 = min(xz8, qy5)

    # Combine branches by max and min.
    # Used in later blocks: yg0, yg1, yg2, yg3, yg4, yg5, yg6, yg7, yg8, yg9.
    yg0 = max(xz9, nu8)
    yg1 = max(bq5, xz9)
    yg2 = min(xy4, fu0)
    yg3 = max(be9, ya0)
    yg4 = min(xz9, ou6)
    yg5 = max(k2, ya2)
    yg6 = max(ya4, je7)
    yg7 = max(kn6, ya5)
    yg8 = min(xz0, kp1)
    yg9 = min(xz9, kp3)

    # Combine branches by max and min.
    # Used in later blocks: yh0, yh1, yh2, yh3, yh4, yh5, yh6, yh7, yh8, yh9.
    yh0 = min(ya9, kq0)
    yh1 = max(to3, yb0)
    yh2 = min(yb0, lv9)
    yh3 = max(s4, yb1)
    yh4 = min(ya9, rr3)
    yh5 = max(fr0, yb2)
    yh6 = min(xz9, pt9)
    yh7 = max(ao3, ya7)
    yh8 = min(yb4, xv2)
    yh9 = max(af7, yb5)

    # Combine branches by max and min.
    # Used in later blocks: yi0, yi1, yi2, yi3, yi4, yi5, yi6, yi7, yi8, yi9.
    yi0 = min(xy7, vn8)
    yi1 = max(yb0, tg3)
    yi2 = max(yb6, rt2)
    yi3 = min(in9, yb8)
    yi4 = min(ev8, yb7)
    yi5 = min(yb8, mz0)
    yi6 = min(yb7, wj3)
    yi7 = min(yc0, wt4)
    yi8 = max(xz5, um8)
    yi9 = max(k0, yb3)

    # Combine branches by max and min.
    # Used in later blocks: yj0, yj1, yj2, yj3, yj4, yj5, yj6, yj7, yj8, yj9.
    yj0 = min(yc5, xc5)
    yj1 = min(yc6, yc7)
    yj2 = max(yc8, wu8)
    yj3 = max(yd0, xp5)
    yj4 = min(bz3, yd1)
    yj5 = min(uo1, yc6)
    yj6 = min(yd2, xp8)
    yj7 = min(yd3, qp6)
    yj8 = max(o5, yb0)
    yj9 = max(xy8, xd4)

    # Combine branches by max and min.
    # Used in later blocks: yk0, yk1, yk2, yk3, yk4, yk5, yk6, yk7, yk8, yk9.
    yk0 = max(h9, ya2)
    yk1 = max(cl4, yd4)
    yk2 = max(xz9, ak6)
    yk3 = min(ij9, ya4)
    yk4 = min(ug5, yb2)
    yk5 = max(qx3, yd7)
    yk6 = max(f1, xy9)
    yk7 = max(lv8, yd8)
    yk8 = max(eb6, yd9)
    yk9 = max(aw1, yc9)

    # Combine branches by max and min.
    # Used in later blocks: yl0, yl1, yl2, yl3, yl4, yl5, yl6, yl7, yl8, yl9.
    yl0 = max(yb0, ut3)
    yl1 = max(au1, xz7)
    yl2 = min(ye0, nl5)
    yl3 = min(qf6, ye1)
    yl4 = min(cr9, ye2)
    yl5 = min(qu0, ye3)
    yl6 = min(cp4, ye4)
    yl7 = max(dg0, ye5)
    yl8 = min(fg6, ye6)
    yl9 = min(ye7, mo9)

    # Combine branches by max and min.
    # Used in later blocks: ym0, ym1, ym2, ym3, ym4, ym5, ym6, ym7, ym8, ym9.
    ym0 = min(ye2, uv6)
    ym1 = min(c8, ye8)
    ym2 = max(nm6, ye9)
    ym3 = min(yf0, rm8)
    ym4 = max(fn6, yf1)
    ym5 = max(yf1, vw8)
    ym6 = min(yf2, dr1)
    ym7 = min(xz4, yf3)
    ym8 = min(yf4, fp0)
    ym9 = min(fp2, yf5)

    # Combine branches by max and min.
    # Used in later blocks: yn0, yn1, yn2, yn3, yn4, yn5, yn6, yn7, yn8, yn9.
    yn0 = min(rn9, yf8)
    yn1 = max(ye5, fr7)
    yn2 = max(yf9, wq5)
    yn3 = min(kc4, yg0)
    yn4 = min(m2, yg1)
    yn5 = max(yg2, qy9)
    yn6 = min(yg3, kk0)
    yn7 = max(nv6, yg4)
    yn8 = min(yg5, tt7)
    yn9 = max(be8, ye2)

    # Combine branches by max and min.
    # Used in later blocks: yo0, yo1, yo2, yo3, yo4, yo5, yo6, yo7, yo8, yo9.
    yo0 = min(bg2, yg7)
    yo1 = max(my2, yg8)
    yo2 = max(u4, yg9)
    yo3 = min(po9, yf8)
    yo4 = min(yh0, vm4)
    yo5 = max(br7, yh0)
    yo6 = min(yh1, lx1)
    yo7 = max(lm7, yh2)
    yo8 = max(yh3, oa2)
    yo9 = min(yg6, uz4)

    # Combine branches by max and min.
    # Used in later blocks: yp0, yp1, yp2, yp3, yp4, yp5, yp6, yp7, yp8, yp9.
    yp0 = max(cp0, yf8)
    yp1 = max(yh4, oz3)
    yp2 = min(kh5, yg0)
    yp3 = min(cw3, yh5)
    yp4 = min(yh7, va0)
    yp5 = min(e9, ye7)
    yp6 = max(rl1, yh2)
    yp7 = max(gw2, yi0)
    yp8 = min(dj7, yi2)
    yp9 = min(ja7, yi2)

    # Combine branches by max and min.
    # Used in later blocks: yq0, yq1, yq2, yq3, yq4, yq5, yq6, yq7, yq8, yq9.
    yq0 = max(yf5, pa9)
    yq1 = max(qe5, yi4)
    yq2 = max(bc1, yi5)
    yq3 = min(io0, yf0)
    yq4 = min(yi8, wj7)
    yq5 = min(yh3, wt5)
    yq6 = min(yi9, kx4)
    yq7 = min(ye5, ti3)
    yq8 = min(tp3, yi3)
    yq9 = min(j7, yi9)

    # Combine branches by max and min.
    # Used in later blocks: yr0, yr1, yr2, yr3, yr4, yr5, yr6, yr7, yr8, yr9.
    yr0 = max(dw3, yi8)
    yr1 = min(yi9, pd0)
    yr2 = min(yg1, ek0)
    yr3 = min(fc5, yi8)
    yr4 = max(wl0, yj0)
    yr5 = min(b0, yi9)
    yr6 = min(lg3, yj3)
    yr7 = min(yj4, el2)
    yr8 = max(y1, yj5)
    yr9 = max(z0, yj6)

    # Combine branches by max and min.
    # Used in later blocks: yt0, yt1, yt2, yt3, yt4, yt5, yt6, yt7, yt8, yt9.
    yt0 = min(yh2, ve6)
    yt1 = max(i1, yg7)
    yt2 = min(up7, yj8)
    yt3 = max(yj9, tk6)
    yt4 = min(yg5, fw8)
    yt5 = min(il6, yk0)
    yt6 = min(pp3, yj9)
    yt7 = min(nz4, yk1)
    yt8 = min(yk2, wc8)
    yt9 = min(yg3, rw8)

    # Combine branches by max and min.
    # Used in later blocks: yu0, yu1, yu2, yu3, yu4, yu5, yu6, yu7, yu8, yu9.
    yu0 = min(bn9, yg4)
    yu1 = min(ya8, yk5)
    yu2 = min(yi0, xb5)
    yu3 = min(ye3, mg7)
    yu4 = min(ye3, jj0)
    yu5 = min(ot7, yk9)
    yu6 = min(yl1, ld9)
    yu7 = min(yj4, vu7)
    yu8 = max(uf0, yl2)
    yu9 = max(bl9, yl3)

    # Combine branches by max and min.
    # Used in later blocks: yv0, yv1, yv2, yv3, yv4, yv5, yv6, yv7, yv8, yv9.
    yv0 = max(yl4, gu9)
    yv1 = max(yl5, rl2)
    yv2 = max(d5, yl6)
    yv3 = max(yl7, qv7)
    yv4 = max(il7, yl8)
    yv5 = max(u6, yl9)
    yv6 = max(ym0, hc3)
    yv7 = min(hd6, yl4)
    yv8 = max(ym1, tb4)
    yv9 = max(g5, ym2)

    # Combine branches by max and min.
    # Used in later blocks: yw0, yw1, yw2, yw3, yw4, yw5, yw6, yw7, yw8, yw9.
    yw0 = max(tq5, ym3)
    yw1 = min(mm8, ym4)
    yw2 = min(ym5, wq1)
    yw3 = min(ym6, uf9)
    yw4 = min(c7, ym8)
    yw5 = max(dq3, ym9)
    yw6 = max(ym8, ug3)
    yw7 = max(pn8, yn0)
    yw8 = min(im5, ym2)
    yw9 = min(ax0, ym2)

    # Combine branches by max and min.
    # Used in later blocks: yx0, yx1, yx2, yx3, yx4, yx5, yx6, yx7, yx8, yx9.
    yx0 = min(yn1, ot3)
    yx1 = max(yl7, iz4)
    yx2 = min(yn2, vk5)
    yx3 = min(pn5, ym6)
    yx4 = max(bg9, yn4)
    yx5 = max(wq5, yn5)
    yx6 = min(bd5, ym4)
    yx7 = max(bo4, yn6)
    yx8 = min(ew6, yn7)
    yx9 = max(fu5, yn8)

    # Combine branches by max and min.
    # Used in later blocks: yy0, yy1, yy2, yy3, yy4, yy5, yy6, yy7, yy8, yy9.
    yy0 = min(yn9, kl8)
    yy1 = min(h3, yo0)
    yy2 = min(yo1, tv0)
    yy3 = max(bj8, yl8)
    yy4 = max(bw9, yo3)
    yy5 = min(yo1, rb3)
    yy6 = max(yo6, kq5)
    yy7 = min(oa0, yo7)
    yy8 = max(lt2, yp1)
    yy9 = max(ft5, yp2)

    # Combine branches by max and min.
    # Used in later blocks: yz0, yz1, yz2, yz3, yz4, yz5, yz6, yz7, yz8, yz9.
    yz0 = max(df9, yp4)
    yz1 = min(yl7, yp5)
    yz2 = max(yl4, xv5)
    yz3 = min(f9, yp7)
    yz4 = max(ym8, wr8)
    yz5 = min(yp8, nb9)
    yz6 = max(yp9, nc0)
    yz7 = min(yp8, tg8)
    yz8 = min(ug2, yq0)
    yz9 = min(yq1, vb5)

    # Combine branches by max and min.
    # Used in later blocks: za0, za1, za2, za3, za4, za5, za6, za7, za8, za9.
    za0 = max(yq3, rd6)
    za1 = max(yl4, eh5)
    za2 = min(mb4, yq4)
    za3 = max(yl6, ei1)
    za4 = max(ro8, yq6)
    za5 = min(yl9, un3)
    za6 = max(ad2, yq7)
    za7 = max(qx6, yq8)
    za8 = min(qw9, yq2)
    za9 = max(yq9, ky0)

    # Combine branches by max and min.
    # Used in later blocks: zb0, zb1, zb2, zb3, zb4, zb5, zb6, zb7, zb8, zb9.
    zb0 = min(yr0, ib4)
    zb1 = max(ov0, yr1)
    zb2 = max(qg7, yq4)
    zb3 = max(yr2, gi9)
    zb4 = min(yr4, at1)
    zb5 = min(wq7, yq4)
    zb6 = max(yl7, ao9)
    zb7 = max(ja5, yr5)
    zb8 = min(yl6, yr7)
    zb9 = min(yr8, wb9)

    # Combine branches by max and min.
    # Used in later blocks: zc0, zc1, zc2, zc3, zc4, zc5, zc6, zc7, zc8, zc9.
    zc0 = max(yo0, pe3)
    zc1 = max(tv9, yt0)
    zc2 = max(qg8, yn5)
    zc3 = max(la8, yt2)
    zc4 = min(kj3, yt3)
    zc5 = max(ym9, xd5)
    zc6 = min(ny2, yt4)
    zc7 = min(lt5, yt5)
    zc8 = min(yn5, rw9)
    zc9 = max(yo6, lb2)

    # Combine branches by max and min.
    # Used in later blocks: zd0, zd1, zd2, zd3, zd4, zd5, zd6, zd7, zd8, zd9.
    zd0 = max(ym0, t6)
    zd1 = max(dx6, yu0)
    zd2 = min(yt5, vt3)
    zd3 = min(yu1, qq9)
    zd4 = max(yh5, yu1)
    zd5 = min(ym0, ak3)
    zd6 = max(ww3, yu3)
    zd7 = max(ah3, yu4)
    zd8 = min(ym2, af1)
    zd9 = max(dd5, ym3)

    # Combine branches by max and min.
    # Used in later blocks: ze0, ze1, ze2, ze3, ze4, ze5, ze6, ze7, ze8, ze9.
    ze0 = min(yp6, tm3)
    ze1 = min(yp0, mh4)
    ze2 = max(gq7, yu5)
    ze3 = max(pr0, yt4)
    ze4 = min(yl4, yd6)
    ze5 = max(yu6, ig6)
    ze6 = min(yl8, by5)
    ze7 = max(ro3, yu7)
    ze8 = min(jt9, yu8)
    ze9 = min(uu2, yv0)

    # Combine branches by max and min.
    # Used in later blocks: zf0, zf1, zf2, zf3, zf4, zf5, zf6, zf7, zf8, zf9.
    zf0 = min(xl7, yv1)
    zf1 = min(yv2, ue4)
    zf2 = min(yv3, np4)
    zf3 = min(yv4, mo3)
    zf4 = min(ba9, yv5)
    zf5 = min(l1, yv6)
    zf6 = max(lm2, yv7)
    zf7 = min(yv9, wy9)
    zf8 = min(i6, yw0)
    zf9 = max(yw1, tc0)

    # Combine branches by max and min.
    # Used in later blocks: zg0, zg1, zg2, zg3, zg4, zg5, zg6, zg7, zg8, zg9.
    zg0 = min(yw3, ym7)
    zg1 = max(yw4, mr1)
    zg2 = min(yw5, vk1)
    zg3 = min(bb2, yw8)
    zg4 = max(yv3, bo9)
    zg5 = max(ik6, yw4)
    zg6 = max(oo7, yw9)
    zg7 = min(fr6, yx0)
    zg8 = min(yx1, yx2)
    zg9 = max(yx3, wq6)

    # Combine branches by max and min.
    # Used in later blocks: zh0, zh1, zh2, zh3, zh4, zh5, zh6, zh7, zh8, zh9.
    zh0 = max(ka1, yx4)
    zh1 = min(qy8, yx5)
    zh2 = min(ev2, yx7)
    zh3 = max(be1, yx8)
    zh4 = min(gu7, yx9)
    zh5 = max(cq7, yy0)
    zh6 = max(yv5, qi1)
    zh7 = min(yw3, uy0)
    zh8 = max(ac0, yy1)
    zh9 = max(yy2, xa0)

    # Combine branches by max and min.
    # Used in later blocks: zi0, zi1, zi2, zi3, zi4, zi5, zi6, zi7, zi8, zi9.
    zi0 = min(yy3, jg5)
    zi1 = max(bl1, yy4)
    zi2 = max(io0, yv4)
    zi3 = max(yy5, oy1)
    zi4 = min(yy6, oy6)
    zi5 = max(yp0, yy1)
    zi6 = min(yx4, xo0)
    zi7 = min(wr4, yy8)
    zi8 = min(yz0, vz0)
    zi9 = max(lj2, yz1)

    # Combine branches by max and min.
    # Used in later blocks: zj0, zj1, zj2, zj3, zj4, zj5, zj6, zj7, zj8, zj9.
    zj0 = min(yz2, ku0)
    zj1 = max(yv7, yf0)
    zj2 = max(ql6, yz5)
    zj3 = min(vb0, yz6)
    zj4 = max(gd8, yz7)
    zj5 = min(cm4, yw6)
    zj6 = min(yw6, jl6)
    zj7 = min(tx2, za0)
    zj8 = min(za1, ru1)
    zj9 = max(dw7, za2)

    # Combine branches by max and min.
    # Used in later blocks: zk0, zk1, zk2, zk3, zk4, zk5, zk6, zk7, zk8, zk9.
    zk0 = min(b4, za3)
    zk1 = min(za4, yc2)
    zk2 = max(dz5, za5)
    zk3 = max(ab5, yx0)
    zk4 = max(za7, za8)
    zk5 = min(wb2, zb1)
    zk6 = min(a3, zb1)
    zk7 = min(zb2, vp6)
    zk8 = min(ev9, zb2)
    zk9 = min(og0, zb3)

    # Combine branches by max and min.
    # Used in later blocks: zl0, zl1, zl2, zl3, zl4, zl5, zl6, zl7, zl8, zl9.
    zl0 = max(eh4, zb5)
    zl1 = min(yv5, hy6)
    zl2 = min(zb7, rv9)
    zl3 = max(yw8, fu9)
    zl4 = min(yx7, tj7)
    zl5 = max(ew3, zb8)
    zl6 = max(yx6, up4)
    zl7 = min(ij1, zc0)
    zl8 = min(yz1, oh3)
    zl9 = min(zc1, wl6)

    # Combine branches by max and min.
    # Used in later blocks: zm0, zm1, zm2, zm3, zm4, zm5, zm6, zm7, zm8, zm9.
    zm0 = min(zc2, nh6)
    zm1 = min(rm7, yy6)
    zm2 = max(bg1, zc4)
    zm3 = min(zc5, xd6)
    zm4 = max(af0, zc6)
    zm5 = min(nh3, zc7)
    zm6 = max(fg9, za1)
    zm7 = min(zc9, lb3)
    zm8 = min(zc7, yd6)
    zm9 = max(zd2, ie7)

    # Combine branches by max and min.
    # Used in later blocks: zn0, zn1, zn2, zn3, zn4, zn5, zn6, zn7, zn8, zn9.
    zn0 = min(zd4, rx8)
    zn1 = min(yy4, wd4)
    zn2 = min(yz2, aq6)
    zn3 = min(zd9, xy2)
    zn4 = min(te0, zc1)
    zn5 = min(yy0, xe7)
    zn6 = min(ap4, ze3)
    zn7 = max(v8, yv3)
    zn8 = max(ib0, ze6)
    zn9 = min(zb0, th9)

    # Combine branches by max and min.
    # Used in later blocks: zo0, zo1, zo2, zo3, zo4, zo5, zo6, zo7, zo8, zo9.
    zo0 = min(vx4, ze2)
    zo1 = max(aa9, ze9)
    zo2 = max(bb8, zf0)
    zo3 = max(dg0, zf1)
    zo4 = max(df1, zf3)
    zo5 = max(zf4, uv5)
    zo6 = max(jx0, zf5)
    zo7 = min(wy5, zf6)
    zo8 = max(z9, zf7)
    zo9 = min(qf0, zf8)

    # Combine branches by max and min.
    # Used in later blocks: zp0, zp1, zp2, zp3, zp4, zp5, zp6, zp7, zp8, zp9.
    zp0 = min(zf9, xm8)
    zp1 = max(zg0, zg1)
    zp2 = min(zg2, yw6)
    zp3 = max(zg3, mr8)
    zp4 = min(zg5, uw6)
    zp5 = min(he3, zg6)
    zp6 = max(fr5, zg7)
    zp7 = min(zg9, yn3)
    zp8 = min(ab2, zh0)
    zp9 = max(zh2, fu7)

    # Combine branches by max and min.
    # Used in later blocks: zq0, zq1, zq2, zq3, zq4, zq5, zq6, zq7, zq8, zq9.
    zq0 = min(zh3, jb6)
    zq1 = max(zf1, cr3)
    zq2 = min(tb3, zh4)
    zq3 = min(bv6, zh5)
    zq4 = min(zh6, ov4)
    zq5 = min(zf1, vy1)
    zq6 = min(y2, zh3)
    zq7 = min(kn5, zh8)
    zq8 = min(cb3, zh9)
    zq9 = min(zi0, lw0)

    # Combine branches by max and min.
    # Used in later blocks: zr0, zr1, zr2, zr3, zr4, zr5, zr6, zr7, zr8, zr9.
    zr0 = min(ya1, zi1)
    zr1 = min(jg9, zi2)
    zr2 = min(zi3, yo5)
    zr3 = min(zh1, yy6)
    zr4 = max(ba9, zi4)
    zr5 = min(pr7, zi5)
    zr6 = min(yw8, zi7)
    zr7 = min(xh9, zi9)
    zr8 = min(yz4, zj2)
    zr9 = min(zj4, ul5)

    # Combine branches by max and min.
    # Used in later blocks: zt0, zt1, zt2, zt3, zt4, zt5, zt6, zt7, zt8, zt9.
    zt0 = max(fe0, zj5)
    zt1 = max(bv3, zj6)
    zt2 = max(zf8, ux8)
    zt3 = max(ql1, zj8)
    zt4 = min(rl8, zj9)
    zt5 = max(zk0, gg8)
    zt6 = max(zk1, kx5)
    zt7 = min(zh4, od9)
    zt8 = min(ib0, zk4)
    zt9 = max(oo9, zk5)

    # Combine branches by max and min.
    # Used in later blocks: zu0, zu1, zu2, zu3, zu4, zu5, zu6, zu7, zu8, zu9.
    zu0 = min(zh4, at0)
    zu1 = max(wi3, zk6)
    zu2 = min(zj9, zk7)
    zu3 = min(de3, zk9)
    zu4 = min(zk2, xc4)
    zu5 = min(pa1, zl0)
    zu6 = max(ec4, zl1)
    zu7 = max(tv6, zl2)
    zu8 = min(y3, zf6)
    zu9 = max(ny5, zi7)

    # Combine branches by max and min.
    # Used in later blocks: zv0, zv1, zv2, zv3, zv4, zv5, zv6, zv7, zv8, zv9.
    zv0 = min(qp2, zl3)
    zv1 = min(xx0, zl5)
    zv2 = min(zl6, la0)
    zv3 = min(zl8, la2)
    zv4 = max(kw9, zl9)
    zv5 = min(zj1, rg3)
    zv6 = min(kn9, zm0)
    zv7 = min(zh0, at3)
    zv8 = min(zm6, zc8)
    zv9 = max(ba1, zm7)

    # Combine branches by max and min.
    # Used in later blocks: zw0, zw1, zw2, zw3, zw4, zw5, zw6, zw7, zw8, zw9.
    zw0 = max(o6, zm4)
    zw1 = max(xr2, zm8)
    zw2 = max(zm9, xe0)
    zw3 = max(zm9, xe1)
    zw4 = max(ke1, zl8)
    zw5 = min(zn1, lc1)
    zw6 = max(bf0, zh0)
    zw7 = max(zn2, zd8)
    zw8 = max(g3, zn3)
    zw9 = min(zl7, ri7)

    # Combine branches by max and min.
    # Used in later blocks: zx0, zx1, zx2, zx3, zx4, zx5, zx6, zx7, zx8, zx9.
    zx0 = min(zn7, ok7)
    zx1 = min(wn8, zn8)
    zx2 = min(zg2, za7)
    zx3 = max(zi0, xl4)
    zx4 = min(zh1, uz4)
    zx5 = max(mq4, zo0)
    zx6 = min(hh3, zf8)
    zx7 = min(zo1, wx7)
    zx8 = min(cz1, zo2)
    zx9 = min(np0, zo3)

    # Combine branches by max and min.
    # Used in later blocks: zy0, zy1, zy2, zy3, zy4, zy5, zy6, zy7, zy8, zy9.
    zy0 = min(zo4, hb4)
    zy1 = min(zo6, xt0)
    zy2 = min(ag2, zo7)
    zy3 = max(aw2, zo8)
    zy4 = max(zo9, rm9)
    zy5 = min(iw1, zp0)
    zy6 = min(zp1, zp2)
    zy7 = min(rl1, zp3)
    zy8 = min(hd6, zp4)
    zy9 = min(zp6, vx2)

    # Combine branches by max and min.
    # Used in later blocks: zz0, zz1, zz2, zz3, zz4, zz5, zz6, zz7, zz8, zz9.
    zz0 = min(zp7, ot8)
    zz1 = max(zp8, zh1)
    zz2 = min(zp9, qz1)
    zz3 = max(c7, zq0)
    zz4 = min(cp1, zp8)
    zz5 = min(vi4, zq1)
    zz6 = max(zq3, mw3)
    zz7 = max(gu1, zq5)
    zz8 = max(ad4, zq7)
    zz9 = max(bt5, zp7)

    # Combine branches by max and min.
    # Used in later blocks: aaa0, aaa1, aaa2, aaa3, aaa4, aaa5, aaa6, aaa7, aaa8, aaa9.
    aaa0 = max(pk2, zp7)
    aaa1 = min(zp7, ya7)
    aaa2 = max(my1, zq8)
    aaa3 = min(aa4, zq9)
    aaa4 = min(nr1, zq6)
    aaa5 = min(fz9, zr0)
    aaa6 = min(ga3, zr1)
    aaa7 = max(zr3, tf7)
    aaa8 = min(gp8, zq1)
    aaa9 = min(zr5, uk2)

    # Combine branches by max and min.
    # Used in later blocks: aab0, aab1, aab2, aab3, aab4, aab5, aab6, aab7, aab8, aab9.
    aab0 = max(mr4, zr6)
    aab1 = min(zr0, vy8)
    aab2 = min(zq6, zi8)
    aab3 = max(mq7, zr8)
    aab4 = min(zt1, ul8)
    aab5 = min(zt2, yi6)
    aab6 = min(zt3, mb0)
    aab7 = min(xt3, zr7)
    aab8 = max(zt4, cg3)
    aab9 = min(zp9, vp2)

    # Combine branches by max and min.
    # Used in later blocks: aac0, aac1, aac2, aac3, aac4, aac5, aac6, aac7, aac8, aac9.
    aac0 = max(ty4, zt7)
    aac1 = max(fe0, zt8)
    aac2 = min(qx0, zq9)
    aac3 = max(ej5, zu0)
    aac4 = max(zp5, ea2)
    aac5 = max(zu2, ch1)
    aac6 = min(zt5, wu3)
    aac7 = min(zt6, lv0)
    aac8 = max(zu3, ky7)
    aac9 = min(zp5, og3)

    # Combine branches by max and min.
    # Used in later blocks: aad0, aad1, aad2, aad3, aad4, aad5, aad6, aad7, aad8, aad9.
    aad0 = max(zp5, pw9)
    aad1 = max(ir3, zu5)
    aad2 = min(jp5, zu6)
    aad3 = min(zu7, md6)
    aad4 = min(yz2, zu9)
    aad5 = max(zt4, gk0)
    aad6 = min(zv0, md9)
    aad7 = min(zr5, zl7)
    aad8 = min(al8, zp5)
    aad9 = max(ag3, zv3)

    # Combine branches by max and min.
    # Used in later blocks: aae0, aae1, aae2, aae3, aae4, aae5, aae6, aae7, aae8, aae9.
    aae0 = max(z1, zo7)
    aae1 = min(zv4, qp5)
    aae2 = max(zv6, py4)
    aae3 = max(ah8, zv8)
    aae4 = min(pf6, zv9)
    aae5 = max(zp7, iu4)
    aae6 = min(zq6, vf4)
    aae7 = min(zw0, vf8)
    aae8 = min(lu0, zw3)
    aae9 = max(zo6, jj5)

    # Combine branches by max and min.
    # Used in later blocks: aaf0, aaf1, aaf2, aaf3, aaf4, aaf5, aaf6, aaf7, aaf8, aaf9.
    aaf0 = max(li4, zw5)
    aaf1 = min(zw6, jt0)
    aaf2 = min(cy0, zo2)
    aaf3 = max(zo8, tl8)
    aaf4 = min(zw7, tl9)
    aaf5 = max(ho9, zq7)
    aaf6 = min(zv0, zn6)
    aaf7 = max(cd4, zx0)
    aaf8 = max(cv4, zx1)
    aaf9 = max(zx4, zn9)

    # Combine branches by max and min.
    # Used in later blocks: aag0, aag1, aag2, aag3, aag4, aag5, aag6, aag7, aag8, aag9.
    aag0 = min(zx5, vu8)
    aag1 = min(zo5, bw6)
    aag2 = max(az4, zx6)
    aag3 = max(eq3, zw6)
    aag4 = max(zp4, ba5)
    aag5 = min(zq3, xf3)
    aag6 = max(zx2, wf1)
    aag7 = min(zx8, wy0)
    aag8 = max(oo2, zx9)
    aag9 = min(kc8, zy0)

    # Combine branches by max and min.
    # Used in later blocks: aah0, aah1, aah2, aah3, aah4, aah5, aah6, aah7, aah8, aah9.
    aah0 = max(j9, zy1)
    aah1 = max(ll9, zy2)
    aah2 = max(x3, zx8)
    aah3 = min(dc0, zy3)
    aah4 = min(zy4, uf5)
    aah5 = max(fa4, zy6)
    aah6 = max(j7, zy7)
    aah7 = min(al7, zy8)
    aah8 = min(y0, zy3)
    aah9 = min(jx8, zz1)

    # Combine branches by max and min.
    # Used in later blocks: aai0, aai1, aai2, aai3, aai4, aai5, aai6, aai7, aai8, aai9.
    aai0 = max(yx6, zz2)
    aai1 = max(bk7, zz3)
    aai2 = min(zz4, jc4)
    aai3 = min(zx9, xn0)
    aai4 = min(jd3, zz6)
    aai5 = max(zz4, fg0)
    aai6 = min(ui6, zz8)
    aai7 = min(pn3, aaa0)
    aai8 = max(eu7, aaa1)
    aai9 = max(aaa2, ko9)

    # Combine branches by max and min.
    # Used in later blocks: aaj0, aaj1, aaj2, aaj3, aaj4, aaj5, aaj6, aaj7, aaj8, aaj9.
    aaj0 = max(kc3, aaa4)
    aaj1 = max(aaa5, eb5)
    aaj2 = max(cb9, aaa6)
    aaj3 = min(aaa7, oy4)
    aaj4 = min(aaa5, uz2)
    aaj5 = max(iz8, aaa9)
    aaj6 = min(aab0, yy9)
    aaj7 = max(aab2, rc1)
    aaj8 = min(rq2, aaa7)
    aaj9 = min(aab3, zj3)

    # Combine branches by max and min.
    # Used in later blocks: aak0, aak1, aak2, aak3, aak4, aak5, aak6, aak7, aak8, aak9.
    aak0 = min(zz3, hy5)
    aak1 = max(aq5, aab5)
    aak2 = max(aab6, ru2)
    aak3 = min(iv8, aab7)
    aak4 = max(h3, zy1)
    aak5 = max(aab8, ne1)
    aak6 = min(zy3, ne4)
    aak7 = max(jh5, aac0)
    aak8 = max(zy7, jn7)
    aak9 = max(a0, zx7)

    # Combine branches by max and min.
    # Used in later blocks: aal0, aal1, aal2, aal3, aal4, aal5, aal6, aal7, aal8, aal9.
    aal0 = min(aac3, pd1)
    aal1 = max(aac4, tz0)
    aal2 = min(aac5, vd1)
    aal3 = max(aac6, gi6)
    aal4 = max(aab8, tv4)
    aal5 = min(zz4, ic2)
    aal6 = max(aac7, pd4)
    aal7 = min(lr9, aac8)
    aal8 = max(bd8, aac9)
    aal9 = min(aad0, px0)

    # Combine branches by max and min.
    # Used in later blocks: aam0, aam1, aam2, aam3, aam4, aam5, aam6, aam7, aam8, aam9.
    aam0 = min(aad1, yj1)
    aam1 = max(s3, aad2)
    aam2 = max(ae5, aac8)
    aam3 = max(zy0, hz2)
    aam4 = max(zy3, px4)
    aam5 = min(aac8, xj3)
    aam6 = max(be1, aac7)
    aam7 = min(zy7, xx1)
    aam8 = min(aac4, oh0)
    aam9 = max(aad6, el4)

    # Combine branches by max and min.
    # Used in later blocks: aan0, aan1, aan2, aan3, aan4, aan5, aan6, aan7, aan8, aan9.
    aan0 = max(aad7, tj9)
    aan1 = min(aad8, nh4)
    aan2 = min(px6, aad9)
    aan3 = max(wy5, aae0)
    aan4 = max(br7, aab7)
    aan5 = min(wq5, aae0)
    aan6 = min(bl1, aac0)
    aan7 = min(aae3, xd8)
    aan8 = min(zz6, rh2)
    aan9 = min(ux6, aae5)

    # Combine branches by max and min.
    # Used in later blocks: aao0, aao1, aao2, aao3, aao4, aao5, aao6, aao7, aao8, aao9.
    aao0 = min(be9, zz4)
    aao1 = min(zz4, vf6)
    aao2 = max(bt2, aae7)
    aao3 = min(m2, aae9)
    aao4 = min(km8, aaa3)
    aao5 = min(nj5, aaf0)
    aao6 = min(aaf1, rx9)
    aao7 = min(kp2, aad2)
    aao8 = min(va2, aaf3)
    aao9 = min(le9, zz0)

    # Combine branches by max and min.
    # Used in later blocks: aap0, aap1, aap2, aap3, aap4, aap5, aap6, aap7, aap8, aap9.
    aap0 = max(ay2, aab5)
    aap1 = min(lx4, aaf5)
    aap2 = max(aaf6, tm9)
    aap3 = max(zy8, rw7)
    aap4 = min(aaf1, pu7)
    aap5 = min(aad8, vu3)
    aap6 = min(aaf7, xr0)
    aap7 = min(vm1, aaf7)
    aap8 = min(aag2, ih7)
    aap9 = min(zz1, tg9)

    # Combine branches by max and min.
    # Used in later blocks: aaq0, aaq1, aaq2, aaq3, aaq4, aaq5, aaq6, aaq7, aaq8, aaq9.
    aaq0 = min(vj9, aac1)
    aaq1 = min(aag6, qb9)
    aaq2 = max(bb7, aag7)
    aaq3 = min(aag8, zf2)
    aaq4 = max(i4, aag9)
    aaq5 = min(e9, aah0)
    aaq6 = min(hc9, aah1)
    aaq7 = max(aah0, x6)
    aaq8 = max(aah2, qw5)
    aaq9 = max(iv3, aah3)

    # Combine branches by max and min.
    # Used in later blocks: aar0, aar1, aar2, aar3, aar4, aar5, aar6, aar7, aar8, aar9.
    aar0 = min(aah4, zy5)
    aar1 = max(aah6, bw9)
    aar2 = max(aj4, aah7)
    aar3 = max(wz4, aah8)
    aar4 = max(z6, aah9)
    aar5 = min(aai0, nv5)
    aar6 = min(mu7, aai1)
    aar7 = min(rz4, aai2)
    aar8 = max(bh0, aag8)
    aar9 = max(aai4, ov3)

    # Combine branches by max and min.
    # Used in later blocks: aat0, aat1, aat2, aat3, aat4, aat5, aat6, aat7, aat8, aat9.
    aat0 = min(aah2, mx0)
    aat1 = min(aai2, hn2)
    aat2 = max(aai6, ui7)
    aat3 = min(aai8, uj2)
    aat4 = min(aai9, yo2)
    aat5 = min(lk6, aaj0)
    aat6 = min(am1, aaj2)
    aat7 = max(aa9, aaj3)
    aat8 = max(gy7, aah2)
    aat9 = max(te0, aaj4)

    # Combine branches by max and min.
    # Used in later blocks: aau0, aau1, aau2, aau3, aau4, aau5, aau6, aau7, aau8, aau9.
    aau0 = min(vy5, aaj5)
    aau1 = max(aah0, ob5)
    aau2 = min(yi3, aak0)
    aau3 = max(eh4, aak2)
    aau4 = max(aak3, pb8)
    aau5 = min(vc2, aak4)
    aau6 = min(aak5, od4)
    aau7 = min(df5, aag9)
    aau8 = max(gq3, aak6)
    aau9 = min(fm6, aak7)

    # Combine branches by max and min.
    # Used in later blocks: aav0, aav1, aav2, aav3, aav4, aav5, aav6, aav7, aav8, aav9.
    aav0 = min(aak8, oe5)
    aav1 = min(aak9, ty8)
    aav2 = min(yc4, aal1)
    aav3 = max(uh9, aak0)
    aav4 = min(vd2, aal3)
    aav5 = min(aal4, nf9)
    aav6 = max(aal5, jp0)
    aav7 = min(aal6, ky2)
    aav8 = max(aal7, vq0)
    aav9 = min(aal8, xp2)

    # Combine branches by max and min.
    # Used in later blocks: aaw0, aaw1, aaw2, aaw3, aaw4, aaw5, aaw6, aaw7, aaw8, aaw9.
    aaw0 = max(wl0, aal9)
    aaw1 = max(bg1, aam0)
    aaw2 = min(aam1, gj6)
    aaw3 = min(aam2, tz5)
    aaw4 = min(aam3, aad3)
    aaw5 = min(aam4, aad4)
    aaw6 = max(b5, aam5)
    aaw7 = min(aah6, zb9)
    aaw8 = max(g3, aam7)
    aaw9 = min(aam9, me0)

    # Combine branches by max and min.
    # Used in later blocks: aax0, aax1, aax2, aax3, aax4, aax5, aax6, aax7, aax8, aax9.
    aax0 = min(ve3, aan0)
    aax1 = max(ku2, aan2)
    aax2 = min(aan3, oh4)
    aax3 = min(nm8, aam3)
    aax4 = min(rm0, aan4)
    aax5 = max(et3, aan5)
    aax6 = min(aak8, yt8)
    aax7 = max(aan6, gl6)
    aax8 = min(xx6, aan7)
    aax9 = max(ae8, aan8)

    # Combine branches by max and min.
    # Used in later blocks: aay0, aay1, aay2, aay3, aay4, aay5, aay6, aay7, aay8, aay9.
    aay0 = min(tv9, aak2)
    aay1 = max(il1, aao0)
    aay2 = max(aa9, aao1)
    aay3 = max(yg4, aao3)
    aay4 = min(jj9, aao7)
    aay5 = max(b3, aao7)
    aay6 = min(aak0, nj7)
    aay7 = min(aao3, zd6)
    aay8 = max(aai2, mb4)
    aay9 = min(dz6, aam9)

    # Combine branches by max and min.
    # Used in later blocks: aaz0, aaz1, aaz2, aaz3, aaz4, aaz5, aaz6, aaz7, aaz8, aaz9.
    aaz0 = max(p7, aah2)
    aaz1 = max(aao9, aap0)
    aaz2 = max(af0, aap1)
    aaz3 = min(aap2, uc4)
    aaz4 = min(aag8, ww8)
    aaz5 = min(rj2, aap3)
    aaz6 = max(br8, aap4)
    aaz7 = max(u4, aap5)
    aaz8 = min(aai5, mi3)
    aaz9 = max(ck8, aap9)

    # Combine branches by max and min.
    # Used in later blocks: aba0, aba1, aba2, aba3, aba4, aba5, aba6, aba7, aba8, aba9.
    aba0 = max(i4, aaq0)
    aba1 = min(zx7, aaq2)
    aba2 = max(aaq3, kc2)
    aba3 = min(aaq4, xr8)
    aba4 = max(aaq5, it3)
    aba5 = max(dl0, aaq6)
    aba6 = max(cz5, aaq7)
    aba7 = min(qe8, aaq8)
    aba8 = max(nr3, aar0)
    aba9 = min(aar1, zg4)

    # Combine branches by max and min.
    # Used in later blocks: abb0, abb1, abb2, abb3, abb4, abb5, abb6, abb7, abb8, abb9.
    abb0 = min(gx7, aar2)
    abb1 = min(bx5, aar3)
    abb2 = max(aaq5, qg3)
    abb3 = min(aaq7, zp5)
    abb4 = max(ay8, aar4)
    abb5 = max(dv8, aar5)
    abb6 = max(ew5, aar6)
    abb7 = min(nw1, aar7)
    abb8 = max(d5, aar2)
    abb9 = max(dy0, aar9)

    # Combine branches by max and min.
    # Used in later blocks: abc0, abc1, abc2, abc3, abc4, abc5, abc6, abc7, abc8, abc9.
    abc0 = max(dz1, aaq3)
    abc1 = max(dz6, aat0)
    abc2 = min(aat2, ya6)
    abc3 = max(aar7, pq8)
    abc4 = max(on7, aat5)
    abc5 = max(ye8, aat6)
    abc6 = max(aat6, ht6)
    abc7 = min(kk6, aar8)
    abc8 = min(aar7, rb4)
    abc9 = min(ta0, aat7)

    # Combine branches by max and min.
    # Used in later blocks: abd0, abd1, abd2, abd3, abd4, abd5, abd6, abd7, abd8, abd9.
    abd0 = min(aat9, yo8)
    abd1 = min(aat8, xh8)
    abd2 = max(aaq2, lx9)
    abd3 = min(e2, aau1)
    abd4 = min(aau1, yz3)
    abd5 = max(aar4, xm9)
    abd6 = max(cv5, aau2)
    abd7 = min(mp0, aau3)
    abd8 = max(zr5, aau5)
    abd9 = min(y7, aat9)

    # Combine branches by max and min.
    # Used in later blocks: abe0, abe1, abe2, abe3, abe4, abe5, abe6, abe7, abe8, abe9.
    abe0 = min(qo7, aav3)
    abe1 = max(cf5, aav5)
    abe2 = min(bl1, aav6)
    abe3 = max(u4, aav7)
    abe4 = max(s3, aav8)
    abe5 = max(bk9, aav9)
    abe6 = min(aar6, kz3)
    abe7 = max(uh0, aav8)
    abe8 = max(yw8, aaw3)
    abe9 = min(aaw6, md7)

    # Combine branches by max and min.
    # Used in later blocks: abf0, abf1, abf2, abf3, abf4, abf5, abf6, abf7, abf8, abf9.
    abf0 = min(wi7, aaw8)
    abf1 = max(aar5, jn9)
    abf2 = min(aad5, aaw9)
    abf3 = min(aau9, xp9)
    abf4 = max(ql6, aax2)
    abf5 = min(g5, aar4)
    abf6 = max(qu6, aau5)
    abf7 = max(up6, aax3)
    abf8 = max(dz6, aat1)
    abf9 = min(aaq2, rw5)

    # Combine branches by max and min.
    # Used in later blocks: abg0, abg1, abg2, abg3, abg4, abg5, abg6, abg7, abg8, abg9.
    abg0 = max(yf0, aax4)
    abg1 = min(aax5, xd3)
    abg2 = max(aaq5, oi0)
    abg3 = max(kp6, aax6)
    abg4 = min(ud4, aax7)
    abg5 = max(ll9, aax8)
    abg6 = min(my8, aax9)
    abg7 = min(aar9, vf2)
    abg8 = max(ae6, aay0)
    abg9 = min(kj2, aar4)

    # Combine branches by max and min.
    # Used in later blocks: abh0, abh1, abh2, abh3, abh4, abh5, abh6, abh7, abh8, abh9.
    abh0 = min(mg0, aay1)
    abh1 = min(aay2, xk4)
    abh2 = min(aay3, vt1)
    abh3 = max(aay4, pg9)
    abh4 = min(af0, aaq9)
    abh5 = max(c2, aay6)
    abh6 = max(ah5, aay7)
    abh7 = min(aay8, ry3)
    abh8 = min(no6, aar7)
    abh9 = min(aaz1, ub7)

    # Combine branches by max and min.
    # Used in later blocks: abi0, abi1, abi2, abi3, abi4, abi5, abi6, abi7, abi8, abi9.
    abi0 = min(fa1, aau8)
    abi1 = max(kd0, aau8)
    abi2 = min(bb2, aaz2)
    abi3 = max(li2, aaz5)
    abi4 = min(ja7, aaz6)
    abi5 = max(aav0, we3)
    abi6 = min(vu2, aaz7)
    abi7 = max(qe5, aaz8)
    abi8 = max(aav0, zr1)
    abi9 = min(aay4, xr1)

    # Combine branches by max and min.
    # Used in later blocks: abj0, abj1, abj2, abj3, abj4, abj5, abj6, abj7, abj8, abj9.
    abj0 = min(aba0, aaq1)
    abj1 = max(gr6, aba1)
    abj2 = min(aba2, bo3)
    abj3 = max(np7, aba3)
    abj4 = max(aba2, zo5)
    abj5 = min(qe6, aba4)
    abj6 = min(aba6, yv8)
    abj7 = max(cy0, aba7)
    abj8 = min(aba2, rm4)
    abj9 = max(aba2, hf3)

    # Combine branches by max and min.
    # Used in later blocks: abk0, abk1, abk2, abk3, abk4, abk5, abk6, abk7, abk8, abk9.
    abk0 = min(aba8, yw2)
    abk1 = max(aaq5, abb0)
    abk2 = max(abb1, bx8)
    abk3 = min(rz3, abb2)
    abk4 = min(av5, abb4)
    abk5 = min(abb5, vk9)
    abk6 = min(abb6, pp5)
    abk7 = max(bh2, abb7)
    abk8 = min(cr9, abb7)
    abk9 = max(dj4, abb8)

    # Combine branches by max and min.
    # Used in later blocks: abl0, abl1, abl2, abl3, abl4, abl5, abl6, abl7, abl8, abl9.
    abl0 = min(iu1, abb9)
    abl1 = min(qh4, abc0)
    abl2 = min(zz7, abc1)
    abl3 = max(bo8, abc2)
    abl4 = min(abc3, qj8)
    abl5 = min(aba1, rq2)
    abl6 = min(abc4, rq3)
    abl7 = min(np1, abb7)
    abl8 = min(bu6, abc5)
    abl9 = min(abc6, zr2)

    # Combine branches by max and min.
    # Used in later blocks: abm0, abm1, abm2, abm3, abm4, abm5, abm6, abm7, abm8, abm9.
    abm0 = min(by4, abc7)
    abm1 = max(abc8, oy2)
    abm2 = max(abc3, zh9)
    abm3 = max(bk8, abd3)
    abm4 = min(ye9, abb8)
    abm5 = min(hm4, abd5)
    abm6 = min(abd6, yz8)
    abm7 = min(abb6, kw7)
    abm8 = min(abd8, re3)
    abm9 = min(abc0, wj9)

    # Combine branches by max and min.
    # Used in later blocks: abn0, abn1, abn2, abn3, abn4, abn5, abn6, abn7, abn8, abn9.
    abn0 = max(bh2, abc7)
    abn1 = max(cg9, abe0)
    abn2 = min(abe1, pd2)
    abn3 = max(abe2, vd5)
    abn4 = max(abe3, og2)
    abn5 = min(abe4, wk9)
    abn6 = min(abe5, aaw0)
    abn7 = max(gv1, abe3)
    abn8 = min(pv8, abe7)
    abn9 = min(abe4, aaw2)

    # Combine branches by max and min.
    # Used in later blocks: abo0, abo1, abo2, abo3, abo4, abo5, abo6, abo7, abo8, abo9.
    abo0 = min(uu8, abe8)
    abo1 = min(abc1, up1)
    abo2 = min(abe8, aam8)
    abo3 = min(hk4, abf1)
    abo4 = min(abb2, oh2)
    abo5 = max(s4, abf3)
    abo6 = min(abf4, px7)
    abo7 = max(v6, abf5)
    abo8 = max(abf8, zm1)
    abo9 = max(xn9, abf9)

    # Combine branches by max and min.
    # Used in later blocks: abp0, abp1, abp2, abp3, abp4, abp5, abp6, abp7, abp8, abp9.
    abp0 = min(abg0, vr1)
    abp1 = min(op8, abg2)
    abp2 = min(lu0, abg3)
    abp3 = max(jc5, abg4)
    abp4 = min(abf4, ve9)
    abp5 = max(hh2, abg6)
    abp6 = min(abg8, qq6)
    abp7 = max(abb4, jr5)
    abp8 = max(im4, abg9)
    abp9 = max(ev3, abh0)

    # Combine branches by max and min.
    # Used in later blocks: abq0, abq1, abq2, abq3, abq4, abq5, abq6, abq7, abq8, abq9.
    abq0 = max(abf8, zd3)
    abq1 = min(abc4, mg4)
    abq2 = min(aba5, aae0)
    abq3 = max(abe2, lc2)
    abq4 = min(if3, abh3)
    abq5 = min(abh6, zd7)
    abq6 = max(abh7, aay9)
    abq7 = max(abh8, ld2)
    abq8 = max(ey0, abh9)
    abq9 = min(abb9, ov5)

    # Combine branches by max and min.
    # Used in later blocks: abr0, abr1, abr2, abr3, abr4, abr5, abr6, abr7, abr8, abr9.
    abr0 = max(s4, abi0)
    abr1 = min(abi1, xq9)
    abr2 = max(cp9, abi2)
    abr3 = max(ak6, abi2)
    abr4 = min(abi3, vg9)
    abr5 = max(abi4, tn1)
    abr6 = min(abi5, rj5)
    abr7 = max(il9, abi6)
    abr8 = max(abc3, mi2)
    abr9 = min(abi7, ut5)

    # Combine branches by max and min.
    # Used in later blocks: abt0, abt1, abt2, abt3, abt4, abt5, abt6, abt7, abt8, abt9.
    abt0 = max(o0, aba6)
    abt1 = min(abb9, we8)
    abt2 = max(abc5, xf1)
    abt3 = min(er8, abi8)
    abt4 = min(abj1, kb4)
    abt5 = min(l9, abj2)
    abt6 = min(abj3, ll1)
    abt7 = min(bh8, abj4)
    abt8 = max(w6, abj5)
    abt9 = min(abj6, xt2)

    # Combine branches by max and min.
    # Used in later blocks: abu0, abu1, abu2, abu3, abu4, abu5, abu6, abu7, abu8, abu9.
    abu0 = min(abj7, rm3)
    abu1 = max(x7, abj8)
    abu2 = min(uv8, abj9)
    abu3 = max(gy7, abk0)
    abu4 = min(abj5, iy7)
    abu5 = min(kf1, abk1)
    abu6 = max(lf6, abk3)
    abu7 = min(abj7, mp4)
    abu8 = max(vk7, abk4)
    abu9 = max(dw4, abk6)

    # Combine branches by max and min.
    # Used in later blocks: abv0, abv1, abv2, abv3, abv4, abv5, abv6, abv7, abv8, abv9.
    abv0 = min(mv2, abk7)
    abv1 = max(il0, abk8)
    abv2 = min(abk9, uh9)
    abv3 = min(abl0, te5)
    abv4 = min(td6, abl1)
    abv5 = max(ct5, abj2)
    abv6 = min(abl0, jf5)
    abv7 = max(abl5, my4)
    abv8 = max(eb1, abl6)
    abv9 = max(abl7, aaj1)

    # Combine branches by max and min.
    # Used in later blocks: abw0, abw1, abw2, abw3, abw4, abw5, abw6, abw7, abw8, abw9.
    abw0 = min(abk9, te8)
    abw1 = max(abl8, yo4)
    abw2 = max(ai9, abl9)
    abw3 = max(kq3, abm0)
    abw4 = min(abl0, rq8)
    abw5 = max(yb3, abk8)
    abw6 = max(qz9, abm3)
    abw7 = max(gt1, abk9)
    abw8 = min(abj5, ao4)
    abw9 = min(abj4, yi1)

    # Combine branches by max and min.
    # Used in later blocks: abx0, abx1, abx2, abx3, abx4, abx5, abx6, abx7, abx8, abx9.
    abx0 = max(td6, abm5)
    abx1 = max(abj6, zt0)
    abx2 = max(abm6, ge8)
    abx3 = min(abk2, qn2)
    abx4 = max(abm7, pb9)
    abx5 = max(a5, abm8)
    abx6 = max(aw0, abm9)
    abx7 = min(abk3, wt6)
    abx8 = min(abj3, xh7)
    abx9 = max(abm9, yh5)

    # Combine branches by max and min.
    # Used in later blocks: aby0, aby1, aby2, aby3, aby4, aby5, aby6, aby7, aby8, aby9.
    aby0 = min(abj9, xb6)
    aby1 = min(zu1, abn1)
    aby2 = min(xc2, abn3)
    aby3 = max(ir3, abn5)
    aby4 = max(j2, abn8)
    aby5 = min(aaw1, abn9)
    aby6 = max(bl1, abo0)
    aby7 = max(hk4, abl2)
    aby8 = min(abm8, yc9)
    aby9 = min(pp3, abo3)

    # Combine branches by max and min.
    # Used in later blocks: abz0, abz1, abz2, abz3, abz4, abz5, abz6, abz7, abz8, abz9.
    abz0 = max(z1, abo4)
    abz1 = min(abo5, tz9)
    abz2 = min(nu5, abo6)
    abz3 = min(fb0, abo7)
    abz4 = min(zc3, abo8)
    abz5 = min(abo9, ua4)
    abz6 = min(abj7, qp9)
    abz7 = min(tb9, abp0)
    abz8 = min(abo6, abg1)
    abz9 = max(jp3, abp1)

    # Combine branches by max and min.
    # Used in later blocks: aca0, aca1, aca2, aca3, aca4, aca5, aca6, aca7, aca8, aca9.
    aca0 = min(abj7, wm1)
    aca1 = min(abp5, abg7)
    aca2 = max(ev1, abp6)
    aca3 = min(abp9, aae6)
    aca4 = max(al3, abl0)
    aca5 = min(abq0, zn0)
    aca6 = max(fe0, abq1)
    aca7 = max(abj7, wq8)
    aca8 = min(lg4, abq3)
    aca9 = max(ag2, abq5)

    # Combine branches by max and min.
    # Used in later blocks: acb0, acb1, acb2, acb3, acb4, acb5, acb6, acb7, acb8, acb9.
    acb0 = min(abp0, zw8)
    acb1 = min(lv9, abq7)
    acb2 = min(wd4, abo7)
    acb3 = min(ri8, abq8)
    acb4 = max(mf4, abp5)
    acb5 = max(ur8, abq9)
    acb6 = min(abj6, jt8)
    acb7 = min(ey1, abj6)
    acb8 = max(abj6, ut0)
    acb9 = min(abr2, ut2)

    # Combine branches by max and min.
    # Used in later blocks: acc0, acc1, acc2, acc3, acc4, acc5, acc6, acc7, acc8, acc9.
    acc0 = min(qe4, abr3)
    acc1 = max(b2, abr4)
    acc2 = min(nr5, abr5)
    acc3 = max(et6, abr6)
    acc4 = min(abk5, vm8)
    acc5 = min(li7, abr8)
    acc6 = min(fa4, abl1)
    acc7 = max(gp5, abr9)
    acc8 = max(ew8, abo3)
    acc9 = min(fa4, abt0)

    # Combine branches by max and min.
    # Used in later blocks: acd0, acd1, acd2, acd3, acd4, acd5, acd6, acd7, acd8, acd9.
    acd0 = max(u4, abt1)
    acd1 = min(abt2, aag0)
    acd2 = max(qy6, abt3)
    acd3 = max(gq7, abt4)
    acd4 = max(abt5, xg0)
    acd5 = max(di4, abt6)
    acd6 = max(bh3, abt7)
    acd7 = max(abt8, hc5)
    acd8 = max(aba5, abt9)
    acd9 = max(er2, abu0)

    # Combine branches by max and min.
    # Used in later blocks: ace0, ace1, ace2, ace3, ace4, ace5, ace6, ace7, ace8, ace9.
    ace0 = min(abu1, abu2)
    ace1 = min(abt5, wz0)
    ace2 = min(abu3, aah5)
    ace3 = max(aw8, abu4)
    ace4 = min(lq6, abu6)
    ace5 = max(abu7, abb3)
    ace6 = min(td6, abu8)
    ace7 = min(abk5, abu9)
    ace8 = max(abv0, dw8)
    ace9 = min(abv1, mv4)

    # Combine branches by max and min.
    # Used in later blocks: acf0, acf1, acf2, acf3, acf4, acf5, acf6, acf7, acf8, acf9.
    acf0 = max(dx6, abv2)
    acf1 = min(ff9, abv3)
    acf2 = max(p3, abv4)
    acf3 = min(ov7, abv5)
    acf4 = max(abv6, hq9)
    acf5 = min(vy4, abv7)
    acf6 = min(abv8, my6)
    acf7 = min(wf5, abv9)
    acf8 = max(abw0, xa2)
    acf9 = min(abw3, mz1)

    # Combine branches by max and min.
    # Used in later blocks: acg0, acg1, acg2, acg3, acg4, acg5, acg6, acg7, acg8, acg9.
    acg0 = max(af4, abw4)
    acg1 = min(abw4, kq8)
    acg2 = min(abt8, ec7)
    acg3 = min(ij1, abw4)
    acg4 = min(abv3, xa9)
    acg5 = min(abw7, gc7)
    acg6 = max(abu6, ly7)
    acg7 = min(abw8, abd4)
    acg8 = max(du1, abw9)
    acg9 = min(abv3, rc8)

    # Combine branches by max and min.
    # Used in later blocks: ach0, ach1, ach2, ach3, ach4, ach5, ach6, ach7, ach8, ach9.
    ach0 = max(abx0, ce4)
    ach1 = min(abx1, aab4)
    ach2 = min(abx2, yz9)
    ach3 = max(abx4, pv6)
    ach4 = min(f1, abx5)
    ach5 = min(abw6, un0)
    ach6 = min(abx6, ov7)
    ach7 = min(abx6, wk0)
    ach8 = min(abw8, abx7)
    ach9 = max(aw3, abx8)

    # Combine branches by max and min.
    # Used in later blocks: aci0, aci1, aci2, aci3, aci4, aci5, aci6, aci7, aci8, aci9.
    aci0 = max(ew8, abx6)
    aci1 = max(gw7, abx3)
    aci2 = min(abw3, zi7)
    aci3 = min(mp6, abw4)
    aci4 = max(fy2, abx4)
    aci5 = max(dj5, aby2)
    aci6 = min(aby3, gj0)
    aci7 = min(aby4, aby5)
    aci8 = min(aby6, rf9)
    aci9 = min(abx5, zv0)

    # Combine branches by max and min.
    # Used in later blocks: acj0, acj1, acj2, acj3, acj4, acj5, acj6, acj7, acj8, acj9.
    acj0 = min(aby7, zl4)
    acj1 = max(av7, aby8)
    acj2 = max(yo8, aby9)
    acj3 = min(abz0, wc0)
    acj4 = max(qy7, abz3)
    acj5 = max(ba9, abz4)
    acj6 = max(a0, abz5)
    acj7 = max(abz6, wc5)
    acj8 = max(bi3, abz7)
    acj9 = max(f1, abz8)

    # Combine branches by max and min.
    # Used in later blocks: ack0, ack1, ack2, ack3, ack4, ack5, ack6, ack7, ack8, ack9.
    ack0 = min(abv0, abc9)
    ack1 = min(aca2, wd0)
    ack2 = min(jo1, aca4)
    ack3 = min(abx0, xq4)
    ack4 = min(im5, abu8)
    ack5 = min(aca6, oj3)
    ack6 = min(aca7, xk8)
    ack7 = max(zk0, aca8)
    ack8 = min(mo3, abw7)
    ack9 = min(aca9, qa4)

    # Combine branches by max and min.
    # Used in later blocks: acl0, acl1, acl2, acl3, acl4, acl5, acl6, acl7, acl8, acl9.
    acl0 = max(bl1, acb0)
    acl1 = max(fd6, acb1)
    acl2 = max(td9, acb2)
    acl3 = max(acb3, qa8)
    acl4 = min(acb4, acb5)
    acl5 = max(ad4, acb7)
    acl6 = max(ig3, acc2)
    acl7 = max(dx3, abu1)
    acl8 = min(xe9, acc3)
    acl9 = max(acc4, abr7)

    # Combine branches by max and min.
    # Used in later blocks: acm0, acm1, acm2, acm3, acm4, acm5, acm6, acm7, acm8, acm9.
    acm0 = min(acc7, wn9)
    acm1 = min(acc8, aap7)
    acm2 = max(acc9, zx2)
    acm3 = min(acd0, ze7)
    acm4 = min(acd3, oo1)
    acm5 = min(lk7, acd5)
    acm6 = max(acd6, it1)
    acm7 = min(acd8, lm8)
    acm8 = max(no9, acd9)
    acm9 = min(aaq9, ace0)

    # Combine branches by max and min.
    # Used in later blocks: acn0, acn1, acn2, acn3, acn4, acn5, acn6, acn7, acn8, acn9.
    acn0 = max(nn9, ace1)
    acn1 = min(ace2, tr2)
    acn2 = min(ace3, aba9)
    acn3 = max(bc4, ace4)
    acn4 = min(ace5, qg6)
    acn5 = max(aw1, ace6)
    acn6 = min(ace8, ace9)
    acn7 = min(fv7, acf0)
    acn8 = max(ha1, acf1)
    acn9 = min(nw9, acf2)

    # Combine branches by max and min.
    # Used in later blocks: aco0, aco1, aco2, aco3, aco4, aco5, aco6, aco7, aco8, aco9.
    aco0 = max(qf5, acf3)
    aco1 = min(tf1, acf4)
    aco2 = min(xu2, acf5)
    aco3 = max(cw5, acf6)
    aco4 = min(abw2, acf9)
    aco5 = min(acg0, pt1)
    aco6 = min(dx3, acg2)
    aco7 = min(gw9, acd9)
    aco8 = max(acg2, hv7)
    aco9 = max(bl9, acg5)

    # Combine branches by max and min.
    # Used in later blocks: acp0, acp1, acp2, acp3, acp4, acp5, acp6, acp7, acp8, acp9.
    acp0 = min(ace3, ee4)
    acp1 = min(wf5, acg7)
    acp2 = min(acg8, tw2)
    acp3 = max(nc1, acg9)
    acp4 = min(ach0, ge3)
    acp5 = min(acg5, xi3)
    acp6 = min(fu6, acg5)
    acp7 = min(je3, ach3)
    acp8 = max(e0, acg7)
    acp9 = min(bq5, ach5)

    # Combine branches by max and min.
    # Used in later blocks: acq0, acq1, acq2, acq3, acq4, acq5, acq6, acq7, acq8, acq9.
    acq0 = min(acd6, kw2)
    acq1 = min(acf4, fw1)
    acq2 = max(z4, ach7)
    acq3 = max(k1, ach8)
    acq4 = min(un6, ach9)
    acq5 = min(aci0, pc6)
    acq6 = min(gh5, aci1)
    acq7 = max(di3, aci3)
    acq8 = min(aci4, aav2)
    acq9 = min(ach5, of6)

    # Combine branches by max and min.
    # Used in later blocks: acr0, acr1, acr2, acr3, acr4, acr5, acr6, acr7, acr8, acr9.
    acr0 = min(wu5, aci5)
    acr1 = min(abn4, aci6)
    acr2 = max(ll0, aci9)
    acr3 = max(bb7, acj0)
    acr4 = min(acj2, abf2)
    acr5 = min(xc0, acj3)
    acr6 = max(s4, acj3)
    acr7 = min(acj4, yj7)
    acr8 = min(acj5, acj6)
    acr9 = min(acj8, pf3)

    # Combine branches by max and min.
    # Used in later blocks: act0, act1, act2, act3, act4, act5, act6, act7, act8, act9.
    act0 = min(acj9, wv4)
    act1 = min(by7, ack2)
    act2 = min(ack4, yd5)
    act3 = min(acf5, yk4)
    act4 = max(jr8, ack5)
    act5 = min(ack7, aao6)
    act6 = max(ack8, jt1)
    act7 = max(au3, ace0)
    act8 = min(acl0, xl0)
    act9 = max(acf1, vg3)

    # Combine branches by max and min.
    # Used in later blocks: acu0, acu1, acu2, acu3, acu4, acu5, acu6, acu7, acu8, acu9.
    acu0 = min(acl5, zn5)
    acu1 = min(ta1, acg6)
    acu2 = min(ach0, aaz3)
    acu3 = min(acl6, pi0)
    acu4 = min(cj7, acl7)
    acu5 = min(zp0, acl9)
    acu6 = max(hc2, ack4)
    acu7 = max(kg4, acm1)
    acu8 = min(rh0, acm2)
    acu9 = max(d0, acm3)

    # Combine branches by max and min.
    # Used in later blocks: acv0, acv1, acv2, acv3, acv4, acv5, acv6, acv7, acv8, acv9.
    acv0 = max(acd4, qb7)
    acv1 = min(ace2, yu9)
    acv2 = max(acm4, gz5)
    acv3 = min(oo2, acm5)
    acv4 = min(acm6, acd7)
    acv5 = min(de3, acm8)
    acv6 = max(acm9, iv5)
    acv7 = min(acn0, kf5)
    acv8 = max(s9, acn1)
    acv9 = max(po0, acn2)

    # Combine branches by max and min.
    # Used in later blocks: acw0, acw1, acw2, acw3, acw4, acw5, acw6, acw7, acw8, acw9.
    acw0 = min(acn3, tr8)
    acw1 = min(aw8, acn5)
    acw2 = max(qe4, acn6)
    acw3 = max(aai3, acn7)
    acw4 = min(cz0, acm6)
    acw5 = max(kc4, acn8)
    acw6 = max(ro1, acn9)
    acw7 = max(acn9, hj1)
    acw8 = min(aco0, zh7)
    acw9 = min(acn8, aai5)

    # Combine branches by max and min.
    # Used in later blocks: acx0, acx1, acx2, acx3, acx4, acx5, acx6, acx7, acx8, acx9.
    acx0 = min(r7, aco1)
    acx1 = max(aco2, ea9)
    acx2 = min(kp5, aco3)
    acx3 = min(abw1, aco4)
    acx4 = max(a0, aco5)
    acx5 = max(rr0, aco2)
    acx6 = max(cn2, aco6)
    acx7 = max(oa7, aco7)
    acx8 = min(abw6, aco9)
    acx9 = min(acg6, acp0)

    # Combine branches by max and min.
    # Used in later blocks: acy0, acy1, acy2, acy3, acy4, acy5, acy6, acy7, acy8, acy9.
    acy0 = max(p7, acp1)
    acy1 = max(bb5, acp2)
    acy2 = min(acm8, ee6)
    acy3 = min(yf2, acp3)
    acy4 = min(acm8, rc9)
    acy5 = min(acn8, pb1)
    acy6 = max(acp5, hz2)
    acy7 = min(bg5, acp6)
    acy8 = max(gg3, acp7)
    acy9 = min(acm5, ux5)

    # Combine branches by max and min.
    # Used in later blocks: acz0, acz1, acz2, acz3, acz4, acz5, acz6, acz7, acz8, acz9.
    acz0 = min(ace3, acp8)
    acz1 = max(acq0, kx3)
    acz2 = max(rk9, acq1)
    acz3 = min(za6, acq2)
    acz4 = min(it6, acq3)
    acz5 = min(acq7, uo0)
    acz6 = max(acq9, vd4)
    acz7 = min(acn1, md2)
    acz8 = min(acr1, abn6)
    acz9 = min(aco1, zu4)

    # Combine branches by max and min.
    # Used in later blocks: ada0, ada1, ada2, ada3, ada4, ada5, ada6, ada7, ada8, ada9.
    ada0 = max(acf0, acr1)
    ada1 = min(acr2, xw8)
    ada2 = min(acr3, acj1)
    ada3 = min(mj3, acp6)
    ada4 = min(gt9, acm8)
    ada5 = max(fz6, acr9)
    ada6 = min(dh8, act1)
    ada7 = max(ba4, act2)
    ada8 = max(co6, act3)
    ada9 = min(act4, xx9)

    # Combine branches by max and min.
    # Used in later blocks: adb0, adb1, adb2, adb3, adb4, adb5, adb6, adb7, adb8, adb9.
    adb0 = min(act6, yu2)
    adb1 = max(ai9, act8)
    adb2 = min(acn5, xe6)
    adb3 = min(acl2, act9)
    adb4 = max(pc5, acu0)
    adb5 = max(acu1, abr0)
    adb6 = min(act1, ze4)
    adb7 = max(acu4, ze5)
    adb8 = max(s8, acu5)
    adb9 = min(acu6, acc5)

    # Combine branches by max and min.
    # Used in later blocks: adc0, adc1, adc2, adc3, adc4, adc5, adc6, adc7, adc8, adc9.
    adc0 = max(x2, acp6)
    adc1 = min(aaf8, acu7)
    adc2 = min(acu9, wo2)
    adc3 = min(qt9, acv0)
    adc4 = max(qb7, acv1)
    adc5 = min(bd1, acv3)
    adc6 = max(fh9, acv4)
    adc7 = max(acv5, fl8)
    adc8 = min(acv6, acv7)
    adc9 = min(acv8, yf6)

    # Combine branches by max and min.
    # Used in later blocks: add0, add1, add2, add3, add4, add5, add6, add7, add8, add9.
    add0 = min(acv9, abu5)
    add1 = max(kj5, acw1)
    add2 = min(acw2, by8)
    add3 = min(iv2, acw3)
    add4 = max(jd1, acw4)
    add5 = min(acw5, qh9)
    add6 = min(acv2, wh6)
    add7 = min(hj3, acw6)
    add8 = min(m3, acw7)
    add9 = max(bf0, acw9)

    # Combine branches by max and min.
    # Used in later blocks: ade0, ade1, ade2, ade3, ade4, ade5, ade6, ade7, ade8, ade9.
    ade0 = max(l1, acx0)
    ade1 = min(aaa3, acx1)
    ade2 = max(acx2, uj5)
    ade3 = max(vm3, acx3)
    ade4 = min(acx6, zi6)
    ade5 = min(acx7, hv3)
    ade6 = max(ey2, acv4)
    ade7 = max(s3, acx9)
    ade8 = min(wg7, acy0)
    ade9 = min(acy1, aaj8)

    # Combine branches by max and min.
    # Used in later blocks: adf0, adf1, adf2, adf3, adf4, adf5, adf6, adf7, adf8, adf9.
    adf0 = min(acy2, hx2)
    adf1 = max(acy3, pa4)
    adf2 = max(c3, acy4)
    adf3 = min(acy6, nd2)
    adf4 = max(zy3, acy7)
    adf5 = min(iv0, acy7)
    adf6 = min(wt3, acy8)
    adf7 = max(um9, acz0)
    adf8 = min(acy6, vc4)
    adf9 = min(acz2, un2)

    # Combine branches by max and min.
    # Used in later blocks: adg0, adg1, adg2, adg3, adg4, adg5, adg6, adg7, adg8, adg9.
    adg0 = max(s4, acz3)
    adg1 = max(ej4, acz5)
    adg2 = max(bb2, acv9)
    adg3 = min(acz6, rv8)
    adg4 = max(fh9, acz7)
    adg5 = max(fd8, acz9)
    adg6 = min(jb8, ada0)
    adg7 = max(ach4, ada2)
    adg8 = max(b9, acv3)
    adg9 = max(ba1, acw3)

    # Combine branches by max and min.
    # Used in later blocks: adh0, adh1, adh2, adh3, adh4, adh5, adh6, adh7, adh8, adh9.
    adh0 = max(ada3, ve5)
    adh1 = max(bg1, ada4)
    adh2 = min(wz1, ada5)
    adh3 = min(acz9, oh9)
    adh4 = max(i4, acx9)
    adh5 = min(f2, acz2)
    adh6 = max(c2, ada6)
    adh7 = min(ada7, wd3)
    adh8 = min(ada8, aca5)
    adh9 = max(pk3, ada9)

    # Combine branches by max and min.
    # Used in later blocks: adi0, adi1, adi2, adi3, adi4, adi5, adi6, adi7, adi8, adi9.
    adi0 = min(acv8, dw8)
    adi1 = max(z1, adb0)
    adi2 = min(adb1, xe5)
    adi3 = max(acx5, ur5)
    adi4 = min(acw4, ub8)
    adi5 = min(adb4, acb8)
    adi6 = min(adb5, abr1)
    adi7 = max(ku8, adb6)
    adi8 = max(mi1, adb9)
    adi9 = min(ja5, adc0)

    # Combine branches by max and min.
    # Used in later blocks: adj0, adj1, adj2, adj3, adj4, adj5, adj6, adj7, adj8, adj9.
    adj0 = min(p9, acy2)
    adj1 = max(ga7, adc2)
    adj2 = min(acx7, pi7)
    adj3 = max(acd4, adc5)
    adj4 = min(adc6, ll8)
    adj5 = max(gt9, adc7)
    adj6 = max(fa4, adc8)
    adj7 = min(e5, adc9)
    adj8 = min(add0, abk2)
    adj9 = min(add1, wh4)

    # Combine branches by max and min.
    # Used in later blocks: adk0, adk1, adk2, adk3, adk4, adk5, adk6, adk7, adk8, adk9.
    adk0 = max(add2, vx5)
    adk1 = min(i6, add3)
    adk2 = min(add4, kl6)
    adk3 = max(add5, ux6)
    adk4 = max(ki0, add6)
    adk5 = max(g8, add7)
    adk6 = min(add8, wq9)
    adk7 = min(zq6, add9)
    adk8 = min(ade0, ko1)
    adk9 = max(add2, ya8)

    # Combine branches by max and min.
    # Used in later blocks: adl0, adl1, adl2, adl3, adl4, adl5, adl6, adl7, adl8, adl9.
    adl0 = min(kn6, ade2)
    adl1 = max(bf2, add5)
    adl2 = max(av1, add5)
    adl3 = min(add7, uy9)
    adl4 = min(ade3, aaa2)
    adl5 = max(u6, ade5)
    adl6 = min(aco8, ade6)
    adl7 = max(add0, abm4)
    adl8 = min(ade7, ade8)
    adl9 = min(ec8, adf0)

    # Combine branches by max and min.
    # Used in later blocks: adm0, adm1, adm2, adm3, adm4, adm5, adm6, adm7, adm8, adm9.
    adm0 = max(adf1, vz6)
    adm1 = min(adf2, acp4)
    adm2 = max(adf3, vz9)
    adm3 = min(adf4, hz4)
    adm4 = max(iv0, adc8)
    adm5 = min(adf6, pv7)
    adm6 = max(uw8, adf7)
    adm7 = max(pk1, adf8)
    adm8 = min(l8, add0)
    adm9 = min(ade0, ty2)

    # Combine branches by max and min.
    # Used in later blocks: adn0, adn1, adn2, adn3, adn4, adn5, adn6, adn7, adn8, adn9.
    adn0 = min(zk3, add8)
    adn1 = min(adf7, acz4)
    adn2 = max(adg0, wa4)
    adn3 = min(gu5, adg1)
    adn4 = min(mr7, adg2)
    adn5 = max(adg3, yc1)
    adn6 = min(xr8, adg4)
    adn7 = max(adg4, yr3)
    adn8 = min(adg5, kz2)
    adn9 = max(adg6, abe6)

    # Combine branches by max and min.
    # Used in later blocks: ado0, ado1, ado2, ado3, ado4, ado5, ado6, ado7, ado8, ado9.
    ado0 = max(fn7, ade5)
    ado1 = min(gr5, ade0)
    ado2 = max(adg6, og8)
    ado3 = max(vd2, adf6)
    ado4 = max(adg3, rw3)
    ado5 = min(adh0, aae1)
    ado6 = min(ty9, adg5)
    ado7 = max(xk0, adh2)
    ado8 = min(adf1, act0)
    ado9 = max(fh9, adh3)

    # Combine branches by max and min.
    # Used in later blocks: adp0, adp1, adp2, adp3, adp4, adp5, adp6, adp7, adp8, adp9.
    adp0 = max(adg0, lm8)
    adp1 = min(xx5, adh5)
    adp2 = max(adf0, ef9)
    adp3 = min(adh6, ack3)
    adp4 = max(ie8, adh8)
    adp5 = min(adh9, yk6)
    adp6 = max(cc4, adi0)
    adp7 = min(adi3, zn4)
    adp8 = max(ff6, adg5)
    adp9 = max(eo0, adi5)

    # Combine branches by max and min.
    # Used in later blocks: adq0, adq1, adq2, adq3, adq4, adq5, adq6, adq7, adq8, adq9.
    adq0 = max(e2, adi6)
    adq1 = max(ac4, ade5)
    adq2 = min(ld6, adi7)
    adq3 = min(ur6, adi8)
    adq4 = max(adi9, go6)
    adq5 = max(adj0, eo5)
    adq6 = min(xb3, adj1)
    adq7 = max(adc7, bw6)
    adq8 = max(bl5, adj2)
    adq9 = max(adc9, aq1)

    # Combine branches by max and min.
    # Used in later blocks: adr0, adr1, adr2, adr3, adr4, adr5, adr6, adr7, adr8, adr9.
    adr0 = min(ik2, adj3)
    adr1 = max(mj4, adj4)
    adr2 = min(adj5, fl9)
    adr3 = max(adj7, vk2)
    adr4 = max(u5, adj8)
    adr5 = max(ai3, adj9)
    adr6 = max(adk1, aar8)
    adr7 = max(adk3, kl9)
    adr8 = min(adk4, vx8)
    adr9 = min(adk5, adk6)

    # Combine branches by max and min.
    # Used in later blocks: adt0, adt1, adt2, adt3, adt4, adt5, adt6, adt7, adt8, adt9.
    adt0 = max(bi5, adk7)
    adt1 = max(adk8, uy3)
    adt2 = max(fe1, adk9)
    adt3 = max(my5, adl0)
    adt4 = min(adl2, jg7)
    adt5 = max(f5, adl3)
    adt6 = min(adl5, aaj6)
    adt7 = max(vz1, adl6)
    adt8 = min(adk8, nb3)
    adt9 = max(adl9, pa3)

    # Combine branches by max and min.
    # Used in later blocks: adu0, adu1, adu2, adu3, adu4, adu5, adu6, adu7, adu8, adu9.
    adu0 = min(adm0, ef7)
    adu1 = max(kv0, adm1)
    adu2 = min(co6, adm3)
    adu3 = min(gg1, adm4)
    adu4 = min(fc4, adm5)
    adu5 = max(aau7, adm6)
    adu6 = max(bx5, adm8)
    adu7 = max(adm3, ia5)
    adu8 = min(lj2, adm9)
    adu9 = max(hj6, adn1)

    # Combine branches by max and min.
    # Used in later blocks: adv0, adv1, adv2, adv3, adv4, adv5, adv6, adv7, adv8, adv9.
    adv0 = min(adn2, wt7)
    adv1 = max(adm4, xw3)
    adv2 = min(lj3, adk8)
    adv3 = min(tp9, adk3)
    adv4 = min(adk8, acq8)
    adv5 = max(bh3, adn3)
    adv6 = min(adn5, zk8)
    adv7 = min(adj5, xc3)
    adv8 = max(b5, adn6)
    adv9 = max(yq9, adn8)

    # Combine branches by max and min.
    # Used in later blocks: adw0, adw1, adw2, adw3, adw4, adw5, adw6, adw7, adw8, adw9.
    adw0 = min(adn9, zb4)
    adw1 = min(ado0, xb7)
    adw2 = min(wl3, ado2)
    adw3 = max(adm9, na7)
    adw4 = min(ado3, xj4)
    adw5 = min(adk8, wr6)
    adw6 = min(ado4, rg2)
    adw7 = max(f1, ado5)
    adw8 = max(ch8, ado6)
    adw9 = min(ado7, ado8)

    # Combine branches by max and min.
    # Used in later blocks: adx0, adx1, adx2, adx3, adx4, adx5, adx6, adx7, adx8, adx9.
    adx0 = min(zm2, ado9)
    adx1 = min(adp0, wv5)
    adx2 = min(adm2, pz3)
    adx3 = min(adl6, abg5)
    adx4 = max(xt0, adm3)
    adx5 = min(adp2, rh6)
    adx6 = max(fd2, adp3)
    adx7 = min(adk9, aae8)
    adx8 = min(adp6, mg5)
    adx9 = min(lp7, adp8)

    # Combine branches by max and min.
    # Used in later blocks: ady0, ady1, ady2, ady3, ady4, ady5, ady6, ady7, ady8, ady9.
    ady0 = min(adp9, ry7)
    ady1 = min(pr9, adq0)
    ady2 = max(adj5, qt4)
    ady3 = min(adq4, acm0)
    ady4 = min(adn5, wx0)
    ady5 = min(adq5, vh3)
    ady6 = max(adl5, wo0)
    ady7 = min(adq5, go9)
    ady8 = min(cw2, adq7)
    ady9 = min(adq8, ut6)

    # Combine branches by max and min.
    # Used in later blocks: adz0, adz1, adz2, adz3, adz4, adz5, adz6, adz7, adz8, adz9.
    adz0 = min(adq9, abj0)
    adz1 = max(adr0, ll2)
    adz2 = min(adr1, acm7)
    adz3 = max(cx3, adr2)
    adz4 = min(adj6, adr3)
    adz5 = min(adr4, or7)
    adz6 = min(adr5, uh4)
    adz7 = min(adr6, pp9)
    adz8 = min(adr7, mw5)
    adz9 = max(db8, adr8)

    # Combine branches by max and min.
    # Used in later blocks: aea0, aea1, aea2, aea3, aea4, aea5, aea6, aea7, aea8, aea9.
    aea0 = max(adr9, vy0)
    aea1 = max(yg6, adt0)
    aea2 = min(adt1, lu9)
    aea3 = min(adt2, abl4)
    aea4 = max(adt3, ox8)
    aea5 = min(adt4, lw6)
    aea6 = max(adt5, rl7)
    aea7 = max(adt6, yp3)
    aea8 = max(adr6, uz8)
    aea9 = min(pu2, adt7)

    # Combine branches by max and min.
    # Used in later blocks: aeb0, aeb1, aeb2, aeb3, aeb4, aeb5, aeb6, aeb7, aeb8, aeb9.
    aeb0 = min(adt7, hv9)
    aeb1 = min(ga3, adt9)
    aeb2 = max(adu0, ef8)
    aeb3 = min(nt4, adt4)
    aeb4 = min(adu1, th0)
    aeb5 = min(adu0, aak1)
    aeb6 = max(abd7, adu2)
    aeb7 = max(az8, adu3)
    aeb8 = min(adu5, yq5)
    aeb9 = min(adu6, wa6)

    # Combine branches by max and min.
    # Used in later blocks: aec0, aec1, aec2, aec3, aec4, aec5, aec6, aec7, aec8, aec9.
    aec0 = min(ot4, adu7)
    aec1 = min(adt5, je3)
    aec2 = min(adt5, adn0)
    aec3 = max(ad1, adt2)
    aec4 = min(adv1, aby0)
    aec5 = min(adv2, yc3)
    aec6 = max(adv3, tj0)
    aec7 = min(adm5, adv4)
    aec8 = min(adv5, mc5)
    aec9 = max(bp3, adv6)

    # Combine branches by max and min.
    # Used in later blocks: aed0, aed1, aed2, aed3, aed4, aed5, aed6, aed7, aed8, aed9.
    aed0 = min(adv8, wk8)
    aed1 = min(kt5, adv9)
    aed2 = max(bb7, adw1)
    aed3 = min(adw3, up2)
    aed4 = max(bw9, adw4)
    aed5 = min(adt1, aaw7)
    aed6 = min(adw7, py0)
    aed7 = min(adw8, ua3)
    aed8 = min(adh1, adw9)
    aed9 = max(bf7, adx0)

    # Combine branches by max and min.
    # Used in later blocks: aee0, aee1, aee2, aee3, aee4, aee5, aee6, aee7, aee8, aee9.
    aee0 = min(vy1, adt0)
    aee1 = min(adx4, vr8)
    aee2 = min(adt3, qp2)
    aee3 = max(bw9, adx7)
    aee4 = max(adx8, abq4)
    aee5 = max(rl9, adt3)
    aee6 = min(ady2, ig5)
    aee7 = min(adw1, acb1)
    aee8 = max(aw3, ady3)
    aee9 = max(ady4, le4)

    # Combine branches by max and min.
    # Used in later blocks: aef0, aef1, aef2, aef3, aef4, aef5, aef6, aef7, aef8, aef9.
    aef0 = max(ady7, pi4)
    aef1 = min(adt9, gp2)
    aef2 = min(adc4, adz0)
    aef3 = min(acv2, adz1)
    aef4 = min(adz3, oq0)
    aef5 = max(ak0, adz4)
    aef6 = min(e2, adz5)
    aef7 = min(adz6, ace7)
    aef8 = max(bf4, aea0)
    aef9 = min(aea1, t1)

    # Combine branches by max and min.
    # Used in later blocks: aeg0, aeg1, aeg2, aeg3, aeg4, aeg5, aeg6, aeg7, aeg8, aeg9.
    aeg0 = max(aea2, hr2)
    aeg1 = max(du8, aea3)
    aeg2 = min(ox7, aea4)
    aeg3 = min(adl1, aea5)
    aeg4 = min(or3, aea6)
    aeg5 = min(acx2, aea7)
    aeg6 = min(bf8, aea8)
    aeg7 = max(w6, aea9)
    aeg8 = max(a6, aeb0)
    aeg9 = max(adz8, pa1)

    # Combine branches by max and min.
    # Used in later blocks: aeh0, aeh1, aeh2, aeh3, aeh4, aeh5, aeh6, aeh7, aeh8, aeh9.
    aeh0 = max(aea6, zj1)
    aeh1 = max(dr8, aeb1)
    aeh2 = min(aeb2, vz7)
    aeh3 = max(tg9, aeb3)
    aeh4 = min(aeb6, adf5)
    aeh5 = min(ah3, aeb7)
    aeh6 = max(aeb6, aau8)
    aeh7 = max(fa0, aec0)
    aeh8 = max(fb7, aec1)
    aeh9 = min(aec3, vc8)

    # Combine branches by max and min.
    # Used in later blocks: aei0, aei1, aei2, aei3, aei4, aei5, aei6, aei7, aei8, aei9.
    aei0 = min(aeb7, ib1)
    aei1 = max(f1, aec4)
    aei2 = max(dm7, aec6)
    aei3 = min(aec8, ib5)
    aei4 = min(vv8, aec8)
    aei5 = min(aec6, wk6)
    aei6 = min(adz6, adn4)
    aei7 = min(aec9, acr0)
    aei8 = max(di5, aed0)
    aei9 = max(aed1, gj4)

    # Combine branches by max and min.
    # Used in later blocks: aej0, aej1, aej2, aej3, aej4, aej5, aej6, aej7, aej8, aej9.
    aej0 = max(bl1, aed3)
    aej1 = min(aed4, yr6)
    aej2 = max(b9, aed5)
    aej3 = max(at2, aed6)
    aej4 = min(adz9, id5)
    aej5 = max(jh5, aed7)
    aej6 = max(aw8, aed8)
    aej7 = min(bl1, aed2)
    aej8 = min(aed9, aae4)
    aej9 = max(ei7, aee1)

    # Combine branches by max and min.
    # Used in later blocks: aek0, aek1, aek2, aek3, aek4, aek5, aek6, aek7, aek8, aek9.
    aek0 = max(bd9, aea5)
    aek1 = max(gb5, aee2)
    aek2 = min(ny1, aee3)
    aek3 = min(aee3, adp5)
    aek4 = min(aee4, xk9)
    aek5 = min(w6, aeb7)
    aek6 = max(cj3, aee6)
    aek7 = min(aee9, acu8)
    aek8 = min(aef0, zx3)
    aek9 = min(aee6, aag3)

    # Combine branches by max and min.
    # Used in later blocks: ael0, ael1, ael2, ael3, ael4, ael5, ael6, ael7, ael8, ael9.
    ael0 = max(d7, aef2)
    ael1 = min(aef3, op0)
    ael2 = max(ll7, aef4)
    ael3 = max(ba2, aef5)
    ael4 = max(aef6, tr7)
    ael5 = max(fa0, aef7)
    ael6 = min(wz7, aef8)
    ael7 = max(mp7, aef9)
    ael8 = min(aeg0, vl9)
    ael9 = min(ud3, aeg2)

    # Combine branches by max and min.
    # Used in later blocks: aem0, aem1, aem2, aem3, aem4, aem5, aem6, aem7, aem8, aem9.
    aem0 = min(fu2, aeg3)
    aem1 = max(m3, aeg4)
    aem2 = min(aeg7, tw0)
    aem3 = min(aeg8, oz8)
    aem4 = min(yp0, aeg9)
    aem5 = min(aeh0, acg4)
    aem6 = min(aeh1, vz4)
    aem7 = min(dg1, aeh3)
    aem8 = max(ae8, aeh4)
    aem9 = max(na4, aeh5)

    # Combine branches by max and min.
    # Used in later blocks: aen0, aen1, aen2, aen3, aen4, aen5, aen6, aen7, aen8, aen9.
    aen0 = min(aeg8, re2)
    aen1 = min(aef5, adm7)
    aen2 = min(acz1, aeh6)
    aen3 = min(aeh7, adf9)
    aen4 = min(aeh8, xo6)
    aen5 = min(aah2, aei0)
    aen6 = min(aei2, aec7)
    aen7 = max(kg4, aei3)
    aen8 = max(aei4, zj1)
    aen9 = min(aeh0, gi7)

    # Combine branches by max and min.
    # Used in later blocks: aeo0, aeo1, aeo2, aeo3, aeo4, aeo5, aeo6, aeo7, aeo8, aeo9.
    aeo0 = min(aei8, acz8)
    aeo1 = min(aei9, adw0)
    aeo2 = max(aeg2, ic8)
    aeo3 = min(fy6, aei4)
    aeo4 = min(aej0, xc8)
    aeo5 = min(h7, aej2)
    aeo6 = max(ah7, aej2)
    aeo7 = max(no9, aej3)
    aeo8 = max(bl7, aej4)
    aeo9 = min(aej3, rg4)

    # Combine branches by max and min.
    # Used in later blocks: aep0, aep1, aep2, aep3, aep4, aep5, aep6, aep7, aep8, aep9.
    aep0 = max(aej7, ie2)
    aep1 = min(aej9, zd1)
    aep2 = min(dg1, aef9)
    aep3 = min(aek0, tl4)
    aep4 = min(aek1, aao2)
    aep5 = min(adp4, aek3)
    aep6 = max(a5, aek4)
    aep7 = max(aek5, act7)
    aep8 = max(et6, aek2)
    aep9 = min(aeg3, aaz6)

    # Combine branches by max and min.
    # Used in later blocks: aeq0, aeq1, aeq2, aeq3, aeq4, aeq5, aeq6, aeq7, aeq8, aeq9.
    aeq0 = max(bc0, aek9)
    aeq1 = min(aef3, adc3)
    aeq2 = min(ael0, uu0)
    aeq3 = max(eu2, ael1)
    aeq4 = max(ba9, ael2)
    aeq5 = min(ael4, acw0)
    aeq6 = min(ael2, acn4)
    aeq7 = min(mu1, ael5)
    aeq8 = max(ael6, wh9)
    aeq9 = max(ael7, kn2)

    # Combine branches by max and min.
    # Used in later blocks: aer0, aer1, aer2, aer3, aer4, aer5, aer6, aer7, aer8, aer9.
    aer0 = max(ael9, cb8)
    aer1 = max(oy0, aem0)
    aer2 = min(jd4, aem1)
    aer3 = max(aem2, ed9)
    aer4 = min(aem3, xv3)
    aer5 = max(aem4, nb2)
    aer6 = max(aem7, qm3)
    aer7 = min(abx3, aem8)
    aer8 = min(tx4, aem9)
    aer9 = max(aen0, aau4)

    # Combine branches by max and min.
    # Used in later blocks: aet0, aet1, aet2, aet3, aet4, aet5, aet6, aet7, aet8, aet9.
    aet0 = max(s4, aen1)
    aet1 = max(au5, aen2)
    aet2 = max(aen5, aei1)
    aet3 = max(bj4, ael7)
    aet4 = min(aen8, aby1)
    aet5 = min(ael3, hv1)
    aet6 = min(fl9, ael7)
    aet7 = min(ev2, ael3)
    aet8 = max(add5, ael7)
    aet9 = max(bl1, aen9)

    # Combine branches by max and min.
    # Used in later blocks: aeu0, aeu1, aeu2, aeu3, aeu4, aeu5, aeu6, aeu7, aeu8, aeu9.
    aeu0 = max(jp3, aeo1)
    aeu1 = max(ew8, aeo3)
    aeu2 = min(ael5, aej1)
    aeu3 = max(zp5, aeo5)
    aeu4 = min(aeo6, adg9)
    aeu5 = max(yg6, aeo6)
    aeu6 = min(aeo7, acr7)
    aeu7 = min(wp7, aeo8)
    aeu8 = max(aeo9, zz5)
    aeu9 = max(e6, aeo8)

    # Combine branches by max and min.
    # Used in later blocks: aev0, aev1, aev2, aev3, aev4, aev5, aev6, aev7, aev8, aev9.
    aev0 = min(adk9, aem3)
    aev1 = min(eb6, aep0)
    aev2 = max(ej2, aeo9)
    aev3 = max(aen0, rh1)
    aev4 = min(nu5, aem2)
    aev5 = max(ae8, aem2)
    aev6 = max(az4, aep2)
    aev7 = min(aep3, abp7)
    aev8 = max(ev6, aep4)
    aev9 = min(aep6, aay5)

    # Combine branches by max and min.
    # Used in later blocks: aew0, aew1, aew2, aew3, aew4, aew5, aew6, aew7, aew8, aew9.
    aew0 = min(aep7, wd6)
    aew1 = min(tv3, aep8)
    aew2 = min(jq0, aeo2)
    aew3 = max(yb0, aep9)
    aew4 = min(aep3, ok2)
    aew5 = min(ael7, abp8)
    aew6 = max(bw6, aeq1)
    aew7 = min(v6, aeq3)
    aew8 = max(h7, aeq6)
    aew9 = max(ft5, aeq7)

    # Combine branches by max and min.
    # Used in later blocks: aex0, aex1, aex2, aex3, aex4, aex5, aex6, aex7, aex8, aex9.
    aex0 = min(aeq8, acw8)
    aex1 = min(aat1, aeq9)
    aex2 = min(aer0, acf7)
    aex3 = min(ev9, aer1)
    aex4 = min(aer2, acf8)
    aex5 = min(zx7, aer3)
    aex6 = min(aer5, adt8)
    aex7 = min(aer6, vo2)
    aex8 = max(oc8, aer7)
    aex9 = min(bi6, aer9)

    # Combine branches by max and min.
    # Used in later blocks: aey0, aey1, aey2, aey3, aey4, aey5, aey6, aey7, aey8, aey9.
    aey0 = min(uh0, aet0)
    aey1 = min(aet1, aab9)
    aey2 = max(cx7, aeq5)
    aey3 = min(lh1, aer1)
    aey4 = min(xt9, aet3)
    aey5 = min(aen7, aet4)
    aey6 = max(aet5, gi1)
    aey7 = max(dc9, aet7)
    aey8 = min(aet3, nf8)
    aey9 = min(aet8, xc1)

    # Combine branches by max and min.
    # Used in later blocks: aez0, aez1, aez2, aez3, aez4, aez5, aez6, aez7, aez8, aez9.
    aez0 = min(aeq4, aeo0)
    aez1 = min(aeu0, aci7)
    aez2 = min(qo7, aeu1)
    aez3 = max(aet5, gj9)
    aez4 = min(aeu3, abf0)
    aez5 = max(ac4, aeu6)
    aez6 = max(x5, aeu7)
    aez7 = min(wb8, aeu8)
    aez8 = min(aeu9, adx1)
    aez9 = max(yx9, aev0)

    # Combine branches by max and min.
    # Used in later blocks: afa0, afa1, afa2, afa3, afa4, afa5, afa6, afa7, afa8, afa9.
    afa0 = max(uu3, aev1)
    afa1 = min(aev2, yt9)
    afa2 = min(wi4, aev3)
    afa3 = min(aev5, ack1)
    afa4 = min(aev6, aev7)
    afa5 = min(aev8, zw2)
    afa6 = max(aet2, abh2)
    afa7 = max(d5, aew0)
    afa8 = min(aet2, ack9)
    afa9 = min(aet0, adi2)

    # Combine branches by max and min.
    # Used in later blocks: afb0, afb1, afb2, afb3, afb4, afb5, afb6, afb7, afb8, afb9.
    afb0 = max(aa6, aer2)
    afb1 = max(ju2, aew2)
    afb2 = min(aew3, aew4)
    afb3 = max(ck7, aew5)
    afb4 = max(co0, aew7)
    afb5 = min(aew7, ael3)
    afb6 = min(aew8, po5)
    afb7 = max(po9, aew9)
    afb8 = min(adz9, aex0)
    afb9 = max(abl2, aex1)

    # Combine branches by max and min.
    # Used in later blocks: afc0, afc1, afc2, afc3, afc4, afc5, afc6, afc7, afc8, afc9.
    afc0 = max(cw1, aex3)
    afc1 = max(s3, aex5)
    afc2 = max(yp6, aex6)
    afc3 = min(adm2, aex8)
    afc4 = max(aex9, kw6)
    afc5 = min(ay8, aew9)
    afc6 = max(td7, aey0)
    afc7 = max(aey1, qo1)
    afc8 = min(fe8, aew7)
    afc9 = min(aey2, pw1)

    # Combine branches by max and min.
    # Used in later blocks: afd0, afd1, afd2, afd3, afd4, afd5, afd6, afd7, afd8, afd9.
    afd0 = max(fb7, aey3)
    afd1 = max(aey4, tj2)
    afd2 = max(aey5, ej7)
    afd3 = min(df3, aey6)
    afd4 = min(aey7, rv5)
    afd5 = max(xc0, aey8)
    afd6 = max(aey9, ej8)
    afd7 = max(aex3, ky3)
    afd8 = max(iy9, aex6)
    afd9 = max(db8, aez0)

    # Combine branches by max and min.
    # Used in later blocks: afe0, afe1, afe2, afe3, afe4, afe5, afe6, afe7, afe8, afe9.
    afe0 = max(bf7, aez1)
    afe1 = max(j2, aez2)
    afe2 = min(aez3, zv1)
    afe3 = min(adg8, aez4)
    afe4 = min(aez3, zv2)
    afe5 = min(aew9, aax0)
    afe6 = min(aey2, acr5)
    afe7 = min(aez5, yt1)
    afe8 = min(aez6, xq0)
    afe9 = max(be8, aez7)

    # Combine branches by max and min.
    # Used in later blocks: aff0, aff1, aff2, aff3, aff4, aff5, aff6, aff7, aff8, aff9.
    aff0 = min(aca0, aez9)
    aff1 = min(afa0, afa1)
    aff2 = min(ww0, afa6)
    aff3 = max(aex3, jr9)
    aff4 = min(afa7, abh4)
    aff5 = min(afb0, wn4)
    aff6 = min(we1, afb1)
    aff7 = max(d0, afb2)
    aff8 = min(afb3, aaz9)
    aff9 = max(gr5, afb4)

    # Combine branches by max and min.
    # Used in later blocks: afg0, afg1, afg2, afg3, afg4, afg5, afg6, afg7, afg8, afg9.
    afg0 = min(aeq4, afb5)
    afg1 = min(mu0, afb7)
    afg2 = min(afb9, xu3)
    afg3 = min(afc0, kp8)
    afg4 = min(afc1, aer4)
    afg5 = min(afc2, zj0)
    afg6 = max(d5, afc3)
    afg7 = min(afc4, vc1)
    afg8 = min(afc6, tx9)
    afg9 = min(afc7, aen3)

    # Combine branches by max and min.
    # Used in later blocks: afh0, afh1, afh2, afh3, afh4, afh5, afh6, afh7, afh8, afh9.
    afh0 = max(zk2, afc8)
    afh1 = max(afc9, adu9)
    afh2 = min(afd0, aec5)
    afh3 = min(acw3, afd1)
    afh4 = min(afd2, aal2)
    afh5 = max(qh7, afd4)
    afh6 = min(afd6, aei5)
    afh7 = min(afd7, wb4)
    afh8 = min(afe0, aci8)
    afh9 = min(bn7, afd3)

    # Combine branches by max and min.
    # Used in later blocks: afi0, afi1, afi2, afi3, afi4, afi5, afi6, afi7, afi8, afi9.
    afi0 = min(afe1, aeo4)
    afi1 = max(af7, afe3)
    afi2 = max(ew3, afe4)
    afi3 = min(afb7, bp9)
    afi4 = max(s3, aff1)
    afi5 = min(aff3, act5)
    afi6 = max(aa0, aff4)
    afi7 = max(afc5, aew1)
    afi8 = min(afb4, ll7)
    afi9 = min(aff7, acu3)

    # Combine branches by max and min.
    # Used in later blocks: afj0, afj1, afj2, afj3, afj4, afj5, afj6, afj7, afj8, afj9.
    afj0 = min(afd3, rj9)
    afj1 = min(eu0, aff9)
    afj2 = min(afg0, ix9)
    afj3 = max(zz0, afg1)
    afj4 = max(tq6, afg3)
    afj5 = max(iy9, afg5)
    afj6 = min(aff9, wt0)
    afj7 = min(afg0, km7)
    afj8 = min(afg6, od1)
    afj9 = max(afg8, re7)

    # Combine branches by max and min.
    # Used in later blocks: afk0, afk1, afk2, afk3, afk4, afk5, afk6, afk7, afk8, afk9.
    afk0 = max(afg9, mb8)
    afk1 = min(afh0, adu8)
    afk2 = max(bf5, afh2)
    afk3 = min(afh5, aav4)
    afk4 = min(afd5, afh6)
    afk5 = max(i1, afh7)
    afk6 = min(adg7, afi0)
    afk7 = min(hp3, afi1)
    afk8 = min(afi2, abo2)
    afk9 = max(rn6, afi3)

    # Combine branches by max and min.
    # Used in later blocks: afl0, afl1, afl2, afl3, afl4, afl5, afl6, afl7, afl8, afl9.
    afl0 = min(afi4, rg8)
    afl1 = min(afi6, aaf2)
    afl2 = min(afi7, tm2)
    afl3 = max(yo6, afi8)
    afl4 = max(afi9, rj4)
    afl5 = min(afi5, vh5)
    afl6 = max(cl3, afj0)
    afl7 = max(ba6, afj1)
    afl8 = min(afj3, jb7)
    afl9 = min(afj4, aex4)

    # Combine branches by max and min.
    # Used in later blocks: afm0, afm1, afm2, afm3, afm4, afm5, afm6, afm7, afm8, afm9.
    afm0 = min(nm5, afj3)
    afm1 = min(vn6, afj5)
    afm2 = max(oc2, afj6)
    afm3 = max(jg9, afj7)
    afm4 = max(abj5, afj8)
    afm5 = min(wz0, afj9)
    afm6 = max(hb8, afk0)
    afm7 = max(pu6, afk1)
    afm8 = min(afk0, adv0)
    afm9 = max(afj3, aeh9)

    # Combine branches by max and min.
    # Used in later blocks: afn0, afn1, afn2, afn3, afn4, afn5, afn6, afn7, afn8, afn9.
    afn0 = min(afk2, xi7)
    afn1 = min(afk5, abn2)
    afn2 = max(ow0, afk0)
    afn3 = max(bi2, afk8)
    afn4 = min(wc2, afk9)
    afn5 = min(afj9, adw6)
    afn6 = max(afl1, abh5)
    afn7 = min(ze2, afl3)
    afn8 = max(i0, afl3)
    afn9 = min(afj6, acu2)

    # Combine branches by max and min.
    # Used in later blocks: afo0, afo1, afo2, afo3, afo4, afo5, afo6, afo7, afo8, afo9.
    afo0 = min(afl4, adb7)
    afo1 = max(afl7, fh8)
    afo2 = max(afl8, tt3)
    afo3 = min(rn9, afl9)
    afo4 = min(afl7, wq5)
    afo5 = max(ft6, afm0)
    afo6 = max(bg1, afm1)
    afo7 = min(afm2, wj0)
    afo8 = min(dd0, afm3)
    afo9 = min(uu8, afm4)

    # Combine branches by max and min.
    # Used in later blocks: afp0, afp1, afp2, afp3, afp4, afp5, afp6, afp7, afp8, afp9.
    afp0 = max(afm2, kw7)
    afp1 = max(fx5, afm5)
    afp2 = min(afm6, aen4)
    afp3 = min(pr3, afm7)
    afp4 = min(afm9, ei8)
    afp5 = max(hz6, afm6)
    afp6 = max(av7, afn0)
    afp7 = min(og1, afn2)
    afp8 = min(afm7, vz3)
    afp9 = min(afn3, acr4)

    # Combine branches by max and min.
    # Used in later blocks: afq0, afq1, afq2, afq3, afq4, afq5, afq6, afq7, afq8, afq9.
    afq0 = min(afm0, oh7)
    afq1 = min(afn6, aao8)
    afq2 = min(afl9, acb6)
    afq3 = min(afn8, gn8)
    afq4 = max(i4, afn9)
    afq5 = min(aek6, afo0)
    afq6 = min(afn4, adc1)
    afq7 = min(afn6, pi3)
    afq8 = min(afo1, mo5)
    afq9 = max(f1, afo3)

    # Combine branches by max and min.
    # Used in later blocks: afr0, afr1, afr2, afr3, afr4, afr5, afr6, afr7, afr8, afr9.
    afr0 = min(afo4, aaa8)
    afr1 = min(afo4, hu9)
    afr2 = min(ki0, afo5)
    afr3 = max(pk3, afo7)
    afr4 = min(afo1, ge4)
    afr5 = max(ae9, afo2)
    afr6 = min(fj9, afo6)
    afr7 = max(pb4, afo8)
    afr8 = min(afo9, aer8)
    afr9 = min(bg3, afp0)

    # Combine branches by max and min.
    # Used in later blocks: aft0, aft1, aft2, aft3, aft4, aft5, aft6, aft7, aft8, aft9.
    aft0 = min(afp1, ach6)
    aft1 = max(be8, afp3)
    aft2 = min(add7, afp5)
    aft3 = min(afp6, xi8)
    aft4 = max(ax5, afo9)
    aft5 = max(ik7, afp7)
    aft6 = max(dz5, afp8)
    aft7 = min(afo6, aae2)
    aft8 = min(afo1, wd1)
    aft9 = max(kj7, afo4)

    # Combine branches by max and min.
    # Used in later blocks: afu0, afu1, afu2, afu3, afu4, afu5, afu6, afu7, afu8, afu9.
    afu0 = min(afo1, nj3)
    afu1 = max(x5, afq1)
    afu2 = max(afo9, ri4)
    afu3 = max(fe4, afo2)
    afu4 = max(qp1, afq2)
    afu5 = max(i4, afq6)
    afu6 = max(afq8, dj6)
    afu7 = min(afq9, adl4)
    afu8 = max(av5, afr0)
    afu9 = max(afr1, yo9)

    # Combine branches by max and min.
    # Used in later blocks: afv0, afv1, afv2, afv3, afv4, afv5, afv6, afv7, afv8, afv9.
    afv0 = max(afr2, afo6)
    afv1 = min(ex6, afr3)
    afv2 = max(mm0, afr4)
    afv3 = min(rd4, afr5)
    afv4 = max(cv5, afr6)
    afv5 = max(afr2, acf8)
    afv6 = min(afr7, nd0)
    afv7 = max(bo7, afr9)
    afv8 = max(wq6, afr2)
    afv9 = min(wg7, aft0)

    # Combine branches by max and min.
    # Used in later blocks: afw0, afw1, afw2, afw3, afw4, afw5, afw6, afw7, afw8, afw9.
    afw0 = min(xv6, aft1)
    afw1 = max(uh8, aft2)
    afw2 = max(aci2, aft3)
    afw3 = min(aft4, afh3)
    afw4 = min(aft5, afd9)
    afw5 = min(jk0, aft6)
    afw6 = max(aft0, jq1)
    afw7 = max(abk4, aft8)
    afw8 = min(aft9, adx5)
    afw9 = min(dh5, afr4)

    # Combine branches by max and min.
    # Used in later blocks: afx0, afx1, afx2, afx3, afx4, afx5, afx6, afx7, afx8, afx9.
    afx0 = min(afu1, afa8)
    afx1 = min(afu2, afa9)
    afx2 = min(afu4, aff5)
    afx3 = min(afu5, aek7)
    afx4 = min(afu6, adz2)
    afx5 = min(l7, afu6)
    afx6 = max(bg7, afu7)
    afx7 = min(zr4, afu8)
    afx8 = min(xn5, afu9)
    afx9 = min(np8, afv0)

    # Combine branches by max and min.
    # Used in later blocks: afy0, afy1, afy2, afy3, afy4, afy5, afy6, afy7, afy8, afy9.
    afy0 = min(oc4, afv2)
    afy1 = max(aef3, afv3)
    afy2 = max(yq2, afv4)
    afy3 = min(afv7, acy9)
    afy4 = min(afc5, afv8)
    afy5 = max(afv9, kx2)
    afy6 = min(ql1, afw0)
    afy7 = min(afw1, acq5)
    afy8 = min(abn0, afw2)
    afy9 = max(p7, afw4)

    # Combine branches by max and min.
    # Used in later blocks: afz0, afz1, afz2, afz3, afz4, afz5, afz6, afz7, afz8, afz9.
    afz0 = min(afw5, ado1)
    afz1 = min(aea0, afw6)
    afz2 = min(iq7, afv4)
    afz3 = min(afw7, afw8)
    afz4 = min(ap0, afw9)
    afz5 = max(abk4, afw9)
    afz6 = min(afv3, aaf5)
    afz7 = min(afv3, xq8)
    afz8 = max(pk3, afx2)
    afz9 = min(afu6, afq5)

    # Combine branches by max.
    # Used in later blocks: aga0, aga1, aga2, aga3, aga4, aga5, aga6, aga7, aga8, aga9.
    aga0 = max(nn2, afw5)
    aga1 = max(cq4, afx4)
    aga2 = max(aeq5, afx5)
    aga3 = max(afx5, qi2)
    aga4 = max(afx5, cb1)
    aga5 = max(mk2, afx6)
    aga6 = max(mt9, afx7)
    aga7 = max(afx8, na0)
    aga8 = max(afx9, aem5)
    aga9 = max(afy0, jl6)

    # Combine branches by max and min.
    # Used in later blocks: agb0, agb1, agb2, agb3, agb4, agb5, agb6, agb7, agb8, agb9.
    agb0 = min(fw7, afy1)
    agb1 = min(afy2, afv5)
    agb2 = max(by6, afy4)
    agb3 = min(afy5, aeb9)
    agb4 = max(av7, afy7)
    agb5 = max(be8, afy8)
    agb6 = max(ff1, afy4)
    agb7 = min(ha3, afx5)
    agb8 = max(afz0, adw2)
    agb9 = min(afz0, abf6)

    # Combine branches by max and min.
    # Used in later blocks: agc0, agc1, agc2, agc3, agc4, agc5, agc6, agc7, agc8, agc9.
    agc0 = max(tq3, afx7)
    agc1 = max(dj2, afz2)
    agc2 = max(afz3, oi9)
    agc3 = max(afy0, afu0)
    agc4 = max(g3, afz4)
    agc5 = max(afz0, aek2)
    agc6 = min(afz5, afi5)
    agc7 = min(afx6, afx1)
    agc8 = max(bg2, afz6)
    agc9 = max(bg2, afz7)

    # Combine branches by max and min.
    # Used in later blocks: agd0, agd1, agd2, agd3, agd4, agd5, agd6, agd7, agd8, agd9.
    agd0 = min(afz8, ady0)
    agd1 = min(afx8, afn7)
    agd2 = max(bl9, afz9)
    agd3 = min(aga0, ih0)
    agd4 = min(afx7, aaf9)
    agd5 = min(aga1, afj2)
    agd6 = max(aga2, tr9)
    agd7 = min(aga3, nw8)
    agd8 = min(uh2, aga5)
    agd9 = min(aga6, aeg3)

    # Combine branches by max and min.
    # Used in later blocks: age0, age1, age2, age3, age4, age5, age6, age7, age8, age9.
    age0 = min(aga7, aau0)
    age1 = max(jj5, aga5)
    age2 = min(vn5, aga8)
    age3 = max(zp0, aga6)
    age4 = min(aga6, fx9)
    age5 = min(e5, aga9)
    age6 = min(agb0, nc7)
    age7 = min(agb2, aau6)
    age8 = max(acp9, agb3)
    age9 = min(zt9, agb5)

    # Combine branches by max and min.
    # Used in later blocks: agf0, agf1, agf2, agf3, agf4, agf5, agf6, agf7, agf8, agf9.
    agf0 = max(aga6, adv7)
    agf1 = min(adn7, agb6)
    agf2 = max(zu8, agb7)
    agf3 = min(aga6, afn4)
    agf4 = max(fe7, agb3)
    agf5 = max(agb9, wl8)
    agf6 = min(agb8, xq1)
    agf7 = max(aga6, up8)
    agf8 = max(b0, agc0)
    agf9 = min(agc1, yt7)

    # Combine branches by max and min.
    # Used in later blocks: agg0, agg1, agg2, agg3, agg4, agg5, agg6, agg7, agg8, agg9.
    agg0 = min(agc0, vf1)
    agg1 = min(bl4, aga3)
    agg2 = min(agc2, abp8)
    agg3 = min(agc3, adh7)
    agg4 = max(agc0, zw1)
    agg5 = min(agc4, yk3)
    agg6 = min(agc5, xk6)
    agg7 = min(agc3, agc6)
    agg8 = min(agc8, zw9)
    agg9 = min(agc9, abq6)

    # Combine branches by max and min.
    # Used in later blocks: agh0, agh1, agh2, agh3, agh4, agh5, agh6, agh7, agh8, agh9.
    agh0 = min(l0, aga2)
    agh1 = min(abm9, aga1)
    agh2 = max(bg7, agd0)
    agh3 = max(qh8, agd1)
    agh4 = min(agd2, le0)
    agh5 = max(zx7, agb0)
    agh6 = min(el5, agd3)
    agh7 = min(bi3, agb0)
    agh8 = max(s8, agd4)
    agh9 = min(ca4, agc4)

    # Combine branches by max and min.
    # Used in later blocks: agi0, agi1, agi2, agi3, agi4, agi5, agi6, agi7, agi8, agi9.
    agi0 = min(agd5, dt0)
    agi1 = min(agd6, qg5)
    agi2 = min(agd7, afb8)
    agi3 = max(bd9, agd9)
    agi4 = max(ax8, age0)
    agi5 = min(va3, age1)
    agi6 = max(be8, age2)
    agi7 = min(age3, ade9)
    agi8 = max(age4, qm1)
    agi9 = min(age5, hy4)

    # Combine branches by max and min.
    # Used in later blocks: agj0, agj1, agj2, agj3, agj4, agj5, agj6, agj7, agj8, agj9.
    agj0 = max(e2, age6)
    agj1 = min(age7, zt5)
    agj2 = max(age8, jn7)
    agj3 = max(fy5, age7)
    agj4 = max(cz0, agf1)
    agj5 = min(xw3, agf2)
    agj6 = max(bd9, agf3)
    agj7 = min(agf4, afz1)
    agj8 = min(agd7, afe8)
    agj9 = min(ach5, agf5)

    # Combine branches by max and min.
    # Used in later blocks: agk0, agk1, agk2, agk3, agk4, agk5, agk6, agk7, agk8, agk9.
    agk0 = max(lk8, agf6)
    agk1 = min(age8, acj7)
    agk2 = min(agf7, xx4)
    agk3 = min(agf8, zm5)
    agk4 = min(wb2, agf9)
    agk5 = min(agg0, uq4)
    agk6 = max(agg1, rx1)
    agk7 = min(agg4, afa5)
    agk8 = max(yh8, agg5)
    agk9 = max(agg6, aff2)

    # Combine branches by max and min.
    # Used in later blocks: agl0, agl1, agl2, agl3, agl4, agl5, agl6, agl7, agl8, agl9.
    agl0 = min(age5, aaf4)
    agl1 = max(agg8, tm1)
    agl2 = max(i6, agg9)
    agl3 = max(agg1, adx9)
    agl4 = min(agh2, ady1)
    agl5 = max(iz8, agg0)
    agl6 = min(agh3, afq3)
    agl7 = min(aj6, agh5)
    agl8 = max(fd2, agh6)
    agl9 = max(ti2, agh7)

    # Combine branches by max and min.
    # Used in later blocks: agm0, agm1, agm2, agm3, agm4, agm5, agm6, agm7, agm8, agm9.
    agm0 = max(agh6, ady5)
    agm1 = max(g9, agh9)
    agm2 = max(mp7, agd5)
    agm3 = max(agi0, iy0)
    agm4 = min(qg0, agi1)
    agm5 = max(au0, agi2)
    agm6 = min(nz7, agi3)
    agm7 = min(vm5, agi4)
    agm8 = max(tt6, agi5)
    agm9 = min(agi6, acx8)

    # Combine branches by max and min.
    # Used in later blocks: agn0, agn1, agn2, agn3, agn4, agn5, agn6, agn7, agn8, agn9.
    agn0 = max(s8, agi7)
    agn1 = min(agi8, aex7)
    agn2 = min(agi9, ach1)
    agn3 = min(agj0, agb1)
    agn4 = max(vm9, agj1)
    agn5 = min(oc2, agj2)
    agn6 = min(agj3, ei5)
    agn7 = min(agj3, aec2)
    agn8 = min(abn7, agj4)
    agn9 = max(acy0, agj5)

    # Combine branches by max and min.
    # Used in later blocks: ago0, ago1, ago2, ago3, ago4, ago5, ago6, ago7, ago8, ago9.
    ago0 = min(agj6, abn7)
    ago1 = max(cq4, agj8)
    ago2 = min(agk0, aft7)
    ago3 = max(lg2, agk1)
    ago4 = max(agk2, adh4)
    ago5 = min(un8, agj2)
    ago6 = min(up8, agk3)
    ago7 = max(agk3, aca0)
    ago8 = max(qh5, agk4)
    ago9 = max(bg5, agk5)

    # Combine branches by max and min.
    # Used in later blocks: agp0, agp1, agp2, agp3, agp4, agp5, agp6, agp7, agp8, agp9.
    agp0 = min(agk6, aca1)
    agp1 = max(agi1, wm5)
    agp2 = max(i4, agk7)
    agp3 = max(bu5, agl0)
    agp4 = min(agl2, afl2)
    agp5 = min(agl3, acl4)
    agp6 = max(agi0, acb3)
    agp7 = max(fa4, agl4)
    agp8 = min(agl5, acb9)
    agp9 = max(e2, agl7)

    # Combine branches by max and min.
    # Used in later blocks: agq0, agq1, agq2, agq3, agq4, agq5, agq6, agq7, agq8, agq9.
    agq0 = min(em1, agl8)
    agq1 = min(agl9, adq3)
    agq2 = min(agm1, afl5)
    agq3 = min(agm2, abi9)
    agq4 = max(tj5, agi9)
    agq5 = min(agm3, yf7)
    agq6 = max(lp7, agm4)
    agq7 = max(mp5, agm5)
    agq8 = max(aat8, agm6)
    agq9 = max(ba1, agm7)

    # Combine branches by max and min.
    # Used in later blocks: agr0, agr1, agr2, agr3, agr4, agr5, agr6, agr7, agr8, agr9.
    agr0 = min(agn0, jk3)
    agr1 = max(agn1, afv1)
    agr2 = max(cc2, agn2)
    agr3 = min(agn3, wj2)
    agr4 = min(ed8, agn3)
    agr5 = min(agm9, tx5)
    agr6 = min(agn4, aeb8)
    agr7 = max(acp9, agn5)
    agr8 = max(y1, agn6)
    agr9 = min(ael2, agn7)

    # Combine branches by max and min.
    # Used in later blocks: agt0, agt1, agt2, agt3, agt4, agt5, agt6, agt7, agt8, agt9.
    agt0 = min(agm9, afd8)
    agt1 = max(t8, agn8)
    agt2 = min(agn9, uo9)
    agt3 = min(ey6, ago0)
    agt4 = min(ago1, agj9)
    agt5 = min(afw0, ago3)
    agt6 = max(ago4, ni1)
    agt7 = max(kp5, ago6)
    agt8 = min(tk7, ago7)
    agt9 = min(ago8, ack0)

    # Combine branches by max and min.
    # Used in later blocks: agu0, agu1, agu2, agu3, agu4, agu5, agu6, agu7, agu8, agu9.
    agu0 = min(agm5, vf0)
    agu1 = min(ago9, agp0)
    agu2 = min(ago4, aej8)
    agu3 = min(agp1, jr4)
    agu4 = min(aed6, agp2)
    agu5 = min(agm5, abq2)
    agu6 = min(agp3, agc7)
    agu7 = min(agl1, agp4)
    agu8 = max(nw9, agm4)
    agu9 = max(abv1, agn0)

    # Combine branches by max and min.
    # Used in later blocks: agv0, agv1, agv2, agv3, agv4, agv5, agv6, agv7, agv8, agv9.
    agv0 = max(pu9, agn3)
    agv1 = max(agq0, vh0)
    agv2 = min(ago0, nl0)
    agv3 = max(dg0, agq1)
    agv4 = max(ef9, agq3)
    agv5 = min(agq4, ze8)
    agv6 = min(k2, agq5)
    agv7 = min(agq6, afb6)
    agv8 = min(lt7, agq7)
    agv9 = min(agq8, nz9)

    # Combine branches by max and min.
    # Used in later blocks: agw0, agw1, agw2, agw3, agw4, agw5, agw6, agw7, agw8, agw9.
    agw0 = min(agq9, aeg5)
    agw1 = max(bl3, agr0)
    agw2 = min(agr1, aeb4)
    agw3 = max(bj7, agr3)
    agw4 = max(br6, agr4)
    agw5 = max(c1, agq5)
    agw6 = max(eh6, agr5)
    agw7 = min(agr7, afp2)
    agw8 = min(oc2, agr8)
    agw9 = max(aau9, agr9)

    # Combine branches by max and min.
    # Used in later blocks: agx0, agx1, agx2, agx3, agx4, agx5, agx6, agx7, agx8, agx9.
    agx0 = max(bg1, agt0)
    agx1 = min(agt1, afh8)
    agx2 = max(ah8, agt2)
    agx3 = max(bh0, agt3)
    agx4 = max(e2, agt4)
    agx5 = min(f1, agt6)
    agx6 = min(agt7, agt8)
    agx7 = max(p3, agu1)
    agx8 = min(agu3, aev4)
    agx9 = min(agr8, xy1)

    # Combine branches by max and min.
    # Used in later blocks: agy0, agy1, agy2, agy3, agy4, agy5, agy6, agy7, agy8, agy9.
    agy0 = min(aan2, agu8)
    agy1 = max(br4, agt3)
    agy2 = min(agu9, afq4)
    agy3 = min(agv0, aee7)
    agy4 = min(tp0, agv1)
    agy5 = min(wn8, agv2)
    agy6 = min(pi1, agv3)
    agy7 = max(wb5, agu3)
    agy8 = min(agv2, afq7)
    agy9 = max(agu3, mi5)

    # Combine branches by max and min.
    # Used in later blocks: agz0, agz1, agz2, agz3, agz4, agz5, agz6, agz7, agz8, agz9.
    agz0 = min(agq8, aag1)
    agz1 = min(agq8, afl6)
    agz2 = min(aag4, agv4)
    agz3 = max(j5, agv5)
    agz4 = min(gr4, agv6)
    agz5 = min(agv7, zy9)
    agz6 = max(au3, agv8)
    agz7 = max(bg2, agv9)
    agz8 = max(ij1, agv6)
    agz9 = min(agw1, ul1)

    # Combine branches by max and min.
    # Used in later blocks: aha0, aha1, aha2, aha3, aha4, aha5, aha6, aha7, aha8, aha9.
    aha0 = min(yb7, agw2)
    aha1 = min(agv9, rt5)
    aha2 = min(agw3, zj7)
    aha3 = min(agw4, nc9)
    aha4 = min(agw5, afv6)
    aha5 = max(eq3, agw6)
    aha6 = max(av7, agw7)
    aha7 = max(dt3, agv6)
    aha8 = max(a5, agw8)
    aha9 = min(adg0, agw9)

    # Combine branches by max and min.
    # Used in later blocks: ahb0, ahb1, ahb2, ahb3, ahb4, ahb5, ahb6, ahb7, ahb8, ahb9.
    ahb0 = min(agx0, aei7)
    ahb1 = min(afy9, agx1)
    ahb2 = max(agw8, afh9)
    ahb3 = min(fq0, agx3)
    ahb4 = min(agx4, ago2)
    ahb5 = max(agx5, ago5)
    ahb6 = max(uq3, agw6)
    ahb7 = min(agx7, agu2)
    ahb8 = max(k4, agx8)
    ahb9 = min(ev6, agw1)

    # Combine branches by max and min.
    # Used in later blocks: ahc0, ahc1, ahc2, ahc3, ahc4, ahc5, ahc6, ahc7, ahc8, ahc9.
    ahc0 = min(agv8, ack6)
    ahc1 = max(bx5, agx9)
    ahc2 = max(a1, agw4)
    ahc3 = max(qa9, agy0)
    ahc4 = max(agv7, gn5)
    ahc5 = min(agy1, aff6)
    ahc6 = max(ac4, agy4)
    ahc7 = max(yd8, agy5)
    ahc8 = min(agy7, ady6)
    ahc9 = max(eg2, agy8)

    # Combine branches by max and min.
    # Used in later blocks: ahd0, ahd1, ahd2, ahd3, ahd4, ahd5, ahd6, ahd7, ahd8, ahd9.
    ahd0 = min(agy9, adq6)
    ahd1 = min(agw2, agh8)
    ahd2 = min(agw1, pi5)
    ahd3 = max(bw9, agz1)
    ahd4 = max(qb7, agz2)
    ahd5 = min(at5, agz3)
    ahd6 = max(mj9, agz4)
    ahd7 = max(fa3, agz5)
    ahd8 = min(agz7, yy7)
    ahd9 = max(cv2, agz7)

    # Combine branches by max and min.
    # Used in later blocks: ahe0, ahe1, ahe2, ahe3, ahe4, ahe5, ahe6, ahe7, ahe8, ahe9.
    ahe0 = min(agz8, tv7)
    ahe1 = max(fv4, agz9)
    ahe2 = max(aha0, agr2)
    ahe3 = max(bh3, aha1)
    ahe4 = max(be4, aha2)
    ahe5 = min(aha3, rd7)
    ahe6 = min(wp2, aha5)
    ahe7 = min(aha6, th9)
    ahe8 = min(ia7, aha7)
    ahe9 = max(aj3, aha9)

    # Combine branches by max and min.
    # Used in later blocks: ahf0, ahf1, ahf2, ahf3, ahf4, ahf5, ahf6, ahf7, ahf8, ahf9.
    ahf0 = max(agb8, ahb2)
    ahf1 = max(g8, ahb3)
    ahf2 = min(fv4, ahb6)
    ahf3 = min(ahb8, afa3)
    ahf4 = max(aak8, ahb9)
    ahf5 = max(agu5, ahc0)
    ahf6 = min(ahc1, wm9)
    ahf7 = min(ahc2, mh5)
    ahf8 = min(ahc4, agp5)
    ahf9 = max(pr3, ahc5)

    # Combine branches by max and min.
    # Used in later blocks: ahg0, ahg1, ahg2, ahg3, ahg4, ahg5, ahg6, ahg7, ahg8, ahg9.
    ahg0 = min(re6, aha3)
    ahg1 = min(ahc6, wn7)
    ahg2 = min(adb8, ahc7)
    ahg3 = max(ahc8, go8)
    ahg4 = min(ahc9, aek8)
    ahg5 = max(cj6, ahd1)
    ahg6 = max(br7, ahd2)
    ahg7 = min(ahd4, aew6)
    ahg8 = max(ci7, ahd5)
    ahg9 = min(ahd6, dt4)

    # Combine branches by max and min.
    # Used in later blocks: ahh0, ahh1, ahh2, ahh3, ahh4, ahh5, ahh6, ahh7, ahh8, ahh9.
    ahh0 = min(ahd7, zg8)
    ahh1 = min(ahd8, abd0)
    ahh2 = min(ahd9, abd1)
    ahh3 = min(hl2, ahe1)
    ahh4 = min(ahe2, ach2)
    ahh5 = min(jg1, ahe3)
    ahh6 = min(ahe4, rt7)
    ahh7 = max(dg0, ahe5)
    ahh8 = min(ahd6, ht5)
    ahh9 = min(afm2, ahe6)

    # Combine branches by max and min.
    # Used in later blocks: ahi0, ahi1, ahi2, ahi3, ahi4, ahi5, ahi6, ahi7, ahi8, ahi9.
    ahi0 = max(ahe8, xw1)
    ahi1 = min(ahe9, afh1)
    ahi2 = min(ahe8, aal0)
    ahi3 = min(ahf0, aaw5)
    ahi4 = min(ahf1, aan1)
    ahi5 = max(ahf2, wm3)
    ahi6 = max(s3, ahf3)
    ahi7 = min(em6, ahf4)
    ahi8 = max(gg7, ahf6)
    ahi9 = min(ahd8, acl1)

    # Combine branches by max and min.
    # Used in later blocks: ahj0, ahj1, ahj2, ahj3, ahj4, ahj5, ahj6, ahj7, ahj8, ahj9.
    ahj0 = max(agh0, ahf7)
    ahj1 = min(ahc3, ahf8)
    ahj2 = min(adq1, ahf9)
    ahj3 = max(cu4, ahg0)
    ahj4 = min(ahg3, ahg4)
    ahj5 = min(ahg5, uc7)
    ahj6 = min(ahe1, acd1)
    ahj7 = min(ahf4, pi6)
    ahj8 = min(ahd3, ahg7)
    ahj9 = max(ay2, ahg9)

    # Combine branches by max and min.
    # Used in later blocks: ahk0, ahk1, ahk2, ahk3, ahk4, ahk5, ahk6, ahk7, ahk8, ahk9.
    ahk0 = max(aj3, ahh0)
    ahk1 = min(ahh1, acx5)
    ahk2 = max(ui3, ahh2)
    ahk3 = max(dq3, ahh3)
    ahk4 = max(ag7, ahh5)
    ahk5 = max(ahh6, yb9)
    ahk6 = min(ahh7, ru0)
    ahk7 = max(cf5, ahh8)
    ahk8 = max(qe5, ahh9)
    ahk9 = min(ahi0, ru8)

    # Combine branches by max and min.
    # Used in later blocks: ahl0, ahl1, ahl2, ahl3, ahl4, ahl5, ahl6, ahl7, ahl8, ahl9.
    ahl0 = max(pu9, ahi2)
    ahl1 = max(vq4, ahi3)
    ahl2 = max(qv4, ahi4)
    ahl3 = min(ahh1, afe9)
    ahl4 = min(ahi0, agt9)
    ahl5 = min(ahh5, adx3)
    ahl6 = min(ahi5, afa2)
    ahl7 = min(ahi6, aep1)
    ahl8 = min(f5, ahi7)
    ahl9 = min(ahi8, afx0)

    # Combine branches by max and min.
    # Used in later blocks: ahm0, ahm1, ahm2, ahm3, ahm4, ahm5, ahm6, ahm7, ahm8, ahm9.
    ahm0 = max(ahi9, qr6)
    ahm1 = max(tf8, ahh6)
    ahm2 = min(ahj0, wd9)
    ahm3 = max(ahj2, eo1)
    ahm4 = max(dw4, ahi4)
    ahm5 = min(ahg6, ahj6)
    ahm6 = min(ahi7, ih9)
    ahm7 = max(dx6, ahj7)
    ahm8 = max(d7, ahj8)
    ahm9 = min(ahh6, xf4)

    # Combine branches by max and min.
    # Used in later blocks: ahn0, ahn1, ahn2, ahn3, ahn4, ahn5, ahn6, ahn7, ahn8, ahn9.
    ahn0 = min(ahj9, ug5)
    ahn1 = min(zo8, ahk0)
    ahn2 = min(ft5, ahj9)
    ahn3 = min(ahj9, ov2)
    ahn4 = min(ahj9, aeg1)
    ahn5 = max(jh5, ahk1)
    ahn6 = min(ahk2, xo1)
    ahn7 = min(ahk3, aem6)
    ahn8 = min(yx3, ahk4)
    ahn9 = min(aah4, ahk5)

    # Combine branches by max and min.
    # Used in later blocks: aho0, aho1, aho2, aho3, aho4, aho5, aho6, aho7, aho8, aho9.
    aho0 = max(f1, ahk6)
    aho1 = min(ahk7, aha4)
    aho2 = min(ahk8, afg7)
    aho3 = max(ha3, ahk2)
    aho4 = max(j7, ahk9)
    aho5 = min(adg1, ahl0)
    aho6 = min(ahl1, abe9)
    aho7 = min(ahl2, me4)
    aho8 = max(ahk2, wc3)
    aho9 = min(za3, ahk2)

    # Combine branches by max and min.
    # Used in later blocks: ahp0, ahp1, ahp2, ahp3, ahp4, ahp5, ahp6, ahp7, ahp8, ahp9.
    ahp0 = max(bd9, ahl8)
    ahp1 = min(ahl2, xq7)
    ahp2 = max(gw7, ahl9)
    ahp3 = min(ahm0, aee5)
    ahp4 = min(ahk5, afu3)
    ahp5 = min(ahm1, vg2)
    ahp6 = min(at7, ahm3)
    ahp7 = min(ahm4, acl8)
    ahp8 = max(cv6, ahm5)
    ahp9 = max(ahm6, acd2)

    # Combine branches by max and min.
    # Used in later blocks: ahq0, ahq1, ahq2, ahq3, ahq4, ahq5, ahq6, ahq7, ahq8, ahq9.
    ahq0 = min(ahm7, xf2)
    ahq1 = min(ahm8, ahg8)
    ahq2 = max(gy7, ahm9)
    ahq3 = max(et6, ahn0)
    ahq4 = max(ab5, ahn1)
    ahq5 = min(ahn2, r8)
    ahq6 = max(ahn3, zq2)
    ahq7 = max(ahn3, adz8)
    ahq8 = max(ahn4, ade1)
    ahq9 = min(ox9, ahn5)

    # Combine branches by max and min.
    # Used in later blocks: ahr0, ahr1, ahr2, ahr3, ahr4, ahr5, ahr6, ahr7, ahr8, ahr9.
    ahr0 = max(jh5, ahn6)
    ahr1 = max(br8, ahn7)
    ahr2 = min(ahn8, acy5)
    ahr3 = max(bk9, ahn9)
    ahr4 = min(pv2, aho0)
    ahr5 = max(ef9, aho1)
    ahr6 = max(be9, aho2)
    ahr7 = min(aho3, yi7)
    ahr8 = min(aho4, zt6)
    ahr9 = max(ahn3, rf3)

    # Combine branches by max and min.
    # Used in later blocks: aht0, aht1, aht2, aht3, aht4, aht5, aht6, aht7, aht8, aht9.
    aht0 = min(aac1, aho4)
    aht1 = max(ahn2, aac2)
    aht2 = max(ff7, aho5)
    aht3 = min(ahn0, vb7)
    aht4 = min(agx2, aho6)
    aht5 = max(aho7, ch9)
    aht6 = min(aho8, zv5)
    aht7 = max(be7, aho9)
    aht8 = min(ahn2, aed9)
    aht9 = max(ahn0, adp1)

    # Combine branches by max and min.
    # Used in later blocks: ahu0, ahu1, ahu2, ahu3, ahu4, ahu5, ahu6, ahu7, ahu8, ahu9.
    ahu0 = max(ahn2, wm4)
    ahu1 = min(ahp0, lb5)
    ahu2 = min(ahn2, gi5)
    ahu3 = min(ahn0, agf9)
    ahu4 = max(wy3, ahp1)
    ahu5 = max(ie8, ahp3)
    ahu6 = max(cg8, ahn8)
    ahu7 = max(fu8, ahp5)
    ahu8 = min(ahn8, adi4)
    ahu9 = max(ba3, ahp6)

    # Combine branches by max and min.
    # Used in later blocks: ahv0, ahv1, ahv2, ahv3, ahv4, ahv5, ahv6, ahv7, ahv8, ahv9.
    ahv0 = max(s7, ahp7)
    ahv1 = min(ahp8, aef1)
    ahv2 = min(ahp9, ahq0)
    ahv3 = min(uq3, ahq2)
    ahv4 = min(ahq3, iy3)
    ahv5 = min(ahq4, afo2)
    ahv6 = min(ahq5, adk0)
    ahv7 = max(m2, ahq6)
    ahv8 = min(ahq7, zq4)
    ahv9 = min(ahq8, aex2)

    # Combine branches by max and min.
    # Used in later blocks: ahw0, ahw1, ahw2, ahw3, ahw4, ahw5, ahw6, ahw7, ahw8, ahw9.
    ahw0 = max(hu4, ahq9)
    ahw1 = min(m2, ahr0)
    ahw2 = min(ahq5, abw5)
    ahw3 = min(ahr1, aaj9)
    ahw4 = max(ahr2, xb1)
    ahw5 = min(ahr3, aeb5)
    ahw6 = max(ahr4, wa2)
    ahw7 = min(ahr5, xb2)
    ahw8 = max(ach4, ahr7)
    ahw9 = min(ahq3, vc3)

    # Combine branches by max and min.
    # Used in later blocks: ahx0, ahx1, ahx2, ahx3, ahx4, ahx5, ahx6, ahx7, ahx8, ahx9.
    ahx0 = max(y1, ahr8)
    ahx1 = max(ax8, ahq3)
    ahx2 = min(aht1, abd9)
    ahx3 = min(ahq7, za9)
    ahx4 = min(aht2, aen6)
    ahx5 = max(ba6, ahq3)
    ahx6 = min(vw3, ahr0)
    ahx7 = max(aht3, yj2)
    ahx8 = min(ahq4, aht4)
    ahx9 = min(aht5, acr6)

    # Combine branches by max and min.
    # Used in later blocks: ahy0, ahy1, ahy2, ahy3, ahy4, ahy5, ahy6, ahy7, ahy8, ahy9.
    ahy0 = max(lk8, ahq6)
    ahy1 = min(ahr0, rg3)
    ahy2 = max(aht6, ci4)
    ahy3 = max(ahq8, tk2)
    ahy4 = min(aht7, acr8)
    ahy5 = max(nh8, aht8)
    ahy6 = min(aht9, ahl4)
    ahy7 = min(zd0, ahu0)
    ahy8 = max(d4, ahu1)
    ahy9 = max(ahu2, tl6)

    # Combine branches by max and min.
    # Used in later blocks: ahz0, ahz1, ahz2, ahz3, ahz4, ahz5, ahz6, ahz7, ahz8, ahz9.
    ahz0 = max(ed3, ahu3)
    ahz1 = min(ahu4, ww2)
    ahz2 = min(ahu5, adb2)
    ahz3 = min(ix6, ahu6)
    ahz4 = min(agc3, ahu7)
    ahz5 = max(gp5, ahu8)
    ahz6 = min(ahv0, ahg2)
    ahz7 = max(pn8, ahv2)
    ahz8 = max(ba1, ahv4)
    ahz9 = max(bi3, ahv5)

    # Combine branches by max and min.
    # Used in later blocks: aia0, aia1, aia2, aia3, aia4, aia5, aia6, aia7, aia8, aia9.
    aia0 = min(ahv6, ya1)
    aia1 = max(ahv8, qz7)
    aia2 = max(ba4, ahv9)
    aia3 = min(ahw0, agq9)
    aia4 = max(ahw1, abd2)
    aia5 = max(ahe0, ahw2)
    aia6 = max(ahv6, yh6)
    aia7 = max(c1, ahw3)
    aia8 = max(cf2, ahw5)
    aia9 = max(ao9, ahw7)

    # Combine branches by max and min.
    # Used in later blocks: aib0, aib1, aib2, aib3, aib4, aib5, aib6, aib7, aib8, aib9.
    aib0 = min(ahw8, afy3)
    aib1 = max(mm0, ahw9)
    aib2 = max(qc3, ahx0)
    aib3 = min(qh6, ahw9)
    aib4 = min(ahx1, abx9)
    aib5 = max(oe6, ahx2)
    aib6 = max(ir3, ahx3)
    aib7 = max(bo7, ahx4)
    aib8 = min(ahx0, afw3)
    aib9 = max(cv1, ahv8)

    # Combine branches by max and min.
    # Used in later blocks: aic0, aic1, aic2, aic3, aic4, aic5, aic6, aic7, aic8, aic9.
    aic0 = min(acw9, ahx5)
    aic1 = max(ba1, ahx6)
    aic2 = min(aaa4, ahx7)
    aic3 = min(ahy0, abz1)
    aic4 = max(bg2, ahy1)
    aic5 = min(ahy2, afq0)
    aic6 = min(abf7, ahy3)
    aic7 = max(acv2, ahy4)
    aic8 = max(ahy7, aan9)
    aic9 = max(adt5, ahy8)

    # Combine branches by max and min.
    # Used in later blocks: aid0, aid1, aid2, aid3, aid4, aid5, aid6, aid7, aid8, aid9.
    aid0 = min(ahy9, abh1)
    aid1 = min(ahz0, aep5)
    aid2 = max(ahy9, ph3)
    aid3 = max(ahz3, ze0)
    aid4 = min(ahz5, ahm2)
    aid5 = min(ahw9, agp6)
    aid6 = max(ba5, ahz6)
    aid7 = min(ahy8, ahd0)
    aid8 = min(ahz7, ady9)
    aid9 = min(bd5, ahz9)

    # Combine branches by max and min.
    # Used in later blocks: aie0, aie1, aie2, aie3, aie4, aie5, aie6, aie7, aie8, aie9.
    aie0 = min(uh5, aia0)
    aie1 = min(iv2, aia1)
    aie2 = min(aia3, oy8)
    aie3 = min(ade4, aia4)
    aie4 = min(aia5, aab1)
    aie5 = min(aia6, aaj7)
    aie6 = max(aia0, ed3)
    aie7 = min(aia7, aeh2)
    aie8 = min(aia8, ahw6)
    aie9 = max(adu4, aib0)

    # Combine branches by max and min.
    # Used in later blocks: aif0, aif1, aif2, aif3, aif4, aif5, aif6, aif7, aif8, aif9.
    aif0 = min(yc1, aib1)
    aif1 = min(adk8, aib2)
    aif2 = max(aib3, aht0)
    aif3 = max(ad2, aib4)
    aif4 = min(aib5, pw2)
    aif5 = min(aib6, zb0)
    aif6 = max(a5, aib8)
    aif7 = min(aia1, aet6)
    aif8 = min(aib9, afk4)
    aif9 = max(t4, aic0)

    # Combine branches by max and min.
    # Used in later blocks: aig0, aig1, aig2, aig3, aig4, aig5, aig6, aig7, aig8, aig9.
    aig0 = min(aic1, ahb0)
    aig1 = min(aia1, zk9)
    aig2 = max(aic2, rg0)
    aig3 = max(aic3, ua0)
    aig4 = min(aic4, aeu5)
    aig5 = max(bl1, aic5)
    aig6 = max(aic6, zv7)
    aig7 = min(aic7, agt5)
    aig8 = min(aib4, ahy5)
    aig9 = max(afy4, aic0)

    # Combine branches by max and min.
    # Used in later blocks: aih0, aih1, aih2, aih3, aih4, aih5, aih6, aih7, aih8, aih9.
    aih0 = min(aic8, tl2)
    aih1 = min(aic9, afa4)
    aih2 = min(aid0, mg1)
    aih3 = min(e5, aia6)
    aih4 = max(b5, aid1)
    aih5 = max(f1, aid0)
    aih6 = max(aic6, cj3)
    aih7 = max(aic2, yk8)
    aih8 = min(aid2, xy3)
    aih9 = max(ahp4, aid3)

    # Combine branches by max and min.
    # Used in later blocks: aii0, aii1, aii2, aii3, aii4, aii5, aii6, aii7, aii8, aii9.
    aii0 = max(aat5, aid3)
    aii1 = max(cw3, aid4)
    aii2 = max(ahi0, aid5)
    aii3 = min(rw1, aic1)
    aii4 = min(aid2, agy3)
    aii5 = min(aid6, agy6)
    aii6 = max(cd2, aid7)
    aii7 = max(cl0, aid8)
    aii8 = max(aid9, ou8)
    aii9 = max(bw9, aie0)

    # Combine branches by max and min.
    # Used in later blocks: aij0, aij1, aij2, aij3, aij4, aij5, aij6, aij7, aij8, aij9.
    aij0 = max(kf5, aie1)
    aij1 = max(ec1, aie2)
    aij2 = max(ba4, aie3)
    aij3 = max(bd2, aie5)
    aij4 = min(yh8, aie6)
    aij5 = min(aie7, ce3)
    aij6 = min(ahw4, aie8)
    aij7 = max(cd3, aie7)
    aij8 = min(aif0, agr6)
    aij9 = max(bl9, aif1)

    # Combine branches by max and min.
    # Used in later blocks: aik0, aik1, aik2, aik3, aik4, aik5, aik6, aik7, aik8, aik9.
    aik0 = min(add3, aif2)
    aik1 = min(aif3, agb4)
    aik2 = max(fh4, aif4)
    aik3 = min(aif0, aif5)
    aik4 = min(aif6, afh4)
    aik5 = max(afd3, aif7)
    aik6 = min(hm3, aif9)
    aik7 = max(aig1, jp1)
    aik8 = min(vy1, aig2)
    aik9 = max(aig1, el3)

    # Combine branches by max and min.
    # Used in later blocks: ail0, ail1, ail2, ail3, ail4, ail5, ail6, ail7, ail8, ail9.
    ail0 = min(qj5, aig3)
    ail1 = min(aig5, ahb4)
    ail2 = min(aig6, ahl3)
    ail3 = max(be9, aig7)
    ail4 = max(bl9, aig8)
    ail5 = max(aif9, kx7)
    ail6 = min(aig9, aee0)
    ail7 = max(bf7, aih0)
    ail8 = max(d4, aih1)
    ail9 = min(aih2, aae7)

    # Combine branches by max and min.
    # Used in later blocks: aim0, aim1, aim2, aim3, aim4, aim5, aim6, aim7, aim8, aim9.
    aim0 = max(cj1, aig6)
    aim1 = max(aih3, agk9)
    aim2 = min(ah8, aih4)
    aim3 = max(aih2, ri0)
    aim4 = min(aih6, aev9)
    aim5 = max(aih8, nk1)
    aim6 = min(ahu6, aih9)
    aim7 = min(aii0, adb3)
    aim8 = min(acl3, aii1)
    aim9 = min(aii2, agh1)

    # Combine branches by max and min.
    # Used in later blocks: ain0, ain1, ain2, ain3, ain4, ain5, ain6, ain7, ain8, ain9.
    ain0 = min(ba7, aii3)
    ain1 = min(aii3, aaz4)
    ain2 = min(aie2, le1)
    ain3 = max(be7, aii4)
    ain4 = max(aid3, aii5)
    ain5 = min(aii6, ahj5)
    ain6 = min(aig6, aap8)
    ain7 = min(aig6, ih8)
    ain8 = min(aii7, ahq1)
    ain9 = min(aii8, ou9)

    # Combine branches by max and min.
    # Used in later blocks: aio0, aio1, aio2, aio3, aio4, aio5, aio6, aio7, aio8, aio9.
    aio0 = min(aii9, adz7)
    aio1 = min(aij0, ui1)
    aio2 = min(aij1, vm7)
    aio3 = min(aij2, agw0)
    aio4 = min(aij3, aij4)
    aio5 = max(aij5, pa6)
    aio6 = min(aia9, aij7)
    aio7 = min(aie9, aij8)
    aio8 = min(aij9, pw0)
    aio9 = max(aik0, afp4)

    # Combine branches by max and min.
    # Used in later blocks: aip0, aip1, aip2, aip3, aip4, aip5, aip6, aip7, aip8, aip9.
    aip0 = max(ai4, aik1)
    aip1 = min(aik2, aav1)
    aip2 = min(ir4, aik5)
    aip3 = min(aik6, ej9)
    aip4 = min(aik7, agf0)
    aip5 = min(f1, aik8)
    aip6 = min(yr9, aik9)
    aip7 = max(j3, ail2)
    aip8 = min(ail3, jq8)
    aip9 = min(aej6, ail4)

    # Combine branches by max and min.
    # Used in later blocks: aiq0, aiq1, aiq2, aiq3, aiq4, aiq5, aiq6, aiq7, aiq8, aiq9.
    aiq0 = min(ail5, zm3)
    aiq1 = max(cv9, aik8)
    aiq2 = max(bk9, ail6)
    aiq3 = min(ail5, ahl5)
    aiq4 = min(ail7, ahl7)
    aiq5 = min(ail8, agg2)
    aiq6 = min(agk8, aim0)
    aiq7 = max(aim2, ahf5)
    aiq8 = min(aim1, en1)
    aiq9 = min(aim3, agg7)

    # Combine branches by max and min.
    # Used in later blocks: air0, air1, air2, air3, air4, air5, air6, air7, air8, air9.
    air0 = min(ail6, aet7)
    air1 = min(aih5, aim4)
    air2 = min(afg1, aim5)
    air3 = min(jw0, aik6)
    air4 = max(oa8, aim7)
    air5 = max(aw8, aim8)
    air6 = max(cl3, aim9)
    air7 = max(tu0, ain0)
    air8 = max(agf2, ain1)
    air9 = min(ain3, agp9)

    # Combine branches by max and min.
    # Used in later blocks: ait0, ait1, ait2, ait3, ait4, ait5, ait6, ait7, ait8, ait9.
    ait0 = max(ain6, mi7)
    ait1 = max(cj3, ain7)
    ait2 = min(af6, ain9)
    ait3 = max(fi4, aio1)
    ait4 = min(aio1, afg2)
    ait5 = max(fd9, aio2)
    ait6 = min(aio5, zr9)
    ait7 = max(ah7, aio7)
    ait8 = max(dx1, aio8)
    ait9 = min(ahr9, aio9)

    # Combine branches by max and min.
    # Used in later blocks: aiu0, aiu1, aiu2, aiu3, aiu4, aiu5, aiu6, aiu7, aiu8, aiu9.
    aiu0 = min(aip0, acq6)
    aiu1 = max(lt2, aip1)
    aiu2 = min(ain9, yp1)
    aiu3 = max(bw9, aip2)
    aiu4 = min(aip3, ng0)
    aiu5 = max(i1, aip4)
    aiu6 = max(aip5, wu9)
    aiu7 = max(aip0, aed2)
    aiu8 = max(bv1, aip5)
    aiu9 = max(fe0, aip6)

    # Combine branches by max and min.
    # Used in later blocks: aiv0, aiv1, aiv2, aiv3, aiv4, aiv5, aiv6, aiv7, aiv8, aiv9.
    aiv0 = max(bg1, aip1)
    aiv1 = min(aip7, aej5)
    aiv2 = max(ace3, aiq0)
    aiv3 = min(aiq1, aiq2)
    aiv4 = max(s3, aiq3)
    aiv5 = max(cv6, aiq5)
    aiv6 = min(aiq6, aim1)
    aiv7 = min(aiq7, zw4)
    aiv8 = max(bb6, aiq8)
    aiv9 = max(ia9, aiq9)

    # Combine branches by max and min.
    # Used in later blocks: aiw0, aiw1, aiw2, aiw3, aiw4, aiw5, aiw6, aiw7, aiw8, aiw9.
    aiw0 = max(xe3, air0)
    aiw1 = max(mg9, air2)
    aiw2 = min(air3, ack2)
    aiw3 = max(qk4, air3)
    aiw4 = min(air5, if9)
    aiw5 = min(air6, agp7)
    aiw6 = min(air7, adq2)
    aiw7 = min(air8, yl0)
    aiw8 = max(air9, ahj3)
    aiw9 = min(ait0, agq2)

    # Combine branches by max and min.
    # Used in later blocks: aix0, aix1, aix2, aix3, aix4, aix5, aix6, aix7, aix8, aix9.
    aix0 = min(ait1, ain8)
    aix1 = max(av9, ait2)
    aix2 = min(ait3, ya3)
    aix3 = max(pk1, ait4)
    aix4 = min(ait5, aio3)
    aix5 = max(kb2, ait2)
    aix6 = max(aq1, ait6)
    aix7 = min(ait7, ahe7)
    aix8 = min(ait8, aha8)
    aix9 = max(ah7, ait9)

    # Combine branches by max and min.
    # Used in later blocks: aiy0, aiy1, aiy2, aiy3, aiy4, aiy5, aiy6, aiy7, aiy8, aiy9.
    aiy0 = min(aiu1, aik3)
    aiy1 = max(bf5, aiu2)
    aiy2 = min(aiu3, afk3)
    aiy3 = min(ait3, aif8)
    aiy4 = max(dp4, aiu4)
    aiy5 = min(aiu5, ahb1)
    aiy6 = min(xn9, aiu6)
    aiy7 = min(aiu6, og7)
    aiy8 = min(aiu7, rw0)
    aiy9 = min(aeo2, aiu8)

    # Combine branches by max and min.
    # Used in later blocks: aiz0, aiz1, aiz2, aiz3, aiz4, aiz5, aiz6, aiz7, aiz8, aiz9.
    aiz0 = min(aiu9, afp9)
    aiz1 = min(aiv0, afe7)
    aiz2 = max(bg2, aiv1)
    aiz3 = min(pn6, aiv2)
    aiz4 = min(ait5, yt6)
    aiz5 = min(aiv3, adx2)
    aiz6 = min(aiv4, agu0)
    aiz7 = max(yj9, aiv5)
    aiz8 = max(ba0, aiv6)
    aiz9 = max(il8, aiv8)

    # Combine branches by max and min.
    # Used in later blocks: aja0, aja1, aja2, aja3, aja4, aja5, aja6, aja7, aja8, aja9.
    aja0 = min(aiw0, air1)
    aja1 = min(aiw1, j4)
    aja2 = max(bw9, aiv3)
    aja3 = max(ic0, aiw2)
    aja4 = min(aiw3, ze1)
    aja5 = min(air4, aiw4)
    aja6 = max(bb2, aiw6)
    aja7 = min(aiv8, acc1)
    aja8 = min(aiv4, ain2)
    aja9 = min(aiw8, ahg1)

    # Combine branches by max and min.
    # Used in later blocks: ajb0, ajb1, ajb2, ajb3, ajb4, ajb5, ajb6, ajb7, ajb8, ajb9.
    ajb0 = max(aiv8, tn3)
    ajb1 = max(aiv2, ur6)
    ajb2 = max(ia9, aiw9)
    ajb3 = min(aiv5, aeq0)
    ajb4 = min(abu0, aix1)
    ajb5 = max(ik6, aix2)
    ajb6 = min(aix3, abl3)
    ajb7 = min(aix2, acg1)
    ajb8 = max(aix4, aeg6)
    ajb9 = max(il9, aix2)

    # Combine branches by max and min.
    # Used in later blocks: ajc0, ajc1, ajc2, ajc3, ajc4, ajc5, ajc6, ajc7, ajc8, ajc9.
    ajc0 = min(aix5, adl7)
    ajc1 = min(aix6, ahh4)
    ajc2 = max(c7, aix7)
    ajc3 = min(aix9, acq4)
    ajc4 = max(b9, aiy0)
    ajc5 = min(aiy1, age9)
    ajc6 = max(bk9, aiy2)
    ajc7 = max(qn9, aiy3)
    ajc8 = min(aiy4, aei6)
    ajc9 = max(ai1, aiy6)

    # Combine branches by max and min.
    # Used in later blocks: ajd0, ajd1, ajd2, ajd3, ajd4, ajd5, ajd6, ajd7, ajd8, ajd9.
    ajd0 = max(vq3, aiy7)
    ajd1 = max(aa9, aiy9)
    ajd2 = max(d5, aiz0)
    ajd3 = min(aiz2, aip8)
    ajd4 = max(jy1, aiz3)
    ajd5 = max(bf8, aiz4)
    ajd6 = max(aiz5, xk2)
    ajd7 = min(aiz7, aca3)
    ajd8 = min(aiz8, aiv7)
    ajd9 = min(aiq6, aiz9)

    # Combine branches by max and min.
    # Used in later blocks: aje0, aje1, aje2, aje3, aje4, aje5, aje6, aje7, aje8, aje9.
    aje0 = min(aiv9, aja0)
    aje1 = max(aja1, gn2)
    aje2 = min(aiy9, xl1)
    aje3 = min(zn1, aja3)
    aje4 = max(be1, aja4)
    aje5 = min(b4, aja6)
    aje6 = max(aix4, acc0)
    aje7 = max(aja8, ig9)
    aje8 = max(dg0, aja9)
    aje9 = min(ajb0, acc6)

    # Combine branches by max and min.
    # Used in later blocks: ajf0, ajf1, ajf2, ajf3, ajf4, ajf5, ajf6, ajf7, ajf8, ajf9.
    ajf0 = min(agd3, ajb1)
    ajf1 = min(ajb0, agz0)
    ajf2 = min(ajb2, aff8)
    ajf3 = max(fk4, ajb3)
    ajf4 = max(mp6, ajb4)
    ajf5 = min(ahv7, ajb5)
    ajf6 = max(pq4, ajb6)
    ajf7 = max(fx0, ajb5)
    ajf8 = max(ajb4, jd9)
    ajf9 = max(m2, ajb7)

    # Combine branches by max and min.
    # Used in later blocks: ajg0, ajg1, ajg2, ajg3, ajg4, ajg5, ajg6, ajg7, ajg8, ajg9.
    ajg0 = min(ajb8, xa5)
    ajg1 = min(ajb9, acg3)
    ajg2 = max(aj3, ajc0)
    ajg3 = max(cd1, ajc1)
    ajg4 = min(ajc2, aix8)
    ajg5 = max(bf8, ajc3)
    ajg6 = min(ajc4, ajc5)
    ajg7 = min(ajc7, afn1)
    ajg8 = max(ajc8, aet9)
    ajg9 = min(ajd0, aaw4)

    # Combine branches by max and min.
    # Used in later blocks: ajh0, ajh1, ajh2, ajh3, ajh4, ajh5, ajh6, ajh7, ajh8, ajh9.
    ajh0 = max(kz9, ajd1)
    ajh1 = max(ajb6, afe6)
    ajh2 = min(ajb4, t9)
    ajh3 = max(bb7, ajb6)
    ajh4 = min(ajd5, ahy6)
    ajh5 = min(abp3, ajd6)
    ajh6 = max(bi5, ajd7)
    ajh7 = max(ajd9, ur1)
    ajh8 = max(dz1, ajb4)
    ajh9 = min(aih7, aje1)

    # Combine branches by max and min.
    # Used in later blocks: aji0, aji1, aji2, aji3, aji4, aji5, aji6, aji7, aji8, aji9.
    aji0 = max(a0, aje2)
    aji1 = max(be1, aje3)
    aji2 = min(ajd1, adp7)
    aji3 = min(aje4, aaz0)
    aji4 = min(aje6, ig4)
    aji5 = min(aje8, ain4)
    aji6 = max(abm3, aje9)
    aji7 = max(qe5, ajf0)
    aji8 = max(ady8, ajf1)
    aji9 = min(ajf3, aix0)

    # Combine branches by max and min.
    # Used in later blocks: ajj0, ajj1, ajj2, ajj3, ajj4, ajj5, ajj6, ajj7, ajj8, ajj9.
    ajj0 = min(rn9, ajf4)
    ajj1 = max(ajf5, agz6)
    ajj2 = min(zz9, ajf7)
    ajj3 = min(ajf8, ra9)
    ajj4 = min(acx4, ajf9)
    ajj5 = max(ajg1, gb4)
    ajj6 = min(ajg2, adl8)
    ajj7 = min(ajg3, aij6)
    ajj8 = min(ajg5, aiu0)
    ajj9 = max(aav0, ajg6)

    # Combine branches by max and min.
    # Used in later blocks: ajk0, ajk1, ajk2, ajk3, ajk4, ajk5, ajk6, ajk7, ajk8, ajk9.
    ajk0 = min(ajc6, ajg7)
    ajk1 = min(ajg8, aig0)
    ajk2 = min(ajc9, ajg9)
    ajk3 = min(ajh0, ada1)
    ajk4 = max(ajg6, qp3)
    ajk5 = min(adz5, ajh1)
    ajk6 = max(ajh2, aax1)
    ajk7 = min(ajh3, aiz1)
    ajk8 = max(bg1, ajh4)
    ajk9 = max(ba4, ajh5)

    # Combine branches by max and min.
    # Used in later blocks: ajl0, ajl1, ajl2, ajl3, ajl4, ajl5, ajl6, ajl7, ajl8, ajl9.
    ajl0 = max(cx9, ajf4)
    ajl1 = min(ajh6, adx6)
    ajl2 = min(ajh7, aje0)
    ajl3 = min(adi1, ajh8)
    ajl4 = max(aip3, ajh9)
    ajl5 = min(aji1, agu7)
    ajl6 = max(i1, aji2)
    ajl7 = max(hu6, aji3)
    ajl8 = max(hd6, aji4)
    ajl9 = min(aje7, aji5)

    # Combine branches by max and min.
    # Used in later blocks: ajm0, ajm1, ajm2, ajm3, ajm4, ajm5, ajm6, ajm7, ajm8, ajm9.
    ajm0 = min(aji6, aap6)
    ajm1 = min(aji7, ahj4)
    ajm2 = min(aji8, ajf2)
    ajm3 = max(ey7, ajj0)
    ajm4 = min(ajj1, ajf6)
    ajm5 = max(db8, ajj2)
    ajm6 = max(ajj3, aga4)
    ajm7 = max(fw1, ajj0)
    ajm8 = min(yl4, ajj4)
    ajm9 = min(ajj5, aie4)

    # Combine branches by max and min.
    # Used in later blocks: ajn0, ajn1, ajn2, ajn3, ajn4, ajn5, ajn6, ajn7, ajn8, ajn9.
    ajn0 = min(ahq5, ajj4)
    ajn1 = max(au0, ajj6)
    ajn2 = max(fk5, ajj7)
    ajn3 = min(ajj9, un9)
    ajn4 = min(ajk1, vd6)
    ajn5 = max(ajk2, ek9)
    ajn6 = max(bg1, ajk3)
    ajn7 = min(fc1, ajj9)
    ajn8 = min(ajk4, ajd2)
    ajn9 = max(afe5, ajk5)

    # Combine branches by max and min.
    # Used in later blocks: ajo0, ajo1, ajo2, ajo3, ajo4, ajo5, ajo6, ajo7, ajo8, ajo9.
    ajo0 = min(ajk6, afn5)
    ajo1 = min(aia3, ajk8)
    ajo2 = min(ajk9, gl7)
    ajo3 = min(ajl0, abp4)
    ajo4 = max(ajl1, ail9)
    ajo5 = max(zd5, ajl2)
    ajo6 = max(f1, ajl3)
    ajo7 = min(ajl4, aja2)
    ajo8 = max(ty4, ajl5)
    ajo9 = min(ajl6, ahz2)

    # Combine branches by max and min.
    # Used in later blocks: ajp0, ajp1, ajp2, ajp3, ajp4, ajp5, ajp6, ajp7, ajp8, ajp9.
    ajp0 = min(ajl7, ahz4)
    ajp1 = min(ajl8, aja7)
    ajp2 = max(cw3, ajm0)
    ajp3 = max(ba0, ajm1)
    ajp4 = max(en0, ajm2)
    ajp5 = max(aah0, ajm3)
    ajp6 = min(ajm5, aai7)
    ajp7 = max(nu3, ajm6)
    ajp8 = min(ajm7, uy8)
    ajp9 = min(ajm3, tf5)

    # Combine branches by max and min.
    # Used in later blocks: ajq0, ajq1, ajq2, ajq3, ajq4, ajq5, ajq6, ajq7, ajq8, ajq9.
    ajq0 = max(abc9, ajm8)
    ajq1 = max(ba4, ajm9)
    ajq2 = max(ajn0, wi5)
    ajq3 = min(ajm7, ji9)
    ajq4 = min(ajn2, aio6)
    ajq5 = max(ajn1, afy6)
    ajq6 = max(ajn3, aib7)
    ajq7 = max(ajk0, ajn4)
    ajq8 = min(ajn5, aiy8)
    ajq9 = min(ajn6, afk6)

    # Combine branches by max and min.
    # Used in later blocks: ajr0, ajr1, ajr2, ajr3, ajr4, ajr5, ajr6, ajr7, ajr8, ajr9.
    ajr0 = max(yn5, ajn7)
    ajr1 = min(ajn9, wc1)
    ajr2 = max(bi8, ajo0)
    ajr3 = min(ajn9, aig4)
    ajr4 = min(pe8, ajm6)
    ajr5 = max(cw3, ajo3)
    ajr6 = min(ajo4, agg3)
    ajr7 = min(ajo6, ahp2)
    ajr8 = max(ri6, ajo7)
    ajr9 = max(ajm9, qr5)

    # Combine branches by max and min.
    # Used in later blocks: ajt0, ajt1, ajt2, ajt3, ajt4, ajt5, ajt6, ajt7, ajt8, ajt9.
    ajt0 = max(ajp0, qa7)
    ajt1 = min(ajp2, aee8)
    ajt2 = min(ajp3, ain5)
    ajt3 = min(ajp4, aji9)
    ajt4 = min(yw7, ajp5)
    ajt5 = min(ajp7, aat3)
    ajt6 = max(ajp8, ajp9)
    ajt7 = min(abm1, ajq0)
    ajt8 = min(ajq1, abm2)
    ajt9 = min(ajq2, aio4)

    # Combine branches by max and min.
    # Used in later blocks: aju0, aju1, aju2, aju3, aju4, aju5, aju6, aju7, aju8, aju9.
    aju0 = max(ajq3, ql0)
    aju1 = max(ee5, ajq4)
    aju2 = min(ajq5, ahi1)
    aju3 = min(afp6, ajq6)
    aju4 = min(ajq7, aiy5)
    aju5 = max(i4, ajq8)
    aju6 = min(ajq9, aam6)
    aju7 = min(ajr0, afe2)
    aju8 = max(acw1, ajr1)
    aju9 = max(ajq5, adw5)

    # Combine branches by max and min.
    # Used in later blocks: ajv0, ajv1, ajv2, ajv3, ajv4, ajv5, ajv6, ajv7, ajv8, ajv9.
    ajv0 = min(ajr2, ail0)
    ajv1 = max(dw2, ajr3)
    ajv2 = min(my0, ajr2)
    ajv3 = max(bf5, ajq9)
    ajv4 = min(ajp8, ajd4)
    ajv5 = max(ajq9, adv2)
    ajv6 = min(tr3, ajq3)
    ajv7 = min(ajr5, aiz6)
    ajv8 = min(ajp9, uq6)
    ajv9 = max(pg3, ajr6)

    # Combine branches by max and min.
    # Used in later blocks: ajw0, ajw1, ajw2, ajw3, ajw4, ajw5, ajw6, ajw7, ajw8, ajw9.
    ajw0 = min(nj9, ajr8)
    ajw1 = min(aji0, ajr9)
    ajw2 = min(ajp7, qa6)
    ajw3 = max(aet2, ajt1)
    ajw4 = max(yg3, ajt2)
    ajw5 = min(ajt4, aio0)
    ajw6 = min(ajt4, mw1)
    ajw7 = max(j9, ajt5)
    ajw8 = min(ajt6, agd8)
    ajw9 = max(bg1, ajt7)

    # Combine branches by max and min.
    # Used in later blocks: ajx0, ajx1, ajx2, ajx3, ajx4, ajx5, ajx6, ajx7, ajx8, ajx9.
    ajx0 = max(bb7, ajt8)
    ajx1 = min(aju0, afg4)
    ajx2 = min(aju1, afr8)
    ajx3 = max(l1, aju2)
    ajx4 = max(aet2, aju3)
    ajx5 = max(aju4, zb6)
    ajx6 = min(aju5, ahx8)
    ajx7 = max(oo2, aju6)
    ajx8 = max(pe0, aju7)
    ajx9 = min(aju8, ahx9)

    # Combine branches by max and min.
    # Used in later blocks: ajy0, ajy1, ajy2, ajy3, ajy4, ajy5, ajy6, ajy7, ajy8, ajy9.
    ajy0 = min(aju9, ajv0)
    ajy1 = min(j9, ajv1)
    ajy2 = max(bf4, ajv2)
    ajy3 = min(ajv3, ajd3)
    ajy4 = max(ab5, ajv6)
    ajy5 = max(ey0, ajv7)
    ajy6 = min(ajv9, agu4)
    ajy7 = max(yg6, ajw0)
    ajy8 = max(bh0, ajw1)
    ajy9 = max(j9, ajw2)

    # Combine branches by max and min.
    # Used in later blocks: ajz0, ajz1, ajz2, ajz3, ajz4, ajz5, ajz6, ajz7, ajz8, ajz9.
    ajz0 = max(yb6, ajw0)
    ajz1 = max(al6, aju0)
    ajz2 = min(ajw3, afx3)
    ajz3 = max(ajw5, vl3)
    ajz4 = max(zz5, ajw6)
    ajz5 = min(ajw7, aat4)
    ajz6 = max(tf4, ajw8)
    ajz7 = min(ajw9, ajg0)
    ajz8 = min(ajx0, ajt9)
    ajz9 = max(ajx1, ql2)

    # Combine branches by max and min.
    # Used in later blocks: aka0, aka1, aka2, aka3, aka4, aka5, aka6, aka7, aka8, aka9.
    aka0 = max(ajn1, ajx2)
    aka1 = min(ajx3, afm8)
    aka2 = min(ajx4, aik4)
    aka3 = min(ajx5, ajx6)
    aka4 = min(xc7, ajx7)
    aka5 = min(ajx8, afk7)
    aka6 = max(f1, ajx9)
    aka7 = max(ajy1, abz2)
    aka8 = min(ex2, ajy2)
    aka9 = min(ajy4, ajo2)

    # Combine branches by max and min.
    # Used in later blocks: akb0, akb1, akb2, akb3, akb4, akb5, akb6, akb7, akb8, akb9.
    akb0 = min(ajy5, ahl6)
    akb1 = max(br9, ajy6)
    akb2 = max(yg4, ajw9)
    akb3 = min(ve3, ajy7)
    akb4 = min(ajy8, ajo8)
    akb5 = min(ajy9, aim6)
    akb6 = min(ajy2, ajt0)
    akb7 = min(ajz0, aja5)
    akb8 = min(bx9, ajz1)
    akb9 = max(ajz3, dx7)

    # Combine branches by max and min.
    # Used in later blocks: akc0, akc1, akc2, akc3, akc4, akc5, akc6, akc7, akc8, akc9.
    akc0 = min(ajz4, ajm4)
    akc1 = min(ajz6, ajz7)
    akc2 = min(ajz9, rr6)
    akc3 = min(aka0, ahr6)
    akc4 = max(cd4, aka1)
    akc5 = max(bf8, aka2)
    akc6 = max(aka4, md8)
    akc7 = max(bf5, aka5)
    akc8 = min(aka7, ajk7)
    akc9 = max(hj1, aka8)

    # Combine branches by max and min.
    # Used in later blocks: akd0, akd1, akd2, akd3, akd4, akd5, akd6, akd7, akd8, akd9.
    akd0 = min(ajz9, ahb5)
    akd1 = max(ajz3, ajv5)
    akd2 = max(au2, akb0)
    akd3 = min(akb1, ajd8)
    akd4 = min(ade4, akb2)
    akd5 = min(aka4, ahz1)
    akd6 = max(e8, akb3)
    akd7 = max(uw5, akb4)
    akd8 = max(akb5, cj5)
    akd9 = max(fm4, akb8)

    # Combine branches by max and min.
    # Used in later blocks: ake0, ake1, ake2, ake3, ake4, ake5, ake6, ake7, ake8, ake9.
    ake0 = min(akb3, ahj1)
    ake1 = min(aka6, agl6)
    ake2 = min(akb9, adk2)
    ake3 = max(fa0, akc0)
    ake4 = max(akc2, rr7)
    ake5 = max(agm9, akc3)
    ake6 = min(akc4, ajj8)
    ake7 = min(akc5, aka3)
    ake8 = min(akc6, aeu2)
    ake9 = min(akc7, aeu4)

    # Combine branches by max and min.
    # Used in later blocks: akf0, akf1, akf2, akf3, akf4, akf5, akf6, akf7, akf8, akf9.
    akf0 = min(akc9, ajr4)
    akf1 = max(bf8, akd0)
    akf2 = min(akd1, aff0)
    akf3 = max(yv5, akc2)
    akf4 = min(akd2, ahb7)
    akf5 = max(aao4, akd4)
    akf6 = max(io6, akd5)
    akf7 = min(akc3, agu6)
    akf8 = min(akd7, ajo9)
    akf9 = min(akd8, akb6)

    # Combine branches by max and min.
    # Used in later blocks: akg0, akg1, akg2, akg3, akg4, akg5, akg6, akg7, akg8, akg9.
    akg0 = min(akd9, ake0)
    akg1 = max(agp8, ake1)
    akg2 = max(af0, ake2)
    akg3 = min(ajz3, ake3)
    akg4 = max(fc2, ake4)
    akg5 = min(jb1, ake5)
    akg6 = max(ake6, ne8)
    akg7 = max(bl1, ake9)
    akg8 = max(py2, akf0)
    akg9 = min(vr3, akf1)

    # Combine branches by max and min.
    # Used in later blocks: akh0, akh1, akh2, akh3, akh4, akh5, akh6, akh7, akh8, akh9.
    akh0 = max(be7, akf2)
    akh1 = min(akf1, vr4)
    akh2 = max(bl5, ake4)
    akh3 = min(akf3, vr5)
    akh4 = max(cd4, akf4)
    akh5 = min(akf5, aao5)
    akh6 = min(akf6, ajr7)
    akh7 = min(akd6, akf8)
    akh8 = max(jn6, akf9)
    akh9 = max(ab5, akg0)

    # Combine branches by max and min.
    # Used in later blocks: aki0, aki1, aki2, aki3, aki4, aki5, aki6, aki7, aki8, aki9.
    aki0 = min(akg1, agy2)
    aki1 = max(bw9, akg2)
    aki2 = max(e2, akg3)
    aki3 = min(akg4, jj4)
    aki4 = max(ai8, akg5)
    aki5 = min(akg6, ake7)
    aki6 = min(akg7, ajn8)
    aki7 = min(akg8, zm0)
    aki8 = max(adt5, akg6)
    aki9 = min(akg8, aez8)

    # Combine branches by max and min.
    # Used in later blocks: akj0, akj1, akj2, akj3, akj4, akj5, akj6, akj7, akj8, akj9.
    akj0 = max(akg9, zm4)
    akj1 = max(av7, akh1)
    akj2 = min(akg2, abp2)
    akj3 = min(akh2, afl0)
    akj4 = max(ac4, akh3)
    akj5 = min(akg8, ajv8)
    akj6 = max(c7, akh5)
    akj7 = max(akh6, gm8)
    akj8 = max(ai4, akh7)
    akj9 = min(akh8, akb7)

    # Combine branches by max and min.
    # Used in later blocks: akk0, akk1, akk2, akk3, akk4, akk5, akk6, akk7, akk8, akk9.
    akk0 = min(akh9, aiw5)
    akk1 = max(d7, aki0)
    akk2 = min(mu9, akg4)
    akk3 = min(ahz8, aki1)
    akk4 = min(aki2, ael8)
    akk5 = min(aki3, zr7)
    akk6 = min(aki4, ajg4)
    akk7 = max(pj3, aki3)
    akk8 = max(bf8, aki6)
    akk9 = max(j9, aki7)

    # Combine branches by max and min.
    # Used in later blocks: akl0, akl1, akl2, akl3, akl4, akl5, akl6, akl7, akl8, akl9.
    akl0 = max(po1, aki8)
    akl1 = min(aki8, jr0)
    akl2 = min(akj0, agx6)
    akl3 = min(akj1, ajo1)
    akl4 = max(a9, akj2)
    akl5 = max(rw7, akj3)
    akl6 = min(akj4, aka9)
    akl7 = max(akj5, ub0)
    akl8 = min(yk7, akj6)
    akl9 = min(akj7, akf7)

    # Combine branches by max and min.
    # Used in later blocks: akm0, akm1, akm2, akm3, akm4, akm5, akm6, akm7, akm8, akm9.
    akm0 = min(akj8, akj9)
    akm1 = max(akk2, cj9)
    akm2 = min(xg7, akj7)
    akm3 = max(ba0, akk3)
    akm4 = min(akk3, aia2)
    akm5 = max(e5, akk5)
    akm6 = min(akk7, abo1)
    akm7 = min(akk7, qn5)
    akm8 = min(akk9, ail1)
    akm9 = min(dz1, akl0)

    # Combine branches by max and min.
    # Used in later blocks: akn0, akn1, akn2, akn3, akn4, akn5, akn6, akn7, akn8, akn9.
    akn0 = max(akl1, abz9)
    akn1 = max(i4, akl2)
    akn2 = min(akl4, akl5)
    akn3 = min(akl6, akh4)
    akn4 = min(akl7, aiq4)
    akn5 = max(ba0, akl8)
    akn6 = max(cu3, akl9)
    akn7 = max(dg0, akm0)
    akn8 = min(tt5, akl6)
    akn9 = min(p0, akl6)

    # Combine branches by max and min.
    # Used in later blocks: ako0, ako1, ako2, ako3, ako4, ako5, ako6, ako7, ako8, ako9.
    ako0 = min(akm1, ajz2)
    ako1 = max(rd6, akm2)
    ako2 = min(akm3, akk4)
    ako3 = max(ax8, akm4)
    ako4 = min(akm5, agm8)
    ako5 = max(aw1, akm6)
    ako6 = max(be8, akm7)
    ako7 = max(yb6, akm8)
    ako8 = max(akm9, akn0)
    ako9 = min(akn1, akh0)

    # Combine branches by max and min.
    # Used in later blocks: akp0, akp1, akp2, akp3, akp4, akp5, akp6, akp7, akp8, akp9.
    akp0 = min(akl3, akn2)
    akp1 = max(cd4, akn4)
    akp2 = min(akn5, ajo5)
    akp3 = min(akn7, akk0)
    akp4 = max(aje5, akn8)
    akp5 = max(akn9, tn2)
    akp6 = max(eg2, ako0)
    akp7 = max(cc1, akn6)
    akp8 = min(ako1, aag5)
    akp9 = max(co2, ako2)

    # Combine branches by max and min.
    # Used in later blocks: akq0, akq1, akq2, akq3, akq4, akq5, akq6, akq7, akq8, akq9.
    akq0 = min(ako3, akc1)
    akq1 = max(ta7, ako4)
    akq2 = min(ako5, ake8)
    akq3 = min(ako6, agj7)
    akq4 = min(ako5, akc8)
    akq5 = min(ako7, ajy3)
    akq6 = min(ako8, aki9)
    akq7 = max(bw9, ako9)
    akq8 = min(aga1, akp1)
    akq9 = max(en0, akp2)

    # Combine branches by max and min.
    # Used in later blocks: akr0, akr1, akr2, akr3, akr4, akr5, akr6, akr7, akr8, akr9.
    akr0 = min(akn6, akp3)
    akr1 = min(akp4, aiw7)
    akr2 = min(akp5, ajl9)
    akr3 = min(akp6, agm0)
    akr4 = min(rt1, akp7)
    akr5 = max(fa4, akp8)
    akr6 = max(az9, akp9)
    akr7 = max(h7, akq0)
    akr8 = min(akq1, yh9)
    akr9 = max(fa3, akq2)

    # Combine branches by max and min.
    # Used in later blocks: akt0, akt1, akt2, akt3, akt4, akt5, akt6, akt7, akt8, akt9.
    akt0 = max(e2, akq3)
    akt1 = max(ai4, akq4)
    akt2 = min(akp9, aip9)
    akt3 = max(cd4, akq6)
    akt4 = min(akq7, akp0)
    akt5 = max(h7, akq8)
    akt6 = min(akq9, akr0)
    akt7 = max(bl1, akr1)
    akt8 = max(ba4, akr2)
    akt9 = max(akr4, at9)

    # Combine branches by max and min.
    # Used in later blocks: aku0, aku1, aku2, aku3, aku4, aku5, aku6, aku7, aku8, aku9.
    aku0 = min(akr5, ahv3)
    aku1 = min(xr2, akr6)
    aku2 = min(akr7, ajz8)
    aku3 = max(be8, akr8)
    aku4 = min(ajk1, akr9)
    aku5 = min(aka6, akt0)
    aku6 = min(akt1, akq5)
    aku7 = min(akt3, ajv4)
    aku8 = max(ai4, akt4)
    aku9 = min(akt5, akd3)

    # Combine branches by max and min.
    # Used in later blocks: akv0, akv1, akv2, akv3, akv4, akv5, akv6, akv7, akv8, akv9.
    akv0 = min(akt7, ajp1)
    akv1 = min(akt8, akr3)
    akv2 = min(akt9, ahv1)
    akv3 = max(s7, aku0)
    akv4 = max(aku1, ox1)
    akv5 = max(ai4, aku2)
    akv6 = min(aku3, akk6)
    akv7 = max(gd4, aku4)
    akv8 = max(au2, aku5)
    akv9 = max(ba4, aku6)

    # Combine branches by max and min.
    # Used in later blocks: akw0, akw1, akw2, akw3, akw4, akw5, akw6, akw7, akw8, akw9.
    akw0 = max(fm6, aku7)
    akw1 = min(aku8, akn3)
    akw2 = max(ci7, aku9)
    akw3 = max(s7, akv0)
    akw4 = max(d7, akv1)
    akw5 = max(ck5, akv2)
    akw6 = min(akv3, aeq2)
    akw7 = min(akv4, ajp6)
    akw8 = max(be9, akv6)
    akw9 = min(akv7, akk8)

    # Combine branches by max and min.
    # Used in later blocks: akx0, akx1, akx2, akx3, akx4, akx5, akx6, akx7, akx8, akx9.
    akx0 = min(akv8, ajy0)
    akx1 = min(akv9, akt2)
    akx2 = min(akw0, akw1)
    akx3 = min(akw2, akt6)
    akx4 = min(akk1, akw3)
    akx5 = min(akw4, ajw4)
    akx6 = min(akw5, ajt3)
    akx7 = max(cu3, akw6)
    akx8 = max(au3, akw7)
    akx9 = min(akw8, aki5)

    # Combine branches by max and min.
    # Used in later blocks: aky2, aky4, aky5, aky6, aky7, aky8, aky9.
    aky0 = max(bk9, akw9)
    aky1 = max(gd4, akx0)
    aky2 = max(d5, akx1)
    aky3 = max(s4, akx2)
    aky4 = max(ay1, akx4)
    aky5 = max(bv5, akx6)
    aky6 = min(ajq4, akx7)
    aky7 = min(akx8, ajz5)
    aky8 = min(aky0, aky1)
    aky9 = min(aky3, akx3)

    # Combine branches by max and min.
    # Used in later blocks: akz4, akz6, akz7, akz8, akz9.
    akz0 = min(aky4, agh4)
    akz1 = max(aky6, cl2)
    akz2 = max(cl4, aky7)
    akz3 = min(akx9, aky8)
    akz4 = min(aky2, aky9)
    akz5 = max(cj6, akz0)
    akz6 = min(aky5, akz1)
    akz7 = min(akz2, akv5)
    akz8 = max(ba5, akz3)
    akz9 = min(akz5, akx5)

    # Combine branches by max and min.
    # Used in later blocks: ala7.
    ala0 = max(gp5, akz7)
    ala1 = min(akz8, akz4)
    ala2 = max(bi2, akz9)
    ala3 = min(ala0, ala1)
    ala4 = min(ala2, akz6)
    ala5 = max(ala3, ahu9)
    ala6 = min(ala5, ala4)
    ala7 = max(ala6, ii1)

    # output
    L = ala7 + b6
    return L
