# L10-PL-002: computes L_10
# Model: PL. Gates: 1596 (+: 106, -: 139, max: 615, min: 736). Depth: 62
# Credit: Matthew Badger, 2026-12-29. Verified with z3.

def L10(s0, s1, s2, s3, s4, s5, s6, s7, s8, s9):
    # Linear forms: s5+s6, s7+s9, s4+s7, s5+s7, s6+s9, s5+s9, s2+s9, s4+s6, s4+s9, s3+s9.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s5 + s6
    a1 = s7 + s9
    a2 = s4 + s7
    a3 = s5 + s7
    a4 = s6 + s9
    a5 = s5 + s9
    a6 = s2 + s9
    a7 = s4 + s6
    a8 = s4 + s9
    a9 = s3 + s9

    # Linear forms: s6+s7, s3+s7, s0+s8, s5+s6-s8, s5+s7+s9, s4+s7+s9, s4+s7-s8, s6+s9-s8, s5+s9-s8, s2+s9-s8.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s6 + s7
    b1 = s3 + s7
    b2 = s0 + s8
    b3 = a0 - s8
    b4 = s5 + a1
    b5 = s4 + a1
    b6 = a2 - s8
    b7 = a4 - s8
    b8 = a5 - s8
    b9 = a6 - s8

    # Linear forms: s4+s6-s8, s4+s9-s8, s3+s9-s8, s6+s7-s8, s3+s7-s8, s5+s7-s8, s5+s7+s9-s0, s4+s7+s9-s0, s4+s6+s9-s8.
    # Combine branches by min.
    # Used in later blocks: c0, c1, c2, c3, c4, c5, c6, c7, c8, c9.
    c0 = a7 - s8
    c1 = a8 - s8
    c2 = a9 - s8
    c3 = b0 - s8
    c4 = b1 - s8
    c5 = a3 - s8
    c6 = min(a0, b1)
    c7 = b4 - s0
    c8 = b5 - s0
    c9 = s4 + b7

    # Linear forms: s4+s6+s7-s8, s5+s6+s9-s8, s5+s7+s9-s8, s6+s7+s9-s8, s5+s6+s7-s8, s4+s5+s6-s8.
    # Combine branches by min.
    # Used in later blocks: d0, d1, d2, d3, d4, d5, d6, d7, d8, d9.
    d0 = min(a1, b7)
    d1 = s4 + c3
    d2 = s5 + b7
    d3 = min(b5, b9)
    d4 = min(a1, c2)
    d5 = min(a4, c1)
    d6 = s7 + b8
    d7 = s7 + b7
    d8 = s5 + c3
    d9 = s4 + b3

    # Linear forms: s3+s5+s7+s9-s0, s1+s4+s7+s9-s0, s2+s4+s7+s9-s0, s4+s5+s6+s7+s9-s0, s5+s6+s7+s9-s0, s2+s5+s7+s9-s0, s3+s4+s7+s9-s0, s1+s5+s7+s9-s0.
    # Combine branches by min.
    # Used in later blocks: e0, e1, e2, e3, e4, e5, e6, e7, e8, e9.
    e0 = min(a5, c2)
    e1 = s3 + c7
    e2 = s1 + c8
    e3 = s2 + c8
    e4 = a0 + c8
    e5 = s6 + c7
    e6 = s2 + c7
    e7 = s3 + c8
    e8 = s1 + c7
    e9 = min(d2, d3)

    # Linear forms: s4+s5+s7+s9-s0, s3+s5+s9-s0, s1+s4+s6+s7+s9-s0, s2+s4+s6+s7+s9-s0, s4+s6+s9-s0, s1+s7+s9-s0, s3+s7+s9-s0, s1+s4+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: f0, f1, f2, f3, f4, f5, f6, f7, f8, f9.
    f0 = min(d4, d5)
    f1 = s4 + c7
    f2 = max(c8, c0)
    f3 = e1 - s7
    f4 = s6 + e2
    f5 = s6 + e3
    f6 = e4 - a3
    f7 = e2 - s4
    f8 = e1 - s5
    f9 = e2 - s9

    # Linear forms: s5+s6+s7-s0, s2+s5+s9-s0, s3+s4+s6+s7+s9-s0, s4+s5+s9-s0, s1+s4+s7+s9-s0-s8, s5+s6+s7+s9-s0-s8, s1+s4+s9-s0, s1+s5+s7-s0, s1+s5+s9-s0, s2+s4+s9-s0.
    # Used in later blocks: g0, g1, g2, g3, g4, g5, g6, g7, g8, g9.
    g0 = e5 - s9
    g1 = e6 - s7
    g2 = s6 + e7
    g3 = e4 - b0
    g4 = e2 - s8
    g5 = e5 - s8
    g6 = e2 - s7
    g7 = e8 - s9
    g8 = e8 - s7
    g9 = e3 - s7

    # Linear forms: s4+s5+s7+s9-s0-s8, s3+s5+s6+s7+s9-s0, s5+s6+s9-s0, s2+s5+s6+s7+s9-s0, s1+s5+s6+s7+s9-s0, s1+s5+s7+s9-s0-s8, s4+s6+s7-s0, s2+s4+s7+s9-s0-s8, s2+s7+s9-s0, s3+s4+s7-s0.
    # Used in later blocks: h0, h1, h2, h3, h4, h5, h6, h7, h8, h9.
    h0 = f1 - s8
    h1 = s3 + e5
    h2 = e4 - a2
    h3 = s2 + e5
    h4 = s1 + e5
    h5 = e8 - s8
    h6 = e4 - a5
    h7 = e3 - s8
    h8 = e3 - s4
    h9 = e7 - s9

    # Linear forms: s3+s4+s9-s0, s3+s5+s7-s0, s3+s4+s7+s9-s0-s8, s4+s5+s6+s7-s0, s1+s3+s5+s9-s0, s2+s4+s6-s0, s1+s4+s6+s9-s0, s2+s3+s5+s9-s0, s2+s3+s7+s9-s0.
    # Combine branches by min.
    # Used in later blocks: i0, i1, i2, i3, i4, i5, i6, i7, i8, i9.
    i0 = e7 - s7
    i1 = e1 - s9
    i2 = e7 - s8
    i3 = e4 - s9
    i4 = s1 + f3
    i5 = min(f4, b6)
    i6 = f5 - a1
    i7 = s1 + f6
    i8 = s2 + f3
    i9 = s2 + f8

    # Linear forms: s1+s4+s5+s6+s7-s0-s8, s1+s5+s6+s7-s0, s2+s4+s6+s9-s0, s2+s6+s9-s0, s3+s4+s5+s6+s9-s0-s8, s1+s2+s5+s9-s0, s3+s6+s7-s0, s2+s4+s5+s9-s0, s2+s5+s6+s7-s0, s1+s4+s6+s7+s9-s0-s8.
    # Used in later blocks: j0, j1, j2, j3, j4, j5, j6, j7, j8, j9.
    j0 = b3 + f9
    j1 = s1 + g0
    j2 = s2 + f6
    j3 = f5 - a2
    j4 = f3 + c0
    j5 = s1 + g1
    j6 = g2 - a8
    j7 = s2 + g3
    j8 = s2 + g0
    j9 = s6 + g4

    # Linear forms: s1+s5+s6+s7+s9-s0-s8, s1+s3+s7+s9-s0, s2+s5+s6+s7+s9-s0-s8, s1+s2+s4+s9-s0, s3+s4+s5+s7+s9-s0-s8, s1+s4+s5+s9-s0, s3+s5+s6-s0, s1+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: k0, k1, k2, k3, k4, k5, k6, k7, k8, k9.
    k0 = s1 + g5
    k1 = max(s7, g6)
    k2 = s1 + f8
    k3 = s2 + g5
    k4 = min(b9, g8)
    k5 = s1 + g9
    k6 = s3 + h0
    k7 = s1 + g3
    k8 = h1 - a1
    k9 = f4 - a2

    # Linear forms: s1+s4+s6-s0, s2+s5+s6+s9-s0, s1+s6+s7+s9-s0, s1+s5+s6-s0, s1+s6+s7-s0, s1+s5+s6+s9-s0, s2+s4+s6+s7+s9-s0-s8, s1+s2+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: l0, l1, l2, l3, l4, l5, l6, l7, l8, l9.
    l0 = f4 - a1
    l1 = s2 + h2
    l2 = s6 + f7
    l3 = h4 - a1
    l4 = max(c4, h2)
    l5 = f4 - a8
    l6 = s1 + h2
    l7 = s6 + h7
    l8 = s1 + h8
    l9 = min(b8, h4)

    # Linear forms: s2+s5+s6-s0, s1+s4+s6+s7-s0, s3+s4+s5+s7-s0, s3+s4+s5+s9-s0, s3+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: m0, m1, m2, m3, m4, m5, m6, m7, m8, m9.
    m0 = min(a4, g4)
    m1 = h3 - a1
    m2 = max(e9, h9)
    m3 = max(h6, f2)
    m4 = min(g6, d3)
    m5 = s1 + h6
    m6 = s4 + i1
    m7 = s3 + g3
    m8 = s3 + f6
    m9 = min(f8, h0)

    # Linear forms: s2+s6+s7+s9-s0, s3+s4+s6+s7+s9-s0-s8, s3+s5+s6+s9-s0, s3+s5+s6+s7-s0, s2+s4+s6+s7-s0, s2+s6+s7-s0, s3+s6+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: n0, n1, n2, n3, n4, n5, n6, n7, n8, n9.
    n0 = s6 + h8
    n1 = s6 + i2
    n2 = max(s5, h8)
    n3 = s3 + h2
    n4 = s3 + g0
    n5 = min(a9, h3)
    n6 = s2 + h6
    n7 = f5 - a8
    n8 = s6 + f8
    n9 = min(c8, h2)

    # Linear forms: s3+s5+s6+s7+s9-s0-s8, s3+s4+s5+s6+s7-s0-s8, s1+s3+s5-s0, s1+s3+s9-s0, s2+s3+s5+s9-s0-s8, s2+s3+s9-s0, s1+s2+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: o0, o1, o2, o3, o4, o5, o6, o7, o8, o9.
    o0 = min(f5, e0)
    o1 = s3 + g5
    o2 = b3 + h9
    o3 = i4 - s9
    o4 = min(i7, c9)
    o5 = i4 - s5
    o6 = i8 - s8
    o7 = i8 - s5
    o8 = s1 + j3
    o9 = max(s9, j4)

    # Linear forms: s1+s2+s5+s9-s0-s8, s2+s3+s6+s7+s9-s0-s8, s2+s4+s5-s0, s3+s5-s8, s1+s5+s6+s9-s0-s8, s2+s3+s5-s0.
    # Combine branches by min.
    # Used in later blocks: p0, p1, p2, p3, p4, p5, p6, p7, p8, p9.
    p0 = j5 - s8
    p1 = b9 + j6
    p2 = min(b7, j5)
    p3 = j7 - s9
    p4 = j4 - f6
    p5 = min(j8, d1)
    p6 = min(b9, j9)
    p7 = k0 - s7
    p8 = min(i4, a8)
    p9 = i8 - s9

    # Linear forms: s1+s3+s7-s0, s2+s3+s7+s9-s0-s8, s1+s4+s6+s7-s0-s8, s1+s3+s5+s9-s0-s8, s2+s6+s7+s9-s0-s8, s1+s2+s4-s0, s1+s4+s6+s9-s0-s8, s2+s3+s5+s6-s0, s1+s3+s7+s9-s0-s8, s2+s4+s5+s9-s0-s8.
    # Used in later blocks: q0, q1, q2, q3, q4, q5, q6, q7, q8, q9.
    q0 = k2 - s9
    q1 = i9 - s8
    q2 = j0 - s5
    q3 = i4 - s8
    q4 = k3 - s5
    q5 = k5 - s9
    q6 = i7 - s8
    q7 = s2 + k8
    q8 = k2 - s8
    q9 = j7 - s8

    # Linear forms: s1+s4+s5-s0, s1+s4+s5+s9-s0-s8, s1+s2-s0, s3+s6-s8, s1+s9-s8, s2+s7-s8.
    # Combine branches by max and min.
    # Used in later blocks: r0, r1, r2, r3, r4, r5, r6, r7, r8, r9.
    r0 = max(k9, c5)
    r1 = j0 - c3
    r2 = k7 - s8
    r3 = j5 - a5
    r4 = j4 - g3
    r5 = min(i8, c1)
    r6 = j9 - h6
    r7 = k3 - h2
    r8 = min(b9, k2)
    r9 = max(g3, l4)

    # Linear forms: s2+s4+s6+s7-s0-s8, s1+s4+s5+s7-s0-s8, s1+s2+s9-s0, s3+s4+s5+s9-s0-s8, s1+s4+s5+s6-s0-s8, s2+s5+s6+s7-s0-s8, s2+s4+s6+s9-s0-s8, s1+s3+s6+s9-s0.
    # Combine branches by max.
    # Combine values by addition.
    # Used in later blocks: t0, t1, t2, t3, t4, t5, t6, t7, t8, t9.
    t0 = l7 - s9
    t1 = j0 - s6
    t2 = j5 - s5
    t3 = j4 - s6
    t4 = s4 + l9
    t5 = j0 - s7
    t6 = j8 - s8
    t7 = j2 - s8
    t8 = s3 + k9
    t9 = max(l4, m1)

    # Linear forms: s1+s2+s7+s9-s0-s8, s1+s5+s6+s7-s0-s8, s3+s5+s6+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: u0, u1, u2, u3, u4, u5, u6, u7, u8, u9.
    u0 = l8 - s8
    u1 = max(j8, g6)
    u2 = min(k3, a9)
    u3 = j0 - s4
    u4 = min(s4, m6)
    u5 = min(b8, m7)
    u6 = max(k8, h7)
    u7 = j4 - s4
    u8 = max(e6, m8)
    u9 = min(e6, m8)

    # Linear forms: s3+s4+s5+s6-s0, s1+s2+s4+s9-s0-s8, s1+s2+s7-s0, s3+s4+s5+s6-s0-s8, s1+s3+s6+s7-s0, s1+s4+s5-s0-s8, s4+s6+s7+s9-s0-s8, s3+s5+s6+s7-s0-s8.
    # Combine branches by min.
    # Used in later blocks: v0, v1, v2, v3, v4, v5, v6, v7, v8, v9.
    v0 = s4 + k8
    v1 = k5 - s8
    v2 = l8 - s9
    v3 = j4 - s9
    v4 = s1 + j6
    v5 = j0 - b0
    v6 = min(g5, j3)
    v7 = j9 - s1
    v8 = min(f3, l4)
    v9 = n4 - s8

    # Linear forms: s2+s5+s6+s9-s0-s8, s1+s7-s8, s3+s4+s5-s0, s1+s5-s8, s1+s3+s6+s7+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: w0, w1, w2, w3, w4, w5, w6, w7, w8, w9.
    w0 = min(m1, h9)
    w1 = k3 - s7
    w2 = j9 - f6
    w3 = min(b1, m5)
    w4 = max(c2, n0)
    w5 = min(a9, l7)
    w6 = max(s3, n2)
    w7 = j4 - b7
    w8 = j0 - h6
    w9 = c2 + l5

    # Linear forms: s2+s3+s6+s7-s0, s3+s4+s5+s7-s0-s8, s1+s6-s8, s1+s2+s5-s0, s1+s2+s6+s7-s0, s1+s3+s5-s0-s8, s1+s2+s3+s4+s5+s6+s7+s9-s0-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: x0, x1, x2, x3, x4, x5, x6, x7, x8, x9.
    x0 = s2 + j6
    x1 = k6 - s9
    x2 = j9 - c8
    x3 = j5 - s9
    x4 = s1 + n7
    x5 = max(b6, n3)
    x6 = o3 - s8
    x7 = max(b8, o5)
    x8 = min(b9, o6)
    x9 = j0 + o7

    # Linear forms: s1+s2+s9-s0-s8, s1+s3+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: y0, y1, y2, y3, y4, y5, y6, y7, y8, y9.
    y0 = min(p0, c1)
    y1 = max(c2, p3)
    y2 = p0 - s5
    y3 = min(p4, p5)
    y4 = max(p7, p8)
    y5 = max(b3, q0)
    y6 = max(q1, g7)
    y7 = max(q1, c3)
    y8 = q0 - s8
    y9 = min(g1, q4)

    # Linear forms: s2+s3+s6+s9-s0-s8, s2+s3+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: z0, z1, z2, z3, z4, z5, z6, z7, z8, z9.
    z0 = p1 - s7
    z1 = min(e7, q5)
    z2 = min(s6, o8)
    z3 = max(o7, q6)
    z4 = q7 - s5
    z5 = min(b9, q9)
    z6 = max(o6, r0)
    z7 = max(k1, r1)
    z8 = max(q8, d5)
    z9 = max(o7, l1)

    # Linear forms: s1+s2+s5+s7-s0-s8, s2+s3+s5+s6-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: aa0, aa1, aa2, aa3, aa4, aa5, aa6, aa7, aa8, aa9.
    aa0 = min(c0, r2)
    aa1 = max(e7, r2)
    aa2 = c5 + r3
    aa3 = max(d4, p9)
    aa4 = q7 - s8
    aa5 = max(q9, l3)
    aa6 = max(a5, o5)
    aa7 = min(e5, r6)
    aa8 = max(l4, r7)
    aa9 = max(r4, l5)

    # Linear forms: s1+s2+s6+s9-s0-s8, s1+s3+s6+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ab0, ab1, ab2, ab3, ab4, ab5, ab6, ab7, ab8, ab9.
    ab0 = min(j7, r8)
    ab1 = max(f6, p4)
    ab2 = b7 + r3
    ab3 = max(t2, t3)
    ab4 = min(g2, t4)
    ab5 = min(b0, t5)
    ab6 = max(r9, m0)
    ab7 = max(f7, t6)
    ab8 = min(t7, r6)
    ab9 = t8 - s8

    # Linear forms: s6+s7+s8+s9-s0, s1+s2+s3+s4+s5+s7-s0-s0.
    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: ac0, ac1, ac2, ac3, ac4, ac5, ac6, ac7, ac8, ac9.
    ac0 = min(d6, p4)
    ac1 = max(l3, t9)
    ac2 = max(s9, r2)
    ac3 = min(i9, p8)
    ac4 = h1 - p4
    ac5 = max(t6, i0)
    ac6 = f9 + p9
    ac7 = s9 + t9
    ac8 = max(o6, m3)
    ac9 = max(p9, m4)

    # Linear forms: s2+s3+s6+s7-s0-s8, s1+s2+s4-s0-s8.
    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: ad0, ad1, ad2, ad3, ad4, ad5, ad6, ad7, ad8, ad9.
    ad0 = max(o4, e6)
    ad1 = p1 - s9
    ad2 = max(i1, t7)
    ad3 = min(p1, d7)
    ad4 = u8 - s8
    ad5 = u9 - s9
    ad6 = max(e2, q7)
    ad7 = q5 - s8
    ad8 = max(t2, n1)
    ad9 = max(l8, v0)

    # Linear forms: s1+s3+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: ae0, ae1, ae2, ae3, ae4, ae5, ae6, ae7, ae8, ae9.
    ae0 = min(n3, v1)
    ae1 = t8 - s9
    ae2 = min(a2, v2)
    ae3 = min(s2, v4)
    ae4 = max(q1, v5)
    ae5 = min(g3, v6)
    ae6 = min(v6, v8)
    ae7 = max(g9, v9)
    ae8 = max(i2, w1)
    ae9 = max(c2, q6)

    # Linear forms: s1+s2+s6+s7-s0-s8, s1+s3+s6+s7-s0-s8, s1+s2+s6-s0, s1+s3+s6-s0-s8, s1+s2+s3-s0.
    # Combine branches by max and min.
    # Used in later blocks: af0, af1, af2, af3, af4, af5, af6, af7, af8, af9.
    af0 = min(t5, r3)
    af1 = c3 + r3
    af2 = w9 - s9
    af3 = max(p9, n1)
    af4 = s6 + r3
    af5 = max(g4, u1)
    af6 = max(j3, x1)
    af7 = max(p7, c2)
    af8 = w9 - a1
    af9 = s3 + r3

    # Linear forms: s1+s2+s3+s9-s0, s1+s2+s3+s7-s0-s8, s1+s2+s3+s4+s5+s6+s7-s0-s0-s8, s2+s3+s4+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ag0, ag1, ag2, ag3, ag4, ag5, ag6, ag7, ag8, ag9.
    ag0 = s1 + o7
    ag1 = c4 + r3
    ag2 = min(x3, x5)
    ag3 = min(b7, t8)
    ag4 = o3 + t0
    ag5 = max(q3, n6)
    ag6 = max(s1, r1)
    ag7 = min(b4, x8)
    ag8 = x9 - j1
    ag9 = max(d0, y0)

    # Linear forms: s2+s3+s5+s7-s0-s8, s2+s3+s4-s0.
    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: ah0, ah1, ah2, ah3, ah4, ah5, ah6, ah7, ah8, ah9.
    ah0 = max(c2, y2)
    ah1 = min(s1, y5)
    ah2 = max(k4, y7)
    ah3 = max(c3, y8)
    ah4 = s1 + y9
    ah5 = max(b8, z0)
    ah6 = max(z2, k6)
    ah7 = x9 - i7
    ah8 = max(s3, z5)
    ah9 = x9 - k0

    # Linear forms: s1+s3+s4-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ai0, ai1, ai2, ai3, ai4, ai5, ai6, ai7, ai8, ai9.
    ai0 = x9 - h3
    ai1 = max(y2, r4)
    ai2 = min(aa4, d7)
    ai3 = min(z0, l2)
    ai4 = min(e8, aa5)
    ai5 = max(y1, h5)
    ai6 = max(y2, r5)
    ai7 = min(s2, aa9)
    ai8 = max(f0, z0)
    ai9 = min(r9, ab1)

    # Linear forms: s1+s2+s6-s0-s8, s2+s4+s5+s7-s0-s8, s2+s4+s5+s6-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: aj0, aj1, aj2, aj3, aj4, aj5, aj6, aj7, aj8, aj9.
    aj0 = ab2 - s9
    aj1 = min(y4, l8)
    aj2 = min(ab3, ab4)
    aj3 = s9 + ab5
    aj4 = max(g8, z0)
    aj5 = x9 - t8
    aj6 = max(e3, ab9)
    aj7 = min(z6, ac0)
    aj8 = x9 - k2
    aj9 = min(z0, t1)

    # Linear forms: s1+s2+s3-s0-s8, s2+s5-s8, s1+s3+s4+s9-s0-s8, s2+s3+s4+s5-s0-s8, s2+s3+s4+s6-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ak0, ak1, ak2, ak3, ak4, ak5, ak6, ak7, ak8, ak9.
    ak0 = x9 - e4
    ak1 = h3 - ac4
    ak2 = max(y3, m2)
    ak3 = min(ab2, ac3)
    ak4 = x9 - j8
    ak5 = max(ac5, ac6)
    ak6 = min(ab9, ac7)
    ak7 = max(t0, ac8)
    ak8 = x9 - l2
    ak9 = x9 - e8

    # Linear forms: s1+s3+s4-s0, s2+s3+s4+s7-s0-s8.
    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: al0, al1, al2, al3, al4, al5, al6, al7, al8, al9.
    al0 = max(a5, ad1)
    al1 = x9 - k3
    al2 = x9 - l6
    al3 = min(r5, ad3)
    al4 = max(ad4, ad5)
    al5 = max(c4, ad2)
    al6 = min(y3, m9)
    al7 = min(y1, t2)
    al8 = min(k7, ad6)
    al9 = ad8 - s9

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: am0, am1, am2, am3, am4, am5, am6, am7, am8, am9.
    am0 = min(n2, ad9)
    am1 = x9 - ae0
    am2 = min(a0, ae2)
    am3 = min(aa8, n2)
    am4 = max(x8, r3)
    am5 = min(a6, aa7)
    am6 = max(s1, ae5)
    am7 = min(a3, ad1)
    am8 = min(o6, aa6)
    am9 = min(g8, ae7)

    # Combine branches by max and min.
    # Used in later blocks: an0, an1, an2, an3, an4, an5, an6, an7, an8, an9.
    an0 = max(w0, ae8)
    an1 = min(e6, ac9)
    an2 = min(ac2, n5)
    an3 = min(z7, w3)
    an4 = min(af1, c6)
    an5 = min(ad2, w7)
    an6 = min(z5, n8)
    an7 = max(f9, z5)
    an8 = min(g9, ad7)
    an9 = max(z5, af2)

    # Combine branches by max and min.
    # Used in later blocks: ao0, ao1, ao2, ao3, ao4, ao5, ao6, ao7, ao8, ao9.
    ao0 = min(a4, af3)
    ao1 = max(m7, ad1)
    ao2 = max(y4, q0)
    ao3 = min(z4, v0)
    ao4 = min(aa3, af6)
    ao5 = min(m7, ad8)
    ao6 = max(y9, w7)
    ao7 = min(e4, ag0)
    ao8 = max(i3, ag1)
    ao9 = min(af2, r0)

    # Linear forms: s1+s3+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ap0, ap1, ap2, ap3, ap4, ap5, ap6, ap7, ap8, ap9.
    ap0 = s5 + y8
    ap1 = max(ac4, ag6)
    ap2 = max(f7, ag7)
    ap3 = min(b9, ag8)
    ap4 = min(ag7, j2)
    ap5 = min(o9, ag9)
    ap6 = max(ah0, y3)
    ap7 = min(y4, ag8)
    ap8 = min(b1, ah1)
    ap9 = max(k3, ah2)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: aq0, aq1, aq2, aq3, aq4, aq5, aq6, aq7, aq8, aq9.
    aq0 = min(ah4, ah5)
    aq1 = max(a4, ah7)
    aq2 = max(q8, ah8)
    aq3 = min(ah9, z7)
    aq4 = min(e2, ah9)
    aq5 = max(ah5, aa0)
    aq6 = max(g1, ai0)
    aq7 = min(ag8, aa1)
    aq8 = ah6 - c7
    aq9 = min(ai8, ab0)

    # Combine branches by max and min.
    # Used in later blocks: ar0, ar1, ar2, ar3, ar4, ar5, ar6, ar7, ar8, ar9.
    ar0 = max(ai1, ai9)
    ar1 = max(k1, aj0)
    ar2 = max(ai6, t0)
    ar3 = max(ab3, aj1)
    ar4 = min(q8, aj3)
    ar5 = min(d7, aj4)
    ar6 = max(ah3, d9)
    ar7 = max(o7, aj5)
    ar8 = min(aj6, aj7)
    ar9 = max(y2, aj8)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: at0, at1, at2, at3, at4, at5, at6, at7, at8, at9.
    at0 = max(aj8, aj7)
    at1 = x9 - aj9
    at2 = min(z3, ai8)
    at3 = min(ak0, ak1)
    at4 = min(q6, ak2)
    at5 = min(ag7, t7)
    at6 = min(ak4, l1)
    at7 = max(ak7, ac9)
    at8 = max(s3, aj0)
    at9 = max(h5, ak9)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: au0, au1, au2, au3, au4, au5, au6, au7, au8, au9.
    au0 = max(b5, al1)
    au1 = min(aj3, u5)
    au2 = min(ak4, al2)
    au3 = aj6 - s9
    au4 = min(ah1, al5)
    au5 = min(ai9, al6)
    au6 = min(t4, al8)
    au7 = max(ad7, al9)
    au8 = min(z7, ak8)
    au9 = min(e7, ak9)

    # Combine branches by max and min.
    # Used in later blocks: av0, av1, av2, av3, av4, av5, av6, av7, av8, av9.
    av0 = min(ab9, ai1)
    av1 = min(y4, ah8)
    av2 = min(p7, al2)
    av3 = min(ac8, am6)
    av4 = max(aj0, ae6)
    av5 = max(g1, al9)
    av6 = min(aa7, am8)
    av7 = min(ae7, an0)
    av8 = min(n6, an3)
    av9 = max(al9, w6)

    # Combine branches by max and min.
    # Used in later blocks: aw0, aw1, aw2, aw3, aw4, aw5, aw6, aw7, aw8, aw9.
    aw0 = max(q4, an5)
    aw1 = min(al4, an6)
    aw2 = min(w9, an9)
    aw3 = min(p8, al0)
    aw4 = min(ao1, af4)
    aw5 = max(ah7, m8)
    aw6 = max(ah5, aj7)
    aw7 = max(ah5, ae2)
    aw8 = max(al8, x0)
    aw9 = max(ag9, x0)

    # Combine branches by max and min.
    # Used in later blocks: ax0, ax1, ax2, ax3, ax4, ax5, ax6, ax7, ax8, ax9.
    ax0 = max(ah9, o1)
    ax1 = min(j4, ak3)
    ax2 = max(af9, ao7)
    ax3 = min(o2, ao8)
    ax4 = min(ah7, n2)
    ax5 = min(q6, ah7)
    ax6 = max(ag3, ap0)
    ax7 = max(ah9, ap1)
    ax8 = min(i9, ap3)
    ax9 = min(o8, ap5)

    # Combine branches by max and min.
    # Used in later blocks: ay0, ay1, ay2, ay3, ay4, ay5, ay6, ay7, ay8, ay9.
    ay0 = min(ap5, p2)
    ay1 = min(g4, ap6)
    ay2 = min(c2, ap7)
    ay3 = min(p9, ap8)
    ay4 = min(ap2, e9)
    ay5 = max(s6, ap3)
    ay6 = min(ah3, aq0)
    ay7 = min(i9, aq1)
    ay8 = min(ap3, d6)
    ay9 = min(o4, aq2)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: az0, az1, az2, az3, az4, az5, az6, az7, az8, az9.
    az0 = min(aq4, z8)
    az1 = min(aq5, f2)
    az2 = max(e8, aq6)
    az3 = max(aq7, aa2)
    az4 = min(aq8, d8)
    az5 = max(q0, aq9)
    az6 = ap9 - c7
    az7 = min(a0, ar1)
    az8 = min(e9, ar3)
    az9 = min(aj2, ar4)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: ba0, ba1, ba2, ba3, ba4, ba5, ba6, ba7, ba8, ba9.
    ba0 = min(ar5, ab6)
    ba1 = ar6 - s6
    ba2 = min(l3, ar9)
    ba3 = min(p7, at0)
    ba4 = min(ac2, at1)
    ba5 = min(aq8, at3)
    ba6 = min(ab9, ap3)
    ba7 = max(a3, at5)
    ba8 = min(r3, ar9)
    ba9 = min(at6, ak5)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: bb0, bb1, bb2, bb3, bb4, bb5, bb6, bb7, bb8, bb9.
    bb0 = min(z7, at7)
    bb1 = min(ap8, at8)
    bb2 = min(aq5, ad0)
    bb3 = s9 + ap8
    bb4 = min(ak8, at9)
    bb5 = max(b0, au1)
    bb6 = min(a1, at4)
    bb7 = min(au2, al3)
    bb8 = min(au3, u6)
    bb9 = min(q8, au4)

    # Combine branches by max and min.
    # Used in later blocks: bc0, bc1, bc2, bc3, bc4, bc5, bc6, bc7, bc8, bc9.
    bc0 = min(au6, u2)
    bc1 = max(n0, au6)
    bc2 = max(au7, am0)
    bc3 = min(ap5, k5)
    bc4 = max(ac1, au8)
    bc5 = max(au8, au2)
    bc6 = max(z5, av0)
    bc7 = min(a4, aq5)
    bc8 = max(g7, av1)
    bc9 = max(ae4, av2)

    # Combine branches by max and min.
    # Used in later blocks: bd0, bd1, bd2, bd3, bd4, bd5, bd6, bd7, bd8, bd9.
    bd0 = min(ap7, am5)
    bd1 = min(av5, av6)
    bd2 = max(aq4, l9)
    bd3 = max(ar2, av8)
    bd4 = max(aw1, n9)
    bd5 = min(j2, aq9)
    bd6 = min(ak6, ar9)
    bd7 = min(a4, aw3)
    bd8 = min(ao0, aw4)
    bd9 = min(e0, aw5)

    # Combine branches by max and min.
    # Used in later blocks: be0, be1, be2, be3, be4, be5, be6, be7, be8, be9.
    be0 = min(u0, aw3)
    be1 = max(u3, au3)
    be2 = min(ap2, i0)
    be3 = min(z9, aw3)
    be4 = min(aj3, aq9)
    be5 = min(ar6, af8)
    be6 = min(ax0, ax1)
    be7 = min(ap5, ax2)
    be8 = max(r0, aq5)
    be9 = max(ax5, ag4)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: bf0, bf1, bf2, bf3, bf4, bf5, bf6, bf7, bf8, bf9.
    bf0 = ax7 - s8
    bf1 = max(ap2, ax8)
    bf2 = s7 + ax9
    bf3 = p1 - ay0
    bf4 = max(y1, ay1)
    bf5 = max(ay2, k1)
    bf6 = min(ay5, q3)
    bf7 = max(ay6, z1)
    bf8 = max(k3, ay2)
    bf9 = min(z4, ay9)

    # Combine branches by max and min.
    # Used in later blocks: bg0, bg1, bg2, bg3, bg4, bg5, bg6, bg7, bg8, bg9.
    bg0 = min(e9, ax8)
    bg1 = max(x6, az0)
    bg2 = max(z9, az1)
    bg3 = min(ay5, aq4)
    bg4 = min(x8, az2)
    bg5 = max(ax9, az3)
    bg6 = min(q2, az4)
    bg7 = min(ai7, az5)
    bg8 = max(c7, az6)
    bg9 = min(ay8, l6)

    # Combine branches by max and min.
    # Used in later blocks: bh0, bh1, bh2, bh3, bh4, bh5, bh6, bh7, bh8, bh9.
    bh0 = max(az7, ar2)
    bh1 = max(z8, az8)
    bh2 = min(ay4, az9)
    bh3 = max(aa5, ba0)
    bh4 = max(ba1, ab8)
    bh5 = max(o7, ba3)
    bh6 = max(ba4, at2)
    bh7 = max(d0, ax8)
    bh8 = min(ai9, ba5)
    bh9 = min(aj1, ba6)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: bi0, bi1, bi2, bi3, bi4, bi5, bi6, bi7, bi8, bi9.
    bi0 = az3 - s7
    bi1 = min(ab0, ba9)
    bi2 = min(bb0, bb1)
    bi3 = min(b9, bb3)
    bi4 = max(u3, bb4)
    bi5 = min(s3, bb5)
    bi6 = min(ay4, x7)
    bi7 = max(ai1, bb6)
    bi8 = max(az7, m0)
    bi9 = max(t7, bb7)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: bj0, bj1, bj2, bj3, bj4, bj5, bj6, bj7, bj8, bj9.
    bj0 = max(bb8, u7)
    bj1 = max(s4, bb9)
    bj2 = min(p3, az2)
    bj3 = max(ba1, au5)
    bj4 = min(x8, bc1)
    bj5 = max(bc3, am1)
    bj6 = min(ae1, bc4)
    bj7 = max(t1, ba8)
    bj8 = h1 - ba7
    bj9 = min(am4, bc8)

    # Combine branches by max and min.
    # Used in later blocks: bk0, bk1, bk2, bk3, bk4, bk5, bk6, bk7, bk8, bk9.
    bk0 = max(ai6, ba5)
    bk1 = max(g0, bd0)
    bk2 = min(an0, bd0)
    bk3 = min(aa8, bb8)
    bk4 = max(o3, az7)
    bk5 = min(al3, bd2)
    bk6 = min(ac2, bd3)
    bk7 = min(aw0, bd4)
    bk8 = max(ah1, bd5)
    bk9 = min(k0, ay6)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: bl0, bl1, bl2, bl3, bl4, bl5, bl6, bl7, bl8, bl9.
    bl0 = min(ba4, t8)
    bl1 = max(aj5, bd6)
    bl2 = min(ay8, be0)
    bl3 = s8 + bb4
    bl4 = max(ae3, be2)
    bl5 = max(ba9, be4)
    bl6 = max(y2, ba7)
    bl7 = min(t2, bd3)
    bl8 = max(p3, ay3)
    bl9 = max(ay2, n4)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: bm0, bm1, bm2, bm3, bm4, bm5, bm6, bm7, bm8, bm9.
    bm0 = max(aa2, ay0)
    bm1 = max(be7, ax3)
    bm2 = min(m5, be9)
    bm3 = x9 - ba9
    bm4 = min(x7, bf1)
    bm5 = min(o4, bf2)
    bm6 = min(bf4, p6)
    bm7 = min(ap9, bf6)
    bm8 = min(bf7, ah6)
    bm9 = min(bf8, z3)

    # Combine branches by max and min.
    # Used in later blocks: bn0, bn1, bn2, bn3, bn4, bn5, bn6, bn7, bn8, bn9.
    bn0 = max(ay8, bf9)
    bn1 = max(z6, bg0)
    bn2 = min(ay8, bg1)
    bn3 = min(s4, bg3)
    bn4 = min(b4, bg5)
    bn5 = max(f0, bf3)
    bn6 = min(i6, bg8)
    bn7 = max(bh0, t1)
    bn8 = max(r3, bh2)
    bn9 = max(ai3, bh3)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: bo0, bo1, bo2, bo3, bo4, bo5, bo6, bo7, bo8, bo9.
    bo0 = max(bh4, ar7)
    bo1 = min(ab1, bh6)
    bo2 = min(e3, bh7)
    bo3 = min(bf2, u0)
    bo4 = min(ay2, bh9)
    bo5 = min(r7, bi0)
    bo6 = bg5 - s5
    bo7 = max(az4, bi2)
    bo8 = max(bf8, bb2)
    bo9 = max(l6, bi4)

    # Combine branches by max and min.
    # Used in later blocks: bp0, bp1, bp2, bp3, bp4, bp5, bp6, bp7, bp8, bp9.
    bp0 = min(bh7, al0)
    bp1 = min(bf2, u4)
    bp2 = max(bi5, bh4)
    bp3 = max(ad2, bi6)
    bp4 = min(bi7, bi8)
    bp5 = min(bj0, al4)
    bp6 = max(az5, bj2)
    bp7 = min(bg8, bj3)
    bp8 = min(bi0, al7)
    bp9 = min(aj3, bj4)

    # Combine branches by max and min.
    # Used in later blocks: bq0, bq1, bq2, bq3, bq4, bq5, bq6, bq7, bq8, bq9.
    bq0 = min(bc2, bj5)
    bq1 = max(z8, bj6)
    bq2 = min(ah0, bh5)
    bq3 = max(l0, bh3)
    bq4 = max(bi0, v3)
    bq5 = min(g0, bj8)
    bq6 = max(bj8, ae3)
    bq7 = max(bi1, bj1)
    bq8 = min(s3, bk0)
    bq9 = max(bg4, bg9)

    # Combine branches by max and min.
    # Used in later blocks: br0, br1, br2, br3, br4, br5, br6, br7, br8, br9.
    br0 = min(bk1, av3)
    br1 = max(t3, bh8)
    br2 = max(bk0, am7)
    br3 = min(bj0, av7)
    br4 = min(bf7, bj1)
    br5 = max(bi5, w4)
    br6 = max(g4, bh3)
    br7 = min(j6, bi5)
    br8 = min(c7, bi0)
    br9 = min(bl1, aw2)

    # Combine branches by max and min.
    # Used in later blocks: bt0, bt1, bt2, bt3, bt4, bt5, bt6, bt7, bt8, bt9.
    bt0 = min(am8, bl2)
    bt1 = max(d8, bk0)
    bt2 = min(bi0, aw7)
    bt3 = min(ai0, bj6)
    bt4 = min(ah7, bg7)
    bt5 = min(aw9, bl6)
    bt6 = min(bg9, ac9)
    bt7 = max(bi5, bh3)
    bt8 = max(bi0, i0)
    bt9 = max(an3, bk6)

    # Combine branches by max and min.
    # Used in later blocks: bu0, bu1, bu2, bu3, bu4, bu5, bu6, bu7, bu8, bu9.
    bu0 = max(o4, bm4)
    bu1 = max(e3, bm5)
    bu2 = min(bm6, bf5)
    bu3 = min(bm5, bm7)
    bu4 = min(f0, bm8)
    bu5 = max(bm9, bn0)
    bu6 = min(bm9, bg2)
    bu7 = max(bn3, bg4)
    bu8 = max(q0, bn3)
    bu9 = max(ai6, bn5)

    # Combine branches by max and min.
    # Used in later blocks: bv0, bv1, bv2, bv3, bv4, bv5, bv6, bv7, bv8, bv9.
    bv0 = min(g5, bn6)
    bv1 = min(e6, bn7)
    bv2 = max(ar5, bo0)
    bv3 = max(bn5, ba2)
    bv4 = max(bh5, bo1)
    bv5 = max(ac3, bo2)
    bv6 = max(x6, bo4)
    bv7 = min(ak3, bo5)
    bv8 = max(g6, bo6)
    bv9 = min(ba7, bo0)

    # Combine branches by max and min.
    # Used in later blocks: bw0, bw1, bw2, bw3, bw4, bw5, bw6, bw7, bw8, bw9.
    bw0 = min(a2, bo7)
    bw1 = min(bo8, bi3)
    bw2 = min(ay9, bo9)
    bw3 = max(ax9, bp1)
    bw4 = min(bp3, bp4)
    bw5 = max(bm4, bi9)
    bw6 = max(c4, bp5)
    bw7 = min(bq1, v1)
    bw8 = min(bo6, bj7)
    bw9 = max(f9, bq2)

    # Combine branches by max and min.
    # Used in later blocks: bx0, bx1, bx2, bx3, bx4, bx5, bx6, bx7, bx8, bx9.
    bx0 = min(ar1, bq4)
    bx1 = min(ai1, bq6)
    bx2 = min(u3, bq9)
    bx3 = min(a4, bq1)
    bx4 = min(f8, bq5)
    bx5 = min(au3, bo6)
    bx6 = min(aj3, bm4)
    bx7 = min(br0, bk3)
    bx8 = min(ac5, br3)
    bx9 = max(ab2, br4)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: by0, by1, by2, by3, by4, by5, by6, by7, by8, by9.
    by0 = max(f7, bo5)
    by1 = max(g1, bq8)
    by2 = s8 + br9
    by3 = max(br9, be3)
    by4 = min(bn0, bl5)
    by5 = max(ar0, bp2)
    by6 = min(bp8, bq3)
    by7 = min(bq9, w5)
    by8 = min(m7, bt5)
    by9 = max(bb5, bq2)

    # Combine branches by max and min.
    # Used in later blocks: bz0, bz1, bz2, bz3, bz4, bz5, bz6, bz7, bz8, bz9.
    bz0 = max(bn2, p9)
    bz1 = max(bo2, ax6)
    bz2 = min(bu0, ap4)
    bz3 = max(bf3, bu2)
    bz4 = min(q2, bu3)
    bz5 = max(bu4, ay7)
    bz6 = min(bf6, bu5)
    bz7 = max(f9, bu6)
    bz8 = max(i5, bu7)
    bz9 = max(z4, bu4)

    # Combine branches by max and min.
    # Used in later blocks: ca0, ca1, ca2, ca3, ca4, ca5, ca6, ca7, ca8, ca9.
    ca0 = min(a3, bu8)
    ca1 = max(p9, bu9)
    ca2 = max(bg7, bv0)
    ca3 = min(bv1, bh1)
    ca4 = min(bv2, ar8)
    ca5 = min(bv4, bv5)
    ca6 = max(bv6, bv7)
    ca7 = min(bv8, ba0)
    ca8 = max(bh5, bv9)
    ca9 = min(bu9, ba8)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: cb0, cb1, cb2, cb3, cb4, cb5, cb6, cb7, cb8, cb9.
    cb0 = max(ah0, bw0)
    cb1 = min(bw1, bw2)
    cb2 = s5 + bw3
    cb3 = max(bn6, bw6)
    cb4 = min(ak7, bw1)
    cb5 = min(bw7, au9)
    cb6 = min(aq3, bv1)
    cb7 = min(bh5, bw9)
    cb8 = max(bc7, bx0)
    cb9 = max(h2, bx1)

    # Combine branches by max and min.
    # Used in later blocks: cc0, cc1, cc2, cc3, cc4, cc5, cc6, cc7, cc8, cc9.
    cc0 = max(bx2, bc9)
    cc1 = min(bv4, br2)
    cc2 = max(bx4, bd1)
    cc3 = min(bw6, am9)
    cc4 = max(ah0, bx5)
    cc5 = min(bx8, br0)
    cc6 = max(bu3, aq9)
    cc7 = max(bw5, bk4)
    cc8 = max(x8, bu8)
    cc9 = max(bu8, an4)

    # Combine branches by max and min.
    # Used in later blocks: cd0, cd1, cd2, cd3, cd4, cd5, cd6, cd7, cd8, cd9.
    cd0 = min(bw9, br6)
    cd1 = max(k2, by2)
    cd2 = min(bx9, bd8)
    cd3 = max(p0, bx9)
    cd4 = max(a2, bw5)
    cd5 = min(bu6, at6)
    cd6 = max(bi5, by8)
    cd7 = max(bu4, bc2)
    cd8 = max(by8, x4)
    cd9 = min(ak5, by7)

    # Combine branches by max and min.
    # Used in later blocks: ce0, ce1, ce2, ce3, ce4, ce5, ce6, ce7, ce8, ce9.
    ce0 = max(f1, bw7)
    ce1 = min(bf3, by9)
    ce2 = min(bz2, bu1)
    ce3 = max(bz3, ay3)
    ce4 = max(y4, bz4)
    ce5 = min(bz5, k7)
    ce6 = max(a1, bz6)
    ce7 = max(q0, bz7)
    ce8 = min(bz9, bn4)
    ce9 = min(bz5, ai2)

    # Combine branches by max and min.
    # Used in later blocks: cf0, cf1, cf2, cf3, cf4, cf5, cf6, cf7, cf8, cf9.
    cf0 = max(ca0, aa6)
    cf1 = min(ai5, ca1)
    cf2 = min(aa8, ca2)
    cf3 = max(a5, ca3)
    cf4 = max(ac1, ca5)
    cf5 = max(bo3, ca6)
    cf6 = max(r3, ca7)
    cf7 = max(bg6, ca9)
    cf8 = min(z3, cb0)
    cf9 = max(bz7, cb1)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: cg0, cg1, cg2, cg3, cg4, cg5, cg6, cg7, cg8, cg9.
    cg0 = m5 + cb2
    cg1 = f4 + cb2
    cg2 = max(bz2, bi1)
    cg3 = max(bz7, bc0)
    cg4 = max(bq0, cb5)
    cg5 = min(e6, bz4)
    cg6 = max(ab9, cb6)
    cg7 = max(y6, cb7)
    cg8 = min(bq3, cb8)
    cg9 = max(cc0, bc6)

    # Combine branches by max and min.
    # Used in later blocks: ch0, ch1, ch2, ch3, ch4, ch5, ch6, ch7, ch8, ch9.
    ch0 = max(ah2, cc1)
    ch1 = min(cc2, cc3)
    ch2 = min(h1, cc4)
    ch3 = min(cc4, bx6)
    ch4 = max(ca3, ae9)
    ch5 = max(cc5, cc6)
    ch6 = min(d2, cc7)
    ch7 = min(cb2, af0)
    ch8 = min(br5, cc8)
    ch9 = max(cc5, cb9)

    # Combine branches by max and min.
    # Used in later blocks: ci0, ci1, ci2, ci3, ci4, ci5, ci6, ci7, ci8, ci9.
    ci0 = max(c5, cd2)
    ci1 = min(cd3, bd9)
    ci2 = min(q9, cc1)
    ci3 = min(cd4, bt1)
    ci4 = max(bz2, ba7)
    ci5 = max(a2, cd5)
    ci6 = max(cb1, af0)
    ci7 = min(y7, cb7)
    ci8 = min(bz3, af5)
    ci9 = min(cc8, bl7)

    # Combine branches by max and min.
    # Used in later blocks: cj0, cj1, cj2, cj3, cj4, cj5, cj6, cj7, cj8, cj9.
    cj0 = min(ae2, cd6)
    cj1 = min(cd8, bm1)
    cj2 = max(m6, cb8)
    cj3 = min(t5, cc0)
    cj4 = min(e1, ce0)
    cj5 = max(ce2, ce3)
    cj6 = min(ce5, bm6)
    cj7 = min(ce6, bn1)
    cj8 = min(l0, ce7)
    cj9 = min(ce8, ca0)

    # Combine branches by max and min.
    # Used in later blocks: ck0, ck1, ck2, ck3, ck4, ck5, ck6, ck7, ck8, ck9.
    ck0 = max(aa3, ce9)
    ck1 = min(cf0, cf1)
    ck2 = max(aa7, cf2)
    ck3 = max(ce8, ab7)
    ck4 = min(l4, cf5)
    ck5 = max(bu3, cf6)
    ck6 = min(cf0, bg9)
    ck7 = max(bo1, cf8)
    ck8 = min(cf9, bp0)
    ck9 = max(ak4, cg0)

    # Combine branches by max and min.
    # Used in later blocks: cl0, cl1, cl2, cl3, cl4, cl5, cl6, cl7, cl8, cl9.
    cl0 = min(cg1, au0)
    cl1 = min(bw5, cg2)
    cl2 = min(ai4, cg3)
    cl3 = min(z8, cg3)
    cl4 = max(bc6, cg5)
    cl5 = min(ce4, bg0)
    cl6 = max(z3, cg7)
    cl7 = max(bu9, cg8)
    cl8 = min(cf2, bh8)
    cl9 = min(o5, cf5)

    # Combine branches by max and min.
    # Used in later blocks: cm0, cm1, cm2, cm3, cm4, cm5, cm6, cm7, cm8, cm9.
    cm0 = min(ce2, ch0)
    cm1 = min(cf6, ch1)
    cm2 = min(aj2, ch2)
    cm3 = max(bb5, ch3)
    cm4 = min(bb2, ch4)
    cm5 = min(ch5, an1)
    cm6 = min(ch6, bx9)
    cm7 = max(j8, ch8)
    cm8 = max(x7, ch6)
    cm9 = min(ci0, ci1)

    # Combine branches by max and min.
    # Used in later blocks: cn0, cn1, cn2, cn3, cn4, cn5, cn6, cn7, cn8, cn9.
    cn0 = max(bw5, ci2)
    cn1 = max(cb9, cg8)
    cn2 = min(ao2, ci4)
    cn3 = min(a7, ci6)
    cn4 = min(ch8, bp9)
    cn5 = min(ch2, be6)
    cn6 = max(cg4, an4)
    cn7 = max(s5, ch8)
    cn8 = max(p0, cj4)
    cn9 = min(cj6, cj7)

    # Combine branches by max and min.
    # Used in later blocks: co0, co1, co2, co3, co4, co5, co6, co7, co8, co9.
    co0 = max(cj8, bz8)
    co1 = min(ai1, ck0)
    co2 = max(ai4, ck1)
    co3 = min(f3, ck2)
    co4 = min(ck3, bh0)
    co5 = min(q1, ck4)
    co6 = max(ar9, ck5)
    co7 = max(ak6, ck6)
    co8 = min(bf8, ck7)
    co9 = min(u2, ck8)

    # Combine branches by max and min.
    # Used in later blocks: cp0, cp1, cp2, cp3, cp4, cp5, cp6, cp7, cp8, cp9.
    cp0 = min(ck9, cl0)
    cp1 = max(cl1, cb3)
    cp2 = min(bp8, cl2)
    cp3 = min(cb4, cl3)
    cp4 = min(cl4, cl5)
    cp5 = min(ak6, ck7)
    cp6 = min(bg3, cl6)
    cp7 = min(bq5, cl8)
    cp8 = max(o6, cm4)
    cp9 = min(ba6, cm8)

    # Combine branches by max and min.
    # Used in later blocks: cq0, cq1, cq2, cq3, cq4, cq5, cq6, cq7, cq8, cq9.
    cq0 = max(ak8, ck8)
    cq1 = max(cl8, an7)
    cq2 = max(al1, cm8)
    cq3 = max(bp7, cm4)
    cq4 = min(ce9, cm9)
    cq5 = min(cn0, aw6)
    cq6 = min(ae2, cn1)
    cq7 = max(r4, cm5)
    cq8 = max(cn3, bt5)
    cq9 = max(ce7, ck1)

    # Combine branches by max and min.
    # Used in later blocks: cr0, cr1, cr2, cr3, cr4, cr5, cr6, cr7, cr8, cr9.
    cr0 = min(ck2, m8)
    cr1 = min(z9, cm8)
    cr2 = max(a3, cm4)
    cr3 = max(v0, cl6)
    cr4 = min(by9, cn6)
    cr5 = min(cn7, bz0)
    cr6 = min(aa1, cn8)
    cr7 = max(cn9, aq3)
    cr8 = min(bn2, co0)
    cr9 = max(co1, bg6)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: ct0, ct1, ct2, ct3, ct4, ct5, ct6, ct7, ct8, ct9.
    ct0 = min(co3, ar0)
    ct1 = min(bn9, co4)
    ct2 = min(u1, co6)
    ct3 = min(bi1, co7)
    ct4 = min(bg3, co8)
    ct5 = cp0 - s4
    ct6 = min(bz9, cp1)
    ct7 = max(bp7, cp2)
    ct8 = max(cp3, bw5)
    ct9 = min(cp4, cg6)

    # Combine branches by max and min.
    # Used in later blocks: cu0, cu1, cu2, cu3, cu4, cu5, cu6, cu7, cu8, cu9.
    cu0 = max(ck4, cp5)
    cu1 = min(bj3, cp7)
    cu2 = max(cb9, cp7)
    cu3 = max(cp2, cl9)
    cu4 = min(v7, co5)
    cu5 = min(co1, al6)
    cu6 = min(cp8, bo2)
    cu7 = max(co5, an2)
    cu8 = min(cp8, ba3)
    cu9 = min(cb4, cp5)

    # Combine branches by max and min.
    # Used in later blocks: cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7, cv8, cv9.
    cv0 = min(co3, bh8)
    cv1 = min(cq2, cd1)
    cv2 = min(co8, cf3)
    cv3 = min(ca6, cp4)
    cv4 = min(cp1, by4)
    cv5 = max(ae0, cq6)
    cv6 = min(cf0, cq7)
    cv7 = min(ah9, cq9)
    cv8 = max(ab2, cq6)
    cv9 = max(cr0, cj0)

    # Combine branches by max and min.
    # Used in later blocks: cw0, cw1, cw2, cw3, cw4, cw5, cw6, cw7, cw8, cw9.
    cw0 = min(cm0, cr1)
    cw1 = min(cp9, cn4)
    cw2 = min(bl9, cr3)
    cw3 = min(cr5, cm3)
    cw4 = max(cd9, cr6)
    cw5 = min(ce4, cr7)
    cw6 = max(cr8, cj9)
    cw7 = min(cr9, ai3)
    cw8 = max(c0, ct0)
    cw9 = min(bn8, ct1)

    # Combine branches by max and min.
    # Used in later blocks: cx0, cx1, cx2, cx3, cx4, cx5, cx6, cx7, cx8, cx9.
    cx0 = max(co5, ct2)
    cx1 = max(a5, ct3)
    cx2 = min(ct5, cj6)
    cx3 = max(ct6, bj1)
    cx4 = max(bz3, ct7)
    cx5 = min(bp9, ct8)
    cx6 = min(ba6, cu0)
    cx7 = min(ct5, k1)
    cx8 = min(cu3, bj9)
    cx9 = max(f6, cu4)

    # Combine branches by max and min.
    # Used in later blocks: cy0, cy1, cy2, cy3, cy4, cy5, cy6, cy7, cy8, cy9.
    cy0 = max(f2, cu5)
    cy1 = min(cu5, av4)
    cy2 = max(cu6, cm5)
    cy3 = min(cu7, cm6)
    cy4 = min(cu8, by0)
    cy5 = max(q0, ct3)
    cy6 = max(cu9, cc9)
    cy7 = min(bm6, cu3)
    cy8 = max(az0, ct3)
    cy9 = min(cu7, cp9)

    # Combine branches by max and min.
    # Used in later blocks: cz0, cz1, cz2, cz3, cz4, cz5, cz6, cz7, cz8, cz9.
    cz0 = max(cv0, an8)
    cz1 = min(bj7, cv1)
    cz2 = min(cr7, cq3)
    cz3 = min(a5, ct7)
    cz4 = min(ct6, bd7)
    cz5 = min(ce5, cu0)
    cz6 = min(cu6, cq5)
    cz7 = min(bv2, cv2)
    cz8 = max(m5, cv2)
    cz9 = max(bn5, cv3)

    # Combine branches by max and min.
    # Used in later blocks: da0, da1, da2, da3, da4, da5, da6, da7, da8, da9.
    da0 = min(bb2, ct8)
    da1 = max(cb5, cv8)
    da2 = max(cw1, bt7)
    da3 = min(bo0, cv8)
    da4 = max(j0, ct5)
    da5 = max(cw5, cw6)
    da6 = max(cw7, co2)
    da7 = max(t1, cw9)
    da8 = max(at4, cx0)
    da9 = min(cx1, ct4)

    # Combine branches by max and min.
    # Used in later blocks: db0, db1, db2, db3, db4, db5, db6, db7, db8, db9.
    db0 = max(p3, cx2)
    db1 = max(aa5, cx3)
    db2 = min(bp6, cx4)
    db3 = max(l7, cx5)
    db4 = min(az8, cx6)
    db5 = max(bu3, cx1)
    db6 = max(ce8, cx7)
    db7 = max(s4, cx8)
    db8 = min(bq5, cx9)
    db9 = max(cm0, cy0)

    # Combine branches by max and min.
    # Used in later blocks: dc0, dc1, dc2, dc3, dc4, dc5, dc6, dc7, dc8, dc9.
    dc0 = max(ad7, cy1)
    dc1 = min(cy2, cy3)
    dc2 = max(bb5, cx5)
    dc3 = min(j8, cy6)
    dc4 = min(ac8, cx6)
    dc5 = min(bx8, cy7)
    dc6 = min(w6, cx3)
    dc7 = min(bz6, cy8)
    dc8 = max(cy9, bk9)
    dc9 = max(k6, cz4)

    # Combine branches by max and min.
    # Used in later blocks: dd0, dd1, dd2, dd3, dd4, dd5, dd6, dd7, dd8, dd9.
    dd0 = max(bn5, cy0)
    dd1 = min(cr9, cz5)
    dd2 = max(bd2, cz5)
    dd3 = max(aa9, cz6)
    dd4 = max(cw7, aj5)
    dd5 = min(s3, cz8)
    dd6 = min(cu3, cy9)
    dd7 = max(a3, da0)
    dd8 = min(cy3, bt6)
    dd9 = min(al2, da1)

    # Combine branches by max and min.
    # Used in later blocks: de0, de1, de2, de3, de4, de5, de6, de7, de8, de9.
    de0 = max(af2, cz4)
    de1 = max(bv6, cw8)
    de2 = max(cw6, be8)
    de3 = min(ay4, da5)
    de4 = min(cf3, da7)
    de5 = min(l0, da8)
    de6 = min(o7, da9)
    de7 = min(db1, db2)
    de8 = min(bj4, db3)
    de9 = max(am2, db4)

    # Combine branches by max and min.
    # Used in later blocks: df0, df1, df2, df3, df4, df5, df6, df7, df8, df9.
    df0 = min(db5, cp6)
    df1 = min(at8, db6)
    df2 = min(ak4, db7)
    df3 = min(db9, dc0)
    df4 = max(ae3, dc1)
    df5 = max(au3, dc1)
    df6 = min(cp1, dc2)
    df7 = max(dc3, bm4)
    df8 = max(ce7, dc4)
    df9 = max(aa0, dc5)

    # Combine branches by max and min.
    # Used in later blocks: dg0, dg1, dg2, dg3, dg4, dg5, dg6, dg7, dg8, dg9.
    dg0 = max(br8, dc7)
    dg1 = min(bf3, dc6)
    dg2 = min(dc9, cq4)
    dg3 = max(bz4, dc4)
    dg4 = min(ck7, dd2)
    dg5 = min(dd3, ci3)
    dg6 = max(am8, dd0)
    dg7 = min(bu7, db5)
    dg8 = max(da9, bt4)
    dg9 = max(bo5, db8)

    # Combine branches by max and min.
    # Used in later blocks: dh0, dh1, dh2, dh3, dh4, dh5, dh6, dh7, dh8, dh9.
    dh0 = min(db7, aw9)
    dh1 = max(dc6, cw9)
    dh2 = min(co9, dd2)
    dh3 = min(af7, dd9)
    dh4 = min(w9, de0)
    dh5 = max(dd9, ag2)
    dh6 = min(de2, cw3)
    dh7 = max(y6, de3)
    dh8 = max(bg9, de4)
    dh9 = max(bh8, de5)

    # Combine branches by max and min.
    # Used in later blocks: di0, di1, di2, di3, di4, di5, di6, di7, di8, di9.
    di0 = max(co5, de6)
    di1 = max(j2, de7)
    di2 = max(cw9, de8)
    di3 = min(cr7, de5)
    di4 = max(f9, df0)
    di5 = min(df1, cl7)
    di6 = max(am3, df2)
    di7 = min(db8, df3)
    di8 = min(df4, w2)
    di9 = min(df9, bk7)

    # Combine branches by max and min.
    # Used in later blocks: dj0, dj1, dj2, dj3, dj4, dj5, dj6, dj7, dj8, dj9.
    dj0 = min(x6, de6)
    dj1 = max(dg1, dg2)
    dj2 = min(dg3, dd1)
    dj3 = max(j1, dg4)
    dj4 = max(cy2, de9)
    dj5 = min(ae3, dg6)
    dj6 = min(cc1, dg7)
    dj7 = max(bq1, dg8)
    dj8 = min(df4, dc3)
    dj9 = min(ap6, df0)

    # Combine branches by max and min.
    # Used in later blocks: dk0, dk1, dk2, dk3, dk4, dk5, dk6, dk7, dk8, dk9.
    dk0 = min(m8, dh0)
    dk1 = min(cn1, dh1)
    dk2 = max(by1, dh2)
    dk3 = min(de3, bw2)
    dk4 = max(ct1, dh3)
    dk5 = min(ca3, df2)
    dk6 = max(df1, x3)
    dk7 = min(bw5, dg7)
    dk8 = min(dh7, da6)
    dk9 = min(dh8, ca4)

    # Combine branches by max and min.
    # Used in later blocks: dl0, dl1, dl2, dl3, dl4, dl5, dl6, dl7, dl8, dl9.
    dl0 = min(b0, dh9)
    dl1 = min(di0, co9)
    dl2 = min(ab0, di2)
    dl3 = max(bn5, di3)
    dl4 = min(cx0, di4)
    dl5 = max(di5, cu1)
    dl6 = max(di6, bq7)
    dl7 = min(e3, di6)
    dl8 = max(s3, di7)
    dl9 = max(bx7, di8)

    # Combine branches by max and min.
    # Used in later blocks: dm0, dm1, dm2, dm3, dm4, dm5, dm6, dm7, dm8, dm9.
    dm0 = max(p9, di4)
    dm1 = max(co9, di2)
    dm2 = max(di9, br7)
    dm3 = max(dj0, cz0)
    dm4 = min(bi9, dj2)
    dm5 = min(di1, bt0)
    dm6 = min(dj3, bl3)
    dm7 = min(dj4, dg5)
    dm8 = max(g7, dj6)
    dm9 = max(dh9, cz7)

    # Combine branches by max and min.
    # Used in later blocks: dn0, dn1, dn2, dn3, dn4, dn5, dn6, dn7, dn8, dn9.
    dn0 = min(ci5, dj7)
    dn1 = max(bh9, dj8)
    dn2 = max(au8, dj2)
    dn3 = max(di6, dd6)
    dn4 = max(bo3, dk0)
    dn5 = min(dd7, dk2)
    dn6 = max(o7, dk3)
    dn7 = min(be4, dk4)
    dn8 = min(dh8, cw0)
    dn9 = max(ap5, dk5)

    # Combine branches by max and min.
    # Used in later blocks: do0, do1, do2, do3, do4, do5, do6, do7, do8, do9.
    do0 = max(dc8, dj8)
    do1 = min(bw3, dk6)
    do2 = max(ax4, dk7)
    do3 = max(dk5, cw4)
    do4 = max(c4, dk8)
    do5 = max(dk9, bv3)
    do6 = min(ac1, dl0)
    do7 = max(cf1, dl1)
    do8 = min(ck4, dl2)
    do9 = max(dk8, bc5)

    # Combine branches by max and min.
    # Used in later blocks: dp0, dp1, dp2, dp3, dp4, dp5, dp6, dp7, dp8, dp9.
    dp0 = max(de9, dl4)
    dp1 = max(at2, dl0)
    dp2 = min(dl5, cu2)
    dp3 = min(cw8, dl6)
    dp4 = max(dl7, cg9)
    dp5 = max(dl8, cm1)
    dp6 = min(dl9, df5)
    dp7 = max(dl0, ch7)
    dp8 = max(dl8, cp3)
    dp9 = max(ce9, dm0)

    # Combine branches by max and min.
    # Used in later blocks: dq0, dq1, dq2, dq3, dq4, dq5, dq6, dq7, dq8, dq9.
    dq0 = max(dm0, bk5)
    dq1 = min(az9, dm1)
    dq2 = max(q3, dl7)
    dq3 = min(ch8, dl1)
    dq4 = max(d4, dl2)
    dq5 = min(dl8, w8)
    dq6 = min(aq6, dm3)
    dq7 = max(dd0, dm4)
    dq8 = max(z4, dm5)
    dq9 = max(bg2, dm6)

    # Combine branches by max and min.
    # Used in later blocks: dr0, dr1, dr2, dr3, dr4, dr5, dr6, dr7, dr8, dr9.
    dr0 = min(dm9, dn0)
    dr1 = min(av4, dn2)
    dr2 = min(dn3, aw8)
    dr3 = max(ah8, dl1)
    dr4 = min(d4, dn4)
    dr5 = min(dl6, bl2)
    dr6 = max(de5, dn5)
    dr7 = min(by7, dn6)
    dr8 = max(dd5, dn8)
    dr9 = max(dh4, dn9)

    # Combine branches by max and min.
    # Used in later blocks: dt0, dt1, dt2, dt3, dt4, dt5, dt6, dt7, dt8, dt9.
    dt0 = min(a0, dl3)
    dt1 = max(af1, do1)
    dt2 = min(do3, bm2)
    dt3 = min(dk8, cf6)
    dt4 = max(l2, dm6)
    dt5 = min(do4, cw8)
    dt6 = min(ai7, do6)
    dt7 = min(do7, db0)
    dt8 = min(di1, do8)
    dt9 = min(co0, do9)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: du0, du1, du2, du3, du4, du5, du6, du7, du8, du9.
    du0 = min(dl3, dp0)
    du1 = min(dp1, dp2)
    du2 = min(bq8, dp4)
    du3 = h6 + dp5
    du4 = min(n4, dp5)
    du5 = min(bq5, dp6)
    du6 = max(bw5, dp7)
    du7 = min(dp8, dc2)
    du8 = min(cm7, dp9)
    du9 = max(ba6, dq0)

    # Combine branches by max and min.
    # Used in later blocks: dv0, dv1, dv2, dv3, dv4, dv5, dv6, dv7, dv8, dv9.
    dv0 = max(dp7, dq1)
    dv1 = min(w5, dq1)
    dv2 = min(dp8, dc6)
    dv3 = min(ah0, dq2)
    dv4 = max(cx2, dq3)
    dv5 = min(ae4, dq4)
    dv6 = max(dq6, by1)
    dv7 = min(aj7, dp4)
    dv8 = min(dq9, dm7)
    dv9 = max(do6, dd4)

    # Combine branches by max and min.
    # Used in later blocks: dw0, dw1, dw2, dw3, dw4, dw5, dw6, dw7, dw8, dw9.
    dw0 = max(av4, dp6)
    dw1 = max(dr1, cz9)
    dw2 = max(de9, dr2)
    dw3 = min(do7, cp5)
    dw4 = max(dr4, ao3)
    dw5 = max(ce8, dr5)
    dw6 = min(dr6, cv7)
    dw7 = max(l3, dr7)
    dw8 = min(dq4, af7)
    dw9 = min(dt1, cj1)

    # Combine branches by max and min.
    # Used in later blocks: dx0, dx1, dx2, dx3, dx4, dx5, dx6, dx7, dx8, dx9.
    dx0 = min(dq6, bt8)
    dx1 = max(cj3, dt2)
    dx2 = min(cj5, dt5)
    dx3 = max(dt6, ca8)
    dx4 = min(cf7, dt7)
    dx5 = max(bw4, dt8)
    dx6 = max(ct9, du0)
    dx7 = min(du2, bx3)
    dx8 = max(z6, du3)
    dx9 = min(du4, cm3)

    # Combine branches by max and min.
    # Used in later blocks: dy0, dy1, dy2, dy3, dy4, dy5, dy6, dy7, dy8, dy9.
    dy0 = max(bk2, du5)
    dy1 = min(du6, df6)
    dy2 = max(av8, du7)
    dy3 = min(df7, du9)
    dy4 = max(dv1, av9)
    dy5 = max(am3, dv3)
    dy6 = min(aa7, dv6)
    dy7 = min(dq8, dv8)
    dy8 = max(aq3, dv7)
    dy9 = max(ab3, du4)

    # Combine branches by max and min.
    # Used in later blocks: dz0, dz1, dz2, dz3, dz4, dz5, dz6, dz7, dz8, dz9.
    dz0 = min(dv9, dm8)
    dz1 = min(bl4, dw2)
    dz2 = min(dw3, ci7)
    dz3 = min(bq8, dw4)
    dz4 = min(dw5, by5)
    dz5 = max(dt6, dn7)
    dz6 = max(dw8, bl8)
    dz7 = min(dw8, ao5)
    dz8 = max(du2, dh4)
    dz9 = max(bo7, dw3)

    # Combine branches by max and min.
    # Combine values by subtraction.
    # Used in later blocks: ea0, ea1, ea2, ea3, ea4, ea5, ea6, ea7, ea8, ea9.
    ea0 = max(du3, bm0)
    ea1 = max(g3, dx0)
    ea2 = x9 - dx1
    ea3 = min(cf4, dx3)
    ea4 = min(dx6, du1)
    ea5 = max(n2, dx7)
    ea6 = min(br1, dx8)
    ea7 = max(aj0, dx9)
    ea8 = min(dy0, cy4)
    ea9 = min(co1, dy1)

    # Combine branches by max and min.
    # Used in later blocks: eb0, eb1, eb2, eb3, eb4, eb5, eb6, eb7, eb8, eb9.
    eb0 = min(dy2, du8)
    eb1 = min(cy5, dy3)
    eb2 = min(dy4, ce3)
    eb3 = min(ch6, dy5)
    eb4 = max(dq5, dy6)
    eb5 = min(av4, dy8)
    eb6 = min(ap6, dy9)
    eb7 = max(ck2, dz0)
    eb8 = min(dx6, dr0)
    eb9 = min(dw1, dz1)

    # Combine branches by max and min.
    # Combine values by addition.
    # Used in later blocks: ec0, ec1, ec2, ec3, ec4, ec5, ec6, ec7, ec8, ec9.
    ec0 = min(ad8, dz3)
    ec1 = min(dx3, dk1)
    ec2 = min(dz3, cv9)
    ec3 = max(v2, dz7)
    ec4 = min(dz8, o0)
    ec5 = min(c4, dz9)
    ec6 = min(ea0, dw9)
    ec7 = s6 + ea1
    ec8 = max(i3, ea2)
    ec9 = min(dz8, bz1)

    # Combine branches by max and min.
    # Used in later blocks: ed0, ed1, ed2, ed3, ed4, ed5, ed6, ed7, ed8, ed9.
    ed0 = min(do5, ea3)
    ed1 = max(ba1, ea4)
    ed2 = max(au4, ea5)
    ed3 = min(ea6, cm2)
    ed4 = min(dx5, ea8)
    ed5 = min(ch7, eb0)
    ed6 = min(eb1, df8)
    ed7 = max(eb0, bk6)
    ed8 = min(dv0, eb2)
    ed9 = max(ah2, eb3)

    # Combine branches by max and min.
    # Used in later blocks: ee0, ee1, ee2, ee3, ee4, ee5, ee6, ee7, ee8, ee9.
    ee0 = max(db9, eb4)
    ee1 = min(ea6, dj1)
    ee2 = max(bp7, eb4)
    ee3 = min(eb7, cn2)
    ee4 = min(eb8, dn1)
    ee5 = max(r7, ea8)
    ee6 = max(ad1, ec0)
    ee7 = min(eb4, ao4)
    ee8 = max(an2, ec1)
    ee9 = max(ab7, eb1)

    # Combine branches by max and min.
    # Used in later blocks: ef0, ef1, ef2, ef3, ef4, ef5, ef6, ef7, ef8, ef9.
    ef0 = min(dz5, ec2)
    ef1 = min(aj2, ec4)
    ef2 = max(n6, ec4)
    ef3 = max(ec1, dr9)
    ef4 = max(da3, ec6)
    ef5 = min(ag3, ec7)
    ef6 = min(ea5, cv1)
    ef7 = max(dx2, ed0)
    ef8 = min(ed1, dp3)
    ef9 = min(ed2, br0)

    # Combine branches by max and min.
    # Used in later blocks: eg0, eg1, eg2, eg3, eg4, eg5, eg6, eg7, eg8, eg9.
    eg0 = max(ed3, ea7)
    eg1 = max(ed4, ea9)
    eg2 = max(ed5, ch9)
    eg3 = max(ar2, ed8)
    eg4 = max(ed3, n7)
    eg5 = min(ed9, dv4)
    eg6 = min(de7, ee0)
    eg7 = min(ed9, bl0)
    eg8 = max(ee1, dq7)
    eg9 = max(p3, ed2)

    # Combine branches by max and min.
    # Used in later blocks: eh0, eh1, eh2, eh3, eh4, eh5, eh6, eh7, eh8, eh9.
    eh0 = max(ee2, cg7)
    eh1 = max(t6, ee4)
    eh2 = min(dw0, ee5)
    eh3 = min(br1, ee6)
    eh4 = min(cf0, ee2)
    eh5 = min(ed6, cq8)
    eh6 = min(p8, ee8)
    eh7 = max(du3, ef1)
    eh8 = min(ef3, cr2)
    eh9 = min(ed9, dj2)

    # Combine branches by max and min.
    # Used in later blocks: ei0, ei1, ei2, ei3, ei4, ei5, ei6, ei7, ei8, ei9.
    ei0 = max(bt3, ee4)
    ei1 = max(ee1, cd7)
    ei2 = max(ef5, do2)
    ei3 = max(ef6, ao9)
    ei4 = min(ed9, bm3)
    ei5 = max(s2, ef8)
    ei6 = min(eg0, eg1)
    ei7 = min(eg2, ed6)
    ei8 = min(ed7, eg3)
    ei9 = min(eg4, dm2)

    # Combine branches by max and min.
    # Used in later blocks: ej0, ej1, ej2, ej3, ej4, ej5, ej6, ej7, ej8, ej9.
    ej0 = max(z4, eg5)
    ej1 = min(do4, eg6)
    ej2 = max(ba7, eg7)
    ej3 = max(eg9, dx5)
    ej4 = min(v7, eh2)
    ej5 = max(eg9, dz2)
    ej6 = max(eg4, eh3)
    ej7 = max(aj0, eh4)
    ej8 = min(eg6, cv6)
    ej9 = min(eh3, ec3)

    # Combine branches by max and min.
    # Used in later blocks: ek0, ek1, ek2, ek3, ek4, ek5, ek6, ek7, ek8, ek9.
    ek0 = min(dr8, eh8)
    ek1 = max(eh9, dt0)
    ek2 = min(ei1, cj2)
    ek3 = min(dq0, ei2)
    ek4 = min(bv2, eh9)
    ek5 = min(ei3, ei4)
    ek6 = max(eh6, ag5)
    ek7 = max(ei5, ef9)
    ek8 = min(ei7, ei8)
    ek9 = max(cl8, ei9)

    # Combine branches by max and min.
    # Used in later blocks: el0, el1, el2, el3, el4, el5, el6, el7, el8, el9.
    el0 = min(ej0, bk8)
    el1 = min(ej2, cz1)
    el2 = min(dq8, ej3)
    el3 = min(ei5, bt2)
    el4 = max(ae3, ej4)
    el5 = min(dv6, ej6)
    el6 = min(ej7, dz4)
    el7 = min(ch4, ei7)
    el8 = max(ej9, ao6)
    el9 = min(da2, ek1)

    # Combine branches by max and min.
    # Used in later blocks: em0, em1, em2, em3, em4, em5, em6, em7, em8, em9.
    em0 = min(dh5, ek2)
    em1 = min(ej5, dh6)
    em2 = max(s7, ek3)
    em3 = min(ej5, ek4)
    em4 = max(ai0, ek5)
    em5 = min(bk4, ek6)
    em6 = min(ek7, ei6)
    em7 = max(t6, ek8)
    em8 = min(ek9, dv2)
    em9 = max(ck8, el1)

    # Combine branches by max and min.
    # Used in later blocks: en0, en1, en2, en3, en4, en5, en6, en7, en8, en9.
    en0 = min(dg9, el4)
    en1 = min(ba7, ek7)
    en2 = max(bw3, el5)
    en3 = max(bz3, el0)
    en4 = max(u1, el7)
    en5 = min(el0, dk1)
    en6 = min(el8, eh7)
    en7 = max(t1, el9)
    en8 = max(c3, em0)
    en9 = max(ah3, em1)

    # Combine branches by max and min.
    # Used in later blocks: eo0, eo1, eo2, eo3, eo4, eo5, eo6, eo7, eo8, eo9.
    eo0 = min(em2, ec8)
    eo1 = max(l5, em3)
    eo2 = max(ec9, em5)
    eo3 = max(bw8, em6)
    eo4 = max(em8, dg0)
    eo5 = min(em9, cz2)
    eo6 = max(c7, em8)
    eo7 = min(m6, em8)
    eo8 = max(dy6, en0)
    eo9 = min(en2, ee7)

    # Combine branches by max and min.
    # Used in later blocks: ep0, ep1, ep2, ep3, ep4, ep5, ep6, ep7, ep8, ep9.
    ep0 = min(en3, eh5)
    ep1 = min(en4, dw6)
    ep2 = min(dz5, en5)
    ep3 = min(dt7, em9)
    ep4 = min(en7, ec5)
    ep5 = min(bn6, en1)
    ep6 = min(en8, cr4)
    ep7 = max(ad1, eo0)
    ep8 = min(eo1, dt3)
    ep9 = min(eo2, da4)

    # Combine branches by max and min.
    # Used in later blocks: eq0, eq1, eq2, eq3, eq4, eq5, eq6, eq7, eq8, eq9.
    eq0 = min(eo3, em7)
    eq1 = max(eo4, el0)
    eq2 = max(bf3, eo5)
    eq3 = min(w1, eo4)
    eq4 = max(el3, eo6)
    eq5 = max(z0, eo7)
    eq6 = min(by0, eo8)
    eq7 = max(aj5, ep2)
    eq8 = min(dh0, ep3)
    eq9 = max(eo9, ef0)

    # Combine branches by max and min.
    # Used in later blocks: er0, er1, er2, er3, er4, er5, er6, er7, er8, er9.
    er0 = min(eo3, x2)
    er1 = max(dd8, ep5)
    er2 = max(au7, ep6)
    er3 = min(en9, ep7)
    er4 = max(bq8, ep8)
    er5 = max(ep3, bt9)
    er6 = min(eq0, cd0)
    er7 = min(eq1, dc8)
    er8 = min(eq2, cz3)
    er9 = max(eq3, ed1)

    # Combine branches by max and min.
    # Used in later blocks: et0, et1, et2, et3, et4, et5, et6, et7, et8, et9.
    et0 = min(eq5, eb6)
    et1 = max(dd5, eq6)
    et2 = min(eq4, cv5)
    et3 = min(dg8, eq1)
    et4 = max(eq6, en3)
    et5 = max(ad1, eq8)
    et6 = min(eq9, en6)
    et7 = max(er0, er1)
    et8 = max(ba1, eq0)
    et9 = min(ef4, er2)

    # Combine branches by max and min.
    # Used in later blocks: eu0, eu1, eu2, eu3, eu4, eu5, eu6, eu7, eu8, eu9.
    eu0 = max(t5, er3)
    eu1 = min(er4, ce1)
    eu2 = min(dr2, er5)
    eu3 = max(dt9, er6)
    eu4 = min(er8, dv7)
    eu5 = min(er9, eq4)
    eu6 = max(eg9, et0)
    eu7 = min(et1, eb9)
    eu8 = max(l0, et0)
    eu9 = max(er8, dj9)

    # Combine branches by max and min.
    # Used in later blocks: ev0, ev1, ev2, ev3, ev4, ev5, ev6, ev7, ev8, ev9.
    ev0 = max(et2, eo9)
    ev1 = max(f9, et3)
    ev2 = min(er8, dd8)
    ev3 = min(dw7, et4)
    ev4 = min(dz6, et5)
    ev5 = max(et6, cd7)
    ev6 = min(eq2, et1)
    ev7 = max(eu1, em4)
    ev8 = max(bg6, eu2)
    ev9 = min(cg4, eu3)

    # Combine branches by max and min.
    # Used in later blocks: ew0, ew1, ew2, ew3, ew4, ew5, ew6, ew7, ew8, ew9.
    ew0 = max(eu4, eg8)
    ew1 = min(eh0, eu6)
    ew2 = max(bw8, eu7)
    ew3 = min(ci6, eu8)
    ew4 = min(dr3, eu9)
    ew5 = min(eu8, ev0)
    ew6 = min(ev1, ep1)
    ew7 = max(av5, ev2)
    ew8 = max(eb4, ev3)
    ew9 = min(eq7, ev4)

    # Combine branches by max and min.
    # Used in later blocks: ex0, ex1, ex2, ex3, ex4, ex5, ex6, ex7, ex8, ex9.
    ex0 = min(ev5, ef2)
    ex1 = min(ev6, ek0)
    ex2 = min(dy4, ev6)
    ex3 = min(ev7, ep9)
    ex4 = max(ev9, er7)
    ex5 = min(ew0, dy7)
    ex6 = max(ad1, ew1)
    ex7 = min(eh1, ew2)
    ex8 = min(cq5, ew3)
    ex9 = max(f9, ew4)

    # Combine branches by max and min.
    # Used in later blocks: ey0, ey1, ey2, ey3, ey4, ey5, ey6, ey7, ey8, ey9.
    ey0 = max(bt2, ew5)
    ey1 = max(y1, ew1)
    ey2 = max(ew3, dk1)
    ey3 = max(ab7, ew6)
    ey4 = min(ew7, ci9)
    ey5 = min(ew8, ew9)
    ey6 = max(q2, ex1)
    ey7 = max(ex2, ei0)
    ey8 = min(eu0, ex3)
    ey9 = max(y7, ev9)

    # Combine branches by max and min.
    # Used in later blocks: ez0, ez1, ez2, ez3, ez4, ez5, ez6, ez7, ez8, ez9.
    ez0 = min(ex4, cq0)
    ez1 = min(dh7, ex6)
    ez2 = max(en1, ex8)
    ez3 = min(ck5, ex9)
    ez4 = min(ey0, el6)
    ez5 = min(ey1, ej8)
    ez6 = min(ey2, ep0)
    ez7 = max(t0, ey4)
    ez8 = max(t0, ey5)
    ez9 = min(bb0, ey7)

    # Combine branches by max and min.
    # Used in later blocks: fa0, fa1, fa2, fa3, fa4, fa5, fa6, fa7, fa8, fa9.
    fa0 = min(bi4, ey9)
    fa1 = max(az7, ez0)
    fa2 = max(ck3, ez1)
    fa3 = max(ah8, ez3)
    fa4 = min(ez3, by6)
    fa5 = max(q2, ez5)
    fa6 = max(aj5, ez6)
    fa7 = min(ez7, ee9)
    fa8 = min(ez8, ex0)
    fa9 = max(dv4, ez9)

    # Combine branches by max and min.
    # Used in later blocks: fb0, fb1, fb2, fb3, fb4, fb5, fb6, fb7, fb8, fb9.
    fb0 = min(dx5, fa1)
    fb1 = min(fa2, ee3)
    fb2 = min(cb0, fa3)
    fb3 = max(cy7, fa4)
    fb4 = min(fa6, ey3)
    fb5 = max(bp1, fa7)
    fb6 = max(ai0, fa8)
    fb7 = min(fa7, et7)
    fb8 = min(fa9, do0)
    fb9 = max(af2, fa9)

    # Combine branches by max and min.
    # Used in later blocks: fc0, fc1, fc2, fc3, fc4, fc5, fc6, fc7, fc8, fc9.
    fc0 = min(fa1, dt4)
    fc1 = max(fb0, cq1)
    fc2 = min(fb1, ef7)
    fc3 = min(fb2, ci8)
    fc4 = min(ex9, fb2)
    fc5 = min(fa5, fb4)
    fc6 = min(fb6, ey6)
    fc7 = max(r4, fb7)
    fc8 = max(t6, fb8)
    fc9 = min(fb9, et8)

    # Combine branches by max and min.
    # Used in later blocks: fd1, fd2, fd3, fd4, fd5, fd6, fd7, fd8, fd9.
    fd0 = max(fa0, fc0)
    fd1 = min(bp2, fc1)
    fd2 = min(fc1, dj5)
    fd3 = max(fc1, cq6)
    fd4 = max(t0, fc2)
    fd5 = min(bo6, fc3)
    fd6 = min(fb3, fc4)
    fd7 = min(eh2, fc8)
    fd8 = max(fc3, de1)
    fd9 = min(fd0, ev8)

    # Combine branches by max and min.
    # Used in later blocks: fe2, fe3, fe4, fe5, fe6, fe7, fe8, fe9.
    fe0 = max(dx4, fd1)
    fe1 = max(fd2, eb5)
    fe2 = min(fd3, eu5)
    fe3 = max(fd5, by3)
    fe4 = max(ad1, fd6)
    fe5 = min(fc7, fd7)
    fe6 = min(fd8, ey8)
    fe7 = max(aa4, fd9)
    fe8 = min(ef7, fe0)
    fe9 = min(fe1, el2)

    # Combine branches by max and min.
    # Used in later blocks: ff1, ff4, ff5, ff6, ff7, ff8, ff9.
    ff0 = min(fe3, cv4)
    ff1 = min(fe4, fc5)
    ff2 = min(fe3, eh6)
    ff3 = max(ep4, fe5)
    ff4 = max(aj8, fe6)
    ff5 = max(fe8, dv5)
    ff6 = max(cv0, fe9)
    ff7 = max(ej5, ff0)
    ff8 = max(ff2, fb5)
    ff9 = min(ff3, fc9)

    # Combine branches by max and min.
    # Used in later blocks: fg0, fg3, fg5, fg6, fg7, fg8, fg9.
    fg0 = min(ff4, fe7)
    fg1 = min(ff5, ej1)
    fg2 = min(ff6, fe2)
    fg3 = min(ff7, ez4)
    fg4 = min(bz7, ff8)
    fg5 = max(be5, ff9)
    fg6 = max(i6, fg1)
    fg7 = max(bo6, fg2)
    fg8 = min(ez2, fg3)
    fg9 = max(d8, fg4)

    # Combine branches by max and min.
    # Used in later blocks: fh4, fh7, fh8, fh9.
    fh0 = min(dg1, fg3)
    fh1 = min(fg6, ex5)
    fh2 = min(fg7, fd4)
    fh3 = max(bo6, fg8)
    fh4 = min(fg9, fc6)
    fh5 = max(cn5, fh0)
    fh6 = max(fh1, be1)
    fh7 = min(fh3, ff1)
    fh8 = min(fh5, cw2)
    fh9 = min(fh6, fh2)

    # Combine branches by max and min.
    # Used in later blocks: fi8, fi9.
    fi0 = max(c0, fh7)
    fi1 = max(b6, fh8)
    fi2 = max(fh9, bt3)
    fi3 = min(fi0, fh4)
    fi4 = min(fi1, et9)
    fi5 = min(fi2, ex7)
    fi6 = max(bq4, fi4)
    fi7 = max(i5, fi5)
    fi8 = min(fi6, fg0)
    fi9 = min(fi7, fi3)

    # Combine branches by max and min.
    # Used in later blocks: fj4.
    fj0 = max(x6, fi9)
    fj1 = min(fj0, fg5)
    fj2 = max(b3, fj1)
    fj3 = min(fj2, fi8)
    fj4 = max(fj3, bf0)

    # output
    L = fj4 + b2
    return L
