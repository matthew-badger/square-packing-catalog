# L9-PL-002: computes L_9
# Model: PL. Gates: 258 (+: 39, -: 38, max: 87, min: 94). Depth: 50
# Credit: Matthew Badger, 2026-12-29. Verified with z3.

def L9(s0, s1, s2, s3, s4, s5, s6, s7, s8):
    # Linear forms: s2-s0, s2-s3, s6-s8, s5+s7, s5-s7, s4+s7, s6+s7, s3+s7, s1+s2-s0, s5+s6+s7-s8.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s2 - s0
    a1 = s2 - s3
    a2 = s6 - s8
    a3 = s5 + s7
    a4 = s5 - s7
    a5 = s4 + s7
    a6 = s6 + s7
    a7 = s3 + s7
    a8 = s1 + a0
    a9 = a2 + a3

    # Linear forms: s2+s3-s0, s4+s7-s8, s4+s6-s8, s2+s3+s7-s0, s3+s7-s8, s2+s4+s7-s0, s6+s7-s8, s1+s2+s7-s0.
    # Combine branches by min.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s3 + a0
    b1 = a5 - s8
    b2 = s4 + a2
    b3 = a0 + a7
    b4 = min(s5, a6)
    b5 = min(s6, a4)
    b6 = a7 - s8
    b7 = a0 + a5
    b8 = s7 + a2
    b9 = s7 + a8

    # Linear forms: s4+s5-s8, s2+s3+s6-s0, s2+s3+s4-s0, s1+s2+s6-s0-s8, s2+s3+s5-s0, s2+s7-s8, s1+s3+s7-s0, s2+s3+s4+s5-s0-s8.
    # Combine values by addition or subtraction.
    # Used in later blocks: c0, c1, c2, c3, c4, c5, c6, c7, c8, c9.
    c0 = a4 + b1
    c1 = s6 + b0
    c2 = s4 + b0
    c3 = a8 + a2
    c4 = b5 + b7
    c5 = s5 + b0
    c6 = a1 + b6
    c7 = b9 - a1
    c8 = b0 + c0
    c9 = c4 - a1

    # Linear forms: s1+s3+s6+s7-s0-s8, s1+s3+s6+s7-s0, s1+s6+s7-s0, s1+s3-s0-s8, s3+s6+s7-s0, s1+s3+s6-s0.
    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: d0, d2, d4, d5, d6, d7, d8, d9.
    d0 = max(s1, c2)
    d1 = c7 + a2
    d2 = s6 + c7
    d3 = max(d1, a9)
    d4 = d2 - s3
    d5 = d1 - a6
    d6 = d2 - s1
    d7 = d2 - s7
    d8 = min(d1, a9)
    d9 = d3 - s7

    # Linear forms: s1+s2+s3+s4+s5+s6+s7-s0-s0-s8, s1+s2+s3-s0-s8, s1+s3+s5-s0-s8, s1+s4+s6+s7-s0, s3+s5+s6-s0, s1+s5+s6-s0, s1+s2+s3+s5+s6+s7-s0-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: e0, e1, e2, e3, e4, e5, e6, e7, e8, e9.
    e0 = d4 + c8
    e1 = s2 + d5
    e2 = s5 + d5
    e3 = max(s3, d4)
    e4 = s4 + d4
    e5 = a4 + d6
    e6 = d4 + a4
    e7 = min(b1, d8)
    e8 = e0 - s4
    e9 = min(e1, b3)

    # Linear forms: s1+s2+s3+s4+s5+s6-s0-s0-s8, s1+s5+s6+s7-s0-s8, s1+s4+s7-s0, s3+s4+s5+s7-s0, s1+s2+s5-s0-s8, s3+s4+s5+s6-s0-s8, s2+s4+s5+s6-s0-s8, s1+s4+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: f0, f1, f2, f3, f4, f5, f6, f7, f8, f9.
    f0 = e0 - s7
    f1 = e0 - c2
    f2 = e4 - s6
    f3 = e0 - c3
    f4 = a1 + e2
    f5 = e0 - b9
    f6 = min(s1, e5)
    f7 = e0 - c7
    f8 = e4 - s7
    f9 = max(e2, e7)

    # Linear forms: s1+s4+s6+s7-s0-s8, s2+s5+s6+s7-s0, s2+s4+s6-s0, s1+s5+s7-s0.
    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: g0, g1, g2, g3, g4, g5, g6, g7, g8, g9.
    g0 = e0 - c5
    g1 = e8 - d5
    g2 = max(d6, e9)
    g3 = f0 - e2
    g4 = f1 - a2
    g5 = max(f2, e2)
    g6 = min(f3, b4)
    g7 = min(d7, f4)
    g8 = f5 - b5
    g9 = min(f7, c1)

    # Linear forms: s1+s4+s5-s0, s1+s2+s4-s0-s8, s3+s4+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: h0, h1, h2, h3, h4, h5, h6, h7, h8, h9.
    h0 = a4 + f2
    h1 = f0 - e5
    h2 = min(f8, c2)
    h3 = f3 - s8
    h4 = min(f2, c5)
    h5 = max(c1, g1)
    h6 = max(g3, e3)
    h7 = max(c8, g4)
    h8 = min(a7, g5)
    h9 = s6 + g6

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: i0, i1, i2, i3, i4, i5, i6, i7, i8, i9.
    i0 = min(s2, g1)
    i1 = max(e8, g8)
    i2 = a1 + g8
    i3 = max(g8, h1)
    i4 = max(c9, g6)
    i5 = max(h0, d7)
    i6 = min(c2, h0)
    i7 = max(h0, d0)
    i8 = e0 - h5
    i9 = min(g2, h6)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: j0, j1, j2, j3, j4, j5, j6, j7, j8, j9.
    j0 = min(s3, h7)
    j1 = min(a5, h9)
    j2 = min(i0, g7)
    j3 = min(f0, i1)
    j4 = i0 - a1
    j5 = max(a8, i2)
    j6 = max(i3, i4)
    j7 = max(c7, h5)
    j8 = e0 - i5
    j9 = a2 + i6

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: k1, k2, k3, k4, k5, k6, k7, k8, k9.
    k0 = a2 + j0
    k1 = max(h8, j1)
    k2 = j3 - e5
    k3 = j3 - e1
    k4 = max(i9, g9)
    k5 = min(d2, j0)
    k6 = min(s4, j6)
    k7 = j7 - s8
    k8 = min(i8, e6)
    k9 = min(e1, k0)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: l0, l1, l3, l5, l6, l7, l8, l9.
    l0 = k1 - a3
    l1 = min(k1, j2)
    l2 = max(k2, k3)
    l3 = max(k2, b8)
    l4 = max(f1, k7)
    l5 = f0 - k8
    l6 = max(c3, l0)
    l7 = min(l2, f6)
    l8 = max(s7, l4)
    l9 = max(l1, j4)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: m1, m2, m5, m8, m9.
    m0 = min(j9, l0)
    m1 = max(k8, l5)
    m2 = min(k9, l6)
    m3 = max(l1, l7)
    m4 = s8 + m0
    m5 = min(m2, m3)
    m6 = min(b7, m3)
    m7 = max(b6, m2)
    m8 = max(j9, m4)
    m9 = max(m6, m7)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: n2, n4, n6, n7, n8, n9.
    n0 = min(m8, m1)
    n1 = min(k4, m9)
    n2 = s7 + n0
    n3 = min(c7, n1)
    n4 = min(c4, n1)
    n5 = min(b6, n3)
    n6 = min(n3, f8)
    n7 = max(g3, n5)
    n8 = min(m5, n7)
    n9 = max(b1, n7)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: o4, o6, o7, o8, o9.
    o0 = max(n8, j4)
    o1 = max(j3, n8)
    o2 = min(a6, o0)
    o3 = min(c9, o1)
    o4 = max(c0, o2)
    o5 = max(a8, o3)
    o6 = min(o4, k5)
    o7 = e0 - o5
    o8 = max(o6, n4)
    o9 = max(l1, o6)

    # Combine branches by max and min.
    # Used in later blocks: p2, p3, p4, p5, p6, p7, p8, p9.
    p0 = min(i9, o8)
    p1 = min(h0, o9)
    p2 = min(g2, o9)
    p3 = max(o8, n7)
    p4 = max(b2, p0)
    p5 = min(a3, p1)
    p6 = max(p0, n6)
    p7 = min(c7, p1)
    p8 = max(l3, p2)
    p9 = min(h9, p1)

    # Combine branches by max and min.
    # Used in later blocks: q1, q2, q3, q4, q5, q6, q7, q8, q9.
    q0 = max(h2, p2)
    q1 = min(e3, p5)
    q2 = max(j6, p8)
    q3 = max(n4, p8)
    q4 = min(p4, b9)
    q5 = min(m2, p9)
    q6 = max(d8, p5)
    q7 = min(l9, q0)
    q8 = min(g0, p4)
    q9 = min(l6, p5)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: r2, r4, r5, r6, r7, r8, r9.
    r0 = max(q1, p6)
    r1 = min(b1, q2)
    r2 = min(b6, q6)
    r3 = max(q7, f9)
    r4 = min(p3, q9)
    r5 = min(e4, r0)
    r6 = b0 + r1
    r7 = min(o7, r1)
    r8 = max(r1, q5)
    r9 = max(k6, r3)

    # Combine branches by max and min.
    # Used in later blocks: t0, t1, t2, t4, t5, t6, t7, t8, t9.
    t0 = max(g5, r5)
    t1 = min(k6, r5)
    t2 = min(c0, r6)
    t3 = max(b1, r5)
    t4 = max(r7, q4)
    t5 = min(t0, p7)
    t6 = max(t1, a8)
    t7 = min(a6, t3)
    t8 = max(g4, t3)
    t9 = min(t4, r8)

    # Combine branches by max and min.
    # Used in later blocks: u1, u2, u3, u4, u5, u6, u7, u8, u9.
    u0 = max(q8, t0)
    u1 = min(j5, t5)
    u2 = max(k9, t6)
    u3 = max(t7, i8)
    u4 = min(t8, p5)
    u5 = max(p2, t9)
    u6 = max(i2, t9)
    u7 = max(t5, q5)
    u8 = min(r9, u0)
    u9 = max(o6, u1)

    # Combine branches by max and min.
    # Used in later blocks: v0, v1, v2, v3, v4, v5, v6, v7, v8, v9.
    v0 = min(u3, k4)
    v1 = min(e6, u4)
    v2 = min(u2, c5)
    v3 = max(f9, u5)
    v4 = max(f5, u5)
    v5 = min(c4, u1)
    v6 = min(u9, u2)
    v7 = min(u9, v0)
    v8 = min(u9, t4)
    v9 = max(v2, u6)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: w0, w2, w4, w5, w6, w7, w8, w9.
    w0 = max(h3, v0)
    w1 = min(v3, m9)
    w2 = max(f4, v4)
    w3 = max(h4, v5)
    w4 = max(v6, t2)
    w5 = max(v7, j8)
    w6 = max(v8, v1)
    w7 = min(v9, u7)
    w8 = max(w1, r4)
    w9 = e0 - w3

    # Combine branches by max and min.
    # Used in later blocks: x2, x3, x4, x5, x6, x7, x8, x9.
    x0 = min(n9, w4)
    x1 = max(k6, w5)
    x2 = min(c7, w5)
    x3 = min(w6, v2)
    x4 = max(w7, r2)
    x5 = min(w4, u8)
    x6 = min(c6, w8)
    x7 = max(w9, t1)
    x8 = min(p4, x0)
    x9 = min(x0, x1)

    # Combine branches by max and min.
    # Used in later blocks: y1, y3, y4, y5, y6, y7, y8, y9.
    y0 = max(c4, x2)
    y1 = min(x4, x5)
    y2 = min(x3, w0)
    y3 = min(o4, x6)
    y4 = min(j9, x7)
    y5 = max(x8, l8)
    y6 = max(x9, q3)
    y7 = min(y0, x3)
    y8 = max(y0, v3)
    y9 = max(i3, y2)

    # Combine branches by max and min.
    # Used in later blocks: z7, z8, z9.
    z0 = max(k2, y3)
    z1 = min(y5, y6)
    z2 = max(i2, y7)
    z3 = min(y8, y1)
    z4 = min(y9, z0)
    z5 = min(z1, z2)
    z6 = max(k7, z3)
    z7 = min(z1, n2)
    z8 = max(i8, z5)
    z9 = min(z6, z4)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: aa6.
    aa0 = max(y4, z7)
    aa1 = min(z8, z9)
    aa2 = min(w2, aa0)
    aa3 = max(d9, aa1)
    aa4 = min(aa3, aa2)
    aa5 = s8 + aa4
    aa6 = max(aa5, i7)

    # output
    L = s0 + aa6
    return L
