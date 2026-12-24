# L9-PL-001: computes L_9
# Model: PL. Gates: 267 (+: 34, -: 44, max: 92, min: 97). Depth: 61
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L9(s0, s1, s2, s3, s4, s5, s6, s7, s8):
    # Linear forms: s2-s3, s4+s7, s0-s4-s7, s1+s4+s7-s0, s1+s4+s6+s7-s0, s1+s6+s7-s0, s1+s3+s6+s7-s0, s1+s3+s6+s7-s0-s8, s6+s7, s1+s3-s0-s8.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s2 - s3
    a1 = s4 + s7
    a2 = s0 - a1
    a3 = s1 - a2
    a4 = s6 + a3
    a5 = a4 - s4
    a6 = s3 + a5
    a7 = a6 - s8
    a8 = s6 + s7
    a9 = a7 - a8

    # Linear forms: s1+s3+s5-s0-s8, s1+s2+s5-s0-s8, s3+s6+s7-s0, s1+s2+s3+s5+s6+s7-s0-s0-s8, s1+s2+s3+s4+s5+s6+s7-s0-s0-s8, s2+s3+s4+s5-s0-s8, s5-s7, s4+s7-s8, s4+s5-s8, s2+s3-s0.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s5 + a9
    b1 = a0 + b0
    b2 = a6 - s1
    b3 = b1 + b2
    b4 = s4 + b3
    b5 = b4 - a5
    b6 = s5 - s7
    b7 = a1 - s8
    b8 = b6 + b7
    b9 = b5 - b8

    # Linear forms: s1+s5+s6+s7-s0-s8, s2+s5+s6+s7-s0, s1+s2+s3+s4+s5+s6-s0-s0-s8, s2+s4+s6-s0, s3+s7, s3+s7-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: c0, c1, c2, c3, c4, c5, c7, c8, c9.
    c0 = b3 - b9
    c1 = b3 - a9
    c2 = min(s2, c1)
    c3 = c2 - a0
    c4 = b4 - s7
    c5 = c4 - b0
    c6 = s3 + s7
    c7 = c6 - s8
    c8 = max(a3, b0)
    c9 = min(c6, c8)

    # Linear forms: s1+s3+s7-s0, s1+s2+s7-s0, s1+s2-s0, s6-s8, s1+s2+s6-s0-s8, s3+s4+s5+s7-s0.
    # Combine branches by min.
    # Combine values by addition or subtraction.
    # Used in later blocks: d0, d1, d2, d3, d4, d5, d7, d8, d9.
    d0 = a6 - s6
    d1 = a0 + d0
    d2 = d1 - s7
    d3 = s6 - s8
    d4 = d2 + d3
    d5 = b4 - d4
    d6 = min(s5, a8)
    d7 = min(d5, d6)
    d8 = s6 + d7
    d9 = min(a1, d8)

    # Linear forms: s1+s3+s6-s0, s3+s5+s6-s0, s3+s4+s5+s6-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: e0, e1, e2, e4, e5, e6, e7, e8, e9.
    e0 = max(c9, d9)
    e1 = min(c2, e0)
    e2 = a6 - s7
    e3 = min(b1, e2)
    e4 = min(e1, e3)
    e5 = b2 + b6
    e6 = b4 - d1
    e7 = min(s6, b6)
    e8 = e6 - e7
    e9 = max(b3, e8)

    # Linear forms: s1+s2+s3-s0-s8, s2+s4+s7-s0, s2+s3+s6-s0, s4+s6-s8, s2+s3+s4+s6-s0-s8, s1+s5+s7-s0.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: f0, f1, f2, f3, f4, f5, f6, f7, f8, f9.
    f0 = min(c4, e9)
    f1 = f0 - e5
    f2 = s2 + a9
    f3 = f0 - f2
    f4 = s2 - a2
    f5 = s6 + b9
    f6 = s4 + d3
    f7 = b9 + f6
    f8 = b4 - f7
    f9 = max(b5, f8)

    # Linear forms: s1+s4+s6+s7-s0-s8, s1+s4+s5+s6-s0-s8, s5+s7.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: g0, g2, g3, g4, g5, g7, g9.
    g0 = min(s3, f9)
    g1 = d3 + g0
    g2 = min(f2, g1)
    g3 = a3 + d3
    g4 = b6 + g3
    g5 = s5 + s7
    g6 = e0 - g5
    g7 = min(g4, g6)
    g8 = max(d4, g7)
    g9 = min(g2, g8)

    # Linear forms: s2+s3+s7-s0, s6+s7-s8, s1+s4+s5-s0.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: h2, h4, h5, h6, h8, h9.
    h0 = b4 - g4
    h1 = min(f2, h0)
    h2 = max(b2, h1)
    h3 = a8 - s8
    h4 = max(f1, h3)
    h5 = e7 + f4
    h6 = max(s3, a5)
    h7 = max(c5, h6)
    h8 = min(h2, h7)
    h9 = a3 + b6

    # Linear forms: s1+s4+s6-s0, s1+s2+s4-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: i0, i2, i3, i5, i6, i7, i8, i9.
    i0 = a4 - s7
    i1 = c4 - e5
    i2 = max(e8, i1)
    i3 = h5 - a0
    i4 = max(d7, i3)
    i5 = max(i2, i4)
    i6 = min(s4, i5)
    i7 = a0 + e8
    i8 = max(d2, i7)
    i9 = min(f7, g4)

    # Linear forms: s1+s5+s6-s0, s5+s6+s7-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: j1, j2, j3, j4, j5, j6, j9.
    j0 = s8 + g7
    j1 = max(g4, j0)
    j2 = a5 + b6
    j3 = max(c1, f5)
    j4 = b4 - j3
    j5 = d3 + g5
    j6 = min(a7, j5)
    j7 = min(b7, j6)
    j8 = max(b0, j7)
    j9 = max(i6, j8)

    # Linear forms: s2+s3+s5-s0, s2+s3+s4-s0, s2+s4+s5+s6-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: k0, k1, k3, k4, k5, k7, k8, k9.
    k0 = b4 - g3
    k1 = min(a3, k0)
    k2 = max(d0, j3)
    k3 = k2 - s8
    k4 = max(h2, i0)
    k5 = s4 + b9
    k6 = max(e2, h9)
    k7 = b4 - k6
    k8 = b4 - d0
    k9 = max(d0, h5)

    # Linear forms: s2+s7-s8, s3+s4+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: l0, l1, l3, l7, l9.
    l0 = a0 + c7
    l1 = d5 - s8
    l2 = max(a7, j5)
    l3 = l2 - s7
    l4 = max(f1, f3)
    l5 = min(s1, e5)
    l6 = min(l4, l5)
    l7 = max(e4, l6)
    l8 = min(f4, l7)
    l9 = max(c7, l8)

    # Combine branches by max and min.
    # Used in later blocks: m0, m1, m2, m4, m6, m9.
    m0 = max(g9, l9)
    m1 = min(f5, m0)
    m2 = min(d0, m1)
    m3 = min(l9, m2)
    m4 = max(c5, m3)
    m5 = min(g9, l7)
    m6 = min(m4, m5)
    m7 = max(c3, m6)
    m8 = min(a8, m7)
    m9 = max(b8, m8)

    # Combine branches by max and min.
    # Used in later blocks: n1, n3, n4, n5, n7, n8, n9.
    n0 = min(a6, g0)
    n1 = min(m9, n0)
    n2 = max(e4, n1)
    n3 = min(h2, n2)
    n4 = max(h4, n3)
    n5 = min(h5, m1)
    n6 = max(n1, n5)
    n7 = min(h8, n6)
    n8 = min(h9, n2)
    n9 = min(g5, n8)

    # Combine branches by max and min.
    # Used in later blocks: o3, o4, o5, o6, o7, o8, o9.
    o0 = min(h6, n9)
    o1 = min(i0, m2)
    o2 = max(n7, o1)
    o3 = max(o0, o2)
    o4 = min(a4, o3)
    o5 = max(c8, o4)
    o6 = min(n8, o5)
    o7 = min(i6, o6)
    o8 = max(d2, o7)
    o9 = max(g2, o8)

    # Combine branches by max and min.
    # Used in later blocks: p0, p1, p2, p3, p4, p5, p6, p8, p9.
    p0 = min(d0, o6)
    p1 = min(i8, p0)
    p2 = max(n1, p1)
    p3 = min(o9, p2)
    p4 = max(b8, p3)
    p5 = min(m4, p4)
    p6 = max(n5, p5)
    p7 = max(n4, p6)
    p8 = min(c0, p7)
    p9 = max(f6, n7)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: q0, q2, q5, q9.
    q0 = min(d1, p9)
    q1 = min(p5, q0)
    q2 = max(p8, q1)
    q3 = min(k1, n3)
    q4 = max(j9, q3)
    q5 = min(j4, q4)
    q6 = min(j2, q5)
    q7 = c4 - q6
    q8 = max(q6, q7)
    q9 = min(j1, q8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: r1, r4, r6, r7, r9.
    r0 = s7 + q9
    r1 = max(i9, r0)
    r2 = min(h5, p1)
    r3 = max(k1, r2)
    r4 = b4 - r3
    r5 = max(i5, n4)
    r6 = min(b7, r5)
    r7 = b9 + r6
    r8 = min(d4, d8)
    r9 = min(n8, r8)

    # Combine branches by max and min.
    # Used in later blocks: t2, t5, t9.
    t0 = min(g2, r9)
    t1 = max(p0, t0)
    t2 = min(k0, o9)
    t3 = max(f6, i7)
    t4 = max(t2, t3)
    t5 = min(t1, t4)
    t6 = max(c7, t5)
    t7 = min(p4, r7)
    t8 = min(t6, t7)
    t9 = max(k3, t8)

    # Combine branches by max and min.
    # Used in later blocks: u5, u7, u9.
    u0 = max(i9, t9)
    u1 = min(r4, u0)
    u2 = max(s7, o7)
    u3 = max(u1, u2)
    u4 = min(r1, u3)
    u5 = max(q2, u4)
    u6 = max(m6, p6)
    u7 = min(n9, u6)
    u8 = max(f0, m6)
    u9 = min(i3, u8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: v3, v4, v6, v7, v8, v9.
    v0 = max(d2, u9)
    v1 = b4 - v0
    v2 = max(d1, v1)
    v3 = min(r6, v2)
    v4 = max(q0, v3)
    v5 = max(u7, v4)
    v6 = min(r9, v5)
    v7 = max(n4, v6)
    v8 = min(f5, p2)
    v9 = min(h5, o8)

    # Combine branches by max and min.
    # Used in later blocks: w0, w8, w9.
    w0 = max(k7, v9)
    w1 = max(v8, w0)
    w2 = min(o5, w1)
    w3 = max(p9, w2)
    w4 = min(k4, k5)
    w5 = min(e1, w4)
    w6 = min(w3, w5)
    w7 = max(k3, w6)
    w8 = min(v7, w7)
    w9 = min(c3, w8)

    # Combine branches by max and min.
    # Used in later blocks: x2, x4, x6, x7, x8, x9.
    x0 = max(b1, e6)
    x1 = max(v3, x0)
    x2 = max(w9, x1)
    x3 = max(h8, k8)
    x4 = max(q5, x3)
    x5 = max(j6, o3)
    x6 = max(t5, x5)
    x7 = max(b7, o4)
    x8 = min(a8, v8)
    x9 = min(x7, x8)

    # Combine branches by max and min.
    # Used in later blocks: y6, y9.
    y0 = max(w0, x9)
    y1 = max(f8, x7)
    y2 = min(j2, n9)
    y3 = min(p3, v4)
    y4 = max(y2, y3)
    y5 = min(t2, y1)
    y6 = min(y4, y5)
    y7 = min(k9, y0)
    y8 = min(y6, y7)
    y9 = max(i7, y8)

    # Combine branches by max and min.
    # Used in later blocks: z2, z3, z4, z7, z9.
    z0 = max(b7, q2)
    z1 = min(y9, z0)
    z2 = max(j4, z1)
    z3 = max(g3, o5)
    z4 = max(j9, w8)
    z5 = max(m0, v6)
    z6 = min(m9, z5)
    z7 = max(h4, z6)
    z8 = max(l1, x8)
    z9 = min(y6, z8)

    # Combine branches by max and min.
    # Used in later blocks: aa9.
    aa0 = max(i2, z9)
    aa1 = min(l0, x4)
    aa2 = min(z3, aa1)
    aa3 = min(x6, aa2)
    aa4 = min(t9, aa3)
    aa5 = min(aa0, aa4)
    aa6 = min(z2, aa5)
    aa7 = min(z4, z7)
    aa8 = min(aa6, aa7)
    aa9 = max(l3, aa8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: ab5.
    ab0 = min(u5, x2)
    ab1 = min(aa9, ab0)
    ab2 = s8 + ab1
    ab3 = max(s1, h9)
    ab4 = max(k5, ab3)
    ab5 = max(ab2, ab4)

    # output
    L = s0 + ab5
    return L
