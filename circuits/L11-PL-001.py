# L11-PL-001: computes L_11
# Model: PL. Gates: 10848 (+: 358, -: 236, max: 4661, min: 5593). Depth: 100
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L11(s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10):
    # Linear forms: s6+s8, s6+s8+s10, s6+s8+s10-s0, s1+s6+s8+s10-s0, s3-s4, s4+s9, s4+s9-s5, s3+s9-s5, s1+s3+s6+s8+s9+s10-s0-s5, s8+s9.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s6 + s8
    a1 = s10 + a0
    a2 = a1 - s0
    a3 = s1 + a2
    a4 = s3 - s4
    a5 = s4 + s9
    a6 = a5 - s5
    a7 = a4 + a6
    a8 = a3 + a7
    a9 = s8 + s9

    # Linear forms: s8+s9+s10, s1+s3+s6-s0-s5, s4+s6, s4+s6-s5, s4+s9+s10, s4+s9+s10-s0, s1+s4+s9+s10-s0, s1+s3+s9+s10-s0, s9+s10, s1+s3-s0.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s10 + a9
    b1 = a8 - b0
    b2 = s4 + s6
    b3 = b2 - s5
    b4 = s10 + a5
    b5 = b4 - s0
    b6 = s1 + b5
    b7 = a4 + b6
    b8 = s9 + s10
    b9 = b7 - b8

    # Linear forms: s6+s7, s6+s7+s10, s6+s7+s10-s0, s2+s6+s7+s10-s0, s2+s6+s7-s0, s8+s9-s5, s2+s8+s9-s5, s2+s8-s5, s4+s8, s7+s10.
    # Used in later blocks: c0, c1, c2, c3, c4, c5, c6, c7, c8, c9.
    c0 = s6 + s7
    c1 = s10 + c0
    c2 = c1 - s0
    c3 = s2 + c2
    c4 = c3 - s10
    c5 = a9 - s5
    c6 = s2 + c5
    c7 = c6 - s9
    c8 = s4 + s8
    c9 = s7 + s10

    # Linear forms: s7+s10-s5, s4+s7+s8+s10-s5, s4+s7+s8+s10-s0-s5, s1+s4+s7+s8+s10-s0-s5, s1+s4+s7+s8-s0-s5, s2+s6+s8+s10-s0, s2+s3+s6+s8+s9+s10-s0-s5, s2+s3+s6+s8-s0-s5, s1+s6+s7+s10-s0.
    # Combine branches by max.
    # Used in later blocks: d0, d1, d2, d3, d4, d5, d6, d7, d8, d9.
    d0 = c9 - s5
    d1 = c8 + d0
    d2 = d1 - s0
    d3 = s1 + d2
    d4 = d3 - s10
    d5 = s2 + a2
    d6 = a7 + d5
    d7 = d6 - b8
    d8 = max(d4, d7)
    d9 = s1 + c2

    # Linear forms: s1+s4+s6+s7+s9+s10-s0-s5, s1+s4+s6+s7-s0-s5, s4+s7, s4+s7-s5, s3+s7-s5, s2+s4+s9+s10-s0, s2+s4+s10-s0, s4+s10, s4+s10-s5.
    # Combine branches by max.
    # Used in later blocks: e0, e1, e2, e3, e4, e5, e6, e7, e8, e9.
    e0 = a6 + d9
    e1 = e0 - b8
    e2 = s4 + s7
    e3 = e2 - s5
    e4 = a4 + e3
    e5 = max(d4, e4)
    e6 = s2 + b5
    e7 = e6 - s9
    e8 = s4 + s10
    e9 = e8 - s5

    # Linear forms: s3+s10-s5, s7+s8, s7+s8+s9, s7+s8+s9-s0, s2+s7+s8+s9-s0, s2+s3+s7+s8+s9+s10-s0-s5, s2+s3+s7+s8-s0-s5, s4+s8+s9-s5.
    # Combine branches by max.
    # Used in later blocks: f0, f1, f2, f3, f4, f5, f6, f7, f8, f9.
    f0 = a4 + e9
    f1 = s7 + s8
    f2 = s9 + f1
    f3 = f2 - s0
    f4 = s2 + f3
    f5 = f0 + f4
    f6 = f5 - b8
    f7 = max(e7, f6)
    f8 = s4 + c5
    f9 = max(f7, f8)

    # Linear forms: s4+s8-s5, s3+s8-s5, s2+s4+s8+s9+s10-s0-s5, s9+s10-s5, s2+s4+s8-s0, s6+s9, s6+s9+s10, s6+s9+s10-s0, s1+s6+s9+s10-s0.
    # Combine branches by max.
    # Used in later blocks: g0, g1, g2, g3, g4, g5, g6, g7, g8, g9.
    g0 = c8 - s5
    g1 = a4 + g0
    g2 = max(e7, g1)
    g3 = b5 + c7
    g4 = b8 - s5
    g5 = g3 - g4
    g6 = s6 + s9
    g7 = s10 + g6
    g8 = g7 - s0
    g9 = s1 + g8

    # Linear forms: s1+s9+s10-s0, s8+s10, s2+s3+s7+s9-s0-s5, s1+s7+s8+s9-s0, s1+s3+s7+s8+s9+s10-s0-s5, s7+s9, s1+s3+s8+s10-s0-s5.
    # Combine branches by max.
    # Used in later blocks: h0, h1, h2, h3, h4, h5, h6, h7, h8, h9.
    h0 = g9 - s6
    h1 = s8 + s10
    h2 = f5 - h1
    h3 = max(h0, h2)
    h4 = s1 + f3
    h5 = f0 + h4
    h6 = s7 + s9
    h7 = h5 - h6
    h8 = max(e7, h7)
    h9 = max(h3, h8)

    # Linear forms: s2+s4+s9-s0, s2+s9+s10-s5, s2+s10-s5, s1+s4+s9+s10-s0-s5, s1+s6+s10-s0, s1+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: i0, i1, i2, i3, i4, i5, i6, i7, i9.
    i0 = max(g5, h9)
    i1 = e6 - s10
    i2 = s2 + g4
    i3 = i2 - s9
    i4 = b6 - s5
    i5 = g9 - s9
    i6 = min(i4, i5)
    i7 = h4 - s8
    i8 = min(i6, i7)
    i9 = max(i3, i8)

    # Linear forms: s8+s9+s10-s5, s3+s4+s8+s9+s10-s0-s5, s3+s4+s10-s0, s2+s3+s7+s10-s0-s5, s1+s9+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: j0, j1, j2, j3, j4, j5, j6, j7, j8, j9.
    j0 = s8 + g4
    j1 = b5 + g1
    j2 = j1 - c5
    j3 = max(j0, j2)
    j4 = min(i9, j3)
    j5 = f5 - a9
    j6 = max(s10, j5)
    j7 = min(j4, j6)
    j8 = max(f6, j7)
    j9 = s1 + g4

    # Linear forms: s1+s10-s5, s1+s7+s8+s9+s10-s0-s5, s1+s8+s9+s10-s0-s5, s1+s3+s9+s10-s0-s5, s1+s3+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: k0, k1, k2, k3, k4, k5, k6, k7, k8, k9.
    k0 = j9 - s9
    k1 = f3 + k0
    k2 = k1 - s7
    k3 = max(i3, k2)
    k4 = max(b3, k3)
    k5 = a4 + i4
    k6 = max(e7, k5)
    k7 = min(k4, k6)
    k8 = max(j8, k7)
    k9 = h5 - c9

    # Linear forms: s2+s6+s7+s8+s9+s10-s0-s5, s6+s8-s5, s2+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: l1, l2, l3, l4, l5, l6, l7, l9.
    l0 = max(f7, k5)
    l1 = max(i1, k9)
    l2 = max(j5, l1)
    l3 = min(h9, l2)
    l4 = c2 + c6
    l5 = a0 - s5
    l6 = l4 - l5
    l7 = max(k9, l6)
    l8 = min(l3, l7)
    l9 = min(l0, l8)

    # Linear forms: s2+s9-s5, s3+s6+s7+s9+s10-s0-s5, s1+s7+s8+s10-s0-s5, s2+s3+s4+s8+s9+s10-s0-s5, s2+s3+s4+s10-s0-s5, s1+s3+s7+s10-s0-s5, s2+s6+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: m0, m1, m2, m3, m4, m5, m6, m7, m8, m9.
    m0 = i2 - s10
    m1 = a7 + c2
    m2 = k1 - s9
    m3 = e6 + g1
    m4 = m3 - a9
    m5 = h5 - a9
    m6 = s2 + g8
    m7 = max(b8, m6)
    m8 = max(m5, m7)
    m9 = min(m4, m8)

    # Linear forms: s6+s10, s6+s10-s5, s4+s6+s10-s5, s4+s6+s8+s9+s10-s0-s5, s4+s6+s8+s9-s0-s5, s1+s7+s9+s10-s0-s5, s1+s9-s5, s1+s6+s8+s9+s10-s0-s5, s1+s8-s5, s2+s7+s9+s10-s0-s5.
    # Used in later blocks: n0, n1, n2, n3, n4, n5, n6, n7, n8, n9.
    n0 = s6 + s10
    n1 = n0 - s5
    n2 = s4 + n1
    n3 = a2 + a6
    n4 = n3 - s10
    n5 = k1 - s8
    n6 = j9 - s10
    n7 = a2 + n6
    n8 = n7 - g8
    n9 = l4 - a0

    # Linear forms: s2+s7+s8+s10-s0-s5, s1+s6+s9+s10-s0-s5, s3+s9+s10-s0, s2+s3+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: o1, o2, o6, o7, o8, o9.
    o0 = max(n8, n9)
    o1 = l4 - g6
    o2 = min(o0, o1)
    o3 = min(c2, o2)
    o4 = max(k0, o3)
    o5 = min(n5, o4)
    o6 = max(c7, o5)
    o7 = g9 - s5
    o8 = a4 + b5
    o9 = c7 + o8

    # Linear forms: s2+s3+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: p0, p1, p3, p4, p6, p8, p9.
    p0 = o9 - s9
    p1 = min(i2, p0)
    p2 = max(o7, p1)
    p3 = min(m2, n6)
    p4 = max(j5, o7)
    p5 = min(p3, p4)
    p6 = max(o1, p5)
    p7 = min(p2, p6)
    p8 = min(o6, p7)
    p9 = min(n3, p8)

    # Linear forms: s6+s7+s8+s9+s10-s0-s5, s6+s7+s8-s0, s4+s6+s9+s10-s5, s4+s6+s9+s10-s0-s5, s4+s7+s9+s10-s5, s4+s7+s9+s10-s0-s5, s3+s7+s9+s10-s0-s5.
    # Combine branches by max.
    # Used in later blocks: q0, q1, q2, q3, q4, q5, q6, q7, q8, q9.
    q0 = max(n4, p9)
    q1 = f3 + n1
    q2 = q1 - g4
    q3 = b2 + g4
    q4 = q3 - s0
    q5 = max(k0, q4)
    q6 = max(q2, q5)
    q7 = e2 + g4
    q8 = q7 - s0
    q9 = a4 + q8

    # Linear forms: s1+s4+s7+s9+s10-s0-s5, s1+s4+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: r0, r1, r2, r3, r4, r5, r6, r7, r9.
    r0 = max(q2, q9)
    r1 = max(b3, g1)
    r2 = s1 + q8
    r3 = r2 - s9
    r4 = max(c2, k0)
    r5 = min(r3, r4)
    r6 = max(r1, r5)
    r7 = max(r0, r6)
    r8 = min(q6, r7)
    r9 = min(q0, r8)

    # Linear forms: s6+s8+s9+s10-s0, s2+s7-s5, s1+s7+s8+s9-s0-s5, s1+s2+s6+s8+s9+s10-s0-s5, s1+s2+s6-s0-s5, s4+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: t0, t1, t2, t3, t4, t5, t6, t7, t8, t9.
    t0 = max(m0, r9)
    t1 = s9 + a2
    t2 = l4 - t1
    t3 = h4 - s5
    t4 = min(n8, t3)
    t5 = a3 + m0
    t6 = t5 - b0
    t7 = max(f0, t6)
    t8 = max(a6, t7)
    t9 = s8 + b5

    # Linear forms: s3+s8+s9+s10-s0, s1+s6+s7+s9+s10-s0-s5, s1+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: u0, u2, u6, u7, u8, u9.
    u0 = a4 + t9
    u1 = min(o7, u0)
    u2 = max(t8, u1)
    u3 = min(m2, u2)
    u4 = max(m0, u3)
    u5 = min(t4, u4)
    u6 = max(q4, u5)
    u7 = c2 + n6
    u8 = u7 - s10
    u9 = max(b8, n8)

    # Linear forms: s1+s6+s7+s10-s0-s5, s2+s6+s7+s10-s0-s5, s2+s4+s7+s9+s10-s0-s5, s2+s4+s7+s10-s0-s5, s1+s7+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: v0, v2, v3, v4, v5, v6, v7, v8, v9.
    v0 = d9 - s5
    v1 = min(n6, v0)
    v2 = c3 - s5
    v3 = max(v1, v2)
    v4 = s2 + q8
    v5 = v4 - s9
    v6 = d9 - s6
    v7 = min(v5, v6)
    v8 = max(k2, v7)
    v9 = min(v3, v8)

    # Linear forms: s4+s9+s10-s5, s4+s6+s7+s9+s10-s0-s5, s4+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: w1, w2, w3, w4, w5, w6, w7, w8, w9.
    w0 = max(a9, v9)
    w1 = min(u9, w0)
    w2 = s4 + g4
    w3 = max(t6, w2)
    w4 = a6 + c2
    w5 = w4 - s9
    w6 = max(k0, w5)
    w7 = min(w3, w6)
    w8 = max(c7, w7)
    w9 = min(v3, w8)

    # Linear forms: s1+s8+s10-s0, s4+s6+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: x0, x2, x3, x4, x5, x6, x8, x9.
    x0 = max(w1, w9)
    x1 = min(u8, x0)
    x2 = max(e4, x1)
    x3 = a3 - s6
    x4 = max(b3, x3)
    x5 = max(x2, x4)
    x6 = max(c7, n5)
    x7 = min(k0, x6)
    x8 = n3 - s9
    x9 = max(x7, x8)

    # Linear forms: s1+s2+s7+s8+s9+s10-s0-s5, s7+s8+s9+s10-s5, s1+s2-s0, s1+s7-s5, s7+s8+s9+s10, s7+s8+s9+s10-s0, s2+s6-s5.
    # Combine branches by max and min.
    # Used in later blocks: y1, y2, y3, y4, y5, y6, y7, y8, y9.
    y0 = min(n8, x9)
    y1 = h4 + i3
    y2 = f1 + g4
    y3 = y1 - y2
    y4 = min(s3, y3)
    y5 = max(y0, y4)
    y6 = u7 - g8
    y7 = b8 + f1
    y8 = y7 - s0
    y9 = l4 - y8

    # Combine branches by max and min.
    # Used in later blocks: z1, z4, z6, z7, z8, z9.
    z0 = max(b9, y9)
    z1 = min(y3, z0)
    z2 = max(y6, z1)
    z3 = max(o7, y3)
    z4 = min(z2, z3)
    z5 = min(y5, z4)
    z6 = min(x5, z5)
    z7 = max(q4, z6)
    z8 = min(u6, z7)
    z9 = max(t2, z8)

    # Linear forms: s4+s7+s8+s9-s5, s4+s7+s8+s9-s0-s5, s3+s7+s8+s9-s0-s5, s2+s3+s6+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: aa0, aa1, aa2, aa5, aa7, aa8, aa9.
    aa0 = max(k2, w5)
    aa1 = c5 + e2
    aa2 = aa1 - s0
    aa3 = min(c7, v2)
    aa4 = max(aa2, aa3)
    aa5 = max(aa0, aa4)
    aa6 = min(z9, aa5)
    aa7 = a4 + aa2
    aa8 = max(aa6, aa7)
    aa9 = d6 - a9

    # Linear forms: s3+s6+s8+s9+s10-s0-s5, s3+s6+s8+s10-s0-s5, s1+s4+s10-s0, s2+s3+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: ab0, ab1, ab2, ab3, ab4, ab5, ab6, ab7, ab9.
    ab0 = max(k2, aa9)
    ab1 = a2 + a7
    ab2 = ab1 - s9
    ab3 = max(n5, n8)
    ab4 = max(ab2, ab3)
    ab5 = b6 - s9
    ab6 = a4 + i1
    ab7 = max(i4, ab6)
    ab8 = min(ab5, ab7)
    ab9 = min(k5, ab8)

    # Linear forms: s7+s9+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: ac1, ac2, ac3, ac4, ac5, ac6, ac7, ac8, ac9.
    ac0 = max(i3, ab9)
    ac1 = s7 + g4
    ac2 = min(i2, m4)
    ac3 = max(ac1, ac2)
    ac4 = min(r4, ac3)
    ac5 = min(ac0, ac4)
    ac6 = max(n8, ac5)
    ac7 = min(ab4, ac6)
    ac8 = min(j9, m2)
    ac9 = min(v5, ac8)

    # Linear forms: s1+s4+s6+s9+s10-s0-s5, s1+s4+s6+s10-s0-s5, s4+s8+s9+s10-s5, s4+s8+s9+s10-s0-s5, s1+s4+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ad2, ad3, ad4, ad5, ad6, ad7, ad8, ad9.
    ad0 = min(ac7, ac9)
    ad1 = max(e4, n4)
    ad2 = max(ad0, ad1)
    ad3 = s1 + q4
    ad4 = ad3 - s9
    ad5 = c8 + g4
    ad6 = ad5 - s0
    ad7 = s1 + ad6
    ad8 = min(i3, ad7)
    ad9 = min(c3, i3)

    # Linear forms: s2+s6+s9+s10-s0-s5, s3+s6+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ae0, ae1, ae2, ae5, ae6, ae7, ae8, ae9.
    ae0 = max(f0, ad9)
    ae1 = max(ad8, ae0)
    ae2 = max(ad4, ae1)
    ae3 = min(q5, w2)
    ae4 = min(ae2, ae3)
    ae5 = max(e4, ae4)
    ae6 = m6 - s5
    ae7 = a4 + q4
    ae8 = max(q6, ae7)
    ae9 = max(c7, ae8)

    # Linear forms: s4+s6+s7+s9-s0-s5, s2+s4+s8+s10-s0-s5, s3+s6+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: af2, af3, af4, af6, af7, af9.
    af0 = min(ae6, ae9)
    af1 = min(ae5, af0)
    af2 = max(q2, af1)
    af3 = w4 - s10
    af4 = g3 - s9
    af5 = min(ac8, af4)
    af6 = max(af3, af5)
    af7 = ab1 - s10
    af8 = min(j5, ac8)
    af9 = max(af7, af8)

    # Linear forms: s2+s7+s10-s0, s1+s4+s8-s0, s1+s4+s9-s0, s1+s4+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: ag2, ag3, ag4, ag5, ag6, ag7, ag8, ag9.
    ag0 = min(af6, af9)
    ag1 = min(af2, ag0)
    ag2 = min(ad2, ag1)
    ag3 = max(ab0, ag2)
    ag4 = c3 - s6
    ag5 = min(c2, j9)
    ag6 = max(t6, ag5)
    ag7 = ad7 - g4
    ag8 = b6 - s10
    ag9 = s8 + ag8

    # Linear forms: s1+s6+s7-s0, s1+s6+s7+s9-s0, s1+s4+s8+s10-s0, s2+s3+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ah0, ah1, ah2, ah3, ah4, ah5, ah6, ah7, ah8, ah9.
    ah0 = d9 - s10
    ah1 = s9 + ah0
    ah2 = max(s8, o9)
    ah3 = s8 + ab5
    ah4 = a4 + e6
    ah5 = min(ah3, ah4)
    ah6 = min(ah2, ah5)
    ah7 = max(ah1, ah6)
    ah8 = min(ag9, ah7)
    ah9 = min(d9, f0)

    # Linear forms: s1+s4+s8+s9-s0-s5, s6+s8+s9-s5, s2+s3+s10-s0, s1+s3+s6+s8-s0-s5, s2+s6+s8-s0, s2+s4+s6+s8+s10-s0-s5, s1+s3+s6+s9-s0-s5.
    # Combine branches by max.
    # Used in later blocks: ai0, ai1, ai2, ai3, ai4, ai5, ai6, ai7, ai8, ai9.
    ai0 = max(ah8, ah9)
    ai1 = max(e9, ab6)
    ai2 = ad7 - s10
    ai3 = s6 + c5
    ai4 = a4 + e7
    ai5 = max(a9, r2)
    ai6 = a8 - b8
    ai7 = d5 - s10
    ai8 = e9 + ai7
    ai9 = a8 - h1

    # Linear forms: s1+s3+s6+s10-s0-s5, s2+s7+s8+s9-s0-s5, s2+s3+s4+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: aj0, aj1, aj2, aj3, aj4, aj5, aj6, aj7, aj8, aj9.
    aj0 = a8 - a9
    aj1 = min(g1, x3)
    aj2 = max(h0, aj1)
    aj3 = f4 - s5
    aj4 = max(o7, aj3)
    aj5 = max(m4, aj4)
    aj6 = max(aj2, aj5)
    aj7 = m3 - h1
    aj8 = max(o7, aj7)
    aj9 = min(i4, aj8)

    # Linear forms: s2+s4+s6+s8+s9+s10-s0-s5, s6+s7+s10-s5, s2+s4+s6+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ak0, ak1, ak2, ak3, ak4, ak7, ak8, ak9.
    ak0 = max(i3, aj9)
    ak1 = min(aj6, ak0)
    ak2 = min(aj0, ak1)
    ak3 = a6 + d5
    ak4 = s6 + d0
    ak5 = min(ak3, ak4)
    ak6 = min(ak2, ak5)
    ak7 = a6 + ai7
    ak8 = max(ak6, ak7)
    ak9 = min(ai9, ak8)

    # Linear forms: s6+s7-s5, s2+s8+s9+s10-s0, s2+s3+s7+s9+s10-s0-s5, s1+s6+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: al0, al1, al2, al3, al4, al5, al6, al7, al9.
    al0 = c0 - s5
    al1 = l4 - al0
    al2 = a4 + v4
    al3 = min(ai4, al2)
    al4 = max(ai6, al3)
    al5 = n7 - s10
    al6 = max(s3, al5)
    al7 = min(al4, al6)
    al8 = min(g3, al7)
    al9 = max(al1, al8)

    # Linear forms: s1+s2+s9+s10-s0-s5, s7+s9-s5, s6+s7+s9-s5, s2+s3+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: am0, am2, am3, am4, am5, am6, am8, am9.
    am0 = min(m4, al9)
    am1 = max(ak9, am0)
    am2 = y1 - f1
    am3 = h6 - s5
    am4 = s6 + am3
    am5 = max(am2, am4)
    am6 = min(am1, am5)
    am7 = max(ai8, am6)
    am8 = min(ai6, am7)
    am9 = f5 - j0

    # Linear forms: s2+s4+s6+s9+s10-s0-s5, s1+s3+s10-s0, s1+s4+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: an0, an3, an7, an8, an9.
    an0 = s2 + q4
    an1 = max(am9, an0)
    an2 = max(am8, an1)
    an3 = a4 + ab5
    an4 = max(ai3, an3)
    an5 = min(a9, an4)
    an6 = min(an2, an5)
    an7 = max(e3, an6)
    an8 = min(ai5, an7)
    an9 = s1 + aa2

    # Linear forms: s1+s3+s7+s8+s9-s0-s5, s1+s3+s7+s8+s10-s0-s5, s6+s9+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: ao0, ao3, ao4, ao5, ao6, ao7, ao9.
    ao0 = a4 + an9
    ao1 = max(g0, ao0)
    ao2 = min(an8, ao1)
    ao3 = max(aa9, ao2)
    ao4 = a4 + d3
    ao5 = s6 + g4
    ao6 = max(an9, ao5)
    ao7 = max(ao4, ao6)
    ao8 = min(h1, ao7)
    ao9 = max(b8, ao8)

    # Linear forms: s1+s6+s8-s0, s1+s4+s6+s8+s9-s0-s5, s1+s4+s7+s10-s0, s1+s4+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ap0, ap1, ap2, ap3, ap8, ap9.
    ap0 = min(ah4, ak4)
    ap1 = a3 - s10
    ap2 = a6 + ap1
    ap3 = s7 + ab5
    ap4 = max(ai6, ap3)
    ap5 = max(ap2, ap4)
    ap6 = min(ap0, ap5)
    ap7 = min(ao9, ap6)
    ap8 = max(an9, ap7)
    ap9 = e9 + h4

    # Linear forms: s2+s4+s8+s9+s10-s0, s2+s3+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: aq0, aq1, aq2, aq3, aq4, aq5, aq6, aq7, aq9.
    aq0 = max(al0, an9)
    aq1 = max(s8, m4)
    aq2 = max(aq0, aq1)
    aq3 = min(ap9, aq2)
    aq4 = max(aa9, aq3)
    aq5 = max(k1, m4)
    aq6 = s8 + e6
    aq7 = a4 + aq6
    aq8 = max(s10, r2)
    aq9 = min(aq7, aq8)

    # Linear forms: s4+s7+s10-s5, s2+s4+s9+s10-s0-s5, s2+s3+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ar0, ar2, ar3, ar4, ar5, ar6, ar7, ar8, ar9.
    ar0 = s4 + d0
    ar1 = max(d5, ar0)
    ar2 = min(ad3, ar1)
    ar3 = max(aq9, ar2)
    ar4 = min(aq5, ar3)
    ar5 = e6 - s5
    ar6 = a4 + ar5
    ar7 = max(ak4, ar6)
    ar8 = min(b0, f0)
    ar9 = min(ar7, ar8)

    # Linear forms: s2+s3+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: at5, at6, at7, at9.
    at0 = min(ar4, ar9)
    at1 = max(g0, at0)
    at2 = min(aq4, at1)
    at3 = min(ap8, at2)
    at4 = max(ab6, at3)
    at5 = o9 - s10
    at6 = max(g0, at5)
    at7 = max(am4, at6)
    at8 = min(at4, at7)
    at9 = min(ao3, at8)

    # Linear forms: s2+s3+s6+s9-s0-s5, s2+s6+s8+s9+s10-s0-s5, s6+s8+s10-s5, s1+s4+s6+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: au0, au1, au2, au3, au4, au5, au6, au7, au8, au9.
    au0 = max(ai4, at9)
    au1 = d6 - h1
    au2 = a2 + m0
    au3 = max(g1, au2)
    au4 = min(au1, au3)
    au5 = min(b6, h1)
    au6 = min(ab6, au5)
    au7 = s8 + n1
    au8 = s6 + ab5
    au9 = min(ap9, au8)

    # Linear forms: s2+s3+s6+s9+s10-s0-s5, s2+s3+s7+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: av2, av3, av6, av7, av8, av9.
    av0 = min(au7, au9)
    av1 = max(au6, av0)
    av2 = a4 + an0
    av3 = min(m4, av2)
    av4 = min(ao7, av3)
    av5 = min(av1, av4)
    av6 = max(an9, av5)
    av7 = s3 + ag4
    av8 = max(ap3, ar6)
    av9 = min(f0, av8)

    # Linear forms: s7+s9+s10, s1+s3+s8-s0-s5, s1+s2+s3+s8-s0-s5, s3+s4+s7+s9+s10-s0-s5, s3+s4+s7-s0, s2+s3+s4+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: aw0, aw1, aw2, aw3, aw5, aw6, aw7, aw8, aw9.
    aw0 = min(aq5, av9)
    aw1 = s10 + h6
    aw2 = h5 - aw1
    aw3 = s2 + aw2
    aw4 = min(aw0, aw3)
    aw5 = max(e9, aw4)
    aw6 = min(av7, aw5)
    aw7 = b5 + e4
    aw8 = aw7 - g4
    aw9 = i3 + aw8

    # Linear forms: s2+s3+s4+s7-s0-s5, s1+s4+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ax0, ax1, ax2, ax4, ax5, ax7, ax8, ax9.
    ax0 = aw9 - s10
    ax1 = max(s10, k5)
    ax2 = max(ax0, ax1)
    ax3 = min(b6, ax2)
    ax4 = min(aw6, ax3)
    ax5 = max(k1, ai4)
    ax6 = min(au6, ax5)
    ax7 = max(e3, ax6)
    ax8 = e9 + ah0
    ax9 = min(c9, ax8)

    # Linear forms: s6+s8+s9+s10-s5, s1+s3+s4+s8+s9+s10-s0-s5, s1+s3+s4+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ay0, ay5, ay6, ay7, ay8, ay9.
    ay0 = max(h1, ax9)
    ay1 = min(ax7, ay0)
    ay2 = min(ax4, ay1)
    ay3 = max(g0, ay2)
    ay4 = min(av6, ay3)
    ay5 = max(au4, ay4)
    ay6 = a0 + g4
    ay7 = b6 + g1
    ay8 = ay7 - a9
    ay9 = max(au2, ay8)

    # Linear forms: s1+s3+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: az0, az1, az2, az3, az4, az6, az8, az9.
    az0 = min(e3, ay9)
    az1 = max(ai4, az0)
    az2 = min(ay6, az1)
    az3 = h5 - ac1
    az4 = min(au5, az3)
    az5 = max(au1, az4)
    az6 = max(d3, ai4)
    az7 = min(az5, az6)
    az8 = max(r2, az7)
    az9 = max(k5, ak4)

    # Linear forms: s2+s3+s4-s0.
    # Combine branches by max and min.
    # Used in later blocks: ba0, ba1, ba2, ba9.
    ba0 = m3 - j0
    ba1 = min(b6, ba0)
    ba2 = max(az9, ba1)
    ba3 = min(c9, ba2)
    ba4 = min(az8, ba3)
    ba5 = min(az2, ba4)
    ba6 = max(ai3, ba5)
    ba7 = min(ay5, ba6)
    ba8 = min(ao3, ba7)
    ba9 = max(s7, ba8)

    # Linear forms: s1+s3+s8+s9+s10-s0-s5, s3+s6+s7+s10-s0, s3+s4+s6+s7+s9+s10-s0-s5, s3+s4+s6+s7-s0-s5, s3+s6-s5, s3+s4+s6+s9+s10-s0-s5, s3+s4+s6-s0, s3+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: bb0, bb1, bb2, bb3, bb4, bb5, bb6, bb7, bb8, bb9.
    bb0 = a4 + ad7
    bb1 = min(h1, bb0)
    bb2 = s3 + c2
    bb3 = a6 + bb2
    bb4 = bb3 - b8
    bb5 = max(j0, bb4)
    bb6 = a4 + b3
    bb7 = b5 + bb6
    bb8 = bb7 - g4
    bb9 = s9 + bb8

    # Linear forms: s7+s8+s10-s5, s1+s2+s9-s0, s1+s2+s3+s9-s0-s5, s3+s7+s8+s9+s10-s0-s5, s7+s8+s9-s5.
    # Combine branches by max and min.
    # Used in later blocks: bc1, bc2, bc4, bc6, bc7, bc8, bc9.
    bc0 = max(y2, bb9)
    bc1 = s8 + d0
    bc2 = y1 - bc1
    bc3 = max(e9, bc2)
    bc4 = min(bc0, bc3)
    bc5 = a7 + y3
    bc6 = min(f0, bc5)
    bc7 = f0 + f3
    bc8 = min(a7, bc7)
    bc9 = s7 + c5

    # Linear forms: s1+s2+s10-s0, s3+s4+s8-s0, s3+s4+s6+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bd0, bd1, bd2, bd3, bd4, bd5, bd8, bd9.
    bd0 = y1 - bc9
    bd1 = max(bc8, bd0)
    bd2 = min(bc6, bd1)
    bd3 = max(bc4, bd2)
    bd4 = j1 - g4
    bd5 = n1 + bd4
    bd6 = max(s9, bd5)
    bd7 = min(ac1, bd6)
    bd8 = min(bd3, bd7)
    bd9 = min(bb5, bd8)

    # Linear forms: s3+s4+s6+s9-s0-s5, s3+s4+s6+s10-s0-s5, s3+s6+s8+s10-s0, s3+s4+s6+s8+s9+s10-s0-s5, s3+s4+s6+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: be0, be1, be4, be5, be6, be9.
    be0 = bb7 - s10
    be1 = bb7 - s9
    be2 = max(bc9, be1)
    be3 = min(be0, be2)
    be4 = s3 + a2
    be5 = a6 + be4
    be6 = be5 - b8
    be7 = min(bc1, be6)
    be8 = max(y9, be7)
    be9 = max(be3, be8)

    # Linear forms: s3+s4+s7+s9-s0-s5, s7+s8+s10, s1+s2+s9-s0-s5, s7+s8-s5, s3+s7+s8-s5, s3+s4+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bf0, bf1, bf3, bf4, bf5, bf6, bf7, bf8, bf9.
    bf0 = max(bd9, be9)
    bf1 = aw7 - s10
    bf2 = min(ai3, bf1)
    bf3 = max(au7, bf2)
    bf4 = max(b9, ao5)
    bf5 = s10 + f1
    bf6 = y1 - bf5
    bf7 = f1 - s5
    bf8 = s3 + bf7
    bf9 = b5 + bf8

    # Linear forms: s3+s4+s7+s8-s0-s5, s3+s4+s7+s10-s0-s5, s3+s4+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bg0, bg1, bg2, bg4, bg5, bg7, bg8, bg9.
    bg0 = bf9 - b8
    bg1 = max(bf6, bg0)
    bg2 = max(bf4, bg1)
    bg3 = min(bf3, bg2)
    bg4 = aw7 - s9
    bg5 = max(t2, bg4)
    bg6 = min(am4, bg5)
    bg7 = max(bg3, bg6)
    bg8 = j1 - s10
    bg9 = max(ak4, bg8)

    # Linear forms: s2+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: bh1, bh2, bh3, bh5, bh6, bh7, bh8, bh9.
    bh0 = min(bg7, bg9)
    bh1 = min(bf0, bh0)
    bh2 = max(a9, bh1)
    bh3 = min(f0, h1)
    bh4 = max(x3, bh3)
    bh5 = max(am4, bh4)
    bh6 = min(bh2, bh5)
    bh7 = s6 + i1
    bh8 = max(k5, bh7)
    bh9 = max(m0, x3)

    # Combine branches by max and min.
    # Used in later blocks: bi0, bi5, bi9.
    bi0 = max(g3, am4)
    bi1 = min(o9, am9)
    bi2 = max(bi0, bi1)
    bi3 = min(bh9, bi2)
    bi4 = min(bh8, bi3)
    bi5 = min(bh6, bi4)
    bi6 = max(bb1, bi5)
    bi7 = max(a7, al1)
    bi8 = min(aj7, bi7)
    bi9 = min(bi6, bi8)

    # Linear forms: s4+s6+s7+s8+s9-s0, s3+s6+s7+s8+s9-s0, s1+s2+s6+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bj1, bj2, bj3, bj4, bj5, bj6, bj7, bj9.
    bj0 = min(ba9, bi9)
    bj1 = min(au0, bj0)
    bj2 = b2 + f3
    bj3 = a4 + bj2
    bj4 = max(a6, f0)
    bj5 = min(w2, bj4)
    bj6 = t5 - a9
    bj7 = min(m4, bj6)
    bj8 = min(bj5, bj7)
    bj9 = max(bj3, bj8)

    # Linear forms: s6+s7+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: bk0, bk2, bk3, bk4, bk5, bk6, bk8, bk9.
    bk0 = s6 + y8
    bk1 = min(ar5, bk0)
    bk2 = max(a7, bk1)
    bk3 = min(bj9, bk2)
    bk4 = min(bj1, bk3)
    bk5 = min(ai3, bk4)
    bk6 = max(m2, aa9)
    bk7 = min(t3, au1)
    bk8 = max(bk6, bk7)
    bk9 = min(d7, ak1)

    # Linear forms: s4+s7+s8+s9-s0, s4+s6+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: bl0, bl2, bl3, bl4, bl6, bl8, bl9.
    bl0 = max(n5, au1)
    bl1 = max(bk9, bl0)
    bl2 = min(bk8, bl1)
    bl3 = s4 + f3
    bl4 = max(aa9, bl3)
    bl5 = max(y3, bl4)
    bl6 = min(o7, bl5)
    bl7 = min(bl2, bl6)
    bl8 = max(bk5, bl7)
    bl9 = s6 + b5

    # Linear forms: s4+s7+s9+s10-s0, s4+s7+s8+s10-s0, s6+s7+s8-s5.
    # Combine branches by max and min.
    # Used in later blocks: bm1, bm2, bm3, bm5, bm6, bm7, bm9.
    bm0 = min(d7, bl9)
    bm1 = s7 + b5
    bm2 = max(bm0, bm1)
    bm3 = s5 + d2
    bm4 = min(bm2, bm3)
    bm5 = max(au1, bm4)
    bm6 = min(bl8, bm5)
    bm7 = s6 + bf7
    bm8 = min(f6, bm7)
    bm9 = max(at5, bm8)

    # Linear forms: s1+s2+s4+s9+s10-s0-s5, s1+s2+s4-s0-s5, s1+s2+s3-s0-s5, s2+s7+s9-s0, s2+s6+s9-s0, s2+s4+s6+s9-s0-s5, s2+s4+s6+s10-s0-s5.
    # Combine branches by max.
    # Used in later blocks: bn0, bn1, bn2, bn3, bn4, bn5, bn6, bn7, bn8, bn9.
    bn0 = max(bm6, bm9)
    bn1 = i3 + ag8
    bn2 = bn1 - b8
    bn3 = a4 + bn2
    bn4 = f4 - s8
    bn5 = max(k2, bn4)
    bn6 = m6 - s10
    bn7 = an0 - s10
    bn8 = an0 - s9
    bn9 = max(b9, bn8)

    # Linear forms: s4+s8+s10-s5, s1+s3+s7+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bo0, bo1, bo2, bo3, bo4, bo5, bo6, bo7, bo8, bo9.
    bo0 = s10 + g0
    bo1 = min(i3, ar0)
    bo2 = min(ai4, ai8)
    bo3 = max(r3, aa9)
    bo4 = max(bo2, bo3)
    bo5 = min(bo1, bo4)
    bo6 = max(bo0, bo5)
    bo7 = a4 + r2
    bo8 = min(bo6, bo7)
    bo9 = max(x2, bo8)

    # Linear forms: s2+s4+s6+s7+s8+s9-s0-s5, s2+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: bp0, bp1, bp2, bp3, bp6, bp7, bp8, bp9.
    bp0 = max(a7, y3)
    bp1 = b3 + f4
    bp2 = min(bp0, bp1)
    bp3 = max(aa0, bp2)
    bp4 = min(y6, bp3)
    bp5 = min(bo9, bp4)
    bp6 = max(aj3, bp5)
    bp7 = max(bn9, bp6)
    bp8 = min(bn7, bp7)
    bp9 = f4 - s9

    # Linear forms: s1+s2+s8-s0-s5, s2+s4+s7-s0, s2+s4+s7+s8+s10-s0-s5, s2+s4+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bq0, bq1, bq2, bq3, bq4, bq5, bq6, bq7, bq8, bq9.
    bq0 = max(bp8, bp9)
    bq1 = y1 - aw1
    bq2 = max(g1, bq1)
    bq3 = v4 - g4
    bq4 = max(bf6, bq3)
    bq5 = s2 + d2
    bq6 = max(bq4, bq5)
    bq7 = min(bq2, bq6)
    bq8 = max(v5, bq7)
    bq9 = bq5 - s10

    # Linear forms: s2+s4+s7+s9-s0-s5, s2+s8+s9-s0, s3+s6+s8-s0, s3+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: br1, br2, br3, br4, br5, br6, br7, br8, br9.
    br0 = min(bq8, bq9)
    br1 = min(bq0, br0)
    br2 = v4 - s10
    br3 = min(u8, br2)
    br4 = f4 - s7
    br5 = max(n5, br4)
    br6 = min(br3, br5)
    br7 = ab1 - g4
    br8 = max(br2, br7)
    br9 = m1 - g4

    # Linear forms: s2+s4+s8+s9-s0-s5, s2+s6+s8+s9-s0-s5, s2+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bt0, bt1, bt2, bt3, bt4, bt5, bt6, bt7, bt8, bt9.
    bt0 = g3 - s10
    bt1 = max(br9, bt0)
    bt2 = min(br8, bt1)
    bt3 = l4 - c9
    bt4 = max(aw8, bt3)
    bt5 = l4 - h1
    bt6 = max(bd4, bt5)
    bt7 = min(i4, v6)
    bt8 = max(bg0, bn6)
    bt9 = max(bt7, bt8)

    # Linear forms: s3+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: bu4, bu5, bu6, bu8, bu9.
    bu0 = min(bt6, bt9)
    bu1 = min(bt4, bu0)
    bu2 = min(bt2, bu1)
    bu3 = max(b3, bu2)
    bu4 = bc7 - g4
    bu5 = max(bn7, bu4)
    bu6 = min(bu3, bu5)
    bu7 = min(bg0, bu6)
    bu8 = max(br6, bu7)
    bu9 = max(ai7, bf1)

    # Linear forms: s6+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: bv0, bv4, bv6, bv7, bv8, bv9.
    bv0 = max(c4, bg8)
    bv1 = min(bu9, bv0)
    bv2 = max(m2, bv1)
    bv3 = min(bu8, bv2)
    bv4 = max(i3, bv3)
    bv5 = min(br1, bv4)
    bv6 = max(bn6, bv5)
    bv7 = max(r1, ac8)
    bv8 = max(b9, ar5)
    bv9 = s9 + c2

    # Linear forms: s6+s7+s9-s0, s3+s4+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: bw0, bw1, bw2, bw3, bw4, bw5, bw6, bw7, bw8, bw9.
    bw0 = bv9 - s10
    bw1 = max(c7, bw0)
    bw2 = min(t2, bw1)
    bw3 = min(bv8, bw2)
    bw4 = j1 - s8
    bw5 = max(k2, bw4)
    bw6 = max(c7, bw5)
    bw7 = max(bw3, bw6)
    bw8 = max(ai7, ar5)
    bw9 = min(bh9, bw8)

    # Linear forms: s2+s6+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: bx1, bx4, bx5, bx7, bx8, bx9.
    bx0 = min(bw7, bw9)
    bx1 = max(bv7, bx0)
    bx2 = max(a7, af4)
    bx3 = min(bt0, bx2)
    bx4 = max(n5, bx3)
    bx5 = min(bx1, bx4)
    bx6 = max(c4, bx5)
    bx7 = min(bv6, bx6)
    bx8 = m6 - s9
    bx9 = max(br2, bx8)

    # Combine branches by max and min.
    # Used in later blocks: by2, by5, by8, by9.
    by0 = min(bn8, bx9)
    by1 = max(bp3, by0)
    by2 = max(br1, by1)
    by3 = max(a7, v5)
    by4 = min(br2, by3)
    by5 = max(ai7, by4)
    by6 = min(by2, by5)
    by7 = min(bx7, by6)
    by8 = max(bn5, by7)
    by9 = max(be6, bn4)

    # Linear forms: s2+s4+s6+s7+s9+s10-s0-s5, s2+s4+s6+s7-s0-s5, s3+s8+s9-s5.
    # Combine branches by max and min.
    # Used in later blocks: bz0, bz3, bz4, bz5, bz6, bz7, bz8, bz9.
    bz0 = max(bb4, br4)
    bz1 = min(by9, bz0)
    bz2 = min(bt2, bz1)
    bz3 = max(i3, o7)
    bz4 = max(bz2, bz3)
    bz5 = a6 + c3
    bz6 = bz5 - b8
    bz7 = max(ai2, ai4)
    bz8 = s3 + c5
    bz9 = max(m5, ab6)

    # Linear forms: s1+s3+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ca0, ca1, ca2, ca4, ca5, ca6, ca8, ca9.
    ca0 = h5 - h1
    ca1 = min(bz9, ca0)
    ca2 = min(ag9, ca1)
    ca3 = min(bz8, ca2)
    ca4 = max(bz7, ca3)
    ca5 = min(i3, aj0)
    ca6 = min(w2, ca5)
    ca7 = min(ad7, ca6)
    ca8 = max(h2, ca7)
    ca9 = max(ab6, ca8)

    # Linear forms: s1+s2+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cb1, cb2, cb3, cb4, cb6, cb9.
    cb0 = min(ca4, ca9)
    cb1 = max(bz6, cb0)
    cb2 = max(ak2, ca0)
    cb3 = y1 - h6
    cb4 = min(h1, cb3)
    cb5 = max(b8, cb4)
    cb6 = min(i3, bb0)
    cb7 = min(cb5, cb6)
    cb8 = max(k9, cb7)
    cb9 = min(g1, cb8)

    # Linear forms: s2+s6+s7+s9-s0, s6+s7+s8+s10-s5, s3+s8+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: cc0, cc1, cc3, cc5, cc6, cc7, cc8, cc9.
    cc0 = s9 + c4
    cc1 = min(i3, k5)
    cc2 = max(cc0, cc1)
    cc3 = max(cb9, cc2)
    cc4 = min(cb2, cc3)
    cc5 = min(cb1, cc4)
    cc6 = max(ah3, ar6)
    cc7 = a0 + d0
    cc8 = min(b4, cc7)
    cc9 = a4 + bo0

    # Combine branches by max and min.
    # Used in later blocks: cd1, cd2, cd3, cd4, cd5, cd6, cd7, cd9.
    cd0 = min(cc8, cc9)
    cd1 = min(cc6, cd0)
    cd2 = max(b6, cd1)
    cd3 = max(ai4, bz6)
    cd4 = min(i3, o9)
    cd5 = min(c3, cd4)
    cd6 = max(m5, n0)
    cd7 = min(cd5, cd6)
    cd8 = min(cd3, cd7)
    cd9 = min(cd2, cd8)

    # Combine branches by max and min.
    # Used in later blocks: ce0, ce1, ce4, ce7, ce8, ce9.
    ce0 = max(n2, bz8)
    ce1 = max(o9, ce0)
    ce2 = min(a5, ce1)
    ce3 = max(at5, ce2)
    ce4 = max(p0, cc0)
    ce5 = min(ce3, ce4)
    ce6 = max(e8, ce5)
    ce7 = max(cd9, ce6)
    ce8 = max(t3, aj7)
    ce9 = max(ca1, ce8)

    # Linear forms: s1+s8+s9-s0, s2+s4+s6+s8-s0-s5, s6+s7+s9+s10-s5, s1+s4+s6+s8+s9+s10-s0-s5, s1+s4+s6+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cf0, cf1, cf2, cf3, cf5, cf6, cf7, cf8, cf9.
    cf0 = h4 - s7
    cf1 = max(ce9, cf0)
    cf2 = ak3 - b8
    cf3 = c0 + g4
    cf4 = max(cf2, cf3)
    cf5 = min(aj0, cf4)
    cf6 = max(am9, ay6)
    cf7 = a3 + a6
    cf8 = cf7 - b8
    cf9 = max(m5, cf8)

    # Linear forms: s2+s6+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: cg1, cg2, cg3, cg5, cg6, cg7, cg9.
    cg0 = min(cf6, cf9)
    cg1 = min(cf5, cg0)
    cg2 = max(cf1, cg1)
    cg3 = l4 - d0
    cg4 = min(ai9, cg3)
    cg5 = max(s7, aj0)
    cg6 = max(cg4, cg5)
    cg7 = min(m4, m6)
    cg8 = max(aj0, al1)
    cg9 = min(d5, cg8)

    # Linear forms: s3+s9+s10-s5, s1+s4+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ch1, ch4, ch5, ch6, ch7, ch8, ch9.
    ch0 = min(cg7, cg9)
    ch1 = max(cf9, ch0)
    ch2 = min(cg6, ch1)
    ch3 = max(ca0, ch2)
    ch4 = min(cg2, ch3)
    ch5 = max(d5, m5)
    ch6 = min(ae2, ch5)
    ch7 = s3 + g4
    ch8 = min(e8, ch7)
    ch9 = s8 + b6

    # Linear forms: s3+s8+s9+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: ci0, ci3, ci4, ci9.
    ci0 = min(ch8, ch9)
    ci1 = min(ch6, ci0)
    ci2 = max(ag9, ci1)
    ci3 = a4 + ad5
    ci4 = min(m0, ci3)
    ci5 = min(ci2, ci4)
    ci6 = min(ch4, ci5)
    ci7 = min(ce7, ci6)
    ci8 = min(cc5, ci7)
    ci9 = max(g1, ci8)

    # Linear forms: s6+s7+s8+s9-s5, s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cj0, cj1, cj3, cj5, cj6, cj7, cj9.
    cj0 = c0 + c5
    cj1 = cj0 - s0
    cj2 = max(m0, cj1)
    cj3 = max(ci9, cj2)
    cj4 = min(q1, v8)
    cj5 = max(t8, cj4)
    cj6 = max(e7, k2)
    cj7 = min(ai4, aj0)
    cj8 = min(bo7, cj7)
    cj9 = max(cj6, cj8)

    # Linear forms: s3+s7+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ck0, ck1, ck2, ck3, ck4, ck6, ck9.
    ck0 = min(i2, cj9)
    ck1 = min(n6, ai3)
    ck2 = max(ag4, ck1)
    ck3 = min(ck0, ck2)
    ck4 = bc7 - c5
    ck5 = max(k0, ck4)
    ck6 = min(ch7, ck5)
    ck7 = max(c7, ck6)
    ck8 = min(ck3, ck7)
    ck9 = min(cj5, ck8)

    # Linear forms: s1+s6+s8+s10-s0-s5, s3+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: cl1, cl2, cl3, cl4, cl5, cl8, cl9.
    cl0 = max(cj3, ck9)
    cl1 = a3 - s5
    cl2 = max(i3, cl1)
    cl3 = max(be0, bp9)
    cl4 = m1 - d0
    cl5 = max(bq9, cl4)
    cl6 = min(cl3, cl5)
    cl7 = max(cl2, cl6)
    cl8 = min(cl0, cl7)
    cl9 = min(bz4, cl8)

    # Linear forms: s2+s3+s6+s7+s8+s9-s0-s5, s2+s3+s6+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cm1, cm2, cm3, cm4, cm5, cm6, cm7, cm8, cm9.
    cm0 = min(by8, cl9)
    cm1 = max(bn3, cm0)
    cm2 = f4 + bb6
    cm3 = cm2 - a9
    cm4 = min(t9, cb3)
    cm5 = max(j5, k2)
    cm6 = max(s4, bt3)
    cm7 = max(cm5, cm6)
    cm8 = min(cm4, cm7)
    cm9 = max(cm3, cm8)

    # Linear forms: s3+s4-s5.
    # Combine branches by max and min.
    # Used in later blocks: cn2, cn3, cn4, cn5, cn6, cn7, cn8, cn9.
    cn0 = min(cm1, cm9)
    cn1 = min(bn0, cn0)
    cn2 = max(f0, cn1)
    cn3 = max(ai2, cn2)
    cn4 = bb7 - g8
    cn5 = max(h0, j5)
    cn6 = max(cn4, cn5)
    cn7 = min(i3, cn6)
    cn8 = min(u7, cn7)
    cn9 = min(cn3, cn8)

    # Linear forms: s3+s6+s7+s8+s9+s10-s0-s5, s6+s9-s5, s3+s7+s8+s10-s0, s4+s6+s7+s8+s10-s0-s5, s4+s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: co0, co1, co4, co5, co6, co7, co8, co9.
    co0 = max(ai1, cn9)
    co1 = min(a7, co0)
    co2 = max(ap9, ar0)
    co3 = min(n2, ci0)
    co4 = min(co2, co3)
    co5 = y8 + bb6
    co6 = g6 - s5
    co7 = co5 - co6
    co8 = c2 + g0
    co9 = b3 + f3

    # Linear forms: s1+s2+s7+s10-s0-s5, s3+s4+s9-s0, s1+s2+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cp0, cp1, cp2, cp5, cp6, cp7, cp9.
    cp0 = min(i3, ai4)
    cp1 = y1 - a9
    cp2 = max(j2, cp1)
    cp3 = min(cp0, cp2)
    cp4 = max(co9, cp3)
    cp5 = aw7 - d0
    cp6 = y1 - h1
    cp7 = min(ab6, cp6)
    cp8 = max(cp5, cp7)
    cp9 = min(cp4, cp8)

    # Linear forms: s1+s4+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cq0, cq1, cq5, cq6, cq7, cq8, cq9.
    cq0 = max(co8, cp9)
    cq1 = ad7 - s9
    cq2 = max(ar6, cq1)
    cq3 = min(c7, cq2)
    cq4 = min(p0, cq3)
    cq5 = max(i4, cq4)
    cq6 = min(aj5, cq5)
    cq7 = min(cq0, cq6)
    cq8 = max(e7, bb6)
    cq9 = max(cq7, cq8)

    # Linear forms: s1+s2+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: cr0, cr1, cr2, cr3, cr6, cr8, cr9.
    cr0 = y1 - c9
    cr1 = min(ca0, cr0)
    cr2 = min(bz8, cj0)
    cr3 = min(cr1, cr2)
    cr4 = max(c3, cr3)
    cr5 = min(cq9, cr4)
    cr6 = max(ai4, cr5)
    cr7 = max(co7, cr6)
    cr8 = min(k5, cr7)
    cr9 = min(n0, ch7)

    # Combine branches by max and min.
    # Used in later blocks: ct1, ct2, ct3, ct9.
    ct0 = min(bb6, cr9)
    ct1 = max(cr8, ct0)
    ct2 = max(co4, ct1)
    ct3 = min(an0, cp0)
    ct4 = max(a3, ar0)
    ct5 = min(ct3, ct4)
    ct6 = min(ct2, ct5)
    ct7 = max(co1, ct6)
    ct8 = min(ai0, ct7)
    ct9 = max(ag7, ct8)

    # Combine branches by max and min.
    # Used in later blocks: cu0, cu1, cu3, cu4, cu5, cu6, cu7, cu8, cu9.
    cu0 = max(e7, au1)
    cu1 = min(j0, ay8)
    cu2 = min(cn3, cu1)
    cu3 = max(cu0, cu2)
    cu4 = max(a7, i1)
    cu5 = max(i1, k5)
    cu6 = max(ch8, cu5)
    cu7 = max(aa9, cq1)
    cu8 = min(e6, i3)
    cu9 = min(a3, cu8)

    # Combine branches by max and min.
    # Used in later blocks: cv2, cv3, cv5, cv7, cv8, cv9.
    cv0 = min(cu7, cu9)
    cv1 = min(cu6, cv0)
    cv2 = max(cu4, cv1)
    cv3 = min(bk6, bz3)
    cv4 = min(ab6, ai9)
    cv5 = max(aj0, cv4)
    cv6 = min(ak4, cv5)
    cv7 = max(e6, cv6)
    cv8 = min(e8, ay6)
    cv9 = max(a3, am4)

    # Combine branches by max and min.
    # Used in later blocks: cw5, cw6, cw7, cw9.
    cw0 = min(cv8, cv9)
    cw1 = max(n7, cw0)
    cw2 = min(d9, cw1)
    cw3 = min(cv7, cw2)
    cw4 = min(cv3, cw3)
    cw5 = max(m0, bl6)
    cw6 = min(ai3, cw5)
    cw7 = max(i1, cw6)
    cw8 = max(cw4, cw7)
    cw9 = min(cv2, cw8)

    # Linear forms: s1+s6+s8+s9-s0, s1+s7+s8+s9+s10-s0, s1+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: cx0, cx1, cx2, cx3, cx4, cx5, cx6, cx8, cx9.
    cx0 = s9 + ap1
    cx1 = max(ah9, cx0)
    cx2 = s1 + y8
    cx3 = cx2 - s7
    cx4 = min(i3, ay8)
    cx5 = min(cx3, cx4)
    cx6 = max(cf0, cx5)
    cx7 = min(au1, cx0)
    cx8 = min(aa9, ak4)
    cx9 = max(cx7, cx8)

    # Linear forms: s2+s4+s7+s8+s9-s0-s5, s4+s6+s7+s8-s0-s5, s4+s7+s8+s9+s10-s0-s5, s4+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: cy0, cy4, cy5, cy6, cy7, cy8, cy9.
    cy0 = max(cx6, cx9)
    cy1 = min(cx1, cy0)
    cy2 = min(cw9, cy1)
    cy3 = min(cu3, cy2)
    cy4 = max(s4, cy3)
    cy5 = s2 + aa2
    cy6 = co8 - s10
    cy7 = max(ab6, cy6)
    cy8 = e9 + f3
    cy9 = cy8 - g4

    # Linear forms: s2+s3+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: cz0, cz1, cz2, cz3, cz4, cz5, cz6, cz8, cz9.
    cz0 = max(b8, cy9)
    cz1 = min(cy7, cz0)
    cz2 = max(ai6, cz1)
    cz3 = min(an3, cz2)
    cz4 = max(bq5, cz3)
    cz5 = o9 - g4
    cz6 = min(h1, cz5)
    cz7 = max(ai9, cz6)
    cz8 = min(a9, cz7)
    cz9 = max(v4, aj0)

    # Combine branches by max and min.
    # Used in later blocks: da0, da1, da2, da4, da5, da6, da7, da8, da9.
    da0 = max(cz8, cz9)
    da1 = min(cz4, da0)
    da2 = max(a3, w2)
    da3 = min(da1, da2)
    da4 = max(cy5, da3)
    da5 = max(i1, aa9)
    da6 = max(e9, ai4)
    da7 = max(s7, da6)
    da8 = max(n7, da7)
    da9 = min(ay8, cn6)

    # Linear forms: s1+s3+s6+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: db0, db1, db3, db5, db9.
    db0 = max(d9, w2)
    db1 = a4 + ad3
    db2 = min(cu8, db1)
    db3 = min(db0, db2)
    db4 = min(a3, c9)
    db5 = max(h1, db4)
    db6 = min(db3, db5)
    db7 = min(da9, db6)
    db8 = min(da8, db7)
    db9 = max(da5, db8)

    # Combine branches by max and min.
    # Used in later blocks: dc0, dc3, dc4, dc5, dc8, dc9.
    dc0 = min(c9, cp0)
    dc1 = max(y3, aj0)
    dc2 = min(al2, dc1)
    dc3 = min(dc0, dc2)
    dc4 = max(e7, aj0)
    dc5 = min(cq8, dc4)
    dc6 = max(bq5, dc5)
    dc7 = min(dc3, dc6)
    dc8 = max(a9, dc7)
    dc9 = min(da0, dc8)

    # Combine branches by max and min.
    # Used in later blocks: dd0, dd3, dd4, dd8, dd9.
    dd0 = max(cx0, dc9)
    dd1 = min(db9, dd0)
    dd2 = min(da4, dd1)
    dd3 = max(ai9, dd2)
    dd4 = min(d9, cp0)
    dd5 = min(a3, dc4)
    dd6 = max(h6, dd5)
    dd7 = min(dd4, dd6)
    dd8 = max(dc3, dd7)
    dd9 = max(c9, an0)

    # Linear forms: s2+s3+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: de1, de2, de3, de4, de8, de9.
    de0 = max(aj0, bq5)
    de1 = min(dd9, de0)
    de2 = a4 + bq5
    de3 = min(b0, n2)
    de4 = max(cx3, de3)
    de5 = min(de2, de4)
    de6 = min(de1, de5)
    de7 = min(dd8, de6)
    de8 = max(bn7, de7)
    de9 = min(an0, cf2)

    # Linear forms: s4+s6+s9-s5.
    # Combine branches by max and min.
    # Used in later blocks: df5, df6, df7, df8, df9.
    df0 = max(al2, de9)
    df1 = min(c9, dc4)
    df2 = max(cx0, df1)
    df3 = min(df0, df2)
    df4 = min(de8, df3)
    df5 = max(a9, df4)
    df6 = s4 + co6
    df7 = max(k6, df6)
    df8 = max(ab6, cu1)
    df9 = min(m0, df8)

    # Linear forms: s1+s2+s7+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dg0, dg1, dg2, dg3, dg4, dg5, dg6, dg9.
    dg0 = max(ai2, cz5)
    dg1 = max(ac1, ai4)
    dg2 = i3 + i7
    dg3 = min(f0, dg2)
    dg4 = min(dg1, dg3)
    dg5 = max(dg0, dg4)
    dg6 = min(df9, dg5)
    dg7 = min(df7, dg6)
    dg8 = min(df5, dg7)
    dg9 = min(dd3, dg8)

    # Combine branches by max and min.
    # Used in later blocks: dh2, dh3, dh4, dh5, dh6, dh7, dh9.
    dh0 = min(cy4, dg9)
    dh1 = min(ct9, dh0)
    dh2 = max(f6, dh1)
    dh3 = min(c7, cf2)
    dh4 = max(s4, g5)
    dh5 = min(i3, cc9)
    dh6 = min(g9, dh5)
    dh7 = max(i4, aa9)
    dh8 = max(e8, h7)
    dh9 = min(dh7, dh8)

    # Combine branches by max and min.
    # Used in later blocks: di2, di3, di4, di5, di6, di7, di8, di9.
    di0 = min(dh6, dh9)
    di1 = min(cu3, di0)
    di2 = max(dh4, di1)
    di3 = max(j7, ag8)
    di4 = min(ab7, di3)
    di5 = min(ai8, cc9)
    di6 = min(al2, di5)
    di7 = min(b6, cp0)
    di8 = max(h7, n2)
    di9 = min(di7, di8)

    # Combine branches by max and min.
    # Used in later blocks: dj1, dj2, dj3, dj4, dj5, dj6, dj7, dj8, dj9.
    dj0 = min(di6, di9)
    dj1 = max(di4, dj0)
    dj2 = max(ar0, bq5)
    dj3 = min(l4, ar6)
    dj4 = max(ag8, dj3)
    dj5 = min(m0, dj4)
    dj6 = max(g4, ao0)
    dj7 = max(aj0, dj6)
    dj8 = min(dj5, dj7)
    dj9 = min(i3, an3)

    # Combine branches by max and min.
    # Used in later blocks: dk0, dk1, dk2, dk3, dk7, dk8, dk9.
    dk0 = min(bo0, dj9)
    dk1 = max(dj8, dk0)
    dk2 = min(g9, au1)
    dk3 = max(dk1, dk2)
    dk4 = max(dj2, dk3)
    dk5 = min(dj1, dk4)
    dk6 = min(di2, dk5)
    dk7 = max(h2, dk6)
    dk8 = min(ak7, bz8)
    dk9 = max(j5, ab5)

    # Linear forms: s2+s4+s7+s8+s9+s10-s0-s5, s3+s4+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dl0, dl1, dl2, dl8, dl9.
    dl0 = min(an0, dj2)
    dl1 = e9 + f4
    dl2 = min(ak3, ar0)
    dl3 = max(dl1, dl2)
    dl4 = min(dd4, dl3)
    dl5 = min(ct2, dl4)
    dl6 = max(dl0, dl5)
    dl7 = min(dk9, dl6)
    dl8 = max(dk8, dl7)
    dl9 = s3 + aa2

    # Linear forms: s1+s2+s10-s0-s5, s3+s4+s6+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: dm0, dm1, dm4, dm5, dm6, dm7, dm8, dm9.
    dm0 = max(s7, ao5)
    dm1 = y1 - f2
    dm2 = max(b9, dm1)
    dm3 = min(d5, dm2)
    dm4 = max(f0, dm3)
    dm5 = min(dm0, dm4)
    dm6 = max(dl9, dm5)
    dm7 = max(a6, k5)
    dm8 = s10 + bb8
    dm9 = max(am2, dl9)

    # Combine branches by max and min.
    # Used in later blocks: dn1, dn3, dn6, dn8, dn9.
    dn0 = max(dm8, dm9)
    dn1 = min(dm7, dn0)
    dn2 = min(dm6, dn1)
    dn3 = max(bn2, dn2)
    dn4 = max(f0, bn2)
    dn5 = min(m0, dn4)
    dn6 = max(k2, dn5)
    dn7 = max(g0, n5)
    dn8 = max(dn6, dn7)
    dn9 = max(cy5, dm0)

    # Linear forms: s4+s7+s9-s5.
    # Combine branches by max and min.
    # Used in later blocks: do1, do2, do3, do4, do5, do6, do7, do8, do9.
    do0 = min(dn8, dn9)
    do1 = min(dn3, do0)
    do2 = s4 + am3
    do3 = min(m0, do2)
    do4 = max(do1, do3)
    do5 = max(ai8, ct2)
    do6 = max(a7, dh6)
    do7 = min(i3, w2)
    do8 = min(h1, do7)
    do9 = max(au1, do8)

    # Linear forms: s1+s2+s6+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dp0, dp1, dp2, dp3, dp4, dp6, dp9.
    dp0 = min(av2, do9)
    dp1 = max(a9, aa9)
    dp2 = min(dp0, dp1)
    dp3 = t5 - h1
    dp4 = min(a9, dp3)
    dp5 = max(ab5, dp4)
    dp6 = max(dp2, dp5)
    dp7 = min(do6, dp6)
    dp8 = min(do5, dp7)
    dp9 = max(do4, dp8)

    # Linear forms: s1+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: dq3, dq5, dq6, dq7, dq8, dq9.
    dq0 = min(q3, di5)
    dq1 = max(an0, dq0)
    dq2 = max(q7, bq5)
    dq3 = min(cb6, dk9)
    dq4 = min(dq2, dq3)
    dq5 = min(dq1, dq4)
    dq6 = cx2 - s8
    dq7 = max(f8, dq6)
    dq8 = max(ak7, dq7)
    dq9 = min(k9, dq8)

    # Linear forms: s2+s4+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: dr1, dr3, dr4, dr5, dr6, dr7, dr8, dr9.
    dr0 = max(df6, dq9)
    dr1 = max(dq5, dr0)
    dr2 = max(ah1, ai8)
    dr3 = min(df9, dr2)
    dr4 = max(g3, w2)
    dr5 = max(ah1, dr4)
    dr6 = s8 + i1
    dr7 = max(a5, u7)
    dr8 = max(dr6, dr7)
    dr9 = max(bb0, ce1)

    # Combine branches by max and min.
    # Used in later blocks: dt7, dt8, dt9.
    dt0 = min(dr8, dr9)
    dt1 = min(dr5, dt0)
    dt2 = min(dr3, dt1)
    dt3 = min(dr1, dt2)
    dt4 = min(dp9, dt3)
    dt5 = min(dl8, dt4)
    dt6 = min(dk7, dt5)
    dt7 = max(g1, dt6)
    dt8 = min(g9, ai4)
    dt9 = max(j5, dt8)

    # Linear forms: s1+s7+s8+s10-s0, s4+s6+s8-s5.
    # Combine branches by max and min.
    # Used in later blocks: du1, du2, du3, du6, du9.
    du0 = max(ap1, dc4)
    du1 = min(dt9, du0)
    du2 = cx2 - s9
    du3 = s4 + l5
    du4 = min(du2, du3)
    du5 = max(de4, du4)
    du6 = min(b0, i3)
    du7 = min(cz9, du6)
    du8 = min(du5, du7)
    du9 = min(du1, du8)

    # Combine branches by max and min.
    # Used in later blocks: dv5, dv9.
    dv0 = max(h2, du9)
    dv1 = min(ak7, dv0)
    dv2 = max(p0, dq6)
    dv3 = min(k5, dv2)
    dv4 = max(df6, dv3)
    dv5 = min(j5, dv4)
    dv6 = max(f1, dv5)
    dv7 = max(dv1, dv6)
    dv8 = min(dt7, dv7)
    dv9 = max(dh3, dv8)

    # Linear forms: s1+s6+s7+s8-s0, s3+s8+s10-s0, s2+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: dw0, dw3, dw6, dw7, dw8, dw9.
    dw0 = s8 + ah0
    dw1 = min(bb6, bo0)
    dw2 = min(an0, dw1)
    dw3 = max(f0, f8)
    dw4 = min(a7, dw3)
    dw5 = max(g3, dw4)
    dw6 = max(dw2, dw5)
    dw7 = bc7 - am3
    dw8 = max(z9, dw7)
    dw9 = d5 - s6

    # Linear forms: s2+s9+s10-s0, s4+s6+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: dx0, dx1, dx4, dx8, dx9.
    dx0 = max(g8, n8)
    dx1 = m6 - s6
    dx2 = min(t2, dx1)
    dx3 = max(dx0, dx2)
    dx4 = min(dw9, dx3)
    dx5 = min(n6, o6)
    dx6 = max(dx4, dx5)
    dx7 = min(dw8, dx6)
    dx8 = max(o8, dx7)
    dx9 = b3 + y8

    # Combine branches by max and min.
    # Used in later blocks: dy0, dy2, dy4, dy5, dy6, dy9.
    dy0 = max(c7, h0)
    dy1 = min(dx9, dy0)
    dy2 = min(al1, dy1)
    dy3 = min(bx5, dy2)
    dy4 = min(dx8, dy3)
    dy5 = max(bt0, bx8)
    dy6 = max(bn8, br4)
    dy7 = min(bn6, dy6)
    dy8 = min(dy5, dy7)
    dy9 = min(cj3, dy8)

    # Combine branches by max and min.
    # Used in later blocks: dz1, dz2, dz6, dz7, dz8, dz9.
    dz0 = max(s4, dy9)
    dz1 = max(dy4, dz0)
    dz2 = max(b5, n6)
    dz3 = max(bw3, dz2)
    dz4 = min(cm5, dz3)
    dz5 = min(n8, af4)
    dz6 = max(dz4, dz5)
    dz7 = max(c9, ai3)
    dz8 = max(d7, dz7)
    dz9 = max(f0, i5)

    # Linear forms: s4+s7+s10-s0, s4+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ea0, ea1, ea3, ea4, ea7, ea8, ea9.
    ea0 = min(y2, dz9)
    ea1 = min(dz8, ea0)
    ea2 = min(dd9, ea1)
    ea3 = max(bc9, ea2)
    ea4 = min(s3, an3)
    ea5 = max(i4, ea4)
    ea6 = min(b8, ea5)
    ea7 = min(ea3, ea6)
    ea8 = cy8 - c5
    ea9 = cy8 - am3

    # Linear forms: s1+s6+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: eb0, eb6, eb7, eb8, eb9.
    eb0 = max(t2, ea9)
    eb1 = min(ea8, eb0)
    eb2 = min(af4, eb1)
    eb3 = max(k0, eb2)
    eb4 = min(ea7, eb3)
    eb5 = max(c7, eb4)
    eb6 = min(dz6, eb5)
    eb7 = max(dz1, eb6)
    eb8 = s9 + d9
    eb9 = min(eb7, eb8)

    # Combine branches by max and min.
    # Used in later blocks: ec0, ec1, ec2, ec3, ec4, ec9.
    ec0 = max(b6, j5)
    ec1 = max(j0, ai4)
    ec2 = min(da6, ec1)
    ec3 = min(ah2, ec2)
    ec4 = max(e9, ec3)
    ec5 = min(ec0, ec4)
    ec6 = min(eb9, ec5)
    ec7 = max(at5, ec6)
    ec8 = min(dw6, ec7)
    ec9 = max(dw0, ec8)

    # Linear forms: s4+s7+s8-s5.
    # Combine branches by max and min.
    # Used in later blocks: ed0, ed1, ed2, ed6, ed7, ed8, ed9.
    ed0 = s4 + bf7
    ed1 = max(w2, an0)
    ed2 = max(a7, ed1)
    ed3 = max(di8, ed2)
    ed4 = min(ch7, ed3)
    ed5 = max(bn7, cy5)
    ed6 = max(ed4, ed5)
    ed7 = max(ar6, cx0)
    ed8 = max(d9, ed7)
    ed9 = max(bq5, cx0)

    # Linear forms: s2+s3+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ee0, ee3, ee4, ee5, ee6, ee9.
    ee0 = max(f0, ed9)
    ee1 = min(ed8, ee0)
    ee2 = min(ed6, ee1)
    ee3 = max(ed0, ee2)
    ee4 = a4 + cy5
    ee5 = max(b8, bn8)
    ee6 = min(i3, ee5)
    ee7 = min(dc4, ee6)
    ee8 = max(ee4, ee7)
    ee9 = min(f5, ee8)

    # Combine branches by max and min.
    # Used in later blocks: ef4, ef5, ef9.
    ef0 = min(ee3, ee9)
    ef1 = min(ec9, ef0)
    ef2 = min(dv9, ef1)
    ef3 = min(dh2, ef2)
    ef4 = max(b3, ef3)
    ef5 = max(ag6, ef4)
    ef6 = min(ag4, ef5)
    ef7 = max(aa7, ef6)
    ef8 = min(q2, ef7)
    ef9 = max(k2, ef8)

    # Linear forms: s2+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: eg4, eg5, eg7, eg9.
    eg0 = min(ag3, ef9)
    eg1 = min(aa8, eg0)
    eg2 = max(b3, eg1)
    eg3 = min(t0, eg2)
    eg4 = l4 - b8
    eg5 = max(b8, eg4)
    eg6 = min(m0, eg5)
    eg7 = max(eg3, eg6)
    eg8 = min(w2, aq5)
    eg9 = max(ai9, eg8)

    # Combine branches by max and min.
    # Used in later blocks: eh0, eh1, eh2, eh3, eh5, eh6, eh7, eh8, eh9.
    eh0 = max(eg7, eg9)
    eh1 = min(n2, eh0)
    eh2 = min(m9, eh1)
    eh3 = max(m2, eh2)
    eh4 = min(m1, eh3)
    eh5 = max(m0, eh4)
    eh6 = max(h7, i7)
    eh7 = max(ad4, ea4)
    eh8 = max(r1, eh7)
    eh9 = min(eh6, eh8)

    # Combine branches by max and min.
    # Used in later blocks: ei2, ei3, ei5, ei6, ei7, ei8, ei9.
    ei0 = max(ce8, eh9)
    ei1 = min(h7, do7)
    ei2 = max(g5, au1)
    ei3 = max(ei1, ei2)
    ei4 = max(cg3, ei3)
    ei5 = min(ei0, ei4)
    ei6 = max(ad4, ar6)
    ei7 = min(i3, ei6)
    ei8 = max(df6, ei7)
    ei9 = max(al1, ar0)

    # Linear forms: s3+s6+s10-s5, s1+s4+s6+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ej0, ej1, ej2, ej3, ej4, ej6, ej9.
    ej0 = s3 + n1
    ej1 = min(db1, ej0)
    ej2 = max(al1, ej1)
    ej3 = min(ei9, ej2)
    ej4 = e9 + ap1
    ej5 = min(du6, ej4)
    ej6 = min(ej3, ej5)
    ej7 = max(ei8, ej6)
    ej8 = min(k9, ej7)
    ej9 = min(ei5, ej8)

    # Linear forms: s2+s7+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ek1, ek2, ek3, ek4, ek5, ek9.
    ek0 = min(eh5, ej9)
    ek1 = max(g5, ek0)
    ek2 = max(l9, ek1)
    ek3 = l4 - co6
    ek4 = min(aa9, aq6)
    ek5 = max(dl2, ek4)
    ek6 = min(ek3, ek5)
    ek7 = min(ek2, ek6)
    ek8 = max(k9, ek7)
    ek9 = min(k8, ek8)

    # Linear forms: s2+s3+s6+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: el1, el2, el3, el6, el8, el9.
    el0 = max(i1, ek9)
    el1 = min(i0, el0)
    el2 = a7 + ai7
    el3 = max(e4, el2)
    el4 = min(an9, el3)
    el5 = min(el1, el4)
    el6 = max(g2, el5)
    el7 = min(f9, el6)
    el8 = max(e5, el7)
    el9 = max(c9, f8)

    # Linear forms: s2+s6+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: em0, em1, em2, em3, em6, em7, em8, em9.
    em0 = max(ad7, el9)
    em1 = max(f8, l6)
    em2 = min(c9, ch5)
    em3 = max(em1, em2)
    em4 = min(em0, em3)
    em5 = min(el8, em4)
    em6 = max(e1, em5)
    em7 = s9 + d5
    em8 = max(b8, j5)
    em9 = max(ax9, em8)

    # Combine branches by max and min.
    # Used in later blocks: en1, en2, en4, en5, en6, en8, en9.
    en0 = min(c3, ad4)
    en1 = max(em9, en0)
    en2 = min(em7, en1)
    en3 = min(d3, en2)
    en4 = max(b8, en3)
    en5 = min(db1, dj9)
    en6 = min(c3, e1)
    en7 = max(bo0, en6)
    en8 = min(en5, en7)
    en9 = min(m4, bo7)

    # Linear forms: s2+s3+s6+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: eo0, eo5, eo7, eo8, eo9.
    eo0 = f0 + ai7
    eo1 = max(r2, eo0)
    eo2 = min(en9, eo1)
    eo3 = min(en8, eo2)
    eo4 = min(en4, eo3)
    eo5 = max(cg3, eo4)
    eo6 = min(b8, ak1)
    eo7 = max(k9, eo6)
    eo8 = max(ei6, eo7)
    eo9 = max(d5, bo7)

    # Combine branches by max and min.
    # Used in later blocks: ep0, ep1, ep2, ep3, ep4, ep6, ep8, ep9.
    ep0 = min(eo8, eo9)
    ep1 = max(an9, ep0)
    ep2 = max(e1, i1)
    ep3 = min(bo7, cu8)
    ep4 = min(an3, ep3)
    ep5 = max(d3, bo0)
    ep6 = min(ep4, ep5)
    ep7 = min(em9, ep6)
    ep8 = max(ep2, ep7)
    ep9 = max(m9, ag7)

    # Combine branches by max and min.
    # Used in later blocks: eq3, eq4, eq5, eq6, eq7, eq8, eq9.
    eq0 = min(ep8, ep9)
    eq1 = min(ep1, eq0)
    eq2 = min(eo5, eq1)
    eq3 = max(ca0, eq2)
    eq4 = max(c3, k5)
    eq5 = min(ai9, ce4)
    eq6 = max(eq4, eq5)
    eq7 = min(e1, eq6)
    eq8 = max(k5, ad7)
    eq9 = max(d5, k5)

    # Linear forms: s1+s4+s6+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: er2, er3, er4, er5, er6, er7, er9.
    er0 = min(k6, eq9)
    er1 = min(eq8, er0)
    er2 = max(eq7, er1)
    er3 = ad3 - s10
    er4 = max(m4, v6)
    er5 = min(en5, er4)
    er6 = min(ad3, er5)
    er7 = max(j5, er6)
    er8 = max(dq6, ej0)
    er9 = min(aw1, er8)

    # Combine branches by max and min.
    # Used in later blocks: et0, et2, et3, et4, et7, et9.
    et0 = min(ch6, er9)
    et1 = min(bj6, bo0)
    et2 = max(b8, l6)
    et3 = max(et1, et2)
    et4 = min(e1, n2)
    et5 = min(d3, et4)
    et6 = max(et3, et5)
    et7 = min(et0, et6)
    et8 = min(er7, et7)
    et9 = max(er3, et8)

    # Combine branches by max and min.
    # Used in later blocks: eu1, eu2, eu3, eu5, eu7, eu8, eu9.
    eu0 = min(er2, et9)
    eu1 = max(h6, eu0)
    eu2 = max(at5, df6)
    eu3 = min(aj7, eu2)
    eu4 = max(aj0, ek3)
    eu5 = max(m6, ar0)
    eu6 = min(g7, eu5)
    eu7 = min(eu4, eu6)
    eu8 = max(n0, r2)
    eu9 = min(m4, eu8)

    # Combine branches by max and min.
    # Used in later blocks: ev0, ev1, ev4, ev5, ev6, ev7, ev9.
    ev0 = min(eu7, eu9)
    ev1 = min(cd4, ev0)
    ev2 = max(eu3, ev1)
    ev3 = max(ad5, ap9)
    ev4 = min(ev2, ev3)
    ev5 = max(c9, ad4)
    ev6 = min(m4, ev5)
    ev7 = max(f8, an9)
    ev8 = max(ev6, ev7)
    ev9 = min(ev4, ev8)

    # Linear forms: s1+s3+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: ew0, ew4, ew5, ew7, ew8, ew9.
    ew0 = max(m5, ag7)
    ew1 = max(g1, k1)
    ew2 = min(ao5, ew1)
    ew3 = min(ew0, ew2)
    ew4 = max(ev9, ew3)
    ew5 = a4 + ag8
    ew6 = max(aj7, an3)
    ew7 = min(ew5, ew6)
    ew8 = min(m0, ew7)
    ew9 = max(a7, an9)

    # Combine branches by max and min.
    # Used in later blocks: ex0, ex8, ex9.
    ex0 = min(i3, m8)
    ex1 = max(ew9, ex0)
    ex2 = min(ew8, ex1)
    ex3 = min(ew4, ex2)
    ex4 = min(eu1, ex3)
    ex5 = min(eq3, ex4)
    ex6 = min(em6, ex5)
    ex7 = max(d8, ex6)
    ex8 = min(c7, ex7)
    ex9 = min(ab0, ad4)

    # Linear forms: s6+s7+s8+s9-s0, s6+s7+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ey0, ey1, ey3, ey4, ey5, ey7, ey8, ey9.
    ey0 = s6 + f3
    ey1 = min(k0, bk0)
    ey2 = min(j0, ey0)
    ey3 = max(m4, ey2)
    ey4 = min(ey1, ey3)
    ey5 = max(ey0, ey4)
    ey6 = max(m0, ey5)
    ey7 = min(aj7, ey6)
    ey8 = s8 + c2
    ey9 = min(n5, ey8)

    # Linear forms: s2+s6+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: ez0, ez1, ez3, ez4, ez5, ez6, ez8, ez9.
    ez0 = max(q2, ey9)
    ez1 = max(ey7, ez0)
    ez2 = max(b9, r3)
    ez3 = l4 - g4
    ez4 = max(dm1, ez3)
    ez5 = min(m5, ez4)
    ez6 = min(ez2, ez5)
    ez7 = max(bg8, ez6)
    ez8 = min(ez1, ez7)
    ez9 = max(ex9, ez8)

    # Combine branches by max and min.
    # Used in later blocks: fa0, fa3, fa4, fa5, fa7, fa9.
    fa0 = min(m5, ab5)
    fa1 = min(r3, ah0)
    fa2 = max(s3, fa1)
    fa3 = min(fa0, fa2)
    fa4 = max(r3, ey0)
    fa5 = max(fa3, fa4)
    fa6 = min(ez9, fa5)
    fa7 = max(ex8, fa6)
    fa8 = max(i1, ca0)
    fa9 = min(bz8, fa8)

    # Combine branches by max and min.
    # Used in later blocks: fb0, fb1, fb2, fb3, fb4, fb5, fb7, fb9.
    fb0 = max(m5, ai2)
    fb1 = max(e7, m5)
    fb2 = max(fb0, fb1)
    fb3 = min(m4, fb2)
    fb4 = min(i3, ad3)
    fb5 = max(d3, ar0)
    fb6 = min(fb4, fb5)
    fb7 = min(fb3, fb6)
    fb8 = max(k1, en9)
    fb9 = min(ej4, fb8)

    # Linear forms: s1+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: fc0, fc1, fc2, fc8, fc9.
    fc0 = min(cc9, fb9)
    fc1 = max(c3, h7)
    fc2 = min(n2, fc1)
    fc3 = min(ep4, fc2)
    fc4 = min(fc0, fc3)
    fc5 = max(fb7, fc4)
    fc6 = max(eh2, fb5)
    fc7 = min(fc5, fc6)
    fc8 = max(fa9, fc7)
    fc9 = g9 - s10

    # Linear forms: s2+s3+s4+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: fd0, fd3, fd4, fd5, fd6, fd7, fd8, fd9.
    fd0 = min(ai2, fc9)
    fd1 = max(i5, cq1)
    fd2 = max(fd0, fd1)
    fd3 = m3 - b8
    fd4 = max(cf0, fd3)
    fd5 = min(ab5, fd4)
    fd6 = max(p0, ad4)
    fd7 = max(fd5, fd6)
    fd8 = max(al5, fd7)
    fd9 = min(fd2, fd8)

    # Combine branches by max and min.
    # Used in later blocks: fe0, fe1, fe4, fe5, fe6, fe7, fe9.
    fe0 = max(e4, fd9)
    fe1 = max(c9, al5)
    fe2 = min(fe0, fe1)
    fe3 = max(b3, fe2)
    fe4 = max(i7, au7)
    fe5 = max(v6, ai3)
    fe6 = min(fe4, fe5)
    fe7 = min(k1, n0)
    fe8 = min(fe6, fe7)
    fe9 = min(fe3, fe8)

    # Combine branches by max and min.
    # Used in later blocks: ff1, ff2, ff3, ff4, ff5, ff6, ff9.
    ff0 = max(e3, fe9)
    ff1 = min(ea3, ff0)
    ff2 = min(b6, f5)
    ff3 = max(w2, cp1)
    ff4 = min(bo1, ff3)
    ff5 = min(ff2, ff4)
    ff6 = max(d0, bd0)
    ff7 = min(am3, bc2)
    ff8 = max(ff6, ff7)
    ff9 = min(dg2, ff8)

    # Combine branches by max and min.
    # Used in later blocks: fg0, fg1, fg2, fg3, fg4, fg5, fg6, fg7, fg9.
    fg0 = max(ar0, ar6)
    fg1 = min(ad5, fg0)
    fg2 = max(ff4, fg1)
    fg3 = min(ak1, fg2)
    fg4 = min(ff9, fg3)
    fg5 = min(ah3, de2)
    fg6 = max(ad4, al2)
    fg7 = max(fg5, fg6)
    fg8 = min(fg4, fg7)
    fg9 = max(ff5, fg8)

    # Combine branches by max and min.
    # Used in later blocks: fh0, fh1, fh2, fh3, fh4, fh5, fh7, fh9.
    fh0 = max(ag8, at5)
    fh1 = max(ab5, ai9)
    fh2 = min(fh0, fh1)
    fh3 = max(aj0, fh2)
    fh4 = max(ar6, ej4)
    fh5 = max(fh3, fh4)
    fh6 = min(an3, fh5)
    fh7 = min(fg9, fh6)
    fh8 = min(cp6, do2)
    fh9 = max(f8, fh8)

    # Combine branches by max and min.
    # Used in later blocks: fi0, fi1, fi3, fi4, fi5, fi6, fi8, fi9.
    fi0 = max(at5, er3)
    fi1 = min(b6, cd4)
    fi2 = min(j5, o9)
    fi3 = max(ad4, cg3)
    fi4 = max(fi2, fi3)
    fi5 = max(n6, q2)
    fi6 = max(n8, bw0)
    fi7 = min(fi5, fi6)
    fi8 = max(ad6, fi7)
    fi9 = max(f0, r3)

    # Combine branches by max and min.
    # Used in later blocks: fj0, fj1, fj4, fj5, fj6, fj7, fj9.
    fj0 = min(e6, fi9)
    fj1 = max(e3, fj0)
    fj2 = min(bc8, fj1)
    fj3 = max(bj6, fj2)
    fj4 = min(bz3, fj3)
    fj5 = min(r5, fj4)
    fj6 = max(n8, fj5)
    fj7 = min(j9, cl1)
    fj8 = min(fj6, fj7)
    fj9 = max(aa2, fj8)

    # Linear forms: s1+s4+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: fk0, fk3, fk4, fk5, fk6, fk7, fk8, fk9.
    fk0 = max(aa2, be1)
    fk1 = min(fj9, fk0)
    fk2 = min(fi8, fk1)
    fk3 = max(b9, fk2)
    fk4 = min(i3, r2)
    fk5 = max(fk3, fk4)
    fk6 = r2 - g4
    fk7 = max(bq1, fk6)
    fk8 = max(n0, fk7)
    fk9 = min(ad5, fk8)

    # Combine branches by max and min.
    # Used in later blocks: fl2, fl4, fl5, fl9.
    fl0 = max(e1, fk9)
    fl1 = min(d5, fl0)
    fl2 = max(h2, fl1)
    fl3 = min(d5, ad3)
    fl4 = min(cf8, fl3)
    fl5 = max(r2, fl4)
    fl6 = max(q7, fl5)
    fl7 = max(d3, n0)
    fl8 = min(cd5, fl7)
    fl9 = min(fl6, fl8)

    # Combine branches by max and min.
    # Used in later blocks: fm0, fm2, fm3, fm6, fm7, fm9.
    fm0 = min(fl2, fl9)
    fm1 = min(fk5, fm0)
    fm2 = max(d5, fm1)
    fm3 = max(f0, er3)
    fm4 = min(bj4, fm3)
    fm5 = min(k2, t1)
    fm6 = max(y3, fm5)
    fm7 = max(fm4, fm6)
    fm8 = max(n0, o9)
    fm9 = min(fb1, fm8)

    # Linear forms: s1+s4+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: fn0, fn1, fn2, fn3, fn4, fn6, fn7, fn8, fn9.
    fn0 = min(fm7, fm9)
    fn1 = min(g5, al1)
    fn2 = min(fn0, fn1)
    fn3 = max(cf9, fn2)
    fn4 = r2 - s10
    fn5 = min(o9, aj0)
    fn6 = max(fn4, fn5)
    fn7 = max(ad4, fn6)
    fn8 = max(al1, er3)
    fn9 = max(fn7, fn8)

    # Combine branches by max and min.
    # Used in later blocks: fo0, fo1, fo2, fo3, fo4, fo5, fo7, fo8, fo9.
    fo0 = min(fn3, fn9)
    fo1 = max(p0, ek3)
    fo2 = min(ad3, au1)
    fo3 = max(fo1, fo2)
    fo4 = max(f6, m6)
    fo5 = min(r2, fo4)
    fo6 = min(fo3, fo5)
    fo7 = max(cf8, fo6)
    fo8 = max(al1, cm3)
    fo9 = max(d7, l6)

    # Combine branches by max and min.
    # Used in later blocks: fp7, fp8, fp9.
    fp0 = min(fo8, fo9)
    fp1 = min(fo7, fp0)
    fp2 = min(er6, fp1)
    fp3 = min(fo0, fp2)
    fp4 = min(fm2, fp3)
    fp5 = max(fi0, fp4)
    fp6 = min(fi4, fp5)
    fp7 = max(d4, fp6)
    fp8 = max(fi1, fp7)
    fp9 = max(fi0, fp8)

    # Combine branches by max and min.
    # Used in later blocks: fq0, fq2, fq4, fq5, fq6, fq7, fq8, fq9.
    fq0 = min(am2, fp9)
    fq1 = max(fh9, fq0)
    fq2 = min(ee4, ew8)
    fq3 = min(fq1, fq2)
    fq4 = max(fh7, fq3)
    fq5 = max(n1, cx3)
    fq6 = max(w5, cn4)
    fq7 = max(m0, n4)
    fq8 = max(s3, cn8)
    fq9 = max(fq7, fq8)

    # Linear forms: s4+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: fr0, fr1, fr2, fr4, fr5, fr6, fr8, fr9.
    fr0 = cy8 - d0
    fr1 = min(fq9, fr0)
    fr2 = min(fq6, fr1)
    fr3 = min(s4, i2)
    fr4 = min(e7, fr3)
    fr5 = max(fr2, fr4)
    fr6 = min(af7, bw0)
    fr7 = max(k2, fr6)
    fr8 = min(bv9, fr7)
    fr9 = max(s4, fr8)

    # Combine branches by max and min.
    # Used in later blocks: ft2, ft3, ft4, ft6, ft7, ft8, ft9.
    ft0 = min(cn4, fr9)
    ft1 = min(fr5, ft0)
    ft2 = max(ac1, ft1)
    ft3 = min(fq5, ft2)
    ft4 = max(g6, eq8)
    ft5 = min(aj7, ft4)
    ft6 = max(ft3, ft5)
    ft7 = min(h2, fn4)
    ft8 = max(aj0, ft7)
    ft9 = max(g4, ax8)

    # Combine branches by max and min.
    # Used in later blocks: fu0, fu1, fu2, fu4, fu6, fu7, fu8, fu9.
    fu0 = min(cf7, ft9)
    fu1 = min(dj9, fu0)
    fu2 = max(ft8, fu1)
    fu3 = min(fg3, fu2)
    fu4 = max(ag9, fu3)
    fu5 = max(al2, ej4)
    fu6 = max(n0, ad7)
    fu7 = min(fu5, fu6)
    fu8 = min(aw0, fu7)
    fu9 = max(ag9, fu8)

    # Combine branches by max and min.
    # Used in later blocks: fv0, fv1, fv3, fv4, fv6, fv7, fv8, fv9.
    fv0 = max(s10, ar6)
    fv1 = max(fu9, fv0)
    fv2 = max(al2, fv1)
    fv3 = min(ch9, fv2)
    fv4 = max(h0, i3)
    fv5 = max(br2, fv4)
    fv6 = min(b8, fv5)
    fv7 = max(h3, fv6)
    fv8 = max(ab5, de2)
    fv9 = max(ad3, fv8)

    # Combine branches by max and min.
    # Used in later blocks: fw1, fw2, fw6, fw8, fw9.
    fw0 = min(fv7, fv9)
    fw1 = max(ai9, fw0)
    fw2 = min(fv3, fw1)
    fw3 = min(fu4, fw2)
    fw4 = max(ap2, fw3)
    fw5 = min(ft6, fw4)
    fw6 = min(fq4, fw5)
    fw7 = min(ff1, fw6)
    fw8 = max(eu3, fw7)
    fw9 = min(ap2, cc0)

    # Linear forms: s2+s7+s8+s9+s10-s0-s5, s2+s3+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: fx0, fx1, fx2, fx3, fx4, fx5, fx6, fx7, fx8, fx9.
    fx0 = max(k7, bt5)
    fx1 = max(d5, w2)
    fx2 = f3 + i3
    fx3 = max(an3, fx2)
    fx4 = min(m4, fx3)
    fx5 = min(fx1, fx4)
    fx6 = min(s10, ac1)
    fx7 = max(ej4, fx6)
    fx8 = s3 + dw9
    fx9 = min(b6, fx8)

    # Combine branches by max and min.
    # Used in later blocks: fy0, fy1, fy5, fy6, fy9.
    fy0 = min(fx7, fx9)
    fy1 = min(fx5, fy0)
    fy2 = max(ad7, fy1)
    fy3 = min(fx0, fy2)
    fy4 = max(fw9, fy3)
    fy5 = min(fw8, fy4)
    fy6 = max(ad3, fc0)
    fy7 = max(d3, q7)
    fy8 = min(q3, fy7)
    fy9 = min(cd5, fy8)

    # Combine branches by max and min.
    # Used in later blocks: fz2, fz5, fz6, fz7, fz9.
    fz0 = min(fy6, fy9)
    fz1 = max(co4, fz0)
    fz2 = min(c3, fu1)
    fz3 = min(fb3, fz2)
    fz4 = min(fz1, fz3)
    fz5 = max(fy5, fz4)
    fz6 = min(i3, q7)
    fz7 = min(h8, fz6)
    fz8 = max(r2, ej0)
    fz9 = min(ek3, fz8)

    # Combine branches by max and min.
    # Used in later blocks: ga2, ga3, ga4, ga5, ga6, ga9.
    ga0 = min(av2, fz9)
    ga1 = min(fz7, ga0)
    ga2 = max(do2, ga1)
    ga3 = min(i3, m6)
    ga4 = max(b8, aj0)
    ga5 = min(ga3, ga4)
    ga6 = max(ga2, ga5)
    ga7 = max(an9, ga6)
    ga8 = min(ce1, ci4)
    ga9 = min(ga7, ga8)

    # Combine branches by max and min.
    # Used in later blocks: gb2, gb4, gb5, gb6, gb9.
    gb0 = min(fz5, ga9)
    gb1 = min(fc8, gb0)
    gb2 = max(g1, gb1)
    gb3 = min(m6, aa9)
    gb4 = max(ek2, gb3)
    gb5 = min(ei3, gb4)
    gb6 = max(aa9, gb5)
    gb7 = min(bb0, gb6)
    gb8 = max(e1, gb7)
    gb9 = min(dp6, gb8)

    # Combine branches by max and min.
    # Used in later blocks: gc0, gc3, gc4, gc6, gc7, gc8, gc9.
    gc0 = max(h6, gb9)
    gc1 = max(aw1, ej4)
    gc2 = min(aa9, gc1)
    gc3 = max(ad7, gc2)
    gc4 = max(k9, ex0)
    gc5 = max(n2, ek3)
    gc6 = min(gc4, gc5)
    gc7 = min(gc3, gc6)
    gc8 = max(m6, aa9)
    gc9 = min(da5, gc8)

    # Combine branches by max and min.
    # Used in later blocks: gd3, gd5, gd6, gd9.
    gd0 = min(aw1, gc9)
    gd1 = min(gc7, gd0)
    gd2 = min(gc0, gd1)
    gd3 = max(e1, gd2)
    gd4 = max(cc0, gc7)
    gd5 = max(c3, an9)
    gd6 = max(bb0, gd5)
    gd7 = min(n2, gd6)
    gd8 = max(ap2, gd7)
    gd9 = min(gd4, gd8)

    # Linear forms: s2+s7+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ge1, ge2, ge4, ge5, ge6, ge7, ge8, ge9.
    ge0 = min(gd3, gd9)
    ge1 = max(k9, ge0)
    ge2 = max(e1, h7)
    ge3 = min(c3, fk6)
    ge4 = min(m5, ge3)
    ge5 = max(h7, ge4)
    ge6 = min(ge2, ge5)
    ge7 = min(q3, cv3)
    ge8 = s2 + y8
    ge9 = min(fh4, ge8)

    # Combine branches by max and min.
    # Used in later blocks: gf4, gf6, gf7, gf9.
    gf0 = max(ad3, bf5)
    gf1 = min(ge9, gf0)
    gf2 = min(ge7, gf1)
    gf3 = min(ge6, gf2)
    gf4 = max(df6, gf3)
    gf5 = min(ad3, en6)
    gf6 = max(w2, gf5)
    gf7 = max(k5, gf6)
    gf8 = min(y3, du2)
    gf9 = max(f0, gf8)

    # Combine branches by max and min.
    # Used in later blocks: gg0, gg1, gg7, gg8, gg9.
    gg0 = min(aw1, ca5)
    gg1 = min(gf9, gg0)
    gg2 = max(ej4, gg1)
    gg3 = min(fo3, gg2)
    gg4 = min(gf7, gg3)
    gg5 = max(du3, gg4)
    gg6 = min(gf4, gg5)
    gg7 = max(f4, gg6)
    gg8 = min(au1, gg7)
    gg9 = min(cc0, et4)

    # Combine branches by max and min.
    # Used in later blocks: gh1, gh2, gh3, gh5, gh8, gh9.
    gh0 = max(w2, ek3)
    gh1 = max(gg9, gh0)
    gh2 = max(e7, n5)
    gh3 = max(cn4, gh2)
    gh4 = min(ag8, gh3)
    gh5 = max(m5, gh4)
    gh6 = min(e7, m6)
    gh7 = max(ge2, gh6)
    gh8 = min(ae1, gh7)
    gh9 = max(f0, r2)

    # Combine branches by max and min.
    # Used in later blocks: gi4, gi6, gi9.
    gi0 = min(m9, gh9)
    gi1 = min(gh8, gi0)
    gi2 = min(gh5, gi1)
    gi3 = min(gh1, gi2)
    gi4 = max(gg8, gi3)
    gi5 = min(r2, ab5)
    gi6 = max(aa9, gi5)
    gi7 = min(b0, gi6)
    gi8 = min(gc6, gi7)
    gi9 = max(ca0, gi8)

    # Combine branches by max and min.
    # Used in later blocks: gj0, gj1, gj2, gj4, gj9.
    gj0 = max(e9, ap2)
    gj1 = max(m5, gj0)
    gj2 = max(ap2, gc3)
    gj3 = min(m0, cf7)
    gj4 = min(gj2, gj3)
    gj5 = min(gj1, gj4)
    gj6 = min(gi9, gj5)
    gj7 = min(gi4, gj6)
    gj8 = min(ge1, gj7)
    gj9 = max(f1, gj8)

    # Linear forms: s1+s3+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: gk1, gk2, gk3, gk5, gk6, gk8, gk9.
    gk0 = min(gb2, gj9)
    gk1 = max(cf8, gk0)
    gk2 = h5 - b8
    gk3 = min(d3, m4)
    gk4 = min(fz2, gk3)
    gk5 = max(aa9, gk4)
    gk6 = min(ad3, fc2)
    gk7 = max(c9, al1)
    gk8 = max(gk6, gk7)
    gk9 = max(h6, eq9)

    # Combine branches by max and min.
    # Used in later blocks: gl0, gl6, gl7, gl9.
    gl0 = min(du6, gk9)
    gl1 = max(bo7, fl4)
    gl2 = min(gl0, gl1)
    gl3 = min(gk8, gl2)
    gl4 = min(gk5, gl3)
    gl5 = min(gc0, gl4)
    gl6 = max(er3, gl5)
    gl7 = max(n8, aj3)
    gl8 = min(bf1, gl7)
    gl9 = min(bh2, gl8)

    # Linear forms: s1+s6+s7+s8+s9-s0-s5, s1+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: gm0, gm1, gm2, gm3, gm4, gm5, gm6, gm7, gm9.
    gm0 = max(h1, gl9)
    gm1 = max(n4, w1)
    gm2 = s1 + cj1
    gm3 = gm2 - s9
    gm4 = min(b8, k5)
    gm5 = max(gm3, gm4)
    gm6 = max(h1, u8)
    gm7 = min(gm5, gm6)
    gm8 = min(bg0, gm7)
    gm9 = min(gm1, gm8)

    # Combine branches by max and min.
    # Used in later blocks: gn2, gn3, gn4, gn5, gn6, gn7, gn9.
    gn0 = min(gm0, gm9)
    gn1 = max(t2, gn0)
    gn2 = min(fe1, gn1)
    gn3 = min(cl2, gn2)
    gn4 = min(bo7, gn3)
    gn5 = max(a9, gn4)
    gn6 = min(b0, m0)
    gn7 = max(b8, m5)
    gn8 = min(av8, gn7)
    gn9 = min(bh1, gn8)

    # Combine branches by max and min.
    # Used in later blocks: go0, go1, go2, go3, go4, go5, go6, go8, go9.
    go0 = max(ao6, gn9)
    go1 = min(i3, bo0)
    go2 = max(i5, w2)
    go3 = min(i3, go2)
    go4 = max(go1, go3)
    go5 = min(ai4, av2)
    go6 = min(go4, go5)
    go7 = min(et3, go6)
    go8 = max(ag8, go7)
    go9 = max(b6, cx2)

    # Combine branches by max and min.
    # Used in later blocks: gp2, gp3, gp4, gp5, gp9.
    gp0 = min(go8, go9)
    gp1 = max(h4, gp0)
    gp2 = min(k1, ay8)
    gp3 = max(ai4, gp2)
    gp4 = max(b8, au1)
    gp5 = min(dp0, gp4)
    gp6 = min(gp3, gp5)
    gp7 = max(y3, gp6)
    gp8 = min(gp1, gp7)
    gp9 = max(au1, gp8)

    # Combine branches by max and min.
    # Used in later blocks: gq5, gq9.
    gq0 = max(w3, gp9)
    gq1 = max(go0, gq0)
    gq2 = min(dp6, gq1)
    gq3 = max(d3, gq2)
    gq4 = min(gn6, gq3)
    gq5 = min(gn5, gq4)
    gq6 = max(ep0, gq5)
    gq7 = min(ae0, gi6)
    gq8 = min(gq6, gq7)
    gq9 = max(cg3, gq8)

    # Linear forms: s1+s2+s6+s8+s10-s0-s5, s3+s4+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: gr1, gr2, gr3, gr4, gr7, gr8, gr9.
    gr0 = min(gl6, gq9)
    gr1 = max(a9, gr0)
    gr2 = min(n6, ez1)
    gr3 = i3 + ap1
    gr4 = bf9 - am3
    gr5 = min(fd3, gr4)
    gr6 = min(gr3, gr5)
    gr7 = max(gr2, gr6)
    gr8 = max(m2, bn6)
    gr9 = min(bx8, fx2)

    # Linear forms: s4+s6+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: gt0, gt1, gt2, gt3, gt4, gt8, gt9.
    gt0 = max(e9, gr9)
    gt1 = min(j9, gm3)
    gt2 = min(w6, gt1)
    gt3 = min(gt0, gt2)
    gt4 = min(i4, t3)
    gt5 = max(gt3, gt4)
    gt6 = min(gr8, gt5)
    gt7 = max(aj3, dx1)
    gt8 = max(gt6, gt7)
    gt9 = e2 + g8

    # Linear forms: s4+s6+s7+s9-s0, s3+s6+s7+s9-s0, s4+s6+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: gu0, gu1, gu2, gu3, gu4, gu5, gu6, gu9.
    gu0 = gt9 - s10
    gu1 = a4 + gu0
    gu2 = max(af4, gu1)
    gu3 = max(aj7, ey8)
    gu4 = min(gu2, gu3)
    gu5 = min(ey5, gu4)
    gu6 = s4 + a2
    gu7 = max(h2, gu6)
    gu8 = min(f6, gu7)
    gu9 = max(bl9, gu8)

    # Linear forms: s1+s2+s3+s10-s0-s5, s1+s2+s4+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: gv0, gv1, gv2, gv5, gv6, gv7, gv8, gv9.
    gv0 = max(g8, y6)
    gv1 = min(gu9, gv0)
    gv2 = min(gu5, gv1)
    gv3 = min(gt8, gv2)
    gv4 = min(gr7, gv3)
    gv5 = max(aj7, gv4)
    gv6 = min(fh0, gv5)
    gv7 = f0 + y3
    gv8 = e9 + y3
    gv9 = max(bc8, gv8)

    # Combine branches by max and min.
    # Used in later blocks: gw0, gw4, gw5, gw6, gw7, gw8, gw9.
    gw0 = min(gv7, gv9)
    gw1 = min(do7, gw0)
    gw2 = max(v0, bq3)
    gw3 = min(gt4, gw2)
    gw4 = max(gw1, gw3)
    gw5 = max(ad9, gw4)
    gw6 = max(h1, em2)
    gw7 = max(c9, aj0)
    gw8 = max(j0, ew5)
    gw9 = max(an3, au2)

    # Combine branches by max and min.
    # Used in later blocks: gx2, gx5, gx6, gx7, gx8, gx9.
    gx0 = min(gw8, gw9)
    gx1 = min(gw7, gx0)
    gx2 = min(av3, gx1)
    gx3 = min(gw6, gx2)
    gx4 = min(gw5, gx3)
    gx5 = max(gv6, gx4)
    gx6 = min(i3, ch7)
    gx7 = min(fd7, gx6)
    gx8 = max(cc0, gx7)
    gx9 = min(d3, gx8)

    # Combine branches by max and min.
    # Used in later blocks: gy1, gy2, gy7, gy8, gy9.
    gy0 = max(av2, gx9)
    gy1 = max(h1, cc0)
    gy2 = min(gf7, gy1)
    gy3 = max(do8, fk4)
    gy4 = min(ev5, gy3)
    gy5 = min(gy2, gy4)
    gy6 = min(gy0, gy5)
    gy7 = max(cg3, gy6)
    gy8 = min(ao4, av2)
    gy9 = max(m6, gy8)

    # Combine branches by max and min.
    # Used in later blocks: gz0, gz1, gz4, gz5, gz6, gz7, gz8, gz9.
    gz0 = min(er5, gy9)
    gz1 = max(h1, ad4)
    gz2 = min(fx1, gz1)
    gz3 = min(gz0, gz2)
    gz4 = max(an9, gz3)
    gz5 = max(e1, g5)
    gz6 = min(i3, ad5)
    gz7 = min(av2, gz6)
    gz8 = min(an3, gz7)
    gz9 = max(r2, w2)

    # Combine branches by max and min.
    # Used in later blocks: ha6, ha8, ha9.
    ha0 = min(ay0, gz9)
    ha1 = min(gz8, ha0)
    ha2 = max(gz5, ha1)
    ha3 = min(gz4, ha2)
    ha4 = min(gy7, ha3)
    ha5 = min(gx5, ha4)
    ha6 = max(au1, ha5)
    ha7 = min(aq4, eo8)
    ha8 = max(ao0, ha7)
    ha9 = min(h5, ga5)

    # Linear forms: s2+s4+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: hb1, hb2, hb3, hb4, hb5, hb8, hb9.
    hb0 = max(ao0, ha9)
    hb1 = min(m0, hb0)
    hb2 = max(a7, er3)
    hb3 = s8 + e7
    hb4 = max(f0, ek3)
    hb5 = min(bb0, hb4)
    hb6 = min(hb3, hb5)
    hb7 = max(cc0, hb6)
    hb8 = min(hb2, hb7)
    hb9 = min(ar4, gx6)

    # Linear forms: s1+s3+s4+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: hc2, hc3, hc5, hc9.
    hc0 = min(fz2, hb9)
    hc1 = max(hb8, hc0)
    hc2 = max(ar8, dr6)
    hc3 = f0 + ag8
    hc4 = min(dr6, hc3)
    hc5 = max(c3, hc4)
    hc6 = min(hc2, hc5)
    hc7 = min(hc1, hc6)
    hc8 = max(g5, hc7)
    hc9 = min(hb1, hc8)

    # Combine branches by max and min.
    # Used in later blocks: hd3, hd4, hd6, hd7, hd9.
    hd0 = min(ha8, hc9)
    hd1 = min(ha6, hd0)
    hd2 = min(gr1, hd1)
    hd3 = max(gk2, hd2)
    hd4 = max(m5, al1)
    hd5 = min(ad3, dp6)
    hd6 = max(do8, hd5)
    hd7 = min(ek5, hd6)
    hd8 = max(r2, hd7)
    hd9 = min(hd4, hd8)

    # Linear forms: s2+s3+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: he2, he4, he5, he6, he7, he8, he9.
    he0 = max(at5, du3)
    he1 = max(hd9, he0)
    he2 = min(fd3, he1)
    he3 = max(ai3, fj5)
    he4 = min(fn4, he3)
    he5 = c4 + f0
    he6 = max(ab6, ad7)
    he7 = max(di3, he6)
    he8 = max(he5, he7)
    he9 = max(d0, ah4)

    # Linear forms: s1+s3+s4-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: hf0, hf1, hf2, hf3, hf4, hf5, hf6, hf9.
    hf0 = min(he8, he9)
    hf1 = max(b8, ab6)
    hf2 = min(ai1, hf1)
    hf3 = min(ap9, hf2)
    hf4 = min(hf0, hf3)
    hf5 = max(aq0, hf4)
    hf6 = ay7 - b0
    hf7 = max(ay8, el2)
    hf8 = min(a6, hf7)
    hf9 = max(hf6, hf8)

    # Combine branches by max and min.
    # Used in later blocks: hg3, hg4, hg5, hg6, hg7, hg8, hg9.
    hg0 = max(s8, hf9)
    hg1 = min(dm7, hg0)
    hg2 = min(hf5, hg1)
    hg3 = max(k1, hg2)
    hg4 = max(fz7, hg3)
    hg5 = max(al5, cx4)
    hg6 = max(au7, bn4)
    hg7 = min(ck2, hg6)
    hg8 = min(hg5, hg7)
    hg9 = min(hg4, hg8)

    # Combine branches by max and min.
    # Used in later blocks: hh0, hh1, hh2, hh5, hh6, hh9.
    hh0 = max(he4, hg9)
    hh1 = min(fz6, gp2)
    hh2 = max(ad4, ch7)
    hh3 = min(hh1, hh2)
    hh4 = max(t3, hh3)
    hh5 = min(an3, cf0)
    hh6 = max(ce9, hh5)
    hh7 = min(hh4, hh6)
    hh8 = min(eq6, hh7)
    hh9 = min(hh0, hh8)

    # Combine branches by max and min.
    # Used in later blocks: hi0, hi1, hi5, hi6, hi7, hi8, hi9.
    hi0 = max(he2, hh9)
    hi1 = min(p0, gz6)
    hi2 = min(cc6, hi1)
    hi3 = max(f8, hi2)
    hi4 = min(fd6, gx6)
    hi5 = max(a7, hi4)
    hi6 = min(hi3, hi5)
    hi7 = max(f8, ar6)
    hi8 = max(d3, hi7)
    hi9 = max(c1, em0)

    # Combine branches by max and min.
    # Used in later blocks: hj2, hj3, hj4, hj5, hj6, hj7, hj9.
    hj0 = min(hi8, hi9)
    hj1 = min(hi6, hj0)
    hj2 = max(cc0, hj1)
    hj3 = max(hi1, hj2)
    hj4 = min(f0, fx3)
    hj5 = max(fi3, hj4)
    hj6 = max(d3, hj5)
    hj7 = min(d5, ch7)
    hj8 = max(n2, fo3)
    hj9 = min(hj7, hj8)

    # Combine branches by max and min.
    # Used in later blocks: hk0, hk4, hk5, hk6, hk7, hk8, hk9.
    hk0 = max(hb2, hj9)
    hk1 = max(ew9, hk0)
    hk2 = min(hj6, hk1)
    hk3 = min(hj3, hk2)
    hk4 = max(ed0, hk3)
    hk5 = max(i1, hj5)
    hk6 = max(ep4, fb0)
    hk7 = min(cb6, hk6)
    hk8 = max(d7, ca0)
    hk9 = max(e4, cc1)

    # Linear forms: s2+s6+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: hl1, hl3, hl4, hl5, hl6, hl7, hl8, hl9.
    hl0 = max(bo0, ca0)
    hl1 = min(hk9, hl0)
    hl2 = min(hk8, hl1)
    hl3 = max(gn7, hl2)
    hl4 = s9 + c3
    hl5 = min(m4, ar0)
    hl6 = min(hl4, hl5)
    hl7 = max(r3, ar6)
    hl8 = max(f1, hl7)
    hl9 = max(aa9, hl8)

    # Combine branches by max and min.
    # Used in later blocks: hm4, hm5, hm6, hm9.
    hm0 = min(hl6, hl9)
    hm1 = min(hl3, hm0)
    hm2 = min(hk7, hm1)
    hm3 = min(hk5, hm2)
    hm4 = max(k9, hm3)
    hm5 = max(f0, fb4)
    hm6 = min(bo0, hm5)
    hm7 = max(ad7, hm6)
    hm8 = min(fz7, hm7)
    hm9 = max(hb2, hm8)

    # Combine branches by max and min.
    # Used in later blocks: hn0, hn1, hn2, hn3, hn4, hn5, hn8, hn9.
    hn0 = min(h7, i3)
    hn1 = max(fn4, hn0)
    hn2 = min(fb0, hn1)
    hn3 = max(au1, hn2)
    hn4 = min(h6, bz8)
    hn5 = max(fo9, hn4)
    hn6 = max(fb0, hn5)
    hn7 = min(f1, hn6)
    hn8 = max(hn3, hn7)
    hn9 = min(ch6, fg0)

    # Combine branches by max and min.
    # Used in later blocks: ho9.
    ho0 = max(f8, hn9)
    ho1 = min(hn8, ho0)
    ho2 = min(hm9, ho1)
    ho3 = min(hm4, ho2)
    ho4 = min(gg7, ho3)
    ho5 = max(ez3, ho4)
    ho6 = min(hk4, ho5)
    ho7 = min(hi0, ho6)
    ho8 = min(hd3, ho7)
    ho9 = min(gk1, ho8)

    # Combine branches by max and min.
    # Used in later blocks: hp1, hp2, hp4, hp5, hp6, hp7, hp8, hp9.
    hp0 = min(fa7, ho9)
    hp1 = max(c4, hp0)
    hp2 = max(e7, bb0)
    hp3 = max(ap2, hp2)
    hp4 = min(el6, hp3)
    hp5 = max(c9, k5)
    hp6 = min(d3, hp5)
    hp7 = max(b8, hp6)
    hp8 = max(k9, cb6)
    hp9 = min(h1, hp8)

    # Combine branches by max and min.
    # Used in later blocks: hq0, hq3, hq4, hq5, hq6, hq9.
    hq0 = min(hp7, hp9)
    hq1 = max(ad7, he5)
    hq2 = min(hq0, hq1)
    hq3 = max(cc0, hq2)
    hq4 = min(b8, ew5)
    hq5 = max(ej4, hq4)
    hq6 = min(bb1, hq5)
    hq7 = min(ep4, hq6)
    hq8 = max(i1, cf8)
    hq9 = max(hq7, hq8)

    # Combine branches by max and min.
    # Used in later blocks: hr2, hr5, hr6, hr7, hr8, hr9.
    hr0 = min(gd6, hq9)
    hr1 = min(hq3, hr0)
    hr2 = max(k9, hr1)
    hr3 = max(ad4, de3)
    hr4 = min(eq4, hr3)
    hr5 = max(at6, cg3)
    hr6 = max(hr4, hr5)
    hr7 = max(g1, h2)
    hr8 = max(g5, hr7)
    hr9 = max(d4, e7)

    # Combine branches by max and min.
    # Used in later blocks: ht0, ht1, ht2, ht5, ht6, ht9.
    ht0 = min(hr8, hr9)
    ht1 = min(r2, ak1)
    ht2 = min(em7, gw7)
    ht3 = max(b0, ht2)
    ht4 = min(k5, em9)
    ht5 = max(c3, ht4)
    ht6 = max(ab5, fi4)
    ht7 = min(ht5, ht6)
    ht8 = min(ht3, ht7)
    ht9 = min(ht1, ht8)

    # Combine branches by max and min.
    # Used in later blocks: hu3, hu4, hu5, hu8, hu9.
    hu0 = min(ht0, ht9)
    hu1 = max(k5, hu0)
    hu2 = min(ei9, hu1)
    hu3 = max(cf8, hu2)
    hu4 = max(j0, m4)
    hu5 = max(bf1, hu4)
    hu6 = min(i3, hr9)
    hu7 = max(bz8, hu6)
    hu8 = min(n6, hu7)
    hu9 = min(hu5, hu8)

    # Combine branches by max and min.
    # Used in later blocks: hv9.
    hv0 = max(d5, gh9)
    hv1 = min(ed0, hv0)
    hv2 = min(gk6, hv1)
    hv3 = max(al1, hv2)
    hv4 = min(du6, hv3)
    hv5 = min(hu9, hv4)
    hv6 = min(hu3, hv5)
    hv7 = max(er3, hv6)
    hv8 = min(hr6, hv7)
    hv9 = max(a9, hv8)

    # Linear forms: s3+s4+s8+s9-s0, s3+s4+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: hw2, hw3, hw5, hw6, hw7, hw9.
    hw0 = min(hr2, hv9)
    hw1 = min(hp4, hw0)
    hw2 = max(d4, hw1)
    hw3 = bf9 - d0
    hw4 = max(am2, hw3)
    hw5 = s3 + b5
    hw6 = max(cm3, hw5)
    hw7 = max(cr0, hw6)
    hw8 = min(a7, hw7)
    hw9 = min(hw4, hw8)

    # Linear forms: s2+s6+s7+s9+s10-s0-s5, s2+s6+s7+s8+s9-s0-s5, s2+s6+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: hx0, hx2, hx3, hx5, hx6, hx7, hx8, hx9.
    hx0 = c2 + m0
    hx1 = min(eh3, hx0)
    hx2 = max(bd4, hx1)
    hx3 = s2 + cj1
    hx4 = max(j2, hx3)
    hx5 = min(cp5, hx4)
    hx6 = max(n5, ck0)
    hx7 = max(hl5, hx6)
    hx8 = c2 + c7
    hx9 = min(hx7, hx8)

    # Combine branches by max and min.
    # Used in later blocks: hy0, hy1, hy4, hy5, hy6, hy7, hy8, hy9.
    hy0 = max(hx5, hx9)
    hy1 = max(g1, hy0)
    hy2 = min(t9, hy1)
    hy3 = min(hx2, hy2)
    hy4 = max(hw9, hy3)
    hy5 = max(f0, cr0)
    hy6 = max(a9, f0)
    hy7 = min(hy5, hy6)
    hy8 = min(an3, bb0)
    hy9 = max(k9, hx0)

    # Linear forms: s3+s4+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: hz4, hz5, hz6, hz7, hz8, hz9.
    hz0 = max(hy8, hy9)
    hz1 = min(hy7, hz0)
    hz2 = min(eo7, hz1)
    hz3 = min(hy4, hz2)
    hz4 = max(y3, hz3)
    hz5 = min(bq1, ed0)
    hz6 = s3 + d2
    hz7 = min(m6, hz6)
    hz8 = min(m4, w2)
    hz9 = max(ab0, hz8)

    # Linear forms: s1+s2+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ia1, ia2, ia3, ia4, ia5, ia7, ia8, ia9.
    ia0 = max(ai4, hz9)
    ia1 = min(ac5, ia0)
    ia2 = min(hz7, ia1)
    ia3 = max(bt8, ia2)
    ia4 = max(gc8, ia3)
    ia5 = min(ay8, bc1)
    ia6 = min(b9, cz5)
    ia7 = max(ac1, ia6)
    ia8 = min(ia5, ia7)
    ia9 = y1 - b0

    # Combine branches by max and min.
    # Used in later blocks: ib0, ib1, ib2, ib4, ib5, ib6, ib8, ib9.
    ib0 = min(n3, q6)
    ib1 = min(t6, ib0)
    ib2 = min(cu4, fm3)
    ib3 = max(ht0, ib2)
    ib4 = min(fp9, ib3)
    ib5 = max(i3, v6)
    ib6 = min(e4, j5)
    ib7 = max(ao5, ib6)
    ib8 = min(ib5, ib7)
    ib9 = max(e9, aa9)

    # Combine branches by max and min.
    # Used in later blocks: ic0, ic1, ic2, ic6, ic7, ic9.
    ic0 = max(h0, bk2)
    ic1 = max(ib9, ic0)
    ic2 = max(bn4, ic1)
    ic3 = min(ib8, ic2)
    ic4 = min(ib4, ic3)
    ic5 = max(c7, ic4)
    ic6 = min(am4, do4)
    ic7 = max(dw9, ic6)
    ic8 = max(ak4, ic7)
    ic9 = min(ic5, ic8)

    # Combine branches by max and min.
    # Used in later blocks: id0, id3, id4, id5, id6, id7, id8, id9.
    id0 = max(bz3, ic9)
    id1 = min(w5, z9)
    id2 = max(k0, y5)
    id3 = max(id1, id2)
    id4 = max(c7, id3)
    id5 = max(bq1, do6)
    id6 = max(ai4, bf6)
    id7 = min(bf6, bz8)
    id8 = max(ia8, id7)
    id9 = max(dm1, id8)

    # Combine branches by max and min.
    # Used in later blocks: ie1, ie3, ie4, ie6, ie7, ie8, ie9.
    ie0 = min(id6, id9)
    ie1 = max(dh4, ie0)
    ie2 = min(id5, ie1)
    ie3 = max(y8, ie2)
    ie4 = max(i3, cq1)
    ie5 = min(p1, ie4)
    ie6 = max(n5, ie5)
    ie7 = min(eb6, ie6)
    ie8 = min(au7, cy8)
    ie9 = min(ie7, ie8)

    # Combine branches by max and min.
    # Used in later blocks: if0, if4, if5, if9.
    if0 = min(ie3, ie9)
    if1 = min(id4, if0)
    if2 = min(id0, if1)
    if3 = max(f3, if2)
    if4 = max(bc1, bk4)
    if5 = min(q1, ie7)
    if6 = min(if4, if5)
    if7 = max(y3, if6)
    if8 = min(if3, if7)
    if9 = max(cn4, if8)

    # Linear forms: s2+s6+s8+s10-s0-s5, s3+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ig0, ig1, ig2, ig4, ig5, ig6, ig7, ig9.
    ig0 = max(h7, bn8)
    ig1 = min(y3, ig0)
    ig2 = max(u6, ae7)
    ig3 = min(t2, ae6)
    ig4 = max(ig2, ig3)
    ig5 = max(n8, ig4)
    ig6 = d5 - s5
    ig7 = m1 - s9
    ig8 = min(t2, ig7)
    ig9 = min(ig6, ig8)

    # Combine branches by max and min.
    # Used in later blocks: ih0, ih2, ih3, ih4, ih7, ih8, ih9.
    ih0 = max(x9, ab2)
    ih1 = max(ig9, ih0)
    ih2 = min(o7, ih1)
    ih3 = min(ig5, ih2)
    ih4 = min(id3, ih3)
    ih5 = max(a2, t2)
    ih6 = min(c2, ih5)
    ih7 = min(dx4, ih6)
    ih8 = min(ih4, ih7)
    ih9 = min(e8, ey1)

    # Combine branches by max and min.
    # Used in later blocks: ii0, ii2, ii3, ii5, ii6, ii8, ii9.
    ii0 = max(m0, ih9)
    ii1 = min(f2, ii0)
    ii2 = max(ee6, ii1)
    ii3 = min(cw5, ii2)
    ii4 = max(c7, ii3)
    ii5 = max(ih8, ii4)
    ii6 = max(m0, cl1)
    ii7 = min(n6, ii6)
    ii8 = max(ig6, ii7)
    ii9 = min(ii5, ii8)

    # Combine branches by max and min.
    # Used in later blocks: ij0, ij2, ij4, ij9.
    ij0 = max(ig1, ii9)
    ij1 = min(n6, x3)
    ij2 = max(dw9, ij1)
    ij3 = min(bt0, dm8)
    ij4 = max(bb2, ij3)
    ij5 = max(c4, j1)
    ij6 = min(fv4, ij5)
    ij7 = min(ij4, ij6)
    ij8 = max(e3, ij7)
    ij9 = min(ao5, ij8)

    # Combine branches by max and min.
    # Used in later blocks: ik2, ik6, ik9.
    ik0 = max(k0, ih7)
    ik1 = min(ij9, ik0)
    ik2 = max(c7, ik1)
    ik3 = min(ij2, ik2)
    ik4 = min(ie9, ik3)
    ik5 = min(ij0, ik4)
    ik6 = max(aa2, ik5)
    ik7 = min(d2, n8)
    ik8 = max(bw2, ik7)
    ik9 = min(q2, ik8)

    # Linear forms: s6+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: il0, il1, il8, il9.
    il0 = q1 - d0
    il1 = max(q8, il0)
    il2 = max(k0, il1)
    il3 = max(ik9, il2)
    il4 = min(ik6, il3)
    il5 = min(if9, il4)
    il6 = max(ib1, il5)
    il7 = min(ag3, il6)
    il8 = max(y4, il7)
    il9 = min(h2, aa9)

    # Combine branches by max and min.
    # Used in later blocks: im1, im3, im5, im7, im8, im9.
    im0 = min(bn7, il9)
    im1 = max(bp7, im0)
    im2 = max(av7, ej4)
    im3 = min(j0, im2)
    im4 = max(ea4, er3)
    im5 = min(cn4, ia5)
    im6 = min(im4, im5)
    im7 = max(aa9, im6)
    im8 = min(im3, im7)
    im9 = max(h2, aa9)

    # Linear forms: s4+s6+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: in0, in1, in2, in5, in6, in7, in9.
    in0 = max(im8, im9)
    in1 = max(im1, in0)
    in2 = min(a6, hw5)
    in3 = max(cb3, in2)
    in4 = min(j0, in3)
    in5 = max(au1, cy9)
    in6 = max(in4, in5)
    in7 = min(ey0, in6)
    in8 = n3 - g4
    in9 = max(h2, in8)

    # Linear forms: s4+s6+s7-s0, s3+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: io0, io2, io4, io5, io6, io7, io8, io9.
    io0 = max(dh3, in9)
    io1 = w4 - g4
    io2 = max(t2, io1)
    io3 = max(at5, io2)
    io4 = min(io0, io3)
    io5 = min(bt2, io4)
    io6 = min(in7, io5)
    io7 = max(in1, io6)
    io8 = a4 + d2
    io9 = max(k0, io8)

    # Combine branches by max and min.
    # Used in later blocks: ip1, ip4, ip8, ip9.
    ip0 = min(k2, io9)
    ip1 = max(e4, ip0)
    ip2 = max(p3, io8)
    ip3 = min(ip1, ip2)
    ip4 = min(cn5, ip3)
    ip5 = min(bv9, ch7)
    ip6 = min(ip4, ip5)
    ip7 = min(io7, ip6)
    ip8 = max(s4, ip7)
    ip9 = min(p4, ip3)

    # Combine branches by max and min.
    # Used in later blocks: iq2, iq3, iq7, iq8, iq9.
    iq0 = max(y3, ip9)
    iq1 = max(co9, em8)
    iq2 = max(j0, in9)
    iq3 = min(b8, ai4)
    iq4 = max(iq2, iq3)
    iq5 = min(iq1, iq4)
    iq6 = min(iq0, iq5)
    iq7 = min(ip8, iq6)
    iq8 = max(ih0, iq7)
    iq9 = max(n6, ea9)

    # Combine branches by max and min.
    # Used in later blocks: ir0, ir6, ir7, ir9.
    ir0 = min(g3, i3)
    ir1 = min(bo4, ir0)
    ir2 = max(t6, ir1)
    ir3 = max(ca0, em7)
    ir4 = min(dj4, ir3)
    ir5 = max(ez3, ir4)
    ir6 = min(ir2, ir5)
    ir7 = max(ch8, ir6)
    ir8 = max(b9, w7)
    ir9 = min(i2, ir8)

    # Linear forms: s2+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: it0, it1, it3, it4, it8, it9.
    it0 = min(ir7, ir9)
    it1 = l4 - c0
    it2 = max(bb6, it1)
    it3 = min(ab2, it2)
    it4 = max(b9, x8)
    it5 = min(ea9, it4)
    it6 = min(it3, it5)
    it7 = min(it0, it6)
    it8 = max(bw0, it7)
    it9 = max(z6, it8)

    # Combine branches by max and min.
    # Used in later blocks: iu2, iu6, iu9.
    iu0 = min(iq9, it9)
    iu1 = min(iq8, iu0)
    iu2 = max(bw0, iu1)
    iu3 = min(fr2, iu2)
    iu4 = max(k0, iu3)
    iu5 = min(fr9, iu4)
    iu6 = max(c2, iu5)
    iu7 = min(v0, ea8)
    iu8 = min(x0, iu7)
    iu9 = max(n6, iu8)

    # Linear forms: s4+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: iv0, iv3, iv4, iv6, iv7, iv8, iv9.
    iv0 = max(s4, ig7)
    iv1 = min(s3, iv0)
    iv2 = min(iu9, iv1)
    iv3 = max(w6, iv2)
    iv4 = min(s4, y3)
    iv5 = min(ab3, iv4)
    iv6 = min(n5, t1)
    iv7 = max(iv5, iv6)
    iv8 = w4 - n1
    iv9 = max(e7, j0)

    # Combine branches by max and min.
    # Used in later blocks: iw1, iw2, iw4, iw9.
    iw0 = max(iv8, iv9)
    iw1 = min(cz0, iw0)
    iw2 = max(h0, bu5)
    iw3 = min(iw1, iw2)
    iw4 = min(cw7, iw3)
    iw5 = min(iv7, iw4)
    iw6 = min(iv3, iw5)
    iw7 = max(t2, iw6)
    iw8 = min(t9, iw7)
    iw9 = min(ft2, iw8)

    # Combine branches by max and min.
    # Used in later blocks: ix1, ix3, ix4, ix5, ix6, ix8, ix9.
    ix0 = min(iu6, iw9)
    ix1 = max(il0, ix0)
    ix2 = min(a7, t3)
    ix3 = max(f0, m2)
    ix4 = max(ix2, ix3)
    ix5 = min(k5, ix4)
    ix6 = min(e6, cb6)
    ix7 = max(i1, ix6)
    ix8 = min(db9, ix7)
    ix9 = max(s3, bn7)

    # Combine branches by max and min.
    # Used in later blocks: iy0, iy2, iy9.
    iy0 = max(aa9, cx3)
    iy1 = min(ct3, iy0)
    iy2 = max(ix9, iy1)
    iy3 = max(e1, gm2)
    iy4 = max(dm1, iy3)
    iy5 = min(j5, iy4)
    iy6 = min(n7, ex9)
    iy7 = max(iy5, iy6)
    iy8 = min(v4, iy7)
    iy9 = max(g5, iy8)

    # Combine branches by max and min.
    # Used in later blocks: iz1, iz2, iz6, iz7, iz8, iz9.
    iz0 = min(iy2, iy9)
    iz1 = min(ix8, iz0)
    iz2 = max(ix5, iz1)
    iz3 = min(t3, iz2)
    iz4 = max(e7, iz3)
    iz5 = min(ix1, iz4)
    iz6 = max(c7, iz5)
    iz7 = max(f8, k5)
    iz8 = max(hb3, iz7)
    iz9 = min(a7, iz8)

    # Combine branches by max and min.
    # Used in later blocks: ja0, ja4, ja6, ja7, ja9.
    ja0 = max(bf6, iz9)
    ja1 = min(cp5, gm3)
    ja2 = max(gh2, ja1)
    ja3 = min(aj2, ja2)
    ja4 = max(a7, ja3)
    ja5 = min(g2, cx2)
    ja6 = max(ja4, ja5)
    ja7 = min(u8, bd4)
    ja8 = max(m2, ja7)
    ja9 = min(ja6, ja8)

    # Combine branches by max and min.
    # Used in later blocks: jb0, jb1, jb2, jb4, jb6, jb7, jb9.
    jb0 = max(ai4, ja9)
    jb1 = min(h8, jb0)
    jb2 = min(gx6, hb3)
    jb3 = min(jb1, jb2)
    jb4 = max(ja0, jb3)
    jb5 = min(k9, hc2)
    jb6 = min(jb4, jb5)
    jb7 = min(bf4, ib9)
    jb8 = min(au1, bf6)
    jb9 = max(jb7, jb8)

    # Combine branches by max and min.
    # Used in later blocks: jc0, jc3, jc6, jc9.
    jc0 = max(f4, i1)
    jc1 = min(jb9, jc0)
    jc2 = max(e1, f6)
    jc3 = max(jc1, jc2)
    jc4 = max(ac1, ai7)
    jc5 = min(hx7, jc4)
    jc6 = max(bf6, jc5)
    jc7 = max(f4, h2)
    jc8 = min(jc6, jc7)
    jc9 = max(gz5, jc8)

    # Combine branches by max and min.
    # Used in later blocks: jd0, jd2, jd6, jd7, jd8, jd9.
    jd0 = min(jc3, jc9)
    jd1 = max(j5, ek3)
    jd2 = min(du6, jd1)
    jd3 = min(h7, jd2)
    jd4 = max(jd0, jd3)
    jd5 = min(jb6, jd4)
    jd6 = max(g5, jd5)
    jd7 = min(i4, cf0)
    jd8 = max(br4, jd7)
    jd9 = max(i1, n5)

    # Combine branches by max and min.
    # Used in later blocks: je0, je1, je3, je4, je5, je9.
    je0 = min(jd8, jd9)
    je1 = min(v6, je0)
    je2 = min(hx3, je1)
    je3 = max(f0, je2)
    je4 = max(jd6, je3)
    je5 = min(m1, t9)
    je6 = max(bf6, je5)
    je7 = min(bz8, do2)
    je8 = min(je6, je7)
    je9 = max(g5, je8)

    # Combine branches by max and min.
    # Used in later blocks: jf2, jf3, jf4, jf7, jf8, jf9.
    jf0 = min(s2, je9)
    jf1 = min(x3, dy0)
    jf2 = min(if5, jf1)
    jf3 = max(jf0, jf2)
    jf4 = min(dn6, fm3)
    jf5 = min(hx6, ij2)
    jf6 = max(iv8, jf5)
    jf7 = min(ez0, jf6)
    jf8 = max(i3, ey0)
    jf9 = max(an3, au1)

    # Linear forms: s6+s7+s8+s9+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: jg0, jg1, jg2, jg3, jg4, jg5, jg6, jg7, jg8, jg9.
    jg0 = max(an0, jf9)
    jg1 = f2 + n1
    jg2 = min(m0, jg1)
    jg3 = min(jg0, jg2)
    jg4 = min(jf8, jg3)
    jg5 = max(jf7, jg4)
    jg6 = min(jf4, jg5)
    jg7 = min(bc1, co8)
    jg8 = min(hx6, jg7)
    jg9 = min(bx8, jg8)

    # Combine branches by max and min.
    # Used in later blocks: jh2, jh4, jh7, jh8, jh9.
    jh0 = max(af7, jg9)
    jh1 = min(q2, jh0)
    jh2 = max(jg6, jh1)
    jh3 = max(n6, bx8)
    jh4 = min(i5, bc1)
    jh5 = min(jh3, jh4)
    jh6 = min(ck0, jh5)
    jh7 = max(fr1, jh6)
    jh8 = max(n6, bn8)
    jh9 = min(t1, jh8)

    # Combine branches by max and min.
    # Used in later blocks: ji9.
    ji0 = min(ex9, jh9)
    ji1 = min(jg8, ji0)
    ji2 = max(cn4, ji1)
    ji3 = min(ae8, ji2)
    ji4 = min(jh7, ji3)
    ji5 = min(jh2, ji4)
    ji6 = min(s4, cf8)
    ji7 = max(il0, ji6)
    ji8 = max(ji5, ji7)
    ji9 = min(jf3, ji8)

    # Linear forms: s2+s4+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: jj3, jj4, jj6, jj7, jj8, jj9.
    jj0 = min(je4, ji9)
    jj1 = min(iz6, jj0)
    jj2 = min(il8, jj1)
    jj3 = max(cj3, jj2)
    jj4 = min(i3, y2)
    jj5 = min(ad4, jj4)
    jj6 = max(bc9, jj5)
    jj7 = max(g5, jj6)
    jj8 = min(s4, jj7)
    jj9 = an0 - g4

    # Linear forms: s1+s6-s5, s4+s6+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: jk0, jk1, jk3, jk4, jk5, jk6, jk7, jk8, jk9.
    jk0 = max(o7, jj9)
    jk1 = ad3 - b5
    jk2 = min(q5, cq8)
    jk3 = max(b9, jk2)
    jk4 = max(ae7, ey4)
    jk5 = max(ad4, ai4)
    jk6 = min(jk4, jk5)
    jk7 = min(jk3, jk6)
    jk8 = n3 - c5
    jk9 = min(jk7, jk8)

    # Combine branches by max and min.
    # Used in later blocks: jl2, jl3, jl4, jl6, jl9.
    jl0 = max(jk1, jk9)
    jl1 = max(z4, aa2)
    jl2 = min(jl0, jl1)
    jl3 = min(jk0, jl2)
    jl4 = max(p0, br2)
    jl5 = max(bq9, cl1)
    jl6 = min(j5, at5)
    jl7 = min(jl5, jl6)
    jl8 = min(jl4, jl7)
    jl9 = max(v5, jl8)

    # Combine branches by max and min.
    # Used in later blocks: jm0, jm3, jm4, jm9.
    jm0 = max(jl3, jl9)
    jm1 = max(t6, fj7)
    jm2 = min(bv7, jm1)
    jm3 = min(iq8, jm2)
    jm4 = max(o7, bf1)
    jm5 = max(gn3, jm4)
    jm6 = min(m2, be6)
    jm7 = max(be0, jm6)
    jm8 = min(v0, jm7)
    jm9 = min(jm5, jm8)

    # Combine branches by max and min.
    # Used in later blocks: jn2, jn3, jn7, jn9.
    jn0 = max(s2, jm9)
    jn1 = min(i5, m4)
    jn2 = max(bw6, jn1)
    jn3 = min(am2, jn2)
    jn4 = min(cf2, jn3)
    jn5 = min(jn0, jn4)
    jn6 = max(bg8, jn5)
    jn7 = max(jm3, jn6)
    jn8 = max(fn2, jn7)
    jn9 = min(ie6, jn8)

    # Combine branches by max and min.
    # Used in later blocks: jo0, jo1, jo2, jo3, jo6, jo7, jo9.
    jo0 = max(da6, gk2)
    jo1 = min(f0, jo0)
    jo2 = min(n0, aj0)
    jo3 = max(m5, jo2)
    jo4 = min(ae0, fi1)
    jo5 = min(jo3, jo4)
    jo6 = max(at5, fc9)
    jo7 = max(jo5, jo6)
    jo8 = min(cg2, gk2)
    jo9 = min(jo7, jo8)

    # Combine branches by max and min.
    # Used in later blocks: jp2, jp3, jp4, jp6, jp7, jp8, jp9.
    jp0 = max(ad4, jo9)
    jp1 = min(jo1, jp0)
    jp2 = max(s9, jp1)
    jp3 = max(fc9, jo1)
    jp4 = min(f0, o9)
    jp5 = max(er3, jp4)
    jp6 = max(a6, cv5)
    jp7 = min(ai9, jp6)
    jp8 = min(jp5, jp7)
    jp9 = min(s7, ca0)

    # Combine branches by max and min.
    # Used in later blocks: jq1, jq8, jq9.
    jq0 = max(cf8, jp9)
    jq1 = max(er3, gk2)
    jq2 = min(s6, jq1)
    jq3 = min(jq0, jq2)
    jq4 = max(k5, jq3)
    jq5 = min(jp8, jq4)
    jq6 = min(jp3, jq5)
    jq7 = min(jp2, jq6)
    jq8 = max(d4, jq7)
    jq9 = max(f0, fn4)

    # Linear forms: s1+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: jr1, jr7, jr8, jr9.
    jr0 = min(a6, ca0)
    jr1 = max(m5, jr0)
    jr2 = min(jq9, jr1)
    jr3 = max(ap1, jr2)
    jr4 = min(bj4, jr3)
    jr5 = min(jp8, jr4)
    jr6 = max(e9, jr5)
    jr7 = min(jq8, jr6)
    jr8 = h4 - s9
    jr9 = max(j6, jr8)

    # Combine branches by max and min.
    # Used in later blocks: jt0, jt1, jt2, jt5, jt8, jt9.
    jt0 = max(jr7, jr9)
    jt1 = max(k9, m5)
    jt2 = max(bp9, jt1)
    jt3 = min(e7, jt2)
    jt4 = min(bp7, jt3)
    jt5 = min(jt0, jt4)
    jt6 = max(at5, jt5)
    jt7 = min(i1, ai4)
    jt8 = min(im1, jt7)
    jt9 = min(jt6, jt8)

    # Combine branches by max and min.
    # Used in later blocks: ju3, ju6, ju8, ju9.
    ju0 = max(t6, jt9)
    ju1 = max(jn9, ju0)
    ju2 = min(jm0, ju1)
    ju3 = max(ar6, ju2)
    ju4 = max(i3, bm5)
    ju5 = min(cu1, ju4)
    ju6 = max(y3, ju5)
    ju7 = min(ac1, br2)
    ju8 = max(ju6, ju7)
    ju9 = max(i1, jb7)

    # Combine branches by max and min.
    # Used in later blocks: jv0, jv1, jv4, jv6, jv8, jv9.
    jv0 = min(ai4, cu0)
    jv1 = max(bn7, jv0)
    jv2 = min(ju9, jv1)
    jv3 = min(ju8, jv2)
    jv4 = min(ju3, jv3)
    jv5 = min(bg0, ey0)
    jv6 = max(bn6, jv5)
    jv7 = min(bc9, jv6)
    jv8 = max(if4, jv7)
    jv9 = min(bt0, jv8)

    # Linear forms: s4+s6+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: jw0, jw2, jw5, jw6, jw9.
    jw0 = max(jv4, jv9)
    jw1 = max(j7, br2)
    jw2 = max(jt8, jw1)
    jw3 = max(am3, gr4)
    jw4 = min(j0, jw3)
    jw5 = max(gu0, jw4)
    jw6 = dx9 - d0
    jw7 = max(ac1, jw6)
    jw8 = min(h2, jw7)
    jw9 = min(jw5, jw8)

    # Combine branches by max and min.
    # Used in later blocks: jx5, jx6, jx7, jx9.
    jx0 = max(e7, jw9)
    jx1 = min(b8, jx0)
    jx2 = min(jw2, jx1)
    jx3 = min(bt0, co9)
    jx4 = max(t6, jx3)
    jx5 = max(jx2, jx4)
    jx6 = max(aa9, ap1)
    jx7 = max(at5, jx6)
    jx8 = min(bn7, co9)
    jx9 = max(ee5, jx8)

    # Combine branches by max and min.
    # Used in later blocks: jy2, jy6, jy7, jy8, jy9.
    jy0 = max(ao5, bl3)
    jy1 = max(e7, jy0)
    jy2 = min(jx9, jy1)
    jy3 = min(jx7, jy2)
    jy4 = min(jx5, jy3)
    jy5 = min(jw0, jy4)
    jy6 = max(k2, jy5)
    jy7 = max(h7, ag8)
    jy8 = min(k9, jy7)
    jy9 = max(cf5, jy8)

    # Combine branches by max and min.
    # Used in later blocks: jz2, jz5, jz7, jz9.
    jz0 = max(ai7, jy9)
    jz1 = min(jy6, jz0)
    jz2 = max(cn4, jz1)
    jz3 = max(e3, bn2)
    jz4 = min(bl9, jz3)
    jz5 = max(t1, jz4)
    jz6 = min(k2, jz5)
    jz7 = max(m0, jz6)
    jz8 = min(bm1, cp1)
    jz9 = max(m0, jz8)

    # Combine branches by max and min.
    # Used in later blocks: ka1, ka2, ka5, ka6, ka7, ka8, ka9.
    ka0 = max(cp1, el2)
    ka1 = min(jz9, ka0)
    ka2 = min(f8, ka1)
    ka3 = max(gz7, ka2)
    ka4 = max(m0, ey3)
    ka5 = min(ka3, ka4)
    ka6 = min(jz7, ka5)
    ka7 = max(bq3, ka6)
    ka8 = max(m0, w4)
    ka9 = min(dn6, ka8)

    # Combine branches by max and min.
    # Used in later blocks: kb0, kb2, kb3, kb4, kb8, kb9.
    kb0 = max(bz6, ka9)
    kb1 = min(c7, ey8)
    kb2 = max(m0, bv9)
    kb3 = max(kb1, kb2)
    kb4 = min(jf8, kb3)
    kb5 = min(n5, kb4)
    kb6 = min(kb0, kb5)
    kb7 = max(s3, kb6)
    kb8 = min(ka7, kb7)
    kb9 = max(e4, bu5)

    # Combine branches by max and min.
    # Used in later blocks: kc0, kc1, kc2, kc4, kc5, kc6, kc7, kc8, kc9.
    kc0 = min(n8, kb9)
    kc1 = min(gn4, kc0)
    kc2 = max(e7, ai8)
    kc3 = max(kc1, kc2)
    kc4 = min(do8, kc3)
    kc5 = max(kb8, kc4)
    kc6 = max(b8, ac3)
    kc7 = min(ck6, kc6)
    kc8 = min(bc1, kc7)
    kc9 = min(jc6, kc8)

    # Combine branches by max and min.
    # Used in later blocks: kd2, kd6, kd8, kd9.
    kd0 = min(kc5, kc9)
    kd1 = max(bn6, kd0)
    kd2 = max(bc9, bx8)
    kd3 = min(jf8, kd2)
    kd4 = min(kd1, kd3)
    kd5 = min(jz2, kd4)
    kd6 = max(jj8, kd5)
    kd7 = max(f1, ib2)
    kd8 = min(cf8, kd7)
    kd9 = min(ad7, ia8)

    # Linear forms: s1+s3+s4+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ke0, ke1, ke2, ke4, ke8, ke9.
    ke0 = ay7 - b8
    ke1 = min(n7, ke0)
    ke2 = min(kd9, ke1)
    ke3 = max(kd8, ke2)
    ke4 = max(er3, ia5)
    ke5 = max(c9, k9)
    ke6 = min(ke4, ke5)
    ke7 = max(g5, ke6)
    ke8 = min(ke3, ke7)
    ke9 = max(g2, u8)

    # Combine branches by max and min.
    # Used in later blocks: kf0, kf2, kf5, kf6, kf8, kf9.
    kf0 = max(hn4, ke9)
    kf1 = min(i1, kf0)
    kf2 = max(ke8, kf1)
    kf3 = max(y3, bt3)
    kf4 = min(bn4, br5)
    kf5 = max(t6, kf4)
    kf6 = min(bn6, kf5)
    kf7 = max(s3, kf6)
    kf8 = min(kf3, kf7)
    kf9 = min(n5, bt5)

    # Combine branches by max and min.
    # Used in later blocks: kg1, kg2, kg5, kg9.
    kg0 = max(kf8, kf9)
    kg1 = min(bc9, fc9)
    kg2 = max(s4, ae7)
    kg3 = max(kg1, kg2)
    kg4 = min(kg0, kg3)
    kg5 = max(k3, kg4)
    kg6 = min(kf2, kg5)
    kg7 = min(kd6, kg6)
    kg8 = min(jj3, kg7)
    kg9 = max(ia9, kg8)

    # Linear forms: s1+s6+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: kh0, kh1, kh2, kh3, kh5, kh8, kh9.
    kh0 = max(b9, i4)
    kh1 = max(eb9, kh0)
    kh2 = min(s3, jr8)
    kh3 = min(i4, x3)
    kh4 = min(gm3, kh3)
    kh5 = max(kh2, kh4)
    kh6 = max(kh1, kh5)
    kh7 = min(fq8, kh6)
    kh8 = max(jj9, kh7)
    kh9 = d0 + ap1

    # Combine branches by max and min.
    # Used in later blocks: ki0, ki1, ki2, ki5, ki6, ki7, ki8, ki9.
    ki0 = min(i3, kh9)
    ki1 = min(im7, ki0)
    ki2 = max(ad4, ca0)
    ki3 = min(aj0, al5)
    ki4 = max(s4, m5)
    ki5 = max(ki3, ki4)
    ki6 = min(fb0, ki5)
    ki7 = max(ai2, cg5)
    ki8 = min(er3, ki7)
    ki9 = max(ki6, ki8)

    # Combine branches by max and min.
    # Used in later blocks: kj0, kj3, kj5, kj9.
    kj0 = min(ki2, ki9)
    kj1 = max(au1, bq5)
    kj2 = min(m5, kj1)
    kj3 = max(g3, kj2)
    kj4 = min(kj0, kj3)
    kj5 = max(bb6, kj4)
    kj6 = max(aa9, ac1)
    kj7 = min(u7, kj6)
    kj8 = min(kj5, kj7)
    kj9 = max(ap1, kj8)

    # Linear forms: s1+s6+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: kk6, kk7, kk8, kk9.
    kk0 = min(ki1, kj9)
    kk1 = max(fc9, kk0)
    kk2 = min(cn7, ea7)
    kk3 = max(dk2, kk2)
    kk4 = min(kk1, kk3)
    kk5 = min(kh8, kk4)
    kk6 = max(at5, kk5)
    kk7 = max(cf8, id9)
    kk8 = h4 + n1
    kk9 = min(m0, kk8)

    # Combine branches by max and min.
    # Used in later blocks: kl0, kl1, kl2, kl3, kl4, kl5, kl9.
    kl0 = max(b3, ar6)
    kl1 = max(i5, kl0)
    kl2 = min(k1, r3)
    kl3 = max(ai4, kl2)
    kl4 = min(i3, kl3)
    kl5 = min(kl1, kl4)
    kl6 = min(cv3, kl5)
    kl7 = max(gm2, kl6)
    kl8 = min(kk9, kl7)
    kl9 = min(kk7, kl8)

    # Combine branches by max and min.
    # Used in later blocks: km1, km4, km6, km9.
    km0 = min(kk6, kl9)
    km1 = max(bq3, km0)
    km2 = min(ab5, bb4)
    km3 = max(v6, km2)
    km4 = min(cf0, km3)
    km5 = max(aa9, km4)
    km6 = min(dk2, km5)
    km7 = max(h2, hb3)
    km8 = min(km6, km7)
    km9 = max(fc9, km8)

    # Combine branches by max and min.
    # Used in later blocks: kn1, kn3, kn4, kn5, kn7, kn8, kn9.
    kn0 = min(jj9, km9)
    kn1 = max(at5, kn0)
    kn2 = max(g6, at5)
    kn3 = min(f2, kn2)
    kn4 = min(bf6, kn3)
    kn5 = min(kn1, kn4)
    kn6 = min(jb9, kn5)
    kn7 = max(bm7, kn6)
    kn8 = max(g5, cj0)
    kn9 = max(bf6, cu1)

    # Combine branches by max and min.
    # Used in later blocks: ko1, ko3, ko8, ko9.
    ko0 = min(id6, kn9)
    ko1 = min(cy5, ko0)
    ko2 = max(ap1, ko1)
    ko3 = min(kn8, ko2)
    ko4 = min(gm2, kn9)
    ko5 = min(jb9, ko4)
    ko6 = max(jj9, ko5)
    ko7 = min(ko3, ko6)
    ko8 = min(kn7, ko7)
    ko9 = max(cn4, dm1)

    # Combine branches by max and min.
    # Used in later blocks: kp3, kp5, kp6, kp7, kp8, kp9.
    kp0 = max(f1, kn4)
    kp1 = min(bq3, kp0)
    kp2 = max(ko9, kp1)
    kp3 = max(ko8, kp2)
    kp4 = min(km1, kp3)
    kp5 = max(gm3, kp4)
    kp6 = max(m0, m2)
    kp7 = max(ab6, jg8)
    kp8 = max(t3, bg4)
    kp9 = max(kp7, kp8)

    # Combine branches by max and min.
    # Used in later blocks: kq0, kq1, kq2, kq5, kq6, kq7, kq8, kq9.
    kq0 = min(kp6, kp9)
    kq1 = min(i5, al5)
    kq2 = max(v6, kq1)
    kq3 = max(au2, ey0)
    kq4 = min(bt0, kq3)
    kq5 = max(bo3, kq4)
    kq6 = min(a7, a9)
    kq7 = max(kq5, kq6)
    kq8 = min(d4, ap1)
    kq9 = min(ad4, kq8)

    # Combine branches by max and min.
    # Used in later blocks: kr2, kr3, kr4, kr5, kr7, kr9.
    kr0 = max(kq7, kq9)
    kr1 = min(bc9, kr0)
    kr2 = max(s4, eg4)
    kr3 = max(kl1, kr2)
    kr4 = min(ko9, kr3)
    kr5 = max(kr1, kr4)
    kr6 = min(kq2, kr5)
    kr7 = max(cn4, kr6)
    kr8 = max(g1, ki6)
    kr9 = min(hh1, kr8)

    # Combine branches by max and min.
    # Used in later blocks: kt0, kt1, kt7, kt8, kt9.
    kt0 = max(bc1, fc9)
    kt1 = max(i5, ch7)
    kt2 = min(kt0, kt1)
    kt3 = min(kr9, kt2)
    kt4 = min(kr7, kt3)
    kt5 = max(a7, kt4)
    kt6 = min(ff1, kt5)
    kt7 = max(kq0, kt6)
    kt8 = min(q7, dp6)
    kt9 = min(cp0, kt8)

    # Combine branches by max and min.
    # Used in later blocks: ku0, ku1, ku2, ku5, ku9.
    ku0 = max(ai9, kt9)
    ku1 = max(ab5, ar6)
    ku2 = min(cd3, ku1)
    ku3 = max(ca0, ku2)
    ku4 = min(kj3, ku3)
    ku5 = max(fc9, ku4)
    ku6 = min(dg1, dq6)
    ku7 = min(gh5, ku6)
    ku8 = min(ku5, ku7)
    ku9 = max(ap1, ku8)

    # Combine branches by max and min.
    # Used in later blocks: kv0, kv2, kv3, kv8, kv9.
    kv0 = min(du2, fh3)
    kv1 = max(ai4, im5)
    kv2 = max(g3, aj0)
    kv3 = min(g9, cd4)
    kv4 = min(kv2, kv3)
    kv5 = min(kv1, kv4)
    kv6 = min(kv0, kv5)
    kv7 = min(ku9, kv6)
    kv8 = min(ku0, kv7)
    kv9 = max(h4, kt1)

    # Combine branches by max and min.
    # Used in later blocks: kw2, kw4, kw7, kw8, kw9.
    kw0 = min(jo6, kv9)
    kw1 = max(kv8, kw0)
    kw2 = max(cy5, jx6)
    kw3 = min(kw1, kw2)
    kw4 = min(kt7, kw3)
    kw5 = min(k0, al1)
    kw6 = min(aj5, kw5)
    kw7 = max(br4, kw6)
    kw8 = max(ai9, kw7)
    kw9 = max(f0, ai9)

    # Linear forms: s3+s7+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: kx0, kx1, kx2, kx3, kx4, kx5, kx7, kx8, kx9.
    kx0 = min(ao0, kw9)
    kx1 = s3 + d0
    kx2 = min(cp1, kx1)
    kx3 = max(ex0, kx2)
    kx4 = min(ad9, ku1)
    kx5 = min(kx3, kx4)
    kx6 = max(kx0, kx5)
    kx7 = min(kw8, kx6)
    kx8 = max(l7, kx7)
    kx9 = max(ej1, kx8)

    # Combine branches by max and min.
    # Used in later blocks: ky4, ky6, ky7, ky9.
    ky0 = max(v4, kx9)
    ky1 = min(ku0, ky0)
    ky2 = max(do2, ky1)
    ky3 = min(s3, ky2)
    ky4 = max(kw4, ky3)
    ky5 = max(ag7, dq6)
    ky6 = min(b6, ky5)
    ky7 = min(ay8, ib8)
    ky8 = min(ew0, ky7)
    ky9 = max(ab6, ky8)

    # Combine branches by max and min.
    # Used in later blocks: kz1, kz2, kz3, kz4, kz9.
    kz0 = min(ab7, ky9)
    kz1 = min(ky6, kz0)
    kz2 = min(cx4, ec4)
    kz3 = max(aj0, ar0)
    kz4 = max(ai8, dq6)
    kz5 = min(du2, kz4)
    kz6 = min(kz3, kz5)
    kz7 = min(kz2, kz6)
    kz8 = max(ag8, kz7)
    kz9 = min(kz1, kz8)

    # Linear forms: s2+s4+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: la4, la5, la6, la8, la9.
    la0 = max(at5, kz9)
    la1 = min(m0, dq8)
    la2 = min(la0, la1)
    la3 = min(ky4, la2)
    la4 = max(jr8, la3)
    la5 = min(i3, cx2)
    la6 = c4 + e9
    la7 = min(kz3, la6)
    la8 = min(ku2, la7)
    la9 = min(la5, la8)

    # Linear forms: s2+s4+s6+s7+s9-s0-s5, s2+s4+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: lb0, lb3, lb4, lb5, lb6, lb9.
    lb0 = max(h4, la9)
    lb1 = min(la4, lb0)
    lb2 = min(kp5, lb1)
    lb3 = max(bz6, lb2)
    lb4 = a6 + c4
    lb5 = max(cx3, lb4)
    lb6 = c4 + g0
    lb7 = min(du2, lb6)
    lb8 = max(lb5, lb7)
    lb9 = min(bn3, lb8)

    # Combine branches by max and min.
    # Used in later blocks: lc1, lc3, lc7, lc8, lc9.
    lc0 = max(eg4, kh5)
    lc1 = max(s4, bb6)
    lc2 = min(y9, cl1)
    lc3 = max(lc1, lc2)
    lc4 = min(i6, lc3)
    lc5 = max(bp9, lc4)
    lc6 = min(lc0, lc5)
    lc7 = max(ar5, lc6)
    lc8 = min(i7, ai2)
    lc9 = min(v5, lc8)

    # Combine branches by max and min.
    # Used in later blocks: ld0, ld2, ld3, ld4, ld5, ld6, ld9.
    ld0 = min(s9, ah4)
    ld1 = max(ax8, ld0)
    ld2 = min(ah3, ld1)
    ld3 = min(f0, de2)
    ld4 = min(az3, ld3)
    ld5 = max(b6, ld4)
    ld6 = max(c9, ad3)
    ld7 = min(az3, ej4)
    ld8 = max(ld6, ld7)
    ld9 = min(ea1, ld8)

    # Combine branches by max and min.
    # Used in later blocks: le1, le2, le4, le6, le8, le9.
    le0 = min(ld5, ld9)
    le1 = min(ld2, le0)
    le2 = min(fj0, le1)
    le3 = min(s4, le2)
    le4 = max(br4, le3)
    le5 = max(c7, be1)
    le6 = min(e7, le5)
    le7 = max(am9, cf0)
    le8 = min(al6, le7)
    le9 = min(le6, le8)

    # Combine branches by max and min.
    # Used in later blocks: lf0, lf7, lf8, lf9.
    lf0 = min(x3, bq9)
    lf1 = max(br2, lf0)
    lf2 = min(s3, cf0)
    lf3 = min(lf1, lf2)
    lf4 = max(h0, lf3)
    lf5 = min(le9, lf4)
    lf6 = min(le4, lf5)
    lf7 = max(lc9, lf6)
    lf8 = min(s4, v6)
    lf9 = max(bt0, lf8)

    # Combine branches by max and min.
    # Used in later blocks: lg1, lg2, lg4, lg5, lg7, lg8, lg9.
    lg0 = min(lf7, lf9)
    lg1 = max(ag4, lg0)
    lg2 = min(i5, cq1)
    lg3 = min(s4, lg2)
    lg4 = max(bn4, lg3)
    lg5 = max(h0, v2)
    lg6 = min(bt0, bt5)
    lg7 = max(lg5, lg6)
    lg8 = min(k5, v0)
    lg9 = max(bt0, lg8)

    # Combine branches by max and min.
    # Used in later blocks: lh0, lh2, lh4, lh9.
    lh0 = max(br3, cl1)
    lh1 = min(lg9, lh0)
    lh2 = max(af4, lh1)
    lh3 = max(v0, lh2)
    lh4 = min(lg7, lh3)
    lh5 = max(s3, lh4)
    lh6 = min(lg4, lh5)
    lh7 = min(lg1, lh6)
    lh8 = max(af4, lh7)
    lh9 = min(lc7, lh8)

    # Combine branches by max and min.
    # Used in later blocks: li4, li9.
    li0 = min(bp7, bt3)
    li1 = max(lh9, li0)
    li2 = min(fq7, li1)
    li3 = max(o1, o7)
    li4 = max(li2, li3)
    li5 = max(s2, le9)
    li6 = min(bn8, li5)
    li7 = min(u8, kp8)
    li8 = max(s3, li7)
    li9 = max(li6, li8)

    # Linear forms: s2+s4+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: lj1, lj3, lj6, lj8, lj9.
    lj0 = min(li4, li9)
    lj1 = max(lb9, lj0)
    lj2 = min(bq3, cd3)
    lj3 = s7 + i1
    lj4 = max(ay6, lj3)
    lj5 = min(cf3, lj4)
    lj6 = min(ek4, lj5)
    lj7 = max(lj2, lj6)
    lj8 = max(ki1, lj7)
    lj9 = min(jk0, lj8)

    # Combine branches by max and min.
    # Used in later blocks: lk4, lk7, lk8, lk9.
    lk0 = max(eb7, lj9)
    lk1 = min(m0, lk0)
    lk2 = max(cn4, fr8)
    lk3 = max(lk1, lk2)
    lk4 = max(s4, j0)
    lk5 = min(kc5, lk4)
    lk6 = min(lk3, lk5)
    lk7 = max(bq1, lk6)
    lk8 = max(d4, fh3)
    lk9 = min(o9, an3)

    # Combine branches by max and min.
    # Used in later blocks: ll0, ll3, ll4, ll5, ll6, ll7, ll8, ll9.
    ll0 = max(ab5, lk9)
    ll1 = max(ac1, kf2)
    ll2 = min(ll0, ll1)
    ll3 = max(er3, ll2)
    ll4 = max(ab5, ib6)
    ll5 = max(d9, g4)
    ll6 = min(d0, ll5)
    ll7 = max(gm2, ll6)
    ll8 = max(ll4, ll7)
    ll9 = min(jj7, ll8)

    # Combine branches by max and min.
    # Used in later blocks: lm2, lm7, lm8, lm9.
    lm0 = min(jz7, ll9)
    lm1 = min(ll3, lm0)
    lm2 = max(bw3, lm1)
    lm3 = max(ag7, ie1)
    lm4 = max(lm2, lm3)
    lm5 = min(lk8, lm4)
    lm6 = max(cn4, lm5)
    lm7 = max(bz6, ib5)
    lm8 = max(c7, lm7)
    lm9 = min(lm6, lm8)

    # Combine branches by max and min.
    # Used in later blocks: ln5, ln6, ln7, ln8, ln9.
    ln0 = min(lk7, lm9)
    ln1 = max(c4, ln0)
    ln2 = min(lj1, ln1)
    ln3 = min(lb3, ln2)
    ln4 = min(kg9, ln3)
    ln5 = max(bb6, ln4)
    ln6 = max(e4, f7)
    ln7 = min(go5, ln6)
    ln8 = max(jd9, ln7)
    ln9 = min(cu5, ln8)

    # Combine branches by max and min.
    # Used in later blocks: lo0, lo1, lo3, lo4, lo5, lo7, lo8, lo9.
    lo0 = min(ft2, ln9)
    lo1 = max(ln5, lo0)
    lo2 = max(ia8, lo1)
    lo3 = min(fr6, lo2)
    lo4 = max(ai4, ia4)
    lo5 = max(e9, k5)
    lo6 = max(n1, ay8)
    lo7 = max(m4, al0)
    lo8 = min(lo6, lo7)
    lo9 = min(s7, dr6)

    # Combine branches by max and min.
    # Used in later blocks: lp1, lp2, lp4, lp5, lp6, lp7, lp8, lp9.
    lp0 = max(lo8, lo9)
    lp1 = min(lo5, lp0)
    lp2 = min(g6, x6)
    lp3 = min(aj1, az1)
    lp4 = max(kp6, lp3)
    lp5 = min(lp2, lp4)
    lp6 = max(k2, t2)
    lp7 = min(lp5, lp6)
    lp8 = max(lp1, lp7)
    lp9 = min(k0, lp8)

    # Combine branches by max and min.
    # Used in later blocks: lq2, lq3, lq5, lq7, lq9.
    lq0 = min(lo4, lp9)
    lq1 = max(it3, lq0)
    lq2 = max(lo3, lq1)
    lq3 = max(h0, bu6)
    lq4 = min(fc9, fn4)
    lq5 = max(bn8, lq4)
    lq6 = max(e7, lq5)
    lq7 = min(k4, gt2)
    lq8 = min(k5, lq7)
    lq9 = min(lq6, lq8)

    # Linear forms: s3+s6+s7+s8+s9-s0-s5, s3+s6+s7+s8+s10-s0-s5, s3+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: lr1, lr2, lr6, lr7, lr9.
    lr0 = max(m0, lq9)
    lr1 = f3 + bb6
    lr2 = max(i1, k2)
    lr3 = min(lr1, lr2)
    lr4 = min(lr0, lr3)
    lr5 = min(lq3, lr4)
    lr6 = c2 + g1
    lr7 = lr6 - s10
    lr8 = max(i3, lr7)
    lr9 = max(lr5, lr8)

    # Combine branches by max and min.
    # Used in later blocks: lt2, lt4, lt8, lt9.
    lt0 = max(lq2, lr9)
    lt1 = min(ia4, lt0)
    lt2 = max(c7, lt1)
    lt3 = min(cc3, lt2)
    lt4 = max(i1, lt3)
    lt5 = max(e7, eq4)
    lt6 = min(am2, bo1)
    lt7 = min(lt5, lt6)
    lt8 = max(a9, lt7)
    lt9 = max(cm4, gn6)

    # Combine branches by max and min.
    # Used in later blocks: lu2, lu3, lu4, lu6, lu9.
    lu0 = min(lt8, lt9)
    lu1 = min(lt4, lu0)
    lu2 = max(hz5, lu1)
    lu3 = max(k2, m4)
    lu4 = max(cy7, lu3)
    lu5 = min(am2, lu4)
    lu6 = max(x6, lu5)
    lu7 = max(e7, lr1)
    lu8 = max(i1, lr6)
    lu9 = min(lu7, lu8)

    # Linear forms: s1+s2+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: lv0, lv2, lv3, lv5, lv6, lv7, lv8, lv9.
    lv0 = max(c7, lu9)
    lv1 = min(lu6, lv0)
    lv2 = min(cr0, lv1)
    lv3 = max(i3, aj3)
    lv4 = max(z8, lv3)
    lv5 = min(eg7, lv4)
    lv6 = i3 + cf0
    lv7 = min(he5, lv6)
    lv8 = max(c3, e7)
    lv9 = min(g1, bb0)

    # Linear forms: s2+s4+s6+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: lw0, lw7, lw8, lw9.
    lw0 = max(lv8, lv9)
    lw1 = min(lv7, lw0)
    lw2 = min(lv5, lw1)
    lw3 = max(lv2, lw2)
    lw4 = min(lu2, lw3)
    lw5 = min(aa1, eu2)
    lw6 = max(dm1, lw5)
    lw7 = min(bf6, lw6)
    lw8 = max(lw4, lw7)
    lw9 = s6 + e7

    # Combine branches by max and min.
    # Used in later blocks: lx1, lx2, lx4, lx6, lx7, lx9.
    lx0 = min(gx6, lw9)
    lx1 = max(ht5, lx0)
    lx2 = min(p0, lx1)
    lx3 = max(d5, lx2)
    lx4 = min(am2, lx0)
    lx5 = min(lx3, lx4)
    lx6 = max(a7, lx5)
    lx7 = min(g7, i3)
    lx8 = min(lx3, lx7)
    lx9 = max(g6, lx8)

    # Combine branches by max and min.
    # Used in later blocks: ly1, ly2, ly4, ly6, ly7, ly9.
    ly0 = min(lx6, lx9)
    ly1 = max(bf6, ly0)
    ly2 = max(ez3, ly1)
    ly3 = min(am2, hn0)
    ly4 = max(ly2, ly3)
    ly5 = min(hn1, ly4)
    ly6 = max(a7, ly5)
    ly7 = min(b6, ca5)
    ly8 = max(h7, u8)
    ly9 = min(ly7, ly8)

    # Combine branches by max and min.
    # Used in later blocks: lz2, lz6, lz8, lz9.
    lz0 = max(fd3, gm3)
    lz1 = max(k5, lz0)
    lz2 = min(ly9, lz1)
    lz3 = min(eh6, jr8)
    lz4 = max(lz2, lz3)
    lz5 = min(gz1, lz4)
    lz6 = max(ce8, lz5)
    lz7 = max(m0, je5)
    lz8 = min(k9, lz7)
    lz9 = max(f0, ez6)

    # Combine branches by max and min.
    # Used in later blocks: ma2, ma3, ma7, ma8, ma9.
    ma0 = min(er5, lz9)
    ma1 = max(lz8, ma0)
    ma2 = min(eo8, ma1)
    ma3 = max(m4, kp6)
    ma4 = min(ma2, ma3)
    ma5 = min(lz6, ma4)
    ma6 = min(ly6, ma5)
    ma7 = max(g5, ma6)
    ma8 = max(r3, ez3)
    ma9 = max(e3, hn1)

    # Combine branches by max and min.
    # Used in later blocks: mb3, mb4, mb9.
    mb0 = max(a9, ma9)
    mb1 = min(eo7, mb0)
    mb2 = max(ma8, mb1)
    mb3 = max(bf6, jj4)
    mb4 = max(t1, ax0)
    mb5 = max(mb3, mb4)
    mb6 = min(mb2, mb5)
    mb7 = min(ma7, mb6)
    mb8 = min(lw8, mb7)
    mb9 = min(hz4, mb8)

    # Linear forms: s3+s7+s9-s5.
    # Combine branches by max and min.
    # Used in later blocks: mc1, mc2, mc3, mc4, mc5, mc7, mc8, mc9.
    mc0 = min(hw2, mb9)
    mc1 = max(cm3, mc0)
    mc2 = max(ei8, et7)
    mc3 = max(n2, ii3)
    mc4 = s3 + am3
    mc5 = min(cc0, mc4)
    mc6 = min(m5, ca6)
    mc7 = max(au1, mc6)
    mc8 = max(mc5, mc7)
    mc9 = max(b0, m5)

    # Combine branches by max and min.
    # Used in later blocks: md0, md5, md7, md8, md9.
    md0 = max(c3, aa9)
    md1 = min(mc9, md0)
    md2 = max(cr1, md1)
    md3 = min(mc8, md2)
    md4 = min(mc3, md3)
    md5 = min(mc2, md4)
    md6 = max(f1, md5)
    md7 = min(g1, md6)
    md8 = max(ca0, gb4)
    md9 = min(ic1, kj5)

    # Combine branches by max and min.
    # Used in later blocks: me0, me1, me2, me5, me9.
    me0 = max(fc9, md9)
    me1 = max(fy5, me0)
    me2 = min(ad7, an3)
    me3 = min(ib4, me2)
    me4 = max(au1, me3)
    me5 = min(gj2, me4)
    me6 = max(ad7, me5)
    me7 = min(mc7, me6)
    me8 = min(me1, me7)
    me9 = min(md8, me8)

    # Combine branches by max and min.
    # Used in later blocks: mf0, mf2, mf4, mf8, mf9.
    mf0 = max(cf8, me9)
    mf1 = min(ab1, eh3)
    mf2 = max(m0, mf1)
    mf3 = min(cb3, cu8)
    mf4 = max(ca0, mf3)
    mf5 = max(am3, gr3)
    mf6 = min(n1, bf7)
    mf7 = min(mf5, mf6)
    mf8 = max(lv6, mf7)
    mf9 = max(n3, am9)

    # Combine branches by max and min.
    # Used in later blocks: mg0, mg3, mg5, mg6, mg7, mg9.
    mg0 = min(w4, mf9)
    mg1 = min(ig4, mg0)
    mg2 = max(i3, mg1)
    mg3 = min(fb0, mg2)
    mg4 = min(mf8, mg3)
    mg5 = max(cr0, mg4)
    mg6 = min(mf4, mg5)
    mg7 = min(mf2, mg6)
    mg8 = min(ce0, hh6)
    mg9 = min(md5, mg8)

    # Combine branches by max and min.
    # Used in later blocks: mh3, mh4, mh6, mh9.
    mh0 = min(mg7, mg9)
    mh1 = max(bq1, mh0)
    mh2 = min(mf0, mh1)
    mh3 = max(md7, mh2)
    mh4 = min(f0, ar0)
    mh5 = max(at5, mh4)
    mh6 = max(bq3, mh5)
    mh7 = max(f4, mh6)
    mh8 = max(f0, lj3)
    mh9 = min(mh7, mh8)

    # Linear forms: s2+s4+s7+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: mi0, mi1, mi3, mi5, mi7, mi8, mi9.
    mi0 = max(dm1, mh9)
    mi1 = s7 + e7
    mi2 = max(c5, al2)
    mi3 = max(d7, mi2)
    mi4 = max(y2, aw2)
    mi5 = max(g4, ee4)
    mi6 = min(mi4, mi5)
    mi7 = min(mi3, mi6)
    mi8 = max(bq3, gm2)
    mi9 = max(mi7, mi8)

    # Combine branches by max and min.
    # Used in later blocks: mj3, mj4, mj6, mj9.
    mj0 = min(az3, cx3)
    mj1 = min(cn9, mj0)
    mj2 = max(aj7, mj1)
    mj3 = min(a7, mj2)
    mj4 = max(bo2, mj3)
    mj5 = min(ay6, mj4)
    mj6 = max(e2, mj5)
    mj7 = max(b2, lw9)
    mj8 = min(mj6, mj7)
    mj9 = max(mi9, mj8)

    # Combine branches by max and min.
    # Used in later blocks: mk1, mk2, mk3, mk4, mk9.
    mk0 = min(jb4, mj9)
    mk1 = max(mi1, mk0)
    mk2 = max(j5, cg3)
    mk3 = max(a0, mk2)
    mk4 = min(gx6, mk3)
    mk5 = min(aw1, mk4)
    mk6 = min(fo1, mk5)
    mk7 = min(mk1, mk6)
    mk8 = max(bf6, mk7)
    mk9 = min(mi0, mk8)

    # Combine branches by max and min.
    # Used in later blocks: ml0, ml1, ml2, ml3, ml4, ml5, ml6, ml7, ml8, ml9.
    ml0 = max(du3, mk9)
    ml1 = max(k5, la6)
    ml2 = min(m5, ml1)
    ml3 = min(e8, am2)
    ml4 = min(jg4, ml3)
    ml5 = min(ml2, ml4)
    ml6 = max(ly4, ml5)
    ml7 = min(ab1, bm1)
    ml8 = max(m0, ml7)
    ml9 = min(ke4, ml8)

    # Combine branches by max and min.
    # Used in later blocks: mm2, mm5, mm6, mm9.
    mm0 = max(go1, ml9)
    mm1 = min(ml6, mm0)
    mm2 = max(a7, mm1)
    mm3 = min(ad4, ez4)
    mm4 = max(dw3, mm3)
    mm5 = max(a7, ai2)
    mm6 = min(m5, ad8)
    mm7 = min(hh2, mm6)
    mm8 = max(mm5, mm7)
    mm9 = min(mm4, mm8)

    # Combine branches by max and min.
    # Used in later blocks: mn0, mn1, mn6, mn8, mn9.
    mn0 = min(b8, f0)
    mn1 = max(ca0, mn0)
    mn2 = min(ma3, mn1)
    mn3 = min(cf1, mn2)
    mn4 = min(mm9, mn3)
    mn5 = min(mm2, mn4)
    mn6 = max(d7, mn5)
    mn7 = min(am2, ch7)
    mn8 = max(ly1, mn7)
    mn9 = max(c9, am2)

    # Combine branches by max and min.
    # Used in later blocks: mo3, mo6, mo8, mo9.
    mo0 = min(md0, mn9)
    mo1 = max(a9, bf6)
    mo2 = max(mo0, mo1)
    mo3 = min(mn8, mo2)
    mo4 = max(d3, g7)
    mo5 = min(q7, mo4)
    mo6 = min(em7, mo5)
    mo7 = min(k5, at5)
    mo8 = max(c3, mo7)
    mo9 = min(lo8, mo8)

    # Combine branches by max and min.
    # Used in later blocks: mp0, mp3, mp5, mp8, mp9.
    mp0 = min(mo6, mo9)
    mp1 = max(m4, bc1)
    mp2 = max(w2, bb2)
    mp3 = min(mp1, mp2)
    mp4 = max(mp0, mp3)
    mp5 = min(em7, mi1)
    mp6 = min(mp4, mp5)
    mp7 = max(cg3, mp6)
    mp8 = min(hk5, mp7)
    mp9 = max(au1, bh3)

    # Combine branches by max and min.
    # Used in later blocks: mq5, mq6, mq7, mq8, mq9.
    mq0 = max(er3, kq7)
    mq1 = min(hk0, mq0)
    mq2 = min(mp9, mq1)
    mq3 = min(mp8, mq2)
    mq4 = min(mo3, mq3)
    mq5 = max(gk2, mq4)
    mq6 = min(an0, ib9)
    mq7 = max(ao0, mq6)
    mq8 = min(az9, lo5)
    mq9 = min(dp0, mq8)

    # Linear forms: s3+s4+s7+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: mr0, mr1, mr2, mr7, mr9.
    mr0 = max(ht1, mq9)
    mr1 = max(n5, hz9)
    mr2 = bf9 - c5
    mr3 = min(au2, mr2)
    mr4 = min(ae2, mr3)
    mr5 = min(mr1, mr4)
    mr6 = min(mr0, mr5)
    mr7 = max(bt4, mr6)
    mr8 = min(au1, bl4)
    mr9 = max(bm3, mr8)

    # Linear forms: s4+s6+s7-s5.
    # Combine branches by max and min.
    # Used in later blocks: mt1, mt8, mt9.
    mt0 = min(ez1, mr9)
    mt1 = min(mr7, mt0)
    mt2 = max(c7, mt1)
    mt3 = min(mq7, mt2)
    mt4 = min(mq5, mt3)
    mt5 = min(mn6, mt4)
    mt6 = min(ml0, mt5)
    mt7 = min(mh3, mt6)
    mt8 = max(bq3, mt7)
    mt9 = s4 + al0

    # Linear forms: s1+s3+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: mu3, mu4, mu5, mu6, mu8, mu9.
    mu0 = max(e6, bq2)
    mu1 = min(jc3, mu0)
    mu2 = min(jd6, mu1)
    mu3 = max(dm1, mu2)
    mu4 = f0 + ah0
    mu5 = min(gx7, mu4)
    mu6 = max(cr0, mu5)
    mu7 = min(f4, mu6)
    mu8 = max(ax8, mu7)
    mu9 = max(b0, mu8)

    # Combine branches by max and min.
    # Used in later blocks: mv2, mv3, mv4, mv9.
    mv0 = min(l7, mu9)
    mv1 = min(mu3, mv0)
    mv2 = max(mt9, mv1)
    mv3 = min(k6, gz9)
    mv4 = max(j5, n2)
    mv5 = min(d5, ep6)
    mv6 = max(m6, mv5)
    mv7 = min(mv4, mv6)
    mv8 = min(hk7, mv7)
    mv9 = max(l1, mv8)

    # Combine branches by max and min.
    # Used in later blocks: mw1, mw3, mw6, mw9.
    mw0 = min(cg3, mv9)
    mw1 = max(mv3, mw0)
    mw2 = min(h2, an9)
    mw3 = max(d5, mw2)
    mw4 = min(l3, mw3)
    mw5 = max(df6, mw4)
    mw6 = max(ad5, mv4)
    mw7 = min(hp2, mw6)
    mw8 = max(ev7, mw7)
    mw9 = min(mw5, mw8)

    # Combine branches by max and min.
    # Used in later blocks: mx4, mx6, mx9.
    mx0 = min(mw1, mw9)
    mx1 = min(gb5, mx0)
    mx2 = max(e4, mx1)
    mx3 = min(mv2, mx2)
    mx4 = max(e1, mx3)
    mx5 = max(d5, aa9)
    mx6 = min(er4, mx5)
    mx7 = min(n2, mx6)
    mx8 = min(ix6, kx2)
    mx9 = min(mx7, mx8)

    # Linear forms: s1+s2+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: my0, my1, my5, my6, my8, my9.
    my0 = max(ek1, mx9)
    my1 = y1 - b8
    my2 = min(lt2, my1)
    my3 = max(e4, my2)
    my4 = min(bf8, my3)
    my5 = max(i1, my4)
    my6 = min(lv0, my5)
    my7 = max(cu0, ia4)
    my8 = max(my2, my7)
    my9 = max(k9, bv9)

    # Combine branches by max and min.
    # Used in later blocks: mz3, mz4, mz5, mz6, mz9.
    mz0 = min(ey0, my9)
    mz1 = max(h7, mz0)
    mz2 = min(bq9, mz1)
    mz3 = max(b8, mz2)
    mz4 = min(am2, lu3)
    mz5 = min(h7, k0)
    mz6 = min(ad4, mz5)
    mz7 = max(i3, mz6)
    mz8 = min(mz4, mz7)
    mz9 = max(cp5, mz8)

    # Combine branches by max and min.
    # Used in later blocks: na3, na4, na5, na7, na9.
    na0 = min(hw5, mz9)
    na1 = min(mz3, na0)
    na2 = min(hy1, na1)
    na3 = max(eg4, na2)
    na4 = max(m0, fd0)
    na5 = max(j2, na4)
    na6 = max(k9, na5)
    na7 = min(bt6, na6)
    na8 = min(hx0, hz9)
    na9 = min(mr0, na8)

    # Linear forms: s3+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: nb0, nb9.
    nb0 = max(na7, na9)
    nb1 = min(t2, it1)
    nb2 = a4 + ad6
    nb3 = max(nb1, nb2)
    nb4 = min(q9, nb3)
    nb5 = max(fi5, nb4)
    nb6 = max(q9, gv0)
    nb7 = min(fi6, nb6)
    nb8 = max(nb3, nb7)
    nb9 = min(nb5, nb8)

    # Combine branches by max and min.
    # Used in later blocks: nc3, nc5, nc8, nc9.
    nc0 = min(aa7, il0)
    nc1 = max(nb9, nc0)
    nc2 = max(h1, lh0)
    nc3 = min(nc1, nc2)
    nc4 = max(b8, id7)
    nc5 = min(am2, nc4)
    nc6 = max(gm3, nc5)
    nc7 = min(nc3, nc6)
    nc8 = min(nb0, nc7)
    nc9 = max(k5, ey0)

    # Combine branches by max and min.
    # Used in later blocks: nd1, nd3, nd6, nd7, nd8, nd9.
    nd0 = max(i3, fa3)
    nd1 = min(k0, nd0)
    nd2 = min(h1, nd1)
    nd3 = max(nc9, nd2)
    nd4 = max(aj7, aw0)
    nd5 = min(el2, nd4)
    nd6 = max(lu3, nd5)
    nd7 = max(q2, nd6)
    nd8 = max(i4, ai4)
    nd9 = max(ek3, nd8)

    # Combine branches by max and min.
    # Used in later blocks: ne0, ne1, ne5, ne7, ne8, ne9.
    ne0 = min(am2, nd9)
    ne1 = max(ai4, cq1)
    ne2 = max(l6, ne1)
    ne3 = min(ne0, ne2)
    ne4 = max(ey0, ne3)
    ne5 = min(nd7, ne4)
    ne6 = min(ey0, fc9)
    ne7 = max(w2, ne6)
    ne8 = min(g5, cq1)
    ne9 = max(ey0, hx8)

    # Combine branches by max and min.
    # Used in later blocks: nf0, nf9.
    nf0 = min(ne8, ne9)
    nf1 = max(ey0, hx0)
    nf2 = min(br8, nf1)
    nf3 = max(nf0, nf2)
    nf4 = min(cl5, nf3)
    nf5 = max(dh7, nf4)
    nf6 = min(ne7, nf5)
    nf7 = min(gm1, nf6)
    nf8 = min(ne5, nf7)
    nf9 = min(nd3, nf8)

    # Linear forms: s3+s6+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: ng6, ng7, ng8, ng9.
    ng0 = min(nc8, nf9)
    ng1 = min(na3, ng0)
    ng2 = max(y3, ng1)
    ng3 = min(my8, ng2)
    ng4 = min(my6, ng3)
    ng5 = min(my0, ng4)
    ng6 = max(e4, ng5)
    ng7 = max(iw4, nd7)
    ng8 = co5 - d0
    ng9 = max(v5, ng8)

    # Combine branches by max and min.
    # Used in later blocks: nh0, nh1, nh4, nh5, nh6, nh9.
    nh0 = max(be4, br2)
    nh1 = min(ng9, nh0)
    nh2 = min(b5, ae6)
    nh3 = max(fi5, nh2)
    nh4 = min(nh1, nh3)
    nh5 = max(k0, ig7)
    nh6 = min(b3, il0)
    nh7 = min(fk0, nh6)
    nh8 = max(nh5, nh7)
    nh9 = min(ch7, nh8)

    # Combine branches by max and min.
    # Used in later blocks: ni0, ni4, ni5, ni9.
    ni0 = min(ey3, nh9)
    ni1 = min(v4, ni0)
    ni2 = max(br8, ni1)
    ni3 = min(nh4, ni2)
    ni4 = min(ng7, ni3)
    ni5 = min(lq2, ni4)
    ni6 = max(aj7, ni5)
    ni7 = min(n6, ni6)
    ni8 = min(n9, o8)
    ni9 = max(ni7, ni8)

    # Linear forms: s3+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: nj0, nj3, nj4, nj7, nj9.
    nj0 = min(mr9, ni9)
    nj1 = max(t2, am2)
    nj2 = min(o1, nj1)
    nj3 = max(nc8, nj2)
    nj4 = min(i2, ig6)
    nj5 = min(dw7, nj4)
    nj6 = max(bw0, nj5)
    nj7 = bc7 - d0
    nj8 = min(bt3, nj7)
    nj9 = min(nj6, nj8)

    # Combine branches by max and min.
    # Used in later blocks: nk6, nk7, nk9.
    nk0 = min(aj3, nj9)
    nk1 = max(ag5, nk0)
    nk2 = min(nj3, nk1)
    nk3 = min(aj3, il0)
    nk4 = max(n8, nk3)
    nk5 = max(nk2, nk4)
    nk6 = min(q2, nk5)
    nk7 = max(nj0, nk6)
    nk8 = min(c9, m5)
    nk9 = max(bg8, nk8)

    # Combine branches by max and min.
    # Used in later blocks: nl0, nl1, nl2, nl3, nl4, nl5, nl6, nl7, nl8, nl9.
    nl0 = min(gn2, nk9)
    nl1 = max(t6, nl0)
    nl2 = min(t9, mg0)
    nl3 = max(a7, nl2)
    nl4 = max(ab6, bc9)
    nl5 = min(nl3, nl4)
    nl6 = max(ax1, nl5)
    nl7 = max(g9, bc9)
    nl8 = max(ej3, nl7)
    nl9 = max(nl6, nl8)

    # Combine branches by max and min.
    # Used in later blocks: nm0, nm3, nm9.
    nm0 = max(bn8, nc9)
    nm1 = min(m5, do2)
    nm2 = max(nm0, nm1)
    nm3 = min(nl9, nm2)
    nm4 = max(co7, ey0)
    nm5 = min(bt8, nm4)
    nm6 = max(nd8, nm5)
    nm7 = max(k5, jv6)
    nm8 = min(nm0, nm7)
    nm9 = min(nm6, nm8)

    # Combine branches by max and min.
    # Used in later blocks: nn6, nn9.
    nn0 = max(t2, nm9)
    nn1 = min(h6, nn0)
    nn2 = min(nm3, nn1)
    nn3 = max(k6, nn2)
    nn4 = min(nl1, nn3)
    nn5 = max(gm4, nn4)
    nn6 = min(hz9, mn9)
    nn7 = max(in7, nn6)
    nn8 = min(nn5, nn7)
    nn9 = min(nk7, nn8)

    # Combine branches by max and min.
    # Used in later blocks: no0, no2, no3, no7, no9.
    no0 = max(c7, nn9)
    no1 = min(f9, ga2)
    no2 = max(e4, in5)
    no3 = max(no1, no2)
    no4 = max(cp6, kc1)
    no5 = min(no3, no4)
    no6 = max(d5, no5)
    no7 = min(gk9, no6)
    no8 = min(gn4, kx3)
    no9 = max(ca0, no8)

    # Combine branches by max and min.
    # Used in later blocks: np5, np6, np7, np9.
    np0 = min(hl1, no9)
    np1 = max(i1, cg3)
    np2 = max(np0, np1)
    np3 = min(em3, np2)
    np4 = min(no7, np3)
    np5 = max(e7, np4)
    np6 = min(am2, go1)
    np7 = min(h6, el9)
    np8 = min(eo0, fv7)
    np9 = max(cp6, np8)

    # Combine branches by max and min.
    # Used in later blocks: nq1, nq4, nq5, nq6, nq7, nq8, nq9.
    nq0 = min(np7, np9)
    nq1 = max(np6, nq0)
    nq2 = max(hk9, jr8)
    nq3 = min(m5, nq2)
    nq4 = max(fd4, nq3)
    nq5 = max(bv9, fd3)
    nq6 = max(mb3, nq5)
    nq7 = max(i3, gu3)
    nq8 = max(m4, ew7)
    nq9 = min(nq7, nq8)

    # Combine branches by max and min.
    # Used in later blocks: nr0, nr5, nr8, nr9.
    nr0 = min(nq6, nq9)
    nr1 = min(nq4, nr0)
    nr2 = min(ka5, nr1)
    nr3 = min(nq1, nr2)
    nr4 = min(np5, nr3)
    nr5 = max(d7, nr4)
    nr6 = max(d5, dp1)
    nr7 = max(cp6, nr6)
    nr8 = min(ei5, nr7)
    nr9 = max(h1, cp1)

    # Combine branches by max and min.
    # Used in later blocks: nt2, nt3, nt4, nt9.
    nt0 = min(w2, nr9)
    nt1 = max(nr8, nt0)
    nt2 = min(m0, dr6)
    nt3 = min(am2, bb0)
    nt4 = max(h6, nt3)
    nt5 = min(nt2, nt4)
    nt6 = max(ek4, em7)
    nt7 = min(gn3, nt6)
    nt8 = max(nt5, nt7)
    nt9 = min(nt1, nt8)

    # Combine branches by max and min.
    # Used in later blocks: nu3, nu4, nu5, nu7, nu8, nu9.
    nu0 = max(g5, nt9)
    nu1 = max(t6, gq5)
    nu2 = min(nu0, nu1)
    nu3 = max(gk2, nu2)
    nu4 = max(mg3, nl1)
    nu5 = min(cb6, cp1)
    nu6 = max(ca0, cb3)
    nu7 = min(nu5, nu6)
    nu8 = min(ak1, nu7)
    nu9 = max(g5, aw1)

    # Combine branches by max and min.
    # Used in later blocks: nv5, nv6, nv7, nv8, nv9.
    nv0 = min(n2, bf5)
    nv1 = min(nu9, nv0)
    nv2 = min(gc8, nv1)
    nv3 = min(hk6, nv2)
    nv4 = min(nu8, nv3)
    nv5 = max(i1, nv4)
    nv6 = min(w6, cp1)
    nv7 = min(cv3, nv6)
    nv8 = min(fb1, nv7)
    nv9 = min(gg0, nv8)

    # Combine branches by max and min.
    # Used in later blocks: nw3, nw7, nw9.
    nw0 = max(cr0, nv9)
    nw1 = min(nv5, nw0)
    nw2 = min(nu4, nw1)
    nw3 = max(k9, nw2)
    nw4 = min(m0, ei8)
    nw5 = min(n2, ey1)
    nw6 = min(t6, nw5)
    nw7 = max(nw4, nw6)
    nw8 = max(h8, m6)
    nw9 = min(do7, nw8)

    # Combine branches by max and min.
    # Used in later blocks: nx0, nx3, nx4, nx7, nx9.
    nx0 = max(au1, nw9)
    nx1 = min(nw7, nx0)
    nx2 = min(nw3, nx1)
    nx3 = max(f1, nx2)
    nx4 = min(am2, ge7)
    nx5 = min(k6, y7)
    nx6 = min(nx4, nx5)
    nx7 = max(f2, nx6)
    nx8 = min(bt8, lr6)
    nx9 = max(dh7, nx8)

    # Combine branches by max and min.
    # Used in later blocks: ny9.
    ny0 = min(k5, nx9)
    ny1 = max(eb0, jv6)
    ny2 = max(ny0, ny1)
    ny3 = min(nx7, ny2)
    ny4 = min(nx3, ny3)
    ny5 = min(nu3, ny4)
    ny6 = min(nr5, ny5)
    ny7 = min(no0, ny6)
    ny8 = min(ng6, ny7)
    ny9 = max(ia9, ny8)

    # Combine branches by max and min.
    # Used in later blocks: nz6, nz7, nz8, nz9.
    nz0 = max(dp2, my1)
    nz1 = min(ny9, nz0)
    nz2 = min(mx4, nz1)
    nz3 = min(mt8, nz2)
    nz4 = min(mc1, nz3)
    nz5 = min(hp1, nz4)
    nz6 = max(b9, nz5)
    nz7 = min(n6, fe1)
    nz8 = max(ae2, io6)
    nz9 = min(kq5, nz8)

    # Combine branches by max and min.
    # Used in later blocks: oa2, oa4, oa5, oa9.
    oa0 = max(br9, nz9)
    oa1 = min(nz7, oa0)
    oa2 = min(mt1, oa1)
    oa3 = min(aa9, fj9)
    oa4 = max(aa7, oa3)
    oa5 = min(c7, n9)
    oa6 = max(t6, lh2)
    oa7 = max(ai4, lr7)
    oa8 = min(oa6, oa7)
    oa9 = max(jd9, oa8)

    # Combine branches by max and min.
    # Used in later blocks: ob1, ob3, ob4, ob5, ob7, ob8, ob9.
    ob0 = min(my6, oa9)
    ob1 = max(e4, ob0)
    ob2 = min(cz1, kh1)
    ob3 = max(bl0, ob2)
    ob4 = max(b8, ic1)
    ob5 = min(ai4, fb1)
    ob6 = min(ob4, ob5)
    ob7 = max(co9, ob6)
    ob8 = min(ab7, iq9)
    ob9 = min(b3, t6)

    # Combine branches by max and min.
    # Used in later blocks: oc7, oc8, oc9.
    oc0 = max(ob8, ob9)
    oc1 = min(mr9, oc0)
    oc2 = min(ob7, oc1)
    oc3 = min(ob3, oc2)
    oc4 = min(ob1, oc3)
    oc5 = max(e4, t6)
    oc6 = min(dw7, oc5)
    oc7 = max(oc4, oc6)
    oc8 = max(ef5, iq7)
    oc9 = min(h0, iw1)

    # Combine branches by max and min.
    # Used in later blocks: od1, od2, od5, od7, od8, od9.
    od0 = max(in5, oc9)
    od1 = min(cy7, od0)
    od2 = max(ec1, od1)
    od3 = max(e4, it9)
    od4 = min(i2, cy6)
    od5 = min(aa9, od4)
    od6 = max(n5, od5)
    od7 = min(ii8, od6)
    od8 = min(ch7, od7)
    od9 = min(od3, od8)

    # Combine branches by max and min.
    # Used in later blocks: oe2, oe6, oe7, oe8, oe9.
    oe0 = max(y3, od9)
    oe1 = max(n6, jm3)
    oe2 = min(oe0, oe1)
    oe3 = min(od2, oe2)
    oe4 = min(oc8, oe3)
    oe5 = min(oc7, oe4)
    oe6 = max(bw1, oe5)
    oe7 = max(cf3, cf8)
    oe8 = min(o9, cv3)
    oe9 = max(am4, oe8)

    # Combine branches by max and min.
    # Used in later blocks: of0, of2, of5, of6, of7, of9.
    of0 = min(oe7, oe9)
    of1 = max(h2, cb3)
    of2 = min(cp1, of1)
    of3 = min(e8, of2)
    of4 = min(of0, of3)
    of5 = max(fi0, of4)
    of6 = max(l5, at5)
    of7 = max(j6, of6)
    of8 = min(t6, fo2)
    of9 = max(of7, of8)

    # Combine branches by max and min.
    # Used in later blocks: og0, og2, og3, og4, og7, og8, og9.
    og0 = max(a7, t6)
    og1 = max(dx1, og0)
    og2 = min(m0, og1)
    og3 = max(j5, cr0)
    og4 = min(og2, og3)
    og5 = min(of9, og4)
    og6 = min(of5, og5)
    og7 = max(bm7, og6)
    og8 = min(fo2, oe8)
    og9 = min(m0, at5)

    # Combine branches by max and min.
    # Used in later blocks: oh1, oh5, oh6, oh9.
    oh0 = max(cf8, og9)
    oh1 = max(og8, oh0)
    oh2 = max(e4, oh1)
    oh3 = min(c7, oh2)
    oh4 = min(og7, oh3)
    oh5 = max(s4, oh4)
    oh6 = max(n2, at5)
    oh7 = min(o9, oh6)
    oh8 = max(ag8, oh7)
    oh9 = min(kq0, oh8)

    # Combine branches by max and min.
    # Used in later blocks: oi1, oi5, oi9.
    oi0 = max(f1, oh9)
    oi1 = min(u0, ac4)
    oi2 = min(dg1, oi1)
    oi3 = max(nj7, oi2)
    oi4 = min(t3, cz5)
    oi5 = max(hx6, oi4)
    oi6 = min(oi3, oi5)
    oi7 = max(c7, oi6)
    oi8 = min(oi0, oi7)
    oi9 = min(oh5, oi8)

    # Combine branches by max and min.
    # Used in later blocks: oj1, oj3, oj4, oj5, oj6, oj9.
    oj0 = max(b3, oi9)
    oj1 = min(lu9, mr9)
    oj2 = max(aa1, oj1)
    oj3 = min(oj0, oj2)
    oj4 = max(ad4, ib6)
    oj5 = min(ac4, oj4)
    oj6 = max(ac1, cx8)
    oj7 = min(ab1, oj6)
    oj8 = min(oj5, oj7)
    oj9 = max(af7, oj8)

    # Combine branches by max and min.
    # Used in later blocks: ok1, ok5, ok6, ok7, ok8, ok9.
    ok0 = min(bk8, oj9)
    ok1 = max(oj3, ok0)
    ok2 = min(ar0, kj3)
    ok3 = max(a0, at5)
    ok4 = max(ok2, ok3)
    ok5 = min(ed0, ok4)
    ok6 = min(au1, cr0)
    ok7 = max(nv8, ok6)
    ok8 = min(n0, cp0)
    ok9 = min(nu7, ok8)

    # Combine branches by max and min.
    # Used in later blocks: ol0, ol5, ol8, ol9.
    ol0 = max(g6, ar6)
    ol1 = min(l1, ol0)
    ol2 = max(ok9, ol1)
    ol3 = min(ok7, ol2)
    ol4 = max(ok5, ol3)
    ol5 = max(gl7, gt3)
    ol6 = min(ol4, ol5)
    ol7 = min(ok1, ol6)
    ol8 = min(oe6, ol7)
    ol9 = max(fj6, io8)

    # Combine branches by max and min.
    # Used in later blocks: om0, om3, om9.
    om0 = min(u9, ol9)
    om1 = max(ol8, om0)
    om2 = min(r0, om1)
    om3 = max(oa5, om2)
    om4 = min(oa4, om3)
    om5 = max(oa2, om4)
    om6 = min(bt0, nc9)
    om7 = max(c9, om6)
    om8 = min(om5, om7)
    om9 = max(g1, om8)

    # Combine branches by max and min.
    # Used in later blocks: on1, on2, on3, on4, on5, on6, on7, on8, on9.
    on0 = max(h4, ai4)
    on1 = max(aa9, cx2)
    on2 = min(on0, on1)
    on3 = min(ab6, on2)
    on4 = min(b6, dm4)
    on5 = min(on3, on4)
    on6 = max(au1, on5)
    on7 = min(je3, ke9)
    on8 = max(on6, on7)
    on9 = max(my1, on8)

    # Combine branches by max and min.
    # Used in later blocks: oo0, oo4, oo9.
    oo0 = min(d7, on9)
    oo1 = min(au2, eh3)
    oo2 = max(aw8, oo1)
    oo3 = min(bm1, oo2)
    oo4 = max(a7, oo3)
    oo5 = min(ai3, dp3)
    oo6 = min(gu1, oo5)
    oo7 = max(bb2, oo6)
    oo8 = min(a7, oo7)
    oo9 = max(nq5, oo8)

    # Linear forms: s3+s4+s6+s7+s10-s0-s5, s3+s4+s6+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: op0, op1, op3, op5, op6, op8, op9.
    op0 = min(f0, hw5)
    op1 = d0 + bb8
    op2 = max(h1, op1)
    op3 = min(op0, op2)
    op4 = max(cp6, op3)
    op5 = min(dg2, op4)
    op6 = c5 + bb8
    op7 = max(bc1, hw5)
    op8 = min(dg3, op7)
    op9 = min(mr2, op8)

    # Linear forms: s3+s4+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: oq2, oq3, oq7, oq8, oq9.
    oq0 = max(op6, op9)
    oq1 = min(g0, oq0)
    oq2 = max(op5, oq1)
    oq3 = s9 + aw8
    oq4 = min(h7, cp5)
    oq5 = min(fd0, oq4)
    oq6 = max(e7, oq5)
    oq7 = min(am2, oq6)
    oq8 = max(cp5, jn3)
    oq9 = max(lr6, oq8)

    # Combine branches by max and min.
    # Used in later blocks: or2, or3, or4, or5, or6, or8, or9.
    or0 = min(bp3, oq9)
    or1 = max(oq7, or0)
    or2 = max(cp5, eg4)
    or3 = min(bd4, or2)
    or4 = max(j0, or3)
    or5 = min(or1, or4)
    or6 = max(jw5, or5)
    or7 = max(p0, gu1)
    or8 = max(or6, or7)
    or9 = max(oq3, or8)

    # Combine branches by max and min.
    # Used in later blocks: ot0, ot9.
    ot0 = min(oq2, or9)
    ot1 = min(oo9, ot0)
    ot2 = max(am2, ot1)
    ot3 = max(f0, h6)
    ot4 = min(eo7, gw9)
    ot5 = max(ca0, ot4)
    ot6 = min(ot3, ot5)
    ot7 = min(ot2, ot6)
    ot8 = min(oo4, ot7)
    ot9 = max(oo0, ot8)

    # Combine branches by max and min.
    # Used in later blocks: ou4, ou5, ou6, ou7, ou9.
    ou0 = min(f1, my1)
    ou1 = max(hy6, ou0)
    ou2 = min(ot9, ou1)
    ou3 = min(df6, ok6)
    ou4 = max(ou2, ou3)
    ou5 = min(bj5, cb3)
    ou6 = max(ng8, ou5)
    ou7 = max(bd4, my1)
    ou8 = min(ff6, mr2)
    ou9 = max(g4, ou8)

    # Linear forms: s4+s6+s8+s9+s10-s0, s3+s6+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: ov0, ov1, ov2, ov5, ov6, ov7, ov9.
    ov0 = c8 + g8
    ov1 = a4 + ov0
    ov2 = min(f0, ov1)
    ov3 = min(mp3, ov2)
    ov4 = min(ou9, ov3)
    ov5 = max(aw8, ov4)
    ov6 = min(gr4, lv6)
    ov7 = max(gu1, ov6)
    ov8 = min(bn1, hw3)
    ov9 = max(bb2, ov8)

    # Linear forms: s3+s4+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: ow7, ow8, ow9.
    ow0 = min(ov7, ov9)
    ow1 = min(ov5, ow0)
    ow2 = max(ou7, ow1)
    ow3 = max(bb2, ed0)
    ow4 = min(ow2, ow3)
    ow5 = max(ad5, gu1)
    ow6 = min(am2, ow5)
    ow7 = max(ow4, ow6)
    ow8 = bf9 - g4
    ow9 = max(au1, ow8)

    # Linear forms: s3+s6+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: ox1, ox2, ox4, ox5, ox9.
    ox0 = min(ow7, ow9)
    ox1 = max(ou6, ox0)
    ox2 = co5 - g4
    ox3 = min(bj3, cr0)
    ox4 = max(am2, ox3)
    ox5 = min(f0, lv6)
    ox6 = max(cp1, hw5)
    ox7 = max(aa9, ow8)
    ox8 = min(ox6, ox7)
    ox9 = min(ox5, ox8)

    # Linear forms: s3+s6+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: oy0, oy2, oy6, oy9.
    oy0 = a4 + gt9
    oy1 = min(cp6, oy0)
    oy2 = max(bo0, oy1)
    oy3 = min(oy0, oy2)
    oy4 = min(ox9, oy3)
    oy5 = min(fg4, oy4)
    oy6 = max(ox4, oy5)
    oy7 = max(f8, cp1)
    oy8 = min(aj7, oy7)
    oy9 = max(cb3, oy8)

    # Linear forms: s3+s7+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: oz0, oz2, oz7, oz8, oz9.
    oz0 = max(aw8, cp6)
    oz1 = max(ov1, oz0)
    oz2 = s3 + y8
    oz3 = max(df6, oz2)
    oz4 = min(oz1, oz3)
    oz5 = min(oy9, oz4)
    oz6 = min(oy6, oz5)
    oz7 = max(ox2, oz6)
    oz8 = max(s10, m4)
    oz9 = min(s9, aj7)

    # Combine branches by max and min.
    # Used in later blocks: pa0, pa1, pa8, pa9.
    pa0 = max(oz8, oz9)
    pa1 = max(hn3, pa0)
    pa2 = min(dp2, pa1)
    pa3 = max(gk2, pa2)
    pa4 = min(oz7, pa3)
    pa5 = min(ox1, pa4)
    pa6 = min(ou4, pa5)
    pa7 = min(om9, pa6)
    pa8 = max(y3, pa7)
    pa9 = max(i3, ab6)

    # Combine branches by max and min.
    # Used in later blocks: pb1, pb4, pb5, pb6, pb7, pb8, pb9.
    pb0 = min(ab7, pa9)
    pb1 = max(f4, pb0)
    pb2 = max(cy5, ge8)
    pb3 = max(m0, ek3)
    pb4 = min(pb2, pb3)
    pb5 = max(ai4, co9)
    pb6 = max(br4, op1)
    pb7 = min(pb5, pb6)
    pb8 = max(r3, cn3)
    pb9 = min(d4, jt2)

    # Linear forms: s3+s6+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: pc4, pc5, pc6, pc9.
    pc0 = min(pb8, pb9)
    pc1 = max(of7, pc0)
    pc2 = max(cl4, lu3)
    pc3 = min(pc1, pc2)
    pc4 = max(lc3, pc3)
    pc5 = s3 + g8
    pc6 = min(k0, pc5)
    pc7 = min(nd8, pc6)
    pc8 = max(cl4, pc7)
    pc9 = min(bf4, pc8)

    # Combine branches by max and min.
    # Used in later blocks: pd2, pd3, pd7, pd8, pd9.
    pd0 = min(pc4, pc9)
    pd1 = max(bq9, pd0)
    pd2 = max(n8, ao5)
    pd3 = max(br2, on5)
    pd4 = min(nc9, pd3)
    pd5 = max(hg6, pd4)
    pd6 = min(pd2, pd5)
    pd7 = min(pd1, pd6)
    pd8 = max(au7, fr0)
    pd9 = max(b9, fr0)

    # Combine branches by max and min.
    # Used in later blocks: pe0, pe2, pe5, pe7, pe9.
    pe0 = min(aa7, pd9)
    pe1 = min(pd8, pe0)
    pe2 = max(pd7, pe1)
    pe3 = max(bb6, ii5)
    pe4 = min(y9, pe3)
    pe5 = max(lp8, pe4)
    pe6 = min(kc7, ne1)
    pe7 = max(bu4, pe6)
    pe8 = min(pe5, pe7)
    pe9 = max(br2, pe8)

    # Combine branches by max and min.
    # Used in later blocks: pf1, pf2, pf3, pf6, pf7, pf9.
    pf0 = max(bb7, bp9)
    pf1 = max(bd5, bn4)
    pf2 = min(pf0, pf1)
    pf3 = min(nh0, pf2)
    pf4 = max(w2, bn6)
    pf5 = min(cz5, pf4)
    pf6 = max(ai4, ao5)
    pf7 = max(pf5, pf6)
    pf8 = min(l6, pf7)
    pf9 = min(ia1, pf8)

    # Combine branches by max and min.
    # Used in later blocks: pg3, pg4, pg6, pg7, pg8, pg9.
    pg0 = max(by9, pf9)
    pg1 = min(pf3, pg0)
    pg2 = min(pe9, pg1)
    pg3 = max(br7, pg2)
    pg4 = min(j9, x3)
    pg5 = min(af4, pg4)
    pg6 = max(b9, pg5)
    pg7 = min(ai4, am2)
    pg8 = min(nh5, pg7)
    pg9 = min(pg6, pg8)

    # Combine branches by max and min.
    # Used in later blocks: ph2, ph3, ph6, ph7, ph9.
    ph0 = max(v5, pg9)
    ph1 = max(j0, ab5)
    ph2 = min(am2, ph1)
    ph3 = min(nd1, ph2)
    ph4 = min(ph0, ph3)
    ph5 = max(ck1, ph4)
    ph6 = min(fe6, ph5)
    ph7 = max(au7, pe0)
    ph8 = min(j9, v7)
    ph9 = max(pd9, ph8)

    # Combine branches by max and min.
    # Used in later blocks: pi2, pi3, pi6, pi9.
    pi0 = min(ph7, ph9)
    pi1 = min(nc3, pi0)
    pi2 = max(ph6, pi1)
    pi3 = min(hb4, jk4)
    pi4 = min(mz4, pi3)
    pi5 = max(cl3, pi4)
    pi6 = max(ao5, jr8)
    pi7 = min(nh4, pi6)
    pi8 = min(pi5, pi7)
    pi9 = min(ne5, pi8)

    # Combine branches by max and min.
    # Used in later blocks: pj3, pj7, pj8, pj9.
    pj0 = min(pi2, pi9)
    pj1 = min(pg3, pj0)
    pj2 = min(pe2, pj1)
    pj3 = max(e4, pj2)
    pj4 = max(be0, pi3)
    pj5 = max(pj3, pj4)
    pj6 = min(ac4, al1)
    pj7 = max(bz0, pj6)
    pj8 = min(pj5, pj7)
    pj9 = min(pb7, pj8)

    # Combine branches by max and min.
    # Used in later blocks: pk2, pk4, pk5, pk7, pk8, pk9.
    pk0 = max(pb4, pj9)
    pk1 = min(pb1, pk0)
    pk2 = max(bq9, pk1)
    pk3 = min(ka8, me1)
    pk4 = max(cz5, pk3)
    pk5 = min(c7, dg0)
    pk6 = min(co9, cy7)
    pk7 = max(cq7, pk6)
    pk8 = max(l6, be6)
    pk9 = max(br2, pk8)

    # Combine branches by max and min.
    # Used in later blocks: pl2, pl4, pl5, pl9.
    pl0 = min(pk7, pk9)
    pl1 = max(pk5, pl0)
    pl2 = max(t2, bt1)
    pl3 = max(pj7, pl2)
    pl4 = min(pl1, pl3)
    pl5 = max(fe9, lo7)
    pl6 = min(jd2, pl5)
    pl7 = max(pl4, pl6)
    pl8 = min(pk4, pl7)
    pl9 = min(pk2, pl8)

    # Combine branches by max and min.
    # Used in later blocks: pm0, pm3, pm4, pm5, pm7, pm8, pm9.
    pm0 = max(t6, pl9)
    pm1 = min(f0, hg4)
    pm2 = max(ab6, pm1)
    pm3 = min(bo7, cp0)
    pm4 = max(f9, pm3)
    pm5 = min(pm2, pm4)
    pm6 = min(cy5, pm5)
    pm7 = max(ai6, pm6)
    pm8 = max(m0, cz5)
    pm9 = min(u0, mg0)

    # Linear forms: s3+s7+s8+s9-s5, s1+s3+s6+s7+s9+s10-s0-s5, s1+s3+s6+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: pn0, pn1, pn3, pn5, pn6, pn7, pn9.
    pn0 = max(bf6, pm9)
    pn1 = max(pm8, pn0)
    pn2 = min(bf8, pn1)
    pn3 = a4 + aa1
    pn4 = min(ab6, pn3)
    pn5 = max(pn2, pn4)
    pn6 = a7 + d9
    pn7 = pn6 - b8
    pn8 = max(f4, pn7)
    pn9 = min(c7, pn8)

    # Combine branches by max and min.
    # Used in later blocks: po1, po2, po3, po5, po7, po9.
    po0 = max(u0, pn9)
    po1 = min(pn5, po0)
    po2 = min(ay6, ch7)
    po3 = min(bd2, po2)
    po4 = max(e2, ak7)
    po5 = max(po3, po4)
    po6 = max(s8, cf3)
    po7 = min(f0, po6)
    po8 = max(lb4, po7)
    po9 = min(at5, po8)

    # Combine branches by max and min.
    # Used in later blocks: pp1, pp5, pp6, pp9.
    pp0 = min(po5, po9)
    pp1 = max(ag7, pp0)
    pp2 = min(po1, pp1)
    pp3 = min(pl4, pp2)
    pp4 = min(pm7, pp3)
    pp5 = min(ab5, ad7)
    pp6 = min(ca5, kx1)
    pp7 = min(pp5, pp6)
    pp8 = max(bz6, pp7)
    pp9 = max(pp4, pp8)

    # Combine branches by max and min.
    # Used in later blocks: pq1, pq6, pq7, pq9.
    pq0 = min(pm0, pp9)
    pq1 = max(e4, pq0)
    pq2 = min(h0, bk0)
    pq3 = min(bv8, pq2)
    pq4 = min(a5, a7)
    pq5 = max(bf6, pq4)
    pq6 = max(pq3, pq5)
    pq7 = min(e8, f0)
    pq8 = max(cj0, pq7)
    pq9 = max(dm1, pq8)

    # Combine branches by max and min.
    # Used in later blocks: pr1, pr3, pr5, pr6, pr7, pr8, pr9.
    pr0 = min(he6, pq9)
    pr1 = min(pq6, pr0)
    pr2 = min(f6, al5)
    pr3 = max(p4, pr2)
    pr4 = min(v9, y8)
    pr5 = max(b3, pr4)
    pr6 = max(cm5, pr5)
    pr7 = min(h2, fa0)
    pr8 = max(i5, br4)
    pr9 = min(kp7, pr8)

    # Combine branches by max and min.
    # Used in later blocks: pt0, pt3, pt4, pt5, pt6, pt9.
    pt0 = min(cf0, pr9)
    pt1 = max(km4, pt0)
    pt2 = min(pr7, pt1)
    pt3 = max(pr6, pt2)
    pt4 = min(pr3, pt3)
    pt5 = max(am9, pt4)
    pt6 = min(t9, co8)
    pt7 = min(lh4, pt6)
    pt8 = min(pt5, pt7)
    pt9 = max(ab6, pt8)

    # Combine branches by max and min.
    # Used in later blocks: pu0, pu4, pu6, pu7, pu8, pu9.
    pu0 = min(cr0, pt9)
    pu1 = min(h0, hx0)
    pu2 = min(jb0, pu1)
    pu3 = min(kp9, pq6)
    pu4 = max(pu2, pu3)
    pu5 = min(pu0, pu4)
    pu6 = max(f0, pu5)
    pu7 = min(pr1, pu6)
    pu8 = max(ab6, pu7)
    pu9 = max(bz7, jp6)

    # Combine branches by max and min.
    # Used in later blocks: pv1, pv2, pv6, pv8, pv9.
    pv0 = max(ag7, pu9)
    pv1 = min(ee4, pv0)
    pv2 = max(dc0, pv1)
    pv3 = min(ag9, pv2)
    pv4 = min(pu8, pv3)
    pv5 = max(f6, fk6)
    pv6 = max(pv4, pv5)
    pv7 = min(m2, cq6)
    pv8 = max(ab6, pv7)
    pv9 = max(n6, af7)

    # Linear forms: s3+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: pw0, pw1, pw2, pw3, pw5, pw8, pw9.
    pw0 = a4 + bm1
    pw1 = max(cf2, pw0)
    pw2 = min(co7, pw1)
    pw3 = max(bn7, pw2)
    pw4 = max(bg0, pw3)
    pw5 = min(pv9, pw4)
    pw6 = min(pv8, pw5)
    pw7 = min(oi5, pw6)
    pw8 = max(t2, pw7)
    pw9 = max(g1, cy5)

    # Combine branches by max and min.
    # Used in later blocks: px0, px2, px3, px5, px7, px9.
    px0 = min(at5, hx3)
    px1 = max(ew0, px0)
    px2 = max(ag8, cz5)
    px3 = max(hx0, px2)
    px4 = min(eg9, fh3)
    px5 = max(cz5, px4)
    px6 = min(px3, px5)
    px7 = min(px1, px6)
    px8 = max(ab5, px7)
    px9 = min(pw9, px8)

    # Combine branches by max and min.
    # Used in later blocks: py4, py5, py7, py9.
    py0 = max(pn7, px9)
    py1 = min(pw8, py0)
    py2 = min(pv6, py1)
    py3 = min(pq1, py2)
    py4 = max(ai4, py3)
    py5 = max(n3, cj3)
    py6 = max(d4, ag8)
    py7 = max(jp8, py6)
    py8 = min(ai9, an9)
    py9 = min(py7, py8)

    # Linear forms: s1+s3+s6+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: pz7, pz8, pz9.
    pz0 = max(ab5, py9)
    pz1 = min(bw6, pz0)
    pz2 = min(py5, pz1)
    pz3 = max(am9, pz2)
    pz4 = min(py4, pz3)
    pz5 = min(pa8, pz4)
    pz6 = min(nz6, pz5)
    pz7 = max(b3, pz6)
    pz8 = bb6 + cx2
    pz9 = min(hf6, pz8)

    # Combine branches by max and min.
    # Used in later blocks: qa0, qa6, qa7, qa8, qa9.
    qa0 = max(i1, cu1)
    qa1 = min(h4, qa0)
    qa2 = max(e4, qa1)
    qa3 = min(el8, qa2)
    qa4 = min(df8, el2)
    qa5 = min(qa3, qa4)
    qa6 = max(e7, qa5)
    qa7 = max(ak7, dq6)
    qa8 = max(eo0, qa7)
    qa9 = min(ep3, gp3)

    # Combine branches by max and min.
    # Used in later blocks: qb0, qb1, qb2, qb8, qb9.
    qb0 = min(n0, ar0)
    qb1 = max(i5, qb0)
    qb2 = max(h1, du2)
    qb3 = min(qb1, qb2)
    qb4 = min(db0, qb3)
    qb5 = min(qa9, qb4)
    qb6 = max(i1, qb5)
    qb7 = min(qa8, qb6)
    qb8 = max(ca0, qb7)
    qb9 = max(a9, v4)

    # Combine branches by max and min.
    # Used in later blocks: qc0, qc3, qc8, qc9.
    qc0 = max(a9, cx3)
    qc1 = min(qb9, qc0)
    qc2 = max(ar0, qc1)
    qc3 = max(n0, v4)
    qc4 = max(m5, ai8)
    qc5 = min(qc3, qc4)
    qc6 = min(ln7, qc5)
    qc7 = min(qc2, qc6)
    qc8 = max(a9, qc7)
    qc9 = max(a9, cu0)

    # Combine branches by max and min.
    # Used in later blocks: qd8, qd9.
    qd0 = min(ed2, qc9)
    qd1 = max(h4, qd0)
    qd2 = min(dg0, qd1)
    qd3 = max(m5, qd2)
    qd4 = min(gn6, qd3)
    qd5 = min(qc8, qd4)
    qd6 = min(qb8, qd5)
    qd7 = min(qa6, qd6)
    qd8 = max(d7, qd7)
    qd9 = max(b9, bl2)

    # Combine branches by max and min.
    # Used in later blocks: qe1, qe4, qe5, qe6, qe9.
    qe0 = max(b8, dq6)
    qe1 = max(qd9, qe0)
    qe2 = max(ca0, qe1)
    qe3 = min(ln6, qe2)
    qe4 = max(bn7, qe3)
    qe5 = max(k9, r3)
    qe6 = max(gp3, qe5)
    qe7 = min(gz7, qe6)
    qe8 = min(qe4, qe7)
    qe9 = max(g5, qe8)

    # Combine branches by max and min.
    # Used in later blocks: qf1, qf2, qf3, qf4, qf5, qf9.
    qf0 = max(ak7, gp4)
    qf1 = min(kq0, qf0)
    qf2 = max(ai8, cz1)
    qf3 = max(an0, gy8)
    qf4 = min(qf2, qf3)
    qf5 = min(la5, qb1)
    qf6 = max(b8, qf5)
    qf7 = min(cp0, qf6)
    qf8 = min(qf4, qf7)
    qf9 = max(h4, qf8)

    # Linear forms: s2+s3+s4+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: qg1, qg2, qg3, qg8, qg9.
    qg0 = s2 + aw8
    qg1 = min(h4, qg0)
    qg2 = min(qa7, qg1)
    qg3 = max(du2, qg2)
    qg4 = max(av2, qg3)
    qg5 = min(qf9, qg4)
    qg6 = min(qf1, qg5)
    qg7 = min(qe9, qg6)
    qg8 = max(au1, qg7)
    qg9 = min(nl8, qc3)

    # Combine branches by max and min.
    # Used in later blocks: qh1, qh5, qh8, qh9.
    qh0 = max(aa9, du2)
    qh1 = min(qg9, qh0)
    qh2 = max(g6, qh1)
    qh3 = min(do2, qh2)
    qh4 = min(cb6, qh1)
    qh5 = max(qh3, qh4)
    qh6 = min(mz5, pw0)
    qh7 = max(m0, qh6)
    qh8 = min(ak3, qh7)
    qh9 = max(ka6, qh8)

    # Combine branches by max and min.
    # Used in later blocks: qi8, qi9.
    qi0 = max(f8, ak7)
    qi1 = max(bo8, qi0)
    qi2 = min(dl0, on1)
    qi3 = max(ao0, qi2)
    qi4 = min(qi1, qi3)
    qi5 = min(qh9, qi4)
    qi6 = min(qh5, qi5)
    qi7 = min(qg8, qi6)
    qi8 = max(gk2, qi7)
    qi9 = max(ed0, kt8)

    # Combine branches by max and min.
    # Used in later blocks: qj3, qj4, qj6, qj8, qj9.
    qj0 = max(i1, cn6)
    qj1 = min(qi9, qj0)
    qj2 = min(qi8, qj1)
    qj3 = max(k9, qj2)
    qj4 = min(i3, al2)
    qj5 = min(jb1, qj4)
    qj6 = max(g6, qj5)
    qj7 = max(f0, g6)
    qj8 = max(g9, qj7)
    qj9 = max(kx1, qj8)

    # Combine branches by max and min.
    # Used in later blocks: qk2, qk4, qk6, qk7, qk9.
    qk0 = min(qj6, qj9)
    qk1 = min(g7, qk0)
    qk2 = max(h2, qk1)
    qk3 = max(le9, nm0)
    qk4 = min(d9, qk3)
    qk5 = max(ak7, qk4)
    qk6 = min(l1, qk5)
    qk7 = max(an0, cz6)
    qk8 = min(ee6, ge8)
    qk9 = max(ai9, qk8)

    # Combine branches by max and min.
    # Used in later blocks: ql0, ql2, ql3, ql4, ql7, ql8, ql9.
    ql0 = min(qk7, qk9)
    ql1 = max(qb2, ql0)
    ql2 = max(j5, n0)
    ql3 = min(ql1, ql2)
    ql4 = min(ai8, ix6)
    ql5 = min(gp3, ql4)
    ql6 = min(ql3, ql5)
    ql7 = max(qk6, ql6)
    ql8 = max(k9, v6)
    ql9 = max(aa9, kl2)

    # Combine branches by max and min.
    # Used in later blocks: qm1, qm5, qm9.
    qm0 = min(an0, ql9)
    qm1 = max(ql8, qm0)
    qm2 = min(hn1, qa0)
    qm3 = max(au1, qm2)
    qm4 = min(gm2, qm3)
    qm5 = min(e6, cv3)
    qm6 = min(kk8, ql2)
    qm7 = max(ay6, qm6)
    qm8 = min(qm5, qm7)
    qm9 = max(qm4, qm8)

    # Combine branches by max and min.
    # Used in later blocks: qn1, qn2, qn3, qn9.
    qn0 = min(qm1, qm9)
    qn1 = max(g5, qn0)
    qn2 = min(cj9, ct3)
    qn3 = min(hp2, kx1)
    qn4 = max(b0, cx2)
    qn5 = min(qn3, qn4)
    qn6 = min(qn2, qn5)
    qn7 = max(a9, h4)
    qn8 = max(qn6, qn7)
    qn9 = min(dr3, qn8)

    # Linear forms: s3+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: qo3, qo4, qo6, qo9.
    qo0 = min(qn1, qn9)
    qo1 = min(ql7, qo0)
    qo2 = min(qk2, qo1)
    qo3 = max(e4, qo2)
    qo4 = max(h7, hf2)
    qo5 = max(da9, jb1)
    qo6 = min(qo4, qo5)
    qo7 = m1 - n1
    qo8 = max(ec1, qo7)
    qo9 = min(n6, qo8)

    # Combine branches by max and min.
    # Used in later blocks: qp2, qp3, qp8, qp9.
    qp0 = min(cx5, qo9)
    qp1 = min(qo6, qp0)
    qp2 = max(h2, qp1)
    qp3 = max(j5, cx3)
    qp4 = max(k9, v4)
    qp5 = min(qp3, qp4)
    qp6 = min(k9, im9)
    qp7 = max(cf2, qp6)
    qp8 = max(qp5, qp7)
    qp9 = max(k9, pp5)

    # Combine branches by max and min.
    # Used in later blocks: qq2, qq3, qq6, qq7, qq8, qq9.
    qq0 = min(ad7, jy7)
    qq1 = max(h2, qq0)
    qq2 = min(qp9, qq1)
    qq3 = max(j5, qq2)
    qq4 = min(qp8, qq3)
    qq5 = min(qp2, qq4)
    qq6 = max(s3, qq5)
    qq7 = max(w2, du2)
    qq8 = min(e7, qq7)
    qq9 = max(mc4, qq8)

    # Combine branches by max and min.
    # Used in later blocks: qr3, qr6, qr8, qr9.
    qr0 = min(qq6, qq9)
    qr1 = min(qo3, qr0)
    qr2 = min(qj3, qr1)
    qr3 = max(cf2, qr2)
    qr4 = min(bq5, cf8)
    qr5 = min(d7, qr4)
    qr6 = max(k5, qr5)
    qr7 = min(cn4, cq1)
    qr8 = max(x5, qr7)
    qr9 = max(s3, qr8)

    # Combine branches by max and min.
    # Used in later blocks: qt0, qt1, qt4, qt6, qt7, qt8, qt9.
    qt0 = min(gm6, qr9)
    qt1 = max(da5, qt0)
    qt2 = max(f0, n7)
    qt3 = min(hg5, qt2)
    qt4 = min(qt1, qt3)
    qt5 = min(qr6, qt4)
    qt6 = max(i1, qt5)
    qt7 = max(ai4, hg8)
    qt8 = min(cn4, qt7)
    qt9 = min(k6, jv0)

    # Combine branches by max and min.
    # Used in later blocks: qu0, qu8, qu9.
    qu0 = max(qt8, qt9)
    qu1 = min(cx5, qu0)
    qu2 = max(ix9, qu1)
    qu3 = max(d7, f1)
    qu4 = max(v4, qu3)
    qu5 = min(qc9, qu4)
    qu6 = min(qu2, qu5)
    qu7 = min(qt6, qu6)
    qu8 = max(f6, qu7)
    qu9 = max(s3, qp2)

    # Combine branches by max and min.
    # Used in later blocks: qv5, qv6, qv8, qv9.
    qv0 = min(bq5, er9)
    qv1 = min(gz0, qv0)
    qv2 = min(jb1, qv1)
    qv3 = max(h6, qv2)
    qv4 = min(qu9, qv3)
    qv5 = max(au1, qv4)
    qv6 = max(c8, po7)
    qv7 = min(p0, qv6)
    qv8 = max(hb3, qv7)
    qv9 = max(ar6, bc9)

    # Combine branches by max and min.
    # Used in later blocks: qw0, qw1, qw5, qw6, qw8, qw9.
    qw0 = min(c8, fd3)
    qw1 = max(qv9, qw0)
    qw2 = max(kh9, qw1)
    qw3 = min(cc8, qw2)
    qw4 = max(e6, qw3)
    qw5 = min(i3, j5)
    qw6 = min(qw4, qw5)
    qw7 = min(qv8, qw6)
    qw8 = max(gm2, qw7)
    qw9 = min(hr7, qw8)

    # Combine branches by max and min.
    # Used in later blocks: qx7, qx8, qx9.
    qx0 = max(n7, qw9)
    qx1 = max(e1, kn9)
    qx2 = min(h9, qx1)
    qx3 = min(v4, er3)
    qx4 = max(qx2, qx3)
    qx5 = min(in0, qx4)
    qx6 = min(qx0, qx5)
    qx7 = max(g5, qx6)
    qx8 = max(k9, iz1)
    qx9 = min(f6, au1)

    # Linear forms: s1+s4+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: qy4, qy5, qy6, qy9.
    qy0 = min(bz8, qx9)
    qy1 = min(io0, qy0)
    qy2 = max(bn7, qy1)
    qy3 = min(ko3, qy2)
    qy4 = max(c0, qy3)
    qy5 = max(f6, jb9)
    qy6 = ad3 - g4
    qy7 = min(ee4, qy6)
    qy8 = max(hx3, qy7)
    qy9 = min(qy5, qy8)

    # Combine branches by max and min.
    # Used in later blocks: qz3, qz9.
    qz0 = min(ie1, qy9)
    qz1 = min(qy4, qz0)
    qz2 = max(ko9, qz1)
    qz3 = min(m0, dl1)
    qz4 = min(df8, qz3)
    qz5 = min(qz2, qz4)
    qz6 = min(qx8, qz5)
    qz7 = min(qx7, qz6)
    qz8 = min(qv5, qz7)
    qz9 = max(bq9, qz8)

    # Combine branches by max and min.
    # Used in later blocks: ra2, ra3, ra7, ra8, ra9.
    ra0 = max(e7, hy7)
    ra1 = min(qa0, ra0)
    ra2 = max(e1, ra1)
    ra3 = max(ju9, ko1)
    ra4 = min(im9, ra3)
    ra5 = max(cn4, ra4)
    ra6 = min(ra2, ra5)
    ra7 = max(bq1, ra6)
    ra8 = max(b8, g9)
    ra9 = max(cy5, lx7)

    # Combine branches by max and min.
    # Used in later blocks: rb1, rb5, rb9.
    rb0 = max(c9, kw2)
    rb1 = min(ra9, rb0)
    rb2 = min(ra8, rb1)
    rb3 = min(qk4, rb2)
    rb4 = max(cy5, rb3)
    rb5 = max(ah1, bq5)
    rb6 = min(rb4, rb5)
    rb7 = min(ra7, rb6)
    rb8 = min(qz9, rb7)
    rb9 = min(qu8, rb8)

    # Combine branches by max and min.
    # Used in later blocks: rc0, rc1, rc2, rc3, rc4, rc9.
    rc0 = max(bb6, rb9)
    rc1 = max(hn2, me2)
    rc2 = min(cx6, rc1)
    rc3 = max(au1, rc2)
    rc4 = min(qv5, rc3)
    rc5 = max(s4, ac1)
    rc6 = max(bb0, cx0)
    rc7 = min(rc5, rc6)
    rc8 = min(kf0, rc7)
    rc9 = max(e7, rc8)

    # Combine branches by max and min.
    # Used in later blocks: rd0, rd2, rd3, rd4, rd9.
    rd0 = min(dq7, rc9)
    rd1 = max(bf8, rd0)
    rd2 = max(m5, an0)
    rd3 = min(cb6, rd2)
    rd4 = max(n0, bq5)
    rd5 = min(da5, iy0)
    rd6 = min(rd4, rd5)
    rd7 = min(rd3, rd6)
    rd8 = min(rd1, rd7)
    rd9 = max(bn7, rd8)

    # Combine branches by max and min.
    # Used in later blocks: re0, re4, re5, re6, re8, re9.
    re0 = max(cx0, qc3)
    re1 = max(q7, an0)
    re2 = min(re0, re1)
    re3 = min(rd9, re2)
    re4 = max(k9, re3)
    re5 = max(n0, ar6)
    re6 = max(a3, re5)
    re7 = min(ig0, re6)
    re8 = max(g6, cy5)
    re9 = max(re7, re8)

    # Combine branches by max and min.
    # Used in later blocks: rf2, rf5, rf8, rf9.
    rf0 = min(re4, re9)
    rf1 = min(rc4, rf0)
    rf2 = max(ed0, rf1)
    rf3 = min(an0, qp3)
    rf4 = max(k9, rf3)
    rf5 = max(ai8, jp2)
    rf6 = max(h4, rf5)
    rf7 = min(rf4, rf6)
    rf8 = max(du3, rf7)
    rf9 = min(cv3, dl1)

    # Combine branches by max and min.
    # Used in later blocks: rg2, rg8, rg9.
    rg0 = min(nm3, rf9)
    rg1 = max(cy5, rg0)
    rg2 = max(k5, bq9)
    rg3 = max(do2, ed9)
    rg4 = min(qe4, rg3)
    rg5 = max(rg2, rg4)
    rg6 = min(rg1, rg5)
    rg7 = min(rf8, rg6)
    rg8 = max(a0, rg7)
    rg9 = max(aa1, nm0)

    # Combine branches by max and min.
    # Used in later blocks: rh0, rh1, rh3, rh4, rh6, rh7, rh9.
    rh0 = max(e8, at5)
    rh1 = max(dm1, jj9)
    rh2 = min(u7, rh1)
    rh3 = max(rh0, rh2)
    rh4 = min(lj6, rh3)
    rh5 = min(qw6, rh4)
    rh6 = max(nt2, rh5)
    rh7 = min(i3, ay6)
    rh8 = max(c8, n7)
    rh9 = min(rh7, rh8)

    # Combine branches by max and min.
    # Used in later blocks: ri9.
    ri0 = min(km6, rh9)
    ri1 = max(h2, ri0)
    ri2 = max(a5, qw8)
    ri3 = min(ri1, ri2)
    ri4 = min(rh6, ri3)
    ri5 = max(bm7, dh4)
    ri6 = max(ri4, ri5)
    ri7 = min(rg9, ri6)
    ri8 = min(rg8, ri7)
    ri9 = min(rf2, ri8)

    # Combine branches by max and min.
    # Used in later blocks: rj4, rj5, rj9.
    rj0 = min(rc0, ri9)
    rj1 = min(qr3, rj0)
    rj2 = min(ef4, rj1)
    rj3 = min(qd8, rj2)
    rj4 = max(ah0, rj3)
    rj5 = max(hh1, kp9)
    rj6 = min(n0, jb1)
    rj7 = max(kp6, rj6)
    rj8 = min(eh5, rj7)
    rj9 = min(rj5, rj8)

    # Combine branches by max and min.
    # Used in later blocks: rk1, rk6, rk9.
    rk0 = max(fn4, qo4)
    rk1 = min(k9, rk0)
    rk2 = min(n0, kx2)
    rk3 = min(ql4, rk2)
    rk4 = min(kl3, rk3)
    rk5 = max(rk1, rk4)
    rk6 = max(g3, ol0)
    rk7 = min(qj6, rk6)
    rk8 = min(rk5, rk7)
    rk9 = min(rj9, rk8)

    # Combine branches by max and min.
    # Used in later blocks: rl1, rl2, rl7, rl9.
    rl0 = max(e4, g5)
    rl1 = max(rk9, rl0)
    rl2 = max(y3, lv5)
    rl3 = min(v6, ck3)
    rl4 = max(fr0, rl3)
    rl5 = min(r7, ph7)
    rl6 = min(rl4, rl5)
    rl7 = min(ef9, rl6)
    rl8 = max(ao5, bp9)
    rl9 = min(m0, rl8)

    # Combine branches by max and min.
    # Used in later blocks: rm2, rm3, rm5, rm9.
    rm0 = min(hg7, rl9)
    rm1 = max(s4, rm0)
    rm2 = max(rl7, rm1)
    rm3 = max(al5, gn3)
    rm4 = max(aj0, al5)
    rm5 = max(hh5, rm4)
    rm6 = max(e3, rm5)
    rm7 = min(rm3, rm6)
    rm8 = min(n7, rm7)
    rm9 = max(g2, rm8)

    # Combine branches by max and min.
    # Used in later blocks: rn6, rn7, rn8, rn9.
    rn0 = max(ao5, fr4)
    rn1 = min(r5, rn0)
    rn2 = max(fr0, rn1)
    rn3 = min(t9, rn2)
    rn4 = min(rm9, rn3)
    rn5 = max(c7, rn4)
    rn6 = min(d4, rn5)
    rn7 = max(aj3, ib8)
    rn8 = max(k5, gp2)
    rn9 = min(rn7, rn8)

    # Combine branches by max and min.
    # Used in later blocks: ro5, ro9.
    ro0 = max(i1, rn9)
    ro1 = min(an9, dp3)
    ro2 = min(ro0, ro1)
    ro3 = max(e7, ro2)
    ro4 = min(m0, ro3)
    ro5 = max(rn6, ro4)
    ro6 = min(cw5, ma2)
    ro7 = max(hh1, ro6)
    ro8 = min(hh0, ro7)
    ro9 = max(g5, ro8)

    # Combine branches by max and min.
    # Used in later blocks: rp3, rp7, rp9.
    rp0 = min(ro5, ro9)
    rp1 = min(rm2, rp0)
    rp2 = min(rl2, rp1)
    rp3 = max(e4, rp2)
    rp4 = min(m5, pf6)
    rp5 = min(oi1, rp4)
    rp6 = max(nj7, rp5)
    rp7 = max(al5, mj4)
    rp8 = min(rp6, rp7)
    rp9 = max(c7, rp8)

    # Combine branches by max and min.
    # Used in later blocks: rq4, rq5, rq8, rq9.
    rq0 = min(i2, kw7)
    rq1 = min(ik2, rq0)
    rq2 = min(ic7, rq1)
    rq3 = max(aa7, rq2)
    rq4 = max(ak4, br4)
    rq5 = min(rc2, rq4)
    rq6 = min(jg5, rq5)
    rq7 = min(rq3, rq6)
    rq8 = max(s4, rq7)
    rq9 = min(p8, li4)

    # Combine branches by max and min.
    # Used in later blocks: rr0, rr1, rr4, rr7, rr9.
    rr0 = max(af7, rq9)
    rr1 = max(do4, nj4)
    rr2 = min(ii5, rr1)
    rr3 = max(aa7, rr2)
    rr4 = max(ag3, ic6)
    rr5 = min(ez0, rr4)
    rr6 = min(rr3, rr5)
    rr7 = max(b3, rr6)
    rr8 = min(i2, p6)
    rr9 = max(af3, rr8)

    # Combine branches by max and min.
    # Used in later blocks: rt4, rt5, rt9.
    rt0 = max(q2, cv3)
    rt1 = min(rr9, rt0)
    rt2 = min(rr7, rt1)
    rt3 = min(rr0, rt2)
    rt4 = max(m0, rt3)
    rt5 = min(t4, io9)
    rt6 = max(w5, rt5)
    rt7 = min(ih0, rt6)
    rt8 = min(ig2, rt7)
    rt9 = max(lv3, rt8)

    # Combine branches by max and min.
    # Used in later blocks: ru0, ru9.
    ru0 = min(aj6, fx2)
    ru1 = min(rt9, ru0)
    ru2 = min(rt4, ru1)
    ru3 = max(y3, ru2)
    ru4 = min(rq8, ru3)
    ru5 = min(rp9, ru4)
    ru6 = min(rp3, ru5)
    ru7 = max(g1, t6)
    ru8 = max(ru6, ru7)
    ru9 = min(ol8, ru8)

    # Combine branches by max and min.
    # Used in later blocks: rv1, rv2, rv3, rv4, rv5, rv7, rv9.
    rv0 = min(rl1, ru9)
    rv1 = max(ia9, rv0)
    rv2 = max(h7, n0)
    rv3 = min(ge8, rv2)
    rv4 = max(b8, rv3)
    rv5 = min(hq5, rv4)
    rv6 = min(e2, ax8)
    rv7 = max(rv5, rv6)
    rv8 = max(b2, d3)
    rv9 = min(rv7, rv8)

    # Combine branches by max and min.
    # Used in later blocks: rw5, rw7, rw8, rw9.
    rw0 = max(bf6, rv9)
    rw1 = min(mi8, rw0)
    rw2 = max(qw1, rw1)
    rw3 = min(rv1, rw2)
    rw4 = min(rj4, rw3)
    rw5 = max(e3, rw4)
    rw6 = min(el8, mg3)
    rw7 = max(cz5, rw6)
    rw8 = max(ai9, cy5)
    rw9 = max(cz3, gb5)

    # Combine branches by max and min.
    # Used in later blocks: rx0, rx3, rx4, rx6, rx7, rx8, rx9.
    rx0 = max(e6, ai4)
    rx1 = min(qt1, rx0)
    rx2 = min(rw9, rx1)
    rx3 = max(rw8, rx2)
    rx4 = min(bl9, co8)
    rx5 = max(pa9, rx4)
    rx6 = min(df8, rx5)
    rx7 = min(a9, cp6)
    rx8 = min(ic0, rx7)
    rx9 = max(gf9, rx8)

    # Combine branches by max and min.
    # Used in later blocks: ry0, ry6, ry8, ry9.
    ry0 = min(ab1, rx9)
    ry1 = max(fm6, ry0)
    ry2 = min(ec1, pb5)
    ry3 = min(h1, ry2)
    ry4 = min(ry1, ry3)
    ry5 = max(gn6, ry4)
    ry6 = min(rx6, ry5)
    ry7 = max(ai3, ak4)
    ry8 = min(au1, ry7)
    ry9 = min(ad8, ak4)

    # Combine branches by max and min.
    # Used in later blocks: rz0, rz2, rz6, rz7, rz8, rz9.
    rz0 = max(ai2, ry9)
    rz1 = max(cx5, rc1)
    rz2 = min(rz0, rz1)
    rz3 = max(au7, fn4)
    rz4 = min(rz2, rz3)
    rz5 = min(ju6, rz4)
    rz6 = max(ry8, rz5)
    rz7 = min(bo3, rh7)
    rz8 = min(bc7, bl9)
    rz9 = min(s3, m0)

    # Combine branches by max and min.
    # Used in later blocks: ta0, ta1, ta7, ta8, ta9.
    ta0 = max(rz8, rz9)
    ta1 = max(m0, ta0)
    ta2 = min(cw6, ta1)
    ta3 = max(rz7, ta2)
    ta4 = max(d8, ao5)
    ta5 = min(ta3, ta4)
    ta6 = min(rz6, ta5)
    ta7 = max(s4, ta6)
    ta8 = max(ee4, iq3)
    ta9 = max(ai3, dm1)

    # Combine branches by max and min.
    # Used in later blocks: tb1, tb8, tb9.
    tb0 = min(v6, ta9)
    tb1 = max(cn4, tb0)
    tb2 = max(cf0, tb1)
    tb3 = min(ta8, tb2)
    tb4 = min(dc8, tb3)
    tb5 = min(ta7, tb4)
    tb6 = min(ry6, tb5)
    tb7 = min(rx3, tb6)
    tb8 = max(t6, tb7)
    tb9 = max(cx0, eh0)

    # Combine branches by max and min.
    # Used in later blocks: tc1, tc4, tc5, tc6, tc7, tc8, tc9.
    tc0 = max(h6, fq0)
    tc1 = max(ab6, kd9)
    tc2 = min(tc0, tc1)
    tc3 = min(tb9, tc2)
    tc4 = max(ag7, tc3)
    tc5 = max(al7, mi3)
    tc6 = max(a3, tc5)
    tc7 = min(db1, de2)
    tc8 = max(g9, tc7)
    tc9 = max(my1, tc8)

    # Combine branches by max and min.
    # Used in later blocks: td2, td9.
    td0 = min(tc6, tc9)
    td1 = max(cp6, fh1)
    td2 = max(td0, td1)
    td3 = min(b3, an3)
    td4 = max(ai9, td3)
    td5 = min(gk2, td4)
    td6 = max(au1, td5)
    td7 = min(hk8, td6)
    td8 = max(ai4, td7)
    td9 = min(ta1, td8)

    # Linear forms: s1+s6+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: te0, te2, te3, te6, te8, te9.
    te0 = min(n7, bo1)
    te1 = max(y3, te0)
    te2 = max(td9, te1)
    te3 = s9 + a3
    te4 = max(aj0, te3)
    te5 = max(c9, du2)
    te6 = min(ai4, te5)
    te7 = min(te4, te6)
    te8 = max(ag9, te7)
    te9 = min(u0, ja4)

    # Combine branches by max and min.
    # Used in later blocks: tf6, tf9.
    tf0 = max(pm8, te9)
    tf1 = min(te8, tf0)
    tf2 = min(te2, tf1)
    tf3 = min(td2, tf2)
    tf4 = min(tc4, tf3)
    tf5 = min(tb8, tf4)
    tf6 = max(b3, tf5)
    tf7 = min(e6, bo5)
    tf8 = max(ao0, tf7)
    tf9 = min(qf1, tf8)

    # Combine branches by max and min.
    # Used in later blocks: tg0, tg9.
    tg0 = min(ao4, hb3)
    tg1 = max(bo7, tg0)
    tg2 = min(bo6, tg1)
    tg3 = max(fh9, nt3)
    tg4 = max(tg2, tg3)
    tg5 = min(ek5, fg2)
    tg6 = min(pm3, tg5)
    tg7 = max(dr6, tg6)
    tg8 = min(tg4, tg7)
    tg9 = min(tf9, tg8)

    # Combine branches by max and min.
    # Used in later blocks: th0, th2, th3, th6, th7, th8, th9.
    th0 = max(g5, tg9)
    th1 = max(bm7, he6)
    th2 = min(m0, th1)
    th3 = min(fz6, hi8)
    th4 = max(a1, r2)
    th5 = min(fc1, th4)
    th6 = min(th3, th5)
    th7 = max(th2, th6)
    th8 = max(ab6, cc7)
    th9 = max(fb2, kp9)

    # Combine branches by max and min.
    # Used in later blocks: ti1, ti3, ti4, ti5, ti6, ti7, ti8, ti9.
    ti0 = min(th8, th9)
    ti1 = min(th7, ti0)
    ti2 = max(fb2, rn8)
    ti3 = min(cw5, ti2)
    ti4 = max(ti1, ti3)
    ti5 = max(s10, dp3)
    ti6 = max(f8, aa9)
    ti7 = min(pm4, ti6)
    ti8 = min(ti5, ti7)
    ti9 = max(dp6, du2)

    # Combine branches by max and min.
    # Used in later blocks: tj7, tj9.
    tj0 = max(ti8, ti9)
    tj1 = min(pm4, tj0)
    tj2 = min(gp9, tj1)
    tj3 = min(ti4, tj2)
    tj4 = max(t6, tj3)
    tj5 = min(th0, tj4)
    tj6 = min(my5, tj5)
    tj7 = max(gk2, tj6)
    tj8 = max(i1, lp6)
    tj9 = min(rx7, tj8)

    # Combine branches by max and min.
    # Used in later blocks: tk0, tk1, tk2, tk5, tk6, tk8, tk9.
    tk0 = min(s9, b6)
    tk1 = max(eo0, tk0)
    tk2 = min(ec2, tk1)
    tk3 = min(kc4, tk2)
    tk4 = max(tj9, tk3)
    tk5 = min(ry6, tk4)
    tk6 = min(en5, qb0)
    tk7 = min(b0, cp1)
    tk8 = min(tk6, tk7)
    tk9 = min(y3, kc2)

    # Combine branches by max and min.
    # Used in later blocks: tl3, tl5, tl7, tl9.
    tl0 = max(m5, tk9)
    tl1 = min(go5, tl0)
    tl2 = min(tk8, tl1)
    tl3 = max(tk5, tl2)
    tl4 = min(ff3, qt1)
    tl5 = max(ak7, tl4)
    tl6 = max(h4, ag7)
    tl7 = max(w3, tl6)
    tl8 = min(do8, gp3)
    tl9 = max(y3, tl8)

    # Combine branches by max and min.
    # Used in later blocks: tm3, tm8, tm9.
    tm0 = min(tl7, tl9)
    tm1 = min(tl5, tm0)
    tm2 = max(ca0, tm1)
    tm3 = min(bm1, co8)
    tm4 = max(pa9, tm3)
    tm5 = min(ka1, tm4)
    tm6 = min(tm2, tm5)
    tm7 = min(tl3, tm6)
    tm8 = max(d7, tm7)
    tm9 = min(au1, oe9)

    # Combine branches by max and min.
    # Used in later blocks: tn0, tn2, tn7, tn8, tn9.
    tn0 = max(kd9, tm9)
    tn1 = max(i3, kq1)
    tn2 = min(oj6, tn1)
    tn3 = max(ap2, tn2)
    tn4 = min(am5, tn3)
    tn5 = min(gj4, tn4)
    tn6 = min(tn0, tn5)
    tn7 = max(cf8, tn6)
    tn8 = min(do4, rz2)
    tn9 = max(e4, ai2)

    # Combine branches by max and min.
    # Used in later blocks: to0, to6, to7, to8, to9.
    to0 = max(ei7, tn9)
    to1 = min(jj6, to0)
    to2 = min(ml9, to1)
    to3 = min(tn8, to2)
    to4 = max(d7, to3)
    to5 = min(tn7, to4)
    to6 = max(s4, to5)
    to7 = max(b8, el2)
    to8 = max(e4, an0)
    to9 = min(qf3, to8)

    # Combine branches by max and min.
    # Used in later blocks: tp9.
    tp0 = max(cu0, to9)
    tp1 = min(gp5, tp0)
    tp2 = min(ti7, tp1)
    tp3 = max(my1, tp2)
    tp4 = min(to7, tp3)
    tp5 = min(to6, tp4)
    tp6 = min(tm8, tp5)
    tp7 = min(tj7, tp6)
    tp8 = min(tf6, tp7)
    tp9 = min(rw7, tp8)

    # Combine branches by max and min.
    # Used in later blocks: tq1, tq3, tq4, tq5, tq6, tq8, tq9.
    tq0 = max(ia9, tp9)
    tq1 = max(bp0, ru0)
    tq2 = min(tq0, tq1)
    tq3 = max(e3, tq2)
    tq4 = max(a6, cz5)
    tq5 = max(jq9, kq8)
    tq6 = min(cd4, mi1)
    tq7 = max(f1, la6)
    tq8 = min(tq6, tq7)
    tq9 = min(kv2, tq8)

    # Combine branches by max and min.
    # Used in later blocks: tr4, tr8, tr9.
    tr0 = min(du1, tq9)
    tr1 = max(n2, fk7)
    tr2 = min(ai8, tr1)
    tr3 = max(h2, tr2)
    tr4 = min(g9, ap1)
    tr5 = max(aw1, tr4)
    tr6 = min(tr3, tr5)
    tr7 = min(tr0, tr6)
    tr8 = max(b3, tr7)
    tr9 = min(eh1, qj8)

    # Combine branches by max and min.
    # Used in later blocks: tt2, tt5, tt6, tt7, tt9.
    tt0 = max(du2, tr9)
    tt1 = min(tr8, tt0)
    tt2 = max(at5, tt1)
    tt3 = max(c9, kz4)
    tt4 = min(gx6, tt3)
    tt5 = min(ax5, tt4)
    tt6 = max(p0, gm2)
    tt7 = max(n0, tt6)
    tt8 = max(g9, tt7)
    tt9 = min(tt5, tt8)

    # Combine branches by max and min.
    # Used in later blocks: tu3, tu6, tu7, tu9.
    tu0 = max(a7, h4)
    tu1 = max(tt9, tu0)
    tu2 = min(tt2, tu1)
    tu3 = max(fc9, tu2)
    tu4 = max(ai8, bf6)
    tu5 = max(jj9, tu4)
    tu6 = max(lx2, tu5)
    tu7 = max(f1, tu6)
    tu8 = min(p0, do5)
    tu9 = max(h4, tu8)

    # Combine branches by max and min.
    # Used in later blocks: tv2, tv7, tv9.
    tv0 = min(tu7, tu9)
    tv1 = max(df6, tv0)
    tv2 = min(tu3, tv1)
    tv3 = max(tq5, tv2)
    tv4 = min(k1, tv3)
    tv5 = max(am9, tv4)
    tv6 = min(go3, tv5)
    tv7 = max(t3, tv6)
    tv8 = min(d4, k1)
    tv9 = max(k5, tv8)

    # Combine branches by max and min.
    # Used in later blocks: tw6, tw7, tw9.
    tw0 = max(i3, nl2)
    tw1 = min(am2, ia5)
    tw2 = min(tw0, tw1)
    tw3 = max(bf6, tw2)
    tw4 = min(tv9, tw3)
    tw5 = min(tv7, tw4)
    tw6 = max(tq4, tw5)
    tw7 = min(i5, u8)
    tw8 = min(b8, ak4)
    tw9 = max(cz5, tw8)

    # Combine branches by max and min.
    # Used in later blocks: tx4, tx5, tx8, tx9.
    tx0 = max(kp5, tw9)
    tx1 = min(kp3, kr7)
    tx2 = min(tx0, tx1)
    tx3 = max(tw7, tx2)
    tx4 = min(pa9, tx3)
    tx5 = max(ca0, qk7)
    tx6 = min(x0, tx5)
    tx7 = min(az1, rd2)
    tx8 = max(tx6, tx7)
    tx9 = max(ai8, bo7)

    # Combine branches by max and min.
    # Used in later blocks: ty0, ty7, ty8, ty9.
    ty0 = min(tx8, tx9)
    ty1 = max(ca0, go2)
    ty2 = max(a7, qf5)
    ty3 = min(ty1, ty2)
    ty4 = min(ty0, ty3)
    ty5 = max(h4, ty4)
    ty6 = min(dg6, ty5)
    ty7 = max(hh1, ty6)
    ty8 = min(v4, pf6)
    ty9 = max(s3, ty8)

    # Combine branches by max and min.
    # Used in later blocks: tz3, tz4, tz5, tz6, tz8, tz9.
    tz0 = min(cp0, qg9)
    tz1 = max(do2, tz0)
    tz2 = min(ty9, tz1)
    tz3 = max(fc9, tz2)
    tz4 = max(ar6, ty8)
    tz5 = min(cd4, tz4)
    tz6 = max(g6, tz5)
    tz7 = min(pm3, qq7)
    tz8 = max(ak7, tz7)
    tz9 = min(ai4, ed1)

    # Combine branches by max and min.
    # Used in later blocks: ua7, ua9.
    ua0 = max(ag7, tz9)
    ua1 = min(tz8, ua0)
    ua2 = max(ca0, ua1)
    ua3 = min(tz6, ua2)
    ua4 = min(ky9, ua3)
    ua5 = min(tz3, ua4)
    ua6 = min(ty7, ua5)
    ua7 = max(e3, ua6)
    ua8 = min(bb6, ua7)
    ua9 = max(qt0, ua8)

    # Combine branches by max and min.
    # Used in later blocks: ub0, ub2, ub3, ub4, ub6, ub9.
    ub0 = min(n0, hh1)
    ub1 = max(g1, ub0)
    ub2 = min(ua9, ub1)
    ub3 = max(e5, ub2)
    ub4 = max(e3, k5)
    ub5 = min(d4, x5)
    ub6 = max(ub4, ub5)
    ub7 = min(jx7, tv9)
    ub8 = max(ac1, ub7)
    ub9 = min(ky7, ub8)

    # Combine branches by max and min.
    # Used in later blocks: uc2, uc3, uc6, uc8, uc9.
    uc0 = min(ub6, ub9)
    uc1 = min(ub3, uc0)
    uc2 = max(g1, uc1)
    uc3 = max(e9, k9)
    uc4 = min(g0, h7)
    uc5 = max(dm7, uc4)
    uc6 = min(ad7, uc5)
    uc7 = min(ai4, au8)
    uc8 = max(uc6, uc7)
    uc9 = max(ab5, po7)

    # Combine branches by max and min.
    # Used in later blocks: ud0, ud5, ud6, ud7, ud9.
    ud0 = max(hy9, uc9)
    ud1 = min(gn7, ud0)
    ud2 = min(uc8, ud1)
    ud3 = max(s9, k9)
    ud4 = max(ud2, ud3)
    ud5 = min(qo4, ud4)
    ud6 = max(ai4, ud5)
    ud7 = min(uc3, ud6)
    ud8 = min(cb6, da2)
    ud9 = min(gp3, ud8)

    # Combine branches by max and min.
    # Used in later blocks: ue5, ue6, ue8, ue9.
    ue0 = max(ap1, ud9)
    ue1 = max(ud7, ue0)
    ue2 = min(kr5, ue1)
    ue3 = min(uc2, ue2)
    ue4 = min(tx4, ue3)
    ue5 = max(i1, ue4)
    ue6 = min(i5, iq3)
    ue7 = max(kn5, ue6)
    ue8 = min(h4, ue7)
    ue9 = max(e7, bz8)

    # Linear forms: s2+s6+s7+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: uf0, uf1, uf2, uf4, uf5, uf6, uf9.
    uf0 = min(s4, ue9)
    uf1 = max(ab5, ak4)
    uf2 = min(ca5, uf1)
    uf3 = min(b9, uf2)
    uf4 = max(ad4, uf3)
    uf5 = min(cb6, uf4)
    uf6 = max(ca0, cc9)
    uf7 = max(a0, hl4)
    uf8 = s8 + c3
    uf9 = min(uf7, uf8)

    # Combine branches by max and min.
    # Used in later blocks: ug2, ug4, ug5, ug6, ug7, ug9.
    ug0 = min(uf6, uf9)
    ug1 = min(uf5, ug0)
    ug2 = max(g6, k9)
    ug3 = max(ug1, ug2)
    ug4 = min(dj4, ug3)
    ug5 = max(ab5, oe8)
    ug6 = max(ug4, ug5)
    ug7 = max(f1, ug6)
    ug8 = max(g1, g3)
    ug9 = min(ug7, ug8)

    # Combine branches by max and min.
    # Used in later blocks: uh0, uh7, uh9.
    uh0 = max(al7, ug9)
    uh1 = min(fm3, tq5)
    uh2 = min(ao5, im5)
    uh3 = min(uh1, uh2)
    uh4 = max(e7, uh3)
    uh5 = min(cd4, uh4)
    uh6 = min(uh0, uh5)
    uh7 = max(uf0, uh6)
    uh8 = max(g3, n0)
    uh9 = min(cp0, uh8)

    # Combine branches by max and min.
    # Used in later blocks: ui5, ui6, ui7, ui8, ui9.
    ui0 = min(g9, uh9)
    ui1 = max(f8, ui0)
    ui2 = min(uh7, ui1)
    ui3 = max(fc9, ui2)
    ui4 = min(ko9, ui3)
    ui5 = max(ue8, ui4)
    ui6 = max(d4, bf6)
    ui7 = max(ky7, ui6)
    ui8 = max(ja0, uf4)
    ui9 = min(an9, fm3)

    # Combine branches by max and min.
    # Used in later blocks: uj2, uj4, uj7, uj9.
    uj0 = min(ui8, ui9)
    uj1 = max(d4, dm1)
    uj2 = max(uj0, uj1)
    uj3 = min(ui7, uj2)
    uj4 = max(s4, uj3)
    uj5 = min(n0, bo0)
    uj6 = min(cb3, uj5)
    uj7 = max(np7, uj6)
    uj8 = max(f1, bb6)
    uj9 = min(uj7, uj8)

    # Combine branches by max and min.
    # Used in later blocks: uk4, uk5, uk9.
    uk0 = max(g3, uj9)
    uk1 = max(bo0, dq6)
    uk2 = min(a3, uk1)
    uk3 = max(h6, uk2)
    uk4 = min(uk0, uk3)
    uk5 = max(cq8, ee4)
    uk6 = min(f9, uk5)
    uk7 = min(uk4, uk6)
    uk8 = min(rd0, uk7)
    uk9 = max(ap1, uk8)

    # Combine branches by max and min.
    # Used in later blocks: ul3, ul7, ul9.
    ul0 = min(he5, hy8)
    ul1 = max(lb5, ul0)
    ul2 = min(h4, ul1)
    ul3 = max(la6, ul0)
    ul4 = min(ai4, go2)
    ul5 = min(ul3, ul4)
    ul6 = max(k9, ul5)
    ul7 = max(ul2, ul6)
    ul8 = min(g6, h4)
    ul9 = min(el3, ul8)

    # Combine branches by max and min.
    # Used in later blocks: um1, um9.
    um0 = max(ja6, ul9)
    um1 = min(m0, rk6)
    um2 = max(c9, cx0)
    um3 = min(um1, um2)
    um4 = min(um0, um3)
    um5 = min(ul7, um4)
    um6 = min(uk9, um5)
    um7 = min(uj4, um6)
    um8 = min(ui5, um7)
    um9 = min(ue5, um8)

    # Combine branches by max and min.
    # Used in later blocks: un0, un2, un3, un7, un8, un9.
    un0 = max(jr8, um9)
    un1 = max(x6, lo0)
    un2 = min(gh3, un1)
    un3 = min(nn6, ok8)
    un4 = max(la6, lw0)
    un5 = min(lv7, un4)
    un6 = min(un3, un5)
    un7 = max(lv2, un6)
    un8 = min(dg1, pb5)
    un9 = min(rx9, un8)

    # Combine branches by max and min.
    # Used in later blocks: uo3, uo7, uo9.
    uo0 = max(m1, iv4)
    uo1 = min(cm8, uo0)
    uo2 = min(un9, uo1)
    uo3 = max(m0, uo2)
    uo4 = max(i3, pt6)
    uo5 = min(cb3, uo4)
    uo6 = min(id8, uo5)
    uo7 = min(h6, ab6)
    uo8 = max(go5, uo7)
    uo9 = max(uo6, uo8)

    # Combine branches by max and min.
    # Used in later blocks: up6, up8, up9.
    up0 = max(f8, pg7)
    up1 = min(uj7, up0)
    up2 = min(uo9, up1)
    up3 = min(uo3, up2)
    up4 = min(un7, up3)
    up5 = min(un2, up4)
    up6 = max(bq1, up5)
    up7 = max(s4, i3)
    up8 = max(t9, up7)
    up9 = min(hp8, qe6)

    # Combine branches by max and min.
    # Used in later blocks: uq5, uq8, uq9.
    uq0 = min(up8, up9)
    uq1 = max(y3, uq0)
    uq2 = min(lm8, uq1)
    uq3 = min(up6, uq2)
    uq4 = min(un0, uq3)
    uq5 = max(g0, uq4)
    uq6 = max(m2, ln8)
    uq7 = min(pt5, uq6)
    uq8 = max(g0, uq7)
    uq9 = min(v6, je5)

    # Combine branches by max and min.
    # Used in later blocks: ur1, ur2, ur5, ur9.
    ur0 = min(uq8, uq9)
    ur1 = max(m0, ur0)
    ur2 = max(bc1, hg4)
    ur3 = max(j5, hg8)
    ur4 = min(i3, dq6)
    ur5 = min(ur3, ur4)
    ur6 = min(ak4, fc9)
    ur7 = min(ax5, ur6)
    ur8 = max(bc1, ur7)
    ur9 = min(kt1, ur8)

    # Combine branches by max and min.
    # Used in later blocks: ut3, ut4, ut5, ut9.
    ut0 = min(ma9, ur9)
    ut1 = min(ur5, ut0)
    ut2 = min(ur2, ut1)
    ut3 = max(a7, ut2)
    ut4 = max(g1, ei6)
    ut5 = max(bq9, ut4)
    ut6 = max(r6, lq5)
    ut7 = min(ut5, ut6)
    ut8 = min(dr4, ut7)
    ut9 = max(kr3, ut8)

    # Combine branches by max and min.
    # Used in later blocks: uu1, uu2, uu3, uu4, uu8, uu9.
    uu0 = min(ut3, ut9)
    uu1 = max(i7, uu0)
    uu2 = max(bf7, cz5)
    uu3 = max(bz6, dm1)
    uu4 = max(uu2, uu3)
    uu5 = min(fe5, qm1)
    uu6 = max(f0, uu5)
    uu7 = min(uu4, uu6)
    uu8 = max(e9, uu7)
    uu9 = min(cu8, ea1)

    # Combine branches by max and min.
    # Used in later blocks: uv2, uv4, uv7, uv9.
    uv0 = min(ul3, uu9)
    uv1 = min(uu8, uv0)
    uv2 = max(bc9, uv1)
    uv3 = min(fj1, kl4)
    uv4 = max(rk1, uv3)
    uv5 = max(r3, le8)
    uv6 = min(fe1, uv5)
    uv7 = max(bb6, uv6)
    uv8 = min(bq3, tw9)
    uv9 = max(ko9, uv8)

    # Combine branches by max and min.
    # Used in later blocks: uw4, uw5, uw7, uw8, uw9.
    uw0 = max(ab6, go4)
    uw1 = min(uv9, uw0)
    uw2 = min(uv7, uw1)
    uw3 = min(uv4, uw2)
    uw4 = max(g0, uw3)
    uw5 = max(bb0, lb4)
    uw6 = min(eh9, ql8)
    uw7 = max(b3, uw6)
    uw8 = min(gm5, ly9)
    uw9 = max(s4, am9)

    # Combine branches by max and min.
    # Used in later blocks: ux8, ux9.
    ux0 = max(uw8, uw9)
    ux1 = min(ub0, ux0)
    ux2 = min(uw7, ux1)
    ux3 = max(e4, ux2)
    ux4 = min(uw5, ux3)
    ux5 = min(uw4, ux4)
    ux6 = min(kr7, ux5)
    ux7 = min(uv2, ux6)
    ux8 = max(t3, ux7)
    ux9 = max(dr6, ub4)

    # Combine branches by max and min.
    # Used in later blocks: uy3, uy4, uy9.
    uy0 = min(ux8, ux9)
    uy1 = min(uu1, uy0)
    uy2 = min(ur1, uy1)
    uy3 = max(g5, uy2)
    uy4 = max(bf6, un3)
    uy5 = max(dm1, kn3)
    uy6 = min(dr4, qq8)
    uy7 = max(fc9, uy6)
    uy8 = min(g9, uy7)
    uy9 = min(uy5, uy8)

    # Combine branches by max and min.
    # Used in later blocks: uz5, uz7, uz8, uz9.
    uz0 = min(uy4, uy9)
    uz1 = max(f1, uz0)
    uz2 = min(uy3, uz1)
    uz3 = min(uq5, uz2)
    uz4 = min(tw6, uz3)
    uz5 = max(cm3, uz4)
    uz6 = min(r3, tb1)
    uz7 = min(qr8, uz6)
    uz8 = max(al6, uz7)
    uz9 = max(s3, v0)

    # Combine branches by max and min.
    # Used in later blocks: va0, va2, va7, va8, va9.
    va0 = max(cn9, uz9)
    va1 = min(ch7, lc1)
    va2 = max(r3, va1)
    va3 = max(v6, lc8)
    va4 = max(t3, ab5)
    va5 = min(va3, va4)
    va6 = max(bb6, cq1)
    va7 = max(va5, va6)
    va8 = min(va2, va7)
    va9 = min(fe4, rq5)

    # Combine branches by max and min.
    # Used in later blocks: vb5, vb6, vb8, vb9.
    vb0 = max(ry8, va9)
    vb1 = min(va8, vb0)
    vb2 = min(va0, vb1)
    vb3 = max(cf0, vb2)
    vb4 = min(uz8, vb3)
    vb5 = max(s4, vb4)
    vb6 = max(ab6, qt4)
    vb7 = min(x0, ii6)
    vb8 = max(ai4, vb7)
    vb9 = min(pu9, vb8)

    # Combine branches by max and min.
    # Used in later blocks: vc2, vc5, vc6, vc8, vc9.
    vc0 = min(vb6, vb9)
    vc1 = min(vb5, vc0)
    vc2 = max(jj9, vc1)
    vc3 = min(de1, ec3)
    vc4 = max(cu1, ke2)
    vc5 = min(pv1, vc4)
    vc6 = max(vc3, vc5)
    vc7 = min(dq6, rh1)
    vc8 = max(oh6, vc7)
    vc9 = min(i3, vc8)

    # Combine branches by max and min.
    # Used in later blocks: vd1, vd3, vd9.
    vd0 = min(vc6, vc9)
    vd1 = max(uo7, vd0)
    vd2 = max(e6, am4)
    vd3 = max(ar6, vd2)
    vd4 = min(rh3, vd3)
    vd5 = max(am4, vd4)
    vd6 = max(cf8, jf9)
    vd7 = min(cy0, vd6)
    vd8 = min(tn0, vd7)
    vd9 = min(vd5, vd8)

    # Combine branches by max and min.
    # Used in later blocks: ve0, ve5, ve6, ve9.
    ve0 = max(s4, bq3)
    ve1 = max(vd9, ve0)
    ve2 = min(cp0, db5)
    ve3 = min(tc8, ve2)
    ve4 = max(rw8, ve3)
    ve5 = min(pv2, ve4)
    ve6 = min(m0, te3)
    ve7 = max(gn6, ve6)
    ve8 = min(ve5, ve7)
    ve9 = min(ve1, ve8)

    # Linear forms: s1+s3+s4+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: vf1, vf2, vf5, vf7, vf8, vf9.
    vf0 = min(vd1, ve9)
    vf1 = max(ap1, vf0)
    vf2 = ay7 - h1
    vf3 = min(bc6, fx2)
    vf4 = max(e9, vf3)
    vf5 = min(rf5, vf4)
    vf6 = min(ac1, vf5)
    vf7 = max(vf2, vf6)
    vf8 = min(c9, f0)
    vf9 = max(v6, vf8)

    # Combine branches by max and min.
    # Used in later blocks: vg1, vg2, vg3, vg4, vg6, vg7, vg9.
    vg0 = max(ay8, fx2)
    vg1 = min(gv7, vg0)
    vg2 = min(vf9, vg1)
    vg3 = max(ak4, ec3)
    vg4 = min(vg2, vg3)
    vg5 = max(al0, vg4)
    vg6 = max(h0, mn0)
    vg7 = max(ak7, kz2)
    vg8 = min(vg6, vg7)
    vg9 = min(vg5, vg8)

    # Combine branches by max and min.
    # Used in later blocks: vh2, vh3, vh9.
    vh0 = max(cy5, vg9)
    vh1 = max(g0, ql0)
    vh2 = min(h1, jp4)
    vh3 = min(vh1, vh2)
    vh4 = min(qf2, vg1)
    vh5 = min(vh3, vh4)
    vh6 = max(a6, vh5)
    vh7 = min(vh0, vh6)
    vh8 = min(vf7, vh7)
    vh9 = max(hf6, vh8)

    # Linear forms: s1+s2+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: vi0, vi1, vi4, vi5, vi6, vi8, vi9.
    vi0 = max(a6, ai6)
    vi1 = max(m6, vi0)
    vi2 = max(fd3, vi1)
    vi3 = min(vh9, vi2)
    vi4 = max(s8, vi3)
    vi5 = s2 + x3
    vi6 = min(bc1, vi5)
    vi7 = min(s8, b8)
    vi8 = min(vi6, vi7)
    vi9 = max(b7, vi8)

    # Linear forms: s1+s3+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: vj0, vj2, vj4, vj6, vj7, vj9.
    vj0 = max(le2, mu4)
    vj1 = s3 + x3
    vj2 = min(jp3, qz3)
    vj3 = min(vj1, vj2)
    vj4 = min(vj0, vj3)
    vj5 = min(vi9, vj4)
    vj6 = max(s9, vj5)
    vj7 = min(b7, mu4)
    vj8 = max(j7, vj7)
    vj9 = min(vj2, vj8)

    # Linear forms: s1+s3+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: vk5, vk7, vk8, vk9.
    vk0 = max(al0, vj9)
    vk1 = min(vj6, vk0)
    vk2 = max(d5, m4)
    vk3 = max(ei5, vk2)
    vk4 = min(ge8, hj4)
    vk5 = min(vk3, vk4)
    vk6 = max(ve5, vk5)
    vk7 = max(vk1, vk6)
    vk8 = a7 + ah0
    vk9 = min(ec1, rx0)

    # Linear forms: s1+s3+s8+s9-s0, s1+s3+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: vl2, vl3, vl4, vl5, vl6, vl9.
    vl0 = max(vk8, vk9)
    vl1 = min(vk7, vl0)
    vl2 = max(az3, vl1)
    vl3 = s3 + cf0
    vl4 = min(fx7, vj0)
    vl5 = max(vl3, vl4)
    vl6 = a4 + ch9
    vl7 = max(bc9, vj7)
    vl8 = min(s9, vl7)
    vl9 = max(ke0, vl8)

    # Linear forms: s2+s4+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: vm7, vm8, vm9.
    vm0 = max(fx2, mq6)
    vm1 = min(aw5, vm0)
    vm2 = max(vl9, vm1)
    vm3 = min(vl6, vm2)
    vm4 = min(vl5, vm3)
    vm5 = min(vl2, vm4)
    vm6 = min(vi4, vm5)
    vm7 = max(bf7, vm6)
    vm8 = s4 + bp9
    vm9 = max(a8, vm8)

    # Linear forms: s2+s6+s7+s8+s9-s0, s1+s3+s4+s8+s9-s0-s5, s1+s3+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: vn0, vn3, vn4, vn6, vn7, vn9.
    vn0 = s6 + f4
    vn1 = n6 + bd4
    vn2 = min(vn0, vn1)
    vn3 = max(hc3, vn2)
    vn4 = h5 - j0
    vn5 = max(e6, vn4)
    vn6 = min(pa1, vn5)
    vn7 = min(ge8, vn6)
    vn8 = max(co6, ke0)
    vn9 = max(vn7, vn8)

    # Linear forms: s1+s3+s4+s7-s0-s5, s1+s3+s4+s7+s9-s0-s5, s1+s3+s4+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: vo0, vo1, vo9.
    vo0 = min(vn3, vn9)
    vo1 = s7 + hf6
    vo2 = n6 + aw8
    vo3 = min(ay7, vo2)
    vo4 = max(em7, vo3)
    vo5 = k0 + aw8
    vo6 = min(n1, vo5)
    vo7 = max(g4, vo6)
    vo8 = min(hl4, vo7)
    vo9 = min(vo4, vo8)

    # Combine branches by max and min.
    # Used in later blocks: vp3, vp4, vp5, vp6, vp9.
    vp0 = max(vo1, vo9)
    vp1 = max(vo0, vp0)
    vp2 = min(vm9, vp1)
    vp3 = max(ez3, vp2)
    vp4 = max(b9, g0)
    vp5 = max(m4, ai6)
    vp6 = max(f4, vp5)
    vp7 = max(ak4, vp6)
    vp8 = min(vk5, vp7)
    vp9 = max(vp4, vp8)

    # Linear forms: s1+s3+s6+s7+s8-s0-s5, s2+s4+s6+s8-s0, s1+s3+s6+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: vq0, vq1, vq2, vq4, vq7, vq8, vq9.
    vq0 = g1 + ah0
    vq1 = s4 + ai7
    vq2 = min(vq0, vq1)
    vq3 = min(n1, mu4)
    vq4 = a7 + ap1
    vq5 = max(vm8, vq4)
    vq6 = max(vq3, vq5)
    vq7 = min(vq2, vq6)
    vq8 = min(d0, mu4)
    vq9 = max(dr6, mi1)

    # Combine branches by max and min.
    # Used in later blocks: vr9.
    vr0 = min(gw8, vq9)
    vr1 = max(dj6, vr0)
    vr2 = max(vq8, vr1)
    vr3 = max(vq7, vr2)
    vr4 = max(h5, bh7)
    vr5 = max(vq2, vr4)
    vr6 = min(vr3, vr5)
    vr7 = min(vp9, vr6)
    vr8 = min(vp3, vr7)
    vr9 = min(vm7, vr8)

    # Linear forms: s2+s3+s4+s6+s7-s0-s5, s2+s3+s6+s7-s0, s3+s4+s6+s8+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: vt0, vt4, vt5, vt8, vt9.
    vt0 = max(pn7, vr9)
    vt1 = t2 + bb8
    vt2 = max(u7, vt1)
    vt3 = max(qg2, vt2)
    vt4 = min(r2, vt3)
    vt5 = s3 + c4
    vt6 = max(qg1, vt1)
    vt7 = min(an9, vt6)
    vt8 = max(mi9, vt7)
    vt9 = s6 + hw3

    # Combine branches by max and min.
    # Used in later blocks: vu6, vu7, vu9.
    vu0 = max(dg2, vt9)
    vu1 = min(c5, vu0)
    vu2 = min(vt8, vu1)
    vu3 = max(vt5, vu2)
    vu4 = min(pz8, vu3)
    vu5 = max(vt4, vu4)
    vu6 = min(vt0, vu5)
    vu7 = min(bf8, vu6)
    vu8 = min(ah1, cy5)
    vu9 = min(mu6, vu8)

    # Combine branches by max and min.
    # Used in later blocks: vv2, vv7, vv8, vv9.
    vv0 = max(d9, o9)
    vv1 = max(vu9, vv0)
    vv2 = max(da1, dj1)
    vv3 = min(qb9, vv2)
    vv4 = min(vv1, vv3)
    vv5 = max(vu7, vv4)
    vv6 = min(vf1, vv5)
    vv7 = max(fc9, vv6)
    vv8 = min(h7, au8)
    vv9 = max(df6, vv8)

    # Combine branches by max and min.
    # Used in later blocks: vw5, vw7, vw9.
    vw0 = min(ly6, vv9)
    vw1 = max(fh4, vw0)
    vw2 = max(df6, nx4)
    vw3 = min(ic1, vw2)
    vw4 = min(vw1, vw3)
    vw5 = max(bf6, vw4)
    vw6 = max(c3, nd8)
    vw7 = min(mz4, vw6)
    vw8 = min(aj0, vw7)
    vw9 = max(a7, vw8)

    # Combine branches by max and min.
    # Used in later blocks: vx1, vx4, vx5, vx9.
    vx0 = min(po2, vw9)
    vx1 = max(bf6, vx0)
    vx2 = min(vw5, vx1)
    vx3 = max(ak4, ml3)
    vx4 = min(i2, vx3)
    vx5 = min(a5, id7)
    vx6 = max(ta9, vx5)
    vx7 = max(vx4, vx6)
    vx8 = min(on8, vx7)
    vx9 = min(vx2, vx8)

    # Combine branches by max and min.
    # Used in later blocks: vy0, vy1, vy3, vy5, vy9.
    vy0 = max(s4, e1)
    vy1 = max(vx9, vy0)
    vy2 = min(cx0, cy5)
    vy3 = max(g9, vy2)
    vy4 = min(dd0, tc6)
    vy5 = max(vy3, vy4)
    vy6 = max(g3, h6)
    vy7 = max(bq5, vy3)
    vy8 = min(vy6, vy7)
    vy9 = min(uk4, vy8)

    # Combine branches by max and min.
    # Used in later blocks: vz0, vz2, vz5, vz7, vz8, vz9.
    vz0 = max(cz2, vy9)
    vz1 = min(bc6, ke1)
    vz2 = max(hf2, vz1)
    vz3 = min(cx0, vz2)
    vz4 = min(db0, te3)
    vz5 = min(av9, vz4)
    vz6 = min(al3, vz5)
    vz7 = max(vz3, vz6)
    vz8 = min(aj0, mn9)
    vz9 = max(a9, vz8)

    # Combine branches by max and min.
    # Used in later blocks: wa8, wa9.
    wa0 = min(vz7, vz9)
    wa1 = max(fk6, wa0)
    wa2 = min(vz0, wa1)
    wa3 = min(vy5, wa2)
    wa4 = min(vy1, wa3)
    wa5 = min(vv7, wa4)
    wa6 = min(vc2, wa5)
    wa7 = min(tb9, wa6)
    wa8 = max(b3, wa7)
    wa9 = min(th9, tx4)

    # Combine branches by max and min.
    # Used in later blocks: wb0, wb1, wb9.
    wb0 = max(e3, wa9)
    wb1 = min(bh6, gz7)
    wb2 = min(e6, n0)
    wb3 = min(ak4, ca1)
    wb4 = max(wb2, wb3)
    wb5 = max(ai8, an3)
    wb6 = min(ea0, wb5)
    wb7 = min(wb4, wb6)
    wb8 = min(kr4, wb7)
    wb9 = min(ty0, wb8)

    # Combine branches by max and min.
    # Used in later blocks: wc9.
    wc0 = min(wb1, wb9)
    wc1 = max(bc9, wc0)
    wc2 = max(x0, bb6)
    wc3 = min(ar0, ch7)
    wc4 = max(uu4, wc3)
    wc5 = min(eh8, wc4)
    wc6 = min(wc2, wc5)
    wc7 = min(wc1, wc6)
    wc8 = min(ub2, wc7)
    wc9 = min(wb0, wc8)

    # Combine branches by max and min.
    # Used in later blocks: wd0, wd1, wd2, wd3, wd5, wd6, wd7, wd8, wd9.
    wd0 = max(t3, wc9)
    wd1 = min(cf0, ml8)
    wd2 = max(g0, h0)
    wd3 = max(nl0, wd2)
    wd4 = min(r1, ca0)
    wd5 = min(mm5, wd4)
    wd6 = max(la6, tx5)
    wd7 = min(n0, bj5)
    wd8 = min(az1, wd7)
    wd9 = min(ep3, wd8)

    # Combine branches by max and min.
    # Used in later blocks: we2, we4, we6, we7, we9.
    we0 = min(wd6, wd9)
    we1 = max(wd5, we0)
    we2 = max(wd3, we1)
    we3 = min(cx5, ur9)
    we4 = max(a7, we3)
    we5 = max(jj9, pi6)
    we6 = min(kt0, we5)
    we7 = max(ad4, ip1)
    we8 = min(fe0, we7)
    we9 = min(we6, we8)

    # Combine branches by max and min.
    # Used in later blocks: wf9.
    wf0 = max(s4, we9)
    wf1 = min(we4, wf0)
    wf2 = min(we2, wf1)
    wf3 = min(va0, wf2)
    wf4 = max(wd1, wf3)
    wf5 = max(ak7, bo7)
    wf6 = min(lp4, wf5)
    wf7 = min(wf4, wf6)
    wf8 = min(wd0, wf7)
    wf9 = max(bq3, wf8)

    # Combine branches by max and min.
    # Used in later blocks: wg2, wg3, wg9.
    wg0 = max(jr8, ua7)
    wg1 = max(hr6, lb4)
    wg2 = min(va7, wg1)
    wg3 = max(m5, kd2)
    wg4 = max(e6, wg3)
    wg5 = min(wg2, wg4)
    wg6 = min(kt7, wg5)
    wg7 = max(cz5, wg6)
    wg8 = min(wg0, wg7)
    wg9 = min(wf9, wg8)

    # Combine branches by max and min.
    # Used in later blocks: wh0, wh1, wh4, wh5, wh9.
    wh0 = max(d7, wg9)
    wh1 = min(gk2, pn1)
    wh2 = min(bq6, vy3)
    wh3 = max(p0, wh2)
    wh4 = min(mk1, wh3)
    wh5 = min(gx6, ob5)
    wh6 = max(bq4, wh5)
    wh7 = min(ee0, wh6)
    wh8 = min(wh4, wh7)
    wh9 = max(a7, wh8)

    # Combine branches by max and min.
    # Used in later blocks: wi2, wi8, wi9.
    wi0 = min(ml8, rz0)
    wi1 = min(ti3, wi0)
    wi2 = max(t6, wi1)
    wi3 = max(b8, va8)
    wi4 = min(pg7, wi3)
    wi5 = min(wi2, wi4)
    wi6 = max(wh9, wi5)
    wi7 = min(ak7, me0)
    wi8 = min(wi6, wi7)
    wi9 = max(da6, lb4)

    # Combine branches by max and min.
    # Used in later blocks: wj0, wj2, wj3, wj6, wj7, wj9.
    wj0 = min(qt7, wi9)
    wj1 = min(s8, b7)
    wj2 = min(hb3, wj1)
    wj3 = max(co6, wj2)
    wj4 = min(ac1, wj3)
    wj5 = max(bo7, wj4)
    wj6 = min(ak3, wj5)
    wj7 = min(au1, la6)
    wj8 = min(b8, az3)
    wj9 = max(ac1, wj8)

    # Combine branches by max and min.
    # Used in later blocks: wk1, wk2, wk7, wk8, wk9.
    wk0 = max(wj7, wj9)
    wk1 = max(dg1, vi6)
    wk2 = min(dg3, wk1)
    wk3 = min(mi1, wk2)
    wk4 = min(wk0, wk3)
    wk5 = min(wj6, wk4)
    wk6 = min(wj0, wk5)
    wk7 = max(wi8, wk6)
    wk8 = max(am2, ar0)
    wk9 = max(f8, wk8)

    # Combine branches by max and min.
    # Used in later blocks: wl0, wl2, wl3, wl5, wl6, wl7, wl9.
    wl0 = min(au1, wk9)
    wl1 = max(cz1, la6)
    wl2 = min(hb3, wl1)
    wl3 = min(gy8, wl2)
    wl4 = min(wd8, wl3)
    wl5 = max(a6, wl4)
    wl6 = min(f0, y2)
    wl7 = min(n0, wl6)
    wl8 = min(qf4, wl7)
    wl9 = max(bc9, wl8)

    # Combine branches by max and min.
    # Used in later blocks: wm6, wm8, wm9.
    wm0 = min(wl5, wl9)
    wm1 = max(wl0, wm0)
    wm2 = max(dr6, ib9)
    wm3 = min(mq7, wm2)
    wm4 = min(wm1, wm3)
    wm5 = min(wk7, wm4)
    wm6 = max(bq3, wm5)
    wm7 = min(j0, vf5)
    wm8 = max(vf2, wm7)
    wm9 = max(b8, cy5)

    # Combine branches by max and min.
    # Used in later blocks: wn0, wn1, wn3, wn4, wn8, wn9.
    wn0 = min(wm8, wm9)
    wn1 = min(qv8, wn0)
    wn2 = min(wk1, wn1)
    wn3 = max(lb4, wn2)
    wn4 = min(g9, ab6)
    wn5 = min(qo6, tt5)
    wn6 = max(fc9, wn5)
    wn7 = min(wn4, wn6)
    wn8 = max(a7, wn7)
    wn9 = max(k1, bp0)

    # Combine branches by max and min.
    # Used in later blocks: wo0, wo1, wo2, wo5, wo6, wo9.
    wo0 = min(wn8, wn9)
    wo1 = max(dr6, la6)
    wo2 = max(d7, ak7)
    wo3 = max(am9, ay8)
    wo4 = min(lj3, wo3)
    wo5 = max(wo2, wo4)
    wo6 = max(ax1, wo5)
    wo7 = min(hb3, wo6)
    wo8 = max(ew5, lb4)
    wo9 = max(wo7, wo8)

    # Combine branches by max and min.
    # Used in later blocks: wp0, wp2, wp4, wp5, wp9.
    wp0 = min(wo1, wo9)
    wp1 = max(ec3, uw5)
    wp2 = min(wp0, wp1)
    wp3 = max(e6, tg0)
    wp4 = min(la6, wp3)
    wp5 = min(ah4, wl6)
    wp6 = max(ai6, dz7)
    wp7 = min(wp5, wp6)
    wp8 = min(wp4, wp7)
    wp9 = max(nl4, wp8)

    # Combine branches by max and min.
    # Used in later blocks: wq7, wq9.
    wq0 = max(y2, ai4)
    wq1 = min(wp4, wq0)
    wq2 = max(ao0, wq1)
    wq3 = min(wp9, wq2)
    wq4 = min(wp2, wq3)
    wq5 = min(wo0, wq4)
    wq6 = min(wn3, wq5)
    wq7 = max(g5, wq6)
    wq8 = max(do2, dp6)
    wq9 = min(ad5, wq8)

    # Combine branches by max and min.
    # Used in later blocks: wr5, wr8, wr9.
    wr0 = max(bo7, tr4)
    wr1 = min(uh9, wr0)
    wr2 = min(qh1, wr1)
    wr3 = min(wq9, wr2)
    wr4 = max(f8, fc9)
    wr5 = max(wr3, wr4)
    wr6 = min(bo6, di7)
    wr7 = min(wl3, wr6)
    wr8 = max(di4, wr7)
    wr9 = max(h4, go6)

    # Combine branches by max and min.
    # Used in later blocks: wt1, wt2, wt4, wt5, wt6, wt9.
    wt0 = min(wr8, wr9)
    wt1 = max(au1, wt0)
    wt2 = max(ob4, qa7)
    wt3 = min(go3, on2)
    wt4 = max(ao0, wt3)
    wt5 = max(ab5, av2)
    wt6 = max(lb4, wt5)
    wt7 = max(g9, bo0)
    wt8 = min(du2, wt7)
    wt9 = max(g6, wt8)

    # Combine branches by max and min.
    # Used in later blocks: wu7, wu9.
    wu0 = min(h5, wt9)
    wu1 = min(wt6, wu0)
    wu2 = min(um1, wu1)
    wu3 = min(wt4, wu2)
    wu4 = min(wt2, wu3)
    wu5 = min(wt1, wu4)
    wu6 = min(wr5, wu5)
    wu7 = max(e3, wu6)
    wu8 = min(bg2, ku5)
    wu9 = max(s3, wu8)

    # Combine branches by max and min.
    # Used in later blocks: wv9.
    wv0 = min(bo7, dg4)
    wv1 = max(dr6, wv0)
    wv2 = min(aq6, wv1)
    wv3 = min(wu9, wv2)
    wv4 = min(wu7, wv3)
    wv5 = min(wq7, wv4)
    wv6 = min(wm6, wv5)
    wv7 = max(wh1, wv6)
    wv8 = min(wh0, wv7)
    wv9 = min(wa8, wv8)

    # Combine branches by max and min.
    # Used in later blocks: ww3, ww4, ww9.
    ww0 = min(uz5, wv9)
    ww1 = max(bz6, ww0)
    ww2 = min(tq3, ww1)
    ww3 = max(f6, ww2)
    ww4 = max(gb6, vm8)
    ww5 = min(hb5, vk9)
    ww6 = max(l1, ww5)
    ww7 = max(e6, ab6)
    ww8 = min(a7, ww7)
    ww9 = min(ww6, ww8)

    # Combine branches by max and min.
    # Used in later blocks: wx1, wx7, wx8, wx9.
    wx0 = min(ww4, ww9)
    wx1 = max(h8, wx0)
    wx2 = max(n7, vm8)
    wx3 = min(qc0, wx2)
    wx4 = max(ai3, wx3)
    wx5 = min(bp2, do6)
    wx6 = min(wx4, wx5)
    wx7 = max(f0, wx6)
    wx8 = min(ml2, rf9)
    wx9 = min(a3, y3)

    # Combine branches by max and min.
    # Used in later blocks: wy3, wy6, wy9.
    wy0 = max(f0, wx9)
    wy1 = min(mi0, wy0)
    wy2 = min(wx8, wy1)
    wy3 = max(re8, wy2)
    wy4 = max(c9, ar6)
    wy5 = min(b0, wy4)
    wy6 = min(wy3, wy5)
    wy7 = max(a9, wy6)
    wy8 = min(wx7, wy7)
    wy9 = min(wx1, wy8)

    # Combine branches by max and min.
    # Used in later blocks: wz2, wz4, wz8, wz9.
    wz0 = max(lb0, mt9)
    wz1 = min(lb6, wz0)
    wz2 = max(wy9, wz1)
    wz3 = max(ax5, cr0)
    wz4 = min(ca4, wz3)
    wz5 = min(fm9, tz5)
    wz6 = min(jv1, oj6)
    wz7 = max(lp2, wz6)
    wz8 = max(wz5, wz7)
    wz9 = max(n0, bz8)

    # Combine branches by max and min.
    # Used in later blocks: xa5, xa7, xa9.
    xa0 = min(wz8, wz9)
    xa1 = min(wi2, xa0)
    xa2 = min(wz4, xa1)
    xa3 = min(mg7, xa2)
    xa4 = min(rj9, xa3)
    xa5 = max(bq3, xa4)
    xa6 = max(h2, ou5)
    xa7 = min(og3, xa6)
    xa8 = min(cb3, fk8)
    xa9 = max(xa7, xa8)

    # Combine branches by max and min.
    # Used in later blocks: xb0, xb2, xb6, xb7, xb8, xb9.
    xb0 = min(dh9, fb4)
    xb1 = min(cv8, xb0)
    xb2 = max(h2, xb1)
    xb3 = min(xa9, xb2)
    xb4 = max(vy0, xb3)
    xb5 = min(xa5, xb4)
    xb6 = max(bq1, xb5)
    xb7 = min(db1, kx1)
    xb8 = min(ak1, xb7)
    xb9 = min(ug5, xb8)

    # Combine branches by max and min.
    # Used in later blocks: xc4, xc5, xc7, xc8, xc9.
    xc0 = min(dt8, xb9)
    xc1 = max(f8, xc0)
    xc2 = max(m5, mw6)
    xc3 = min(xc1, xc2)
    xc4 = max(cy5, xc3)
    xc5 = max(kz1, wn4)
    xc6 = min(dk3, mc4)
    xc7 = max(bq5, xc6)
    xc8 = max(dh9, nv8)
    xc9 = min(kv3, kx1)

    # Combine branches by max and min.
    # Used in later blocks: xd2, xd9.
    xd0 = min(xc8, xc9)
    xd1 = max(ve0, xd0)
    xd2 = max(ag8, kz2)
    xd3 = max(n2, gh5)
    xd4 = min(xd2, xd3)
    xd5 = min(xd1, xd4)
    xd6 = min(xc7, xd5)
    xd7 = min(xc5, xd6)
    xd8 = max(at5, xd7)
    xd9 = min(xc4, xd8)

    # Combine branches by max and min.
    # Used in later blocks: xe0, xe2, xe3, xe6, xe7, xe8, xe9.
    xe0 = max(x5, xd9)
    xe1 = min(fb0, gp3)
    xe2 = min(ft3, xe1)
    xe3 = min(bq3, tc1)
    xe4 = min(kk8, tt7)
    xe5 = max(g9, xe4)
    xe6 = min(aa9, xe5)
    xe7 = max(cx9, xe6)
    xe8 = min(qm5, re6)
    xe9 = max(am4, gm2)

    # Combine branches by max and min.
    # Used in later blocks: xf9.
    xf0 = max(xe8, xe9)
    xf1 = max(cf3, tt7)
    xf2 = min(xf0, xf1)
    xf3 = max(ca0, mq6)
    xf4 = max(bz8, kh9)
    xf5 = min(xf3, xf4)
    xf6 = min(xf2, xf5)
    xf7 = min(xe7, xf6)
    xf8 = max(xe3, xf7)
    xf9 = max(xe2, xf8)

    # Combine branches by max and min.
    # Used in later blocks: xg4, xg7, xg9.
    xg0 = max(c9, ql3)
    xg1 = min(a3, cc9)
    xg2 = min(qa9, xg1)
    xg3 = min(xg0, xg2)
    xg4 = min(cc9, re6)
    xg5 = max(g9, xg4)
    xg6 = min(fm9, lx7)
    xg7 = min(xg5, xg6)
    xg8 = min(te6, xg7)
    xg9 = max(xg3, xg8)

    # Linear forms: s1+s2+s6+s7+s9+s10-s0-s5, s1+s2+s6+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: xh0, xh4, xh5, xh6, xh7, xh8, xh9.
    xh0 = max(fa9, xg9)
    xh1 = min(rj5, ve6)
    xh2 = min(xh0, xh1)
    xh3 = min(xf9, xh2)
    xh4 = min(xe0, xh3)
    xh5 = d9 + m0
    xh6 = xh5 - b8
    xh7 = max(hx5, ii5)
    xh8 = max(v0, xh7)
    xh9 = max(bl3, xh8)

    # Combine branches by max and min.
    # Used in later blocks: xi0, xi1, xi4, xi7, xi9.
    xi0 = min(bn3, xh9)
    xi1 = max(bt5, kh3)
    xi2 = max(v0, br6)
    xi3 = min(xi1, xi2)
    xi4 = max(dw9, xi3)
    xi5 = max(s7, g0)
    xi6 = max(s7, cl1)
    xi7 = min(wd2, xi6)
    xi8 = min(xi5, xi7)
    xi9 = min(xi4, xi8)

    # Combine branches by max and min.
    # Used in later blocks: xj2, xj4, xj5, xj6, xj7, xj9.
    xj0 = max(u2, xi9)
    xj1 = min(bc7, ix4)
    xj2 = max(a6, xj1)
    xj3 = min(xj0, xj2)
    xj4 = max(xi0, xj3)
    xj5 = min(gw0, xj4)
    xj6 = max(bd5, cz1)
    xj7 = min(xj5, xj6)
    xj8 = min(vh3, xj7)
    xj9 = max(a6, xj8)

    # Linear forms: s1+s2+s4+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: xk1, xk4, xk5, xk6, xk7, xk8, xk9.
    xk0 = min(ak4, bb7)
    xk1 = max(g0, xk0)
    xk2 = max(cz5, xk1)
    xk3 = min(ec4, gv8)
    xk4 = max(op6, xk3)
    xk5 = min(xk2, xk4)
    xk6 = a6 + y3
    xk7 = max(bd8, xk6)
    xk8 = max(al0, gv8)
    xk9 = min(bf9, dm8)

    # Combine branches by max and min.
    # Used in later blocks: xl0, xl1, xl2, xl4, xl5, xl9.
    xl0 = min(xk8, xk9)
    xl1 = min(f0, xl0)
    xl2 = max(ao5, dl9)
    xl3 = min(b8, mr2)
    xl4 = max(xl2, xl3)
    xl5 = min(vg3, xl4)
    xl6 = min(xl1, xl5)
    xl7 = max(dl9, xl6)
    xl8 = min(xk7, xl7)
    xl9 = min(xk5, xl8)

    # Linear forms: s1+s2+s6+s8+s9-s0-s5, s1+s2+s6+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: xm2, xm3, xm5, xm6, xm8, xm9.
    xm0 = min(xj9, xl9)
    xm1 = max(s8, bn2)
    xm2 = max(xm0, xm1)
    xm3 = m0 + ap1
    xm4 = min(s9, hw5)
    xm5 = i3 + ah0
    xm6 = max(xm4, xm5)
    xm7 = min(d0, j0)
    xm8 = max(dm8, xm7)
    xm9 = min(xm6, xm8)

    # Linear forms: s1+s2+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: xn1, xn4, xn5, xn6, xn8, xn9.
    xn0 = min(e9, xm9)
    xn1 = max(g4, xn0)
    xn2 = max(bd0, ft3)
    xn3 = min(xn1, xn2)
    xn4 = max(xm3, xn3)
    xn5 = s2 + h0
    xn6 = min(dm8, gr3)
    xn7 = min(xn5, xn6)
    xn8 = max(lv6, xn7)
    xn9 = min(s10, al0)

    # Linear forms: s3+s4+s6+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: xo1, xo3, xo4, xo5, xo8, xo9.
    xo0 = min(xn8, xn9)
    xo1 = max(co6, xo0)
    xo2 = min(nl6, xo1)
    xo3 = max(bc2, xo2)
    xo4 = max(c5, bb9)
    xo5 = s8 + bb8
    xo6 = min(al0, xo5)
    xo7 = max(ff6, xo6)
    xo8 = min(e9, xo7)
    xo9 = min(mf8, xo8)

    # Combine branches by max and min.
    # Used in later blocks: xp0, xp4, xp5, xp9.
    xp0 = max(xo4, xo9)
    xp1 = min(a6, xp0)
    xp2 = min(xo3, xp1)
    xp3 = min(xn4, xp2)
    xp4 = max(ow8, xp3)
    xp5 = min(s10, xm5)
    xp6 = min(wk1, xp5)
    xp7 = max(xm3, xp6)
    xp8 = min(l5, t5)
    xp9 = min(xp7, xp8)

    # Linear forms: s1+s2+s6+s9+s10-s0-s5, s1+s2+s4+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: xq0, xq1, xq2, xq4, xq7, xq8, xq9.
    xq0 = max(mr2, op6)
    xq1 = max(xp9, xq0)
    xq2 = i3 + fc9
    xq3 = min(xo1, xq2)
    xq4 = max(xq1, xq3)
    xq5 = max(oq3, xq4)
    xq6 = min(s9, bb9)
    xq7 = min(xq5, xq6)
    xq8 = g0 + y3
    xq9 = min(xj2, xq8)

    # Combine branches by max and min.
    # Used in later blocks: xr2, xr3, xr4, xr5, xr8, xr9.
    xr0 = min(aw8, op1)
    xr1 = max(bb7, xr0)
    xr2 = min(hw5, xr1)
    xr3 = min(e9, xr2)
    xr4 = max(xq9, xr3)
    xr5 = max(vi9, xn5)
    xr6 = max(s8, xq2)
    xr7 = min(xn6, xr6)
    xr8 = min(xq1, xr7)
    xr9 = max(mr2, xr8)

    # Combine branches by max and min.
    # Used in later blocks: xt0, xt3, xt7, xt9.
    xt0 = min(bf9, gt0)
    xt1 = max(di3, xm5)
    xt2 = min(xt0, xt1)
    xt3 = min(xr9, xt2)
    xt4 = min(xr5, xt3)
    xt5 = max(dl9, xt4)
    xt6 = min(xr4, xt5)
    xt7 = max(xq7, xt6)
    xt8 = max(mr2, xq2)
    xt9 = min(xn5, xt8)

    # Linear forms: s1+s2+s8+s9-s0, s1+s3+s6+s8+s10-s0-s5, s1+s2+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: xu2, xu3, xu4, xu5, xu6, xu7, xu8, xu9.
    xu0 = min(xt3, xt9)
    xu1 = max(al0, dl9)
    xu2 = max(xu0, xu1)
    xu3 = s2 + cf0
    xu4 = f0 + ap1
    xu5 = max(eo0, fx6)
    xu6 = max(xu4, xu5)
    xu7 = min(xm6, xu6)
    xu8 = s2 + cx3
    xu9 = min(xu7, xu8)

    # Linear forms: s1+s2+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: xv1, xv2, xv3, xv5, xv8, xv9.
    xv0 = min(xq4, xu9)
    xv1 = max(xu3, xv0)
    xv2 = m0 + ah0
    xv3 = max(in6, xv2)
    xv4 = max(bc9, ew5)
    xv5 = min(g6, xv4)
    xv6 = max(bf9, xp5)
    xv7 = min(xt9, xv6)
    xv8 = max(xv5, xv7)
    xv9 = min(y2, xv8)

    # Linear forms: s1+s2+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: xw5, xw8, xw9.
    xw0 = min(xv3, xv9)
    xw1 = min(xv1, xw0)
    xw2 = min(xu2, xw1)
    xw3 = min(xt7, xw2)
    xw4 = min(aw5, bc7)
    xw5 = y1 - ac1
    xw6 = max(bf7, xw5)
    xw7 = max(xw4, xw6)
    xw8 = max(xw3, xw7)
    xw9 = min(e9, xh5)

    # Linear forms: s3+s4+s8+s9+s10-s0, s1+s2+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: xx3, xx5, xx8, xx9.
    xx0 = min(ou9, xw9)
    xx1 = max(hw3, xx0)
    xx2 = max(bc2, jw5)
    xx3 = min(xx1, xx2)
    xx4 = max(y1, bb9)
    xx5 = s8 + hw5
    xx6 = min(a6, xx5)
    xx7 = min(xx4, xx6)
    xx8 = min(xx3, xx7)
    xx9 = c7 + ah0

    # Linear forms: s3+s7+s8+s9-s0, s1+s2+s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: xy0, xy1, xy6, xy8, xy9.
    xy0 = max(xx8, xx9)
    xy1 = s3 + f3
    xy2 = min(ak4, ng8)
    xy3 = max(xy1, xy2)
    xy4 = max(m4, xy3)
    xy5 = min(bd1, oz2)
    xy6 = min(xy4, xy5)
    xy7 = min(jp4, xy6)
    xy8 = max(g0, xy7)
    xy9 = n6 + ez3

    # Linear forms: s3+s4+s7+s8+s9-s0, s1+s2+s7+s8+s9-s0-s5, s3+s4+s6+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: xz1, xz2, xz4, xz6, xz7, xz8, xz9.
    xz0 = min(e3, op1)
    xz1 = max(bd0, xz0)
    xz2 = min(hw6, xz1)
    xz3 = min(e9, xz2)
    xz4 = max(xy9, xz3)
    xz5 = s4 + xy1
    xz6 = max(xq2, xz5)
    xz7 = m0 + jr8
    xz8 = max(xo5, xz7)
    xz9 = s6 + hw5

    # Combine branches by max and min.
    # Used in later blocks: ya9.
    ya0 = min(y1, xz9)
    ya1 = max(xz8, ya0)
    ya2 = min(xz6, ya1)
    ya3 = min(xz4, ya2)
    ya4 = min(xy8, ya3)
    ya5 = min(xy0, ya4)
    ya6 = min(xw8, ya5)
    ya7 = min(xp4, ya6)
    ya8 = min(xm2, ya7)
    ya9 = max(xh6, ya8)

    # Combine branches by max and min.
    # Used in later blocks: yb0, yb3, yb6, yb8, yb9.
    yb0 = max(t1, og2)
    yb1 = min(bc2, ng8)
    yb2 = min(yb0, yb1)
    yb3 = max(ax0, yb2)
    yb4 = min(k5, t3)
    yb5 = max(lv3, yb4)
    yb6 = min(lp5, yb5)
    yb7 = min(bz3, co8)
    yb8 = max(ab6, yb7)
    yb9 = min(pb7, yb8)

    # Combine branches by max and min.
    # Used in later blocks: yc2, yc4, yc6, yc7, yc8, yc9.
    yc0 = min(rn7, yb9)
    yc1 = max(s7, yc0)
    yc2 = min(yb6, yc1)
    yc3 = min(bt3, dm8)
    yc4 = max(mr2, yc3)
    yc5 = min(fv7, ob4)
    yc6 = min(yc4, yc5)
    yc7 = max(aj3, yc6)
    yc8 = max(eg4, hw5)
    yc9 = max(bt5, gr4)

    # Combine branches by max and min.
    # Used in later blocks: yd0, yd3, yd4, yd5, yd9.
    yd0 = min(yc8, yc9)
    yd1 = min(pf2, yd0)
    yd2 = max(e4, yd1)
    yd3 = min(fx2, gu9)
    yd4 = max(j5, jw6)
    yd5 = min(yd3, yd4)
    yd6 = min(mr9, yd5)
    yd7 = min(yd2, yd6)
    yd8 = min(yc7, yd7)
    yd9 = min(yc2, yd8)

    # Combine branches by max and min.
    # Used in later blocks: ye0, ye2, ye4, ye6, ye7, ye9.
    ye0 = max(bn2, yd9)
    ye1 = min(kb4, yb6)
    ye2 = max(hf6, ye1)
    ye3 = min(k5, r3)
    ye4 = min(h2, ye3)
    ye5 = max(ak0, ye4)
    ye6 = max(j5, ao5)
    ye7 = max(hz8, ye6)
    ye8 = min(ij4, ye7)
    ye9 = min(ye5, ye8)

    # Combine branches by max and min.
    # Used in later blocks: yf1, yf7, yf8, yf9.
    yf0 = max(aj3, ye9)
    yf1 = min(yd5, yf0)
    yf2 = min(gu5, yf1)
    yf3 = min(ye2, yf2)
    yf4 = max(e3, yf3)
    yf5 = min(ye0, yf4)
    yf6 = max(g1, yf5)
    yf7 = min(yb3, yf6)
    yf8 = min(bj6, oy0)
    yf9 = min(ov2, yf8)

    # Combine branches by max and min.
    # Used in later blocks: yg1, yg2, yg3, yg4, yg5, yg6, yg7, yg8, yg9.
    yg0 = max(al0, yf9)
    yg1 = max(yf7, yg0)
    yg2 = max(at5, op1)
    yg3 = max(yc6, yg2)
    yg4 = min(j6, yg3)
    yg5 = max(j7, xo4)
    yg6 = max(n1, bc2)
    yg7 = min(yg5, yg6)
    yg8 = max(au7, xy1)
    yg9 = max(bb2, gu4)

    # Linear forms: s1+s2+s6+s8-s0-s5, s1+s2+s4-s0.
    # Combine branches by max and min.
    # Used in later blocks: yh1, yh4, yh5, yh9.
    yh0 = min(yg8, yg9)
    yh1 = t5 - b8
    yh2 = max(m4, yh1)
    yh3 = max(yh0, yh2)
    yh4 = min(yg7, yh3)
    yh5 = s4 + y3
    yh6 = max(yh4, yh5)
    yh7 = min(ov2, yh6)
    yh8 = min(yg4, yh7)
    yh9 = min(or8, yh8)

    # Combine branches by max and min.
    # Used in later blocks: yi9.
    yi0 = max(ng8, yh9)
    yi1 = max(at5, bb2)
    yi2 = min(yi0, yi1)
    yi3 = max(ed0, yi2)
    yi4 = min(yg1, yi3)
    yi5 = max(gr3, mr2)
    yi6 = min(ec2, yi5)
    yi7 = max(xw5, yi6)
    yi8 = min(g0, yi7)
    yi9 = max(yi4, yi8)

    # Linear forms: s4+s6+s7+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: yj0, yj5, yj6, yj9.
    yj0 = s4 + c2
    yj1 = min(k9, ft7)
    yj2 = max(e7, ai2)
    yj3 = max(yj1, yj2)
    yj4 = min(w2, yj0)
    yj5 = max(at5, yj4)
    yj6 = min(yj3, yj5)
    yj7 = min(ab5, fb1)
    yj8 = min(l9, yj7)
    yj9 = min(yj6, yj8)

    # Linear forms: s4+s6+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: yk2, yk3, yk4, yk5, yk9.
    yk0 = max(at5, yj9)
    yk1 = min(gu0, yk0)
    yk2 = max(p0, yk1)
    yk3 = max(ak1, bb6)
    yk4 = max(io4, yk3)
    yk5 = dx9 - g4
    yk6 = max(ar6, yk5)
    yk7 = min(yd4, yk6)
    yk8 = min(fi8, yk7)
    yk9 = min(yk4, yk8)

    # Combine branches by max and min.
    # Used in later blocks: yl0, yl2, yl4, yl9.
    yl0 = min(yk2, yk9)
    yl1 = max(yj0, yl0)
    yl2 = max(bq9, pc5)
    yl3 = min(nh1, yl2)
    yl4 = min(yl1, yl3)
    yl5 = max(h0, hf6)
    yl6 = min(gt4, yl5)
    yl7 = max(lv3, yl6)
    yl8 = min(lp7, yl7)
    yl9 = min(yl4, yl8)

    # Linear forms: s3+s4+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: ym7, ym8, ym9.
    ym0 = max(ff9, yh1)
    ym1 = max(ti5, xo8)
    ym2 = min(yg6, ym1)
    ym3 = min(ym0, ym2)
    ym4 = max(my1, ym3)
    ym5 = min(at6, ym4)
    ym6 = max(c5, ym5)
    ym7 = min(hi7, xz7)
    ym8 = min(ym6, ym7)
    ym9 = s7 + bb8

    # Combine branches by max and min.
    # Used in later blocks: yn2, yn3, yn4, yn9.
    yn0 = max(ym8, ym9)
    yn1 = min(e4, yn0)
    yn2 = max(g4, dm8)
    yn3 = min(cp1, lv6)
    yn4 = max(yn2, yn3)
    yn5 = min(bj5, yn4)
    yn6 = max(yn1, yn5)
    yn7 = max(yl9, yn6)
    yn8 = min(yi9, yn7)
    yn9 = min(ya9, yn8)

    # Combine branches by max and min.
    # Used in later blocks: yo0, yo6, yo9.
    yo0 = max(vg2, yn9)
    yo1 = max(aa9, yo0)
    yo2 = min(c9, u0)
    yo3 = min(un8, yo2)
    yo4 = min(pr9, yo3)
    yo5 = min(yo1, yo4)
    yo6 = max(xh4, yo5)
    yo7 = max(aw1, du2)
    yo8 = min(xg7, yo7)
    yo9 = min(lj8, yo8)

    # Combine branches by max and min.
    # Used in later blocks: yp4, yp7, yp9.
    yp0 = max(at5, yo9)
    yp1 = max(dr1, qn3)
    yp2 = min(re0, yp1)
    yp3 = min(yp0, yp2)
    yp4 = max(g6, yp3)
    yp5 = min(qn2, xg4)
    yp6 = max(h4, h6)
    yp7 = max(yp5, yp6)
    yp8 = min(a3, b8)
    yp9 = max(lb5, yp8)

    # Combine branches by max and min.
    # Used in later blocks: yq9.
    yq0 = min(lj3, yp9)
    yq1 = max(n7, yq0)
    yq2 = max(c9, cx2)
    yq3 = min(la6, yq2)
    yq4 = min(re6, yq3)
    yq5 = min(wh5, yq4)
    yq6 = max(cx0, yq5)
    yq7 = min(yq1, yq6)
    yq8 = min(yp7, yq7)
    yq9 = min(yp4, yq8)

    # Combine branches by max and min.
    # Used in later blocks: yr1, yr2, yr4, yr9.
    yr0 = min(yo6, yq9)
    yr1 = min(c7, ap1)
    yr2 = max(yr0, yr1)
    yr3 = max(h0, ti3)
    yr4 = min(ka8, mm5)
    yr5 = max(gx6, yr4)
    yr6 = min(ad7, yr5)
    yr7 = min(yr3, yr6)
    yr8 = min(xh0, yr7)
    yr9 = max(y3, yr8)

    # Combine branches by max and min.
    # Used in later blocks: yt2, yt3, yt7, yt8, yt9.
    yt0 = min(yr2, yr9)
    yt1 = min(xb6, yt0)
    yt2 = max(g1, yt1)
    yt3 = min(y7, ak7)
    yt4 = min(ml1, vc8)
    yt5 = min(gg1, yt4)
    yt6 = min(pr6, yt5)
    yt7 = max(yt3, yt6)
    yt8 = min(b0, p0)
    yt9 = max(lb4, yt8)

    # Combine branches by max and min.
    # Used in later blocks: yu4, yu5, yu9.
    yu0 = min(ak3, yt9)
    yu1 = min(yt7, yu0)
    yu2 = min(kq0, yu1)
    yu3 = min(tv2, yu2)
    yu4 = max(f1, yu3)
    yu5 = max(do2, wh4)
    yu6 = min(mt9, wx8)
    yu7 = min(e2, dq6)
    yu8 = max(u7, yu7)
    yu9 = max(yu6, yu8)

    # Combine branches by max and min.
    # Used in later blocks: yv6, yv9.
    yv0 = min(kj3, qj8)
    yv1 = min(yu9, yv0)
    yv2 = max(at5, yv1)
    yv3 = min(wy3, yv2)
    yv4 = min(yu5, yv3)
    yv5 = min(wh9, yv4)
    yv6 = max(a0, yv5)
    yv7 = min(au8, bq1)
    yv8 = max(bq4, yv7)
    yv9 = max(tz4, yv8)

    # Combine branches by max and min.
    # Used in later blocks: yw2, yw9.
    yw0 = min(ed7, rb1)
    yw1 = min(yv9, yw0)
    yw2 = max(g6, yw1)
    yw3 = min(qe1, rd4)
    yw4 = min(an0, wq9)
    yw5 = min(yw3, yw4)
    yw6 = max(ca0, yw5)
    yw7 = min(gh5, yw3)
    yw8 = max(au1, yw7)
    yw9 = min(yw6, yw8)

    # Combine branches by max and min.
    # Used in later blocks: yx9.
    yx0 = max(ap1, yw9)
    yx1 = min(yw2, yx0)
    yx2 = max(ed0, yx1)
    yx3 = min(f2, du3)
    yx4 = max(kl5, yx3)
    yx5 = max(qg3, yx4)
    yx6 = min(yx2, yx5)
    yx7 = min(yv6, yx6)
    yx8 = min(yu4, yx7)
    yx9 = min(yt2, yx8)

    # Combine branches by max and min.
    # Used in later blocks: yy0, yy3, yy7, yy8, yy9.
    yy0 = max(bz6, yx9)
    yy1 = max(h0, kn1)
    yy2 = min(dr6, yy1)
    yy3 = max(eb7, yy2)
    yy4 = min(cy9, gt1)
    yy5 = max(i4, yy4)
    yy6 = min(iu9, yy5)
    yy7 = max(og0, yy6)
    yy8 = min(au1, cj0)
    yy9 = min(y2, vg6)

    # Combine branches by max and min.
    # Used in later blocks: yz0, yz4, yz5, yz7, yz8, yz9.
    yz0 = max(yy8, yy9)
    yz1 = min(cv3, kr3)
    yz2 = max(yz0, yz1)
    yz3 = min(dr6, yz2)
    yz4 = min(yy7, yz3)
    yz5 = min(t7, rh4)
    yz6 = min(p0, iz8)
    yz7 = max(dr7, yz6)
    yz8 = max(ix3, ki0)
    yz9 = max(k5, mi1)

    # Combine branches by max and min.
    # Used in later blocks: za3, za9.
    za0 = min(yz8, yz9)
    za1 = min(yz7, za0)
    za2 = min(yz5, za1)
    za3 = max(yz4, za2)
    za4 = max(cf3, tr4)
    za5 = min(tq6, za4)
    za6 = max(s4, za5)
    za7 = min(e8, qj8)
    za8 = max(kh9, za7)
    za9 = min(za6, za8)

    # Combine branches by max and min.
    # Used in later blocks: zb9.
    zb0 = max(at5, za9)
    zb1 = max(cc7, re5)
    zb2 = min(jb2, zb1)
    zb3 = min(xe6, zb2)
    zb4 = max(a7, zb3)
    zb5 = min(yz7, zb4)
    zb6 = max(gm2, zb5)
    zb7 = min(zb0, zb6)
    zb8 = max(fc9, zb7)
    zb9 = min(jg3, zb8)

    # Combine branches by max and min.
    # Used in later blocks: zc6, zc9.
    zc0 = min(za3, zb9)
    zc1 = min(yy3, zc0)
    zc2 = max(bq3, zc1)
    zc3 = min(og4, xb2)
    zc4 = max(bq1, vy0)
    zc5 = max(zc3, zc4)
    zc6 = max(hb3, tu6)
    zc7 = max(a5, zc6)
    zc8 = min(zc5, zc7)
    zc9 = min(zc2, zc8)

    # Combine branches by max and min.
    # Used in later blocks: zd0, zd4, zd9.
    zd0 = max(bm7, zc9)
    zd1 = min(jk8, kc1)
    zd2 = min(kg2, nv7)
    zd3 = max(n6, zd2)
    zd4 = max(zd1, zd3)
    zd5 = min(gt1, io5)
    zd6 = max(h0, zd5)
    zd7 = min(iv4, zd6)
    zd8 = min(ie3, ih2)
    zd9 = max(zd7, zd8)

    # Combine branches by max and min.
    # Used in later blocks: ze3, ze8, ze9.
    ze0 = min(z7, zd9)
    ze1 = min(zd4, ze0)
    ze2 = max(f3, ze1)
    ze3 = min(v6, cf0)
    ze4 = max(v0, al5)
    ze5 = max(ze3, ze4)
    ze6 = min(lr2, ze5)
    ze7 = min(ze2, ze6)
    ze8 = max(y9, ze7)
    ze9 = max(jb6, je4)

    # Combine branches by max and min.
    # Used in later blocks: zf4, zf6, zf9.
    zf0 = min(aa9, do7)
    zf1 = max(qy5, zf0)
    zf2 = min(ee4, zf1)
    zf3 = min(ze9, zf2)
    zf4 = max(dm1, zf3)
    zf5 = min(bq2, kn8)
    zf6 = max(e6, zf5)
    zf7 = max(iz7, rb5)
    zf8 = max(cy5, nm0)
    zf9 = min(zf7, zf8)

    # Combine branches by max and min.
    # Used in later blocks: zg3, zg4, zg9.
    zg0 = min(zf6, zf9)
    zg1 = min(qp8, zg0)
    zg2 = min(zf4, zg1)
    zg3 = max(c0, zg2)
    zg4 = max(q4, bp6)
    zg5 = max(n8, gt2)
    zg6 = min(t1, w8)
    zg7 = max(y3, zg6)
    zg8 = min(zg5, zg7)
    zg9 = min(yy7, zg8)

    # Combine branches by max and min.
    # Used in later blocks: zh0, zh2, zh6, zh8, zh9.
    zh0 = max(il0, zg9)
    zh1 = min(am2, ig6)
    zh2 = max(ab3, zh1)
    zh3 = min(ck4, iv0)
    zh4 = min(bv7, zh3)
    zh5 = min(zh2, zh4)
    zh6 = max(qo9, zh5)
    zh7 = max(q9, rt5)
    zh8 = min(iv6, zh7)
    zh9 = max(t6, iv4)

    # Combine branches by max and min.
    # Used in later blocks: zi8, zi9.
    zi0 = max(zh8, zh9)
    zi1 = min(zh6, zi0)
    zi2 = max(il0, zi1)
    zi3 = max(t3, ue6)
    zi4 = max(b8, bu4)
    zi5 = min(yb8, zi4)
    zi6 = min(zi3, zi5)
    zi7 = min(zi2, zi6)
    zi8 = max(b3, zi7)
    zi9 = min(ei2, ra3)

    # Combine branches by max and min.
    # Used in later blocks: zj2, zj5, zj8, zj9.
    zj0 = max(lr7, zi9)
    zj1 = min(od1, zj0)
    zj2 = max(k2, zj1)
    zj3 = min(k5, ec1)
    zj4 = min(ic2, zj3)
    zj5 = max(bu5, zj4)
    zj6 = min(i5, k6)
    zj7 = min(jy2, zj6)
    zj8 = max(co9, zj7)
    zj9 = min(pw3, xy1)

    # Linear forms: s3+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: zk0, zk9.
    zk0 = max(bn8, zj9)
    zk1 = m1 - s10
    zk2 = max(aa9, zk1)
    zk3 = min(t3, lr7)
    zk4 = max(ao5, zk3)
    zk5 = min(zk2, zk4)
    zk6 = max(lk4, zk5)
    zk7 = min(zk0, zk6)
    zk8 = min(zj8, zk7)
    zk9 = min(zj5, zk8)

    # Linear forms: s2+s3+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: zl4, zl5, zl6, zl7, zl9.
    zl0 = min(zj2, zk9)
    zl1 = min(zi8, zl0)
    zl2 = min(zh0, zl1)
    zl3 = min(zg4, zl2)
    zl4 = max(t2, zl3)
    zl5 = c4 + g1
    zl6 = min(n0, am2)
    zl7 = max(a6, zl6)
    zl8 = min(w2, zl7)
    zl9 = max(bg1, zl8)

    # Linear forms: s2+s4+s6+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: zm1, zm5, zm9.
    zm0 = min(qa0, zl9)
    zm1 = max(zl5, zm0)
    zm2 = max(dw0, to8)
    zm3 = max(e7, bp1)
    zm4 = i3 + bj2
    zm5 = min(zm3, zm4)
    zm6 = max(e9, cm2)
    zm7 = min(zm5, zm6)
    zm8 = min(zm2, zm7)
    zm9 = min(wo6, zm8)

    # Combine branches by min.
    # Used in later blocks: zn9.
    zn0 = min(zm1, zm9)
    zn1 = min(zl4, zn0)
    zn2 = min(zg3, zn1)
    zn3 = min(ze8, zn2)
    zn4 = min(zd0, zn3)
    zn5 = min(ln5, zn4)
    zn6 = min(yy0, zn5)
    zn7 = min(wz2, zn6)
    zn8 = min(ww3, zn7)
    zn9 = min(rw5, zn8)

    # Combine branches by max and min.
    # Used in later blocks: zo0, zo4, zo5, zo9.
    zo0 = max(pz9, zn9)
    zo1 = min(bo0, gi6)
    zo2 = max(ai6, zo1)
    zo3 = max(pm5, zo2)
    zo4 = min(bz6, zo3)
    zo5 = max(a9, ai9)
    zo6 = min(f8, ai6)
    zo7 = max(zo5, zo6)
    zo8 = min(ak7, zo7)
    zo9 = min(tf9, zo8)

    # Combine branches by max and min.
    # Used in later blocks: zp0, zp2, zp3, zp4, zp8, zp9.
    zp0 = max(jo0, zo9)
    zp1 = min(dg0, zp0)
    zp2 = max(ez5, zp1)
    zp3 = min(jc6, kn9)
    zp4 = max(ag8, zp3)
    zp5 = min(cb3, ey5)
    zp6 = min(oi1, zp5)
    zp7 = min(lu6, zp6)
    zp8 = max(m0, zp7)
    zp9 = max(cb4, lb4)

    # Combine branches by max and min.
    # Used in later blocks: zq1, zq6, zq9.
    zq0 = min(a9, zp9)
    zq1 = min(ab5, la6)
    zq2 = max(u0, du6)
    zq3 = min(zq1, zq2)
    zq4 = min(kx1, zq3)
    zq5 = min(vw7, zq4)
    zq6 = max(zq0, zq5)
    zq7 = min(ac1, zq3)
    zq8 = min(nq7, zq7)
    zq9 = max(aj7, zq8)

    # Linear forms: s3+s6+s9-s5.
    # Combine branches by max and min.
    # Used in later blocks: zr3, zr4, zr5, zr6, zr9.
    zr0 = min(zq6, zq9)
    zr1 = min(zp8, zr0)
    zr2 = min(zp4, zr1)
    zr3 = max(bq1, zr2)
    zr4 = max(ag7, zp4)
    zr5 = min(ch7, rq4)
    zr6 = max(uu3, zr5)
    zr7 = s3 + co6
    zr8 = min(pn3, zr7)
    zr9 = min(bf6, zr8)

    # Combine branches by max and min.
    # Used in later blocks: zt0, zt3, zt9.
    zt0 = max(zr6, zr9)
    zt1 = min(ak7, zt0)
    zt2 = min(bf8, fk6)
    zt3 = max(zt1, zt2)
    zt4 = min(ag8, nc5)
    zt5 = max(lb6, zt4)
    zt6 = min(cr0, zt5)
    zt7 = min(zt3, zt6)
    zt8 = min(eo7, zq1)
    zt9 = max(zt7, zt8)

    # Combine branches by max and min.
    # Used in later blocks: zu4, zu8, zu9.
    zu0 = min(nq6, zt9)
    zu1 = min(zr4, zu0)
    zu2 = min(zr3, zu1)
    zu3 = max(dm1, zu2)
    zu4 = max(k5, hx3)
    zu5 = min(hy9, zu4)
    zu6 = max(fk6, zu5)
    zu7 = min(zu3, zu6)
    zu8 = min(zp2, zu7)
    zu9 = min(ax8, fx0)

    # Combine branches by max and min.
    # Used in later blocks: zv7, zv8, zv9.
    zv0 = min(hd7, zu9)
    zv1 = max(f4, zv0)
    zv2 = min(no3, zv1)
    zv3 = min(el1, zv2)
    zv4 = max(e1, zv3)
    zv5 = max(cm3, uk5)
    zv6 = min(zv4, zv5)
    zv7 = max(cf8, zv6)
    zv8 = min(f0, ab5)
    zv9 = max(ca0, zv8)

    # Combine branches by max and min.
    # Used in later blocks: zw1, zw8, zw9.
    zw0 = max(jq1, zv9)
    zw1 = min(bw6, zw0)
    zw2 = min(f4, at5)
    zw3 = max(cf9, zw2)
    zw4 = min(zw1, zw3)
    zw5 = max(bq3, zw4)
    zw6 = min(u0, cq5)
    zw7 = max(y3, zw6)
    zw8 = min(zw5, zw7)
    zw9 = min(zv7, zw8)

    # Combine branches by max and min.
    # Used in later blocks: zx2, zx4, zx5, zx6, zx8, zx9.
    zx0 = max(b9, zw9)
    zx1 = min(zu8, zx0)
    zx2 = max(zo4, zx1)
    zx3 = min(ap9, kx4)
    zx4 = min(ak1, zx3)
    zx5 = max(eq5, zx4)
    zx6 = min(m0, ap9)
    zx7 = max(b0, ai9)
    zx8 = min(zx6, zx7)
    zx9 = max(et0, zx8)

    # Combine branches by max and min.
    # Used in later blocks: zy3, zy8, zy9.
    zy0 = min(kx9, zx9)
    zy1 = min(zx5, zy0)
    zy2 = max(h6, zy1)
    zy3 = min(fh0, zy2)
    zy4 = max(ag7, fo5)
    zy5 = min(fi1, gx2)
    zy6 = min(zy4, zy5)
    zy7 = min(fm2, zy6)
    zy8 = max(zy3, zy7)
    zy9 = max(bg4, fq7)

    # Combine branches by max and min.
    # Used in later blocks: zz0, zz1, zz3, zz4, zz5, zz7, zz9.
    zz0 = min(ac7, aj8)
    zz1 = min(zy9, zz0)
    zz2 = max(a9, cg3)
    zz3 = max(ht9, zz2)
    zz4 = min(an9, cc0)
    zz5 = max(k5, n0)
    zz6 = max(bf5, zz5)
    zz7 = min(mk4, zz6)
    zz8 = min(hp6, zz7)
    zz9 = max(zz4, zz8)

    # Combine branches by max and min.
    # Used in later blocks: aaa8, aaa9.
    aaa0 = min(zz3, zz9)
    aaa1 = min(m7, gw7)
    aaa2 = min(zx4, aaa1)
    aaa3 = max(aaa0, aaa2)
    aaa4 = min(zz1, aaa3)
    aaa5 = min(zy8, aaa4)
    aaa6 = max(b9, aaa5)
    aaa7 = min(px7, aaa6)
    aaa8 = max(d4, aaa7)
    aaa9 = min(em7, uf2)

    # Linear forms: s3+s7+s9+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: aab0, aab3, aab4, aab5, aab6, aab9.
    aab0 = min(c3, aaa9)
    aab1 = a4 + q7
    aab2 = min(n0, aab1)
    aab3 = max(bo7, aab2)
    aab4 = min(aab0, aab3)
    aab5 = min(mc9, mo8)
    aab6 = min(c9, ch7)
    aab7 = min(a9, aab6)
    aab8 = max(aab5, aab7)
    aab9 = max(aab4, aab8)

    # Combine branches by max and min.
    # Used in later blocks: aac2, aac3, aac4, aac5, aac6, aac7, aac9.
    aac0 = min(ep3, ht2)
    aac1 = min(aab9, aac0)
    aac2 = min(cg3, hb1)
    aac3 = max(aac1, aac2)
    aac4 = max(bo7, tc5)
    aac5 = min(eo9, aac4)
    aac6 = min(b0, c3)
    aac7 = min(ab5, aac6)
    aac8 = min(ao4, aac7)
    aac9 = min(ej2, aac8)

    # Combine branches by max and min.
    # Used in later blocks: aad9.
    aad0 = min(gl0, aac9)
    aad1 = min(aac5, aad0)
    aad2 = max(zo5, aad1)
    aad3 = min(au2, cf2)
    aad4 = max(ag8, aad3)
    aad5 = max(bb1, cc0)
    aad6 = min(aad4, aad5)
    aad7 = min(aad2, aad6)
    aad8 = min(aac3, aad7)
    aad9 = max(gk2, aad8)

    # Combine branches by max and min.
    # Used in later blocks: aae0, aae1, aae2, aae4, aae6, aae9.
    aae0 = max(t3, fd3)
    aae1 = max(fi9, aae0)
    aae2 = max(fd5, aae1)
    aae3 = min(x6, aae2)
    aae4 = min(aad9, aae3)
    aae5 = min(c3, k0)
    aae6 = min(j1, aae5)
    aae7 = min(ab5, aae6)
    aae8 = min(bo4, aae7)
    aae9 = min(kc6, aae8)

    # Combine branches by max and min.
    # Used in later blocks: aaf0, aaf1, aaf5, aaf6, aaf9.
    aaf0 = max(bg8, aae9)
    aaf1 = max(po1, aaf0)
    aaf2 = min(ey0, aaf1)
    aaf3 = max(bo4, aaf2)
    aaf4 = min(ez8, aaf3)
    aaf5 = max(aae4, aaf4)
    aaf6 = max(ai2, ez3)
    aaf7 = min(hl8, hn2)
    aaf8 = max(gw6, aaf7)
    aaf9 = min(ae1, aaf8)

    # Combine branches by max and min.
    # Used in later blocks: aag2, aag3, aag4, aag5, aag9.
    aag0 = max(b9, aaf9)
    aag1 = min(gc4, aag0)
    aag2 = max(aaf6, aag1)
    aag3 = max(hx3, uu3)
    aag4 = max(pp1, aag3)
    aag5 = max(s7, vi1)
    aag6 = max(f1, aag5)
    aag7 = max(nt4, pn7)
    aag8 = min(aag6, aag7)
    aag9 = min(aag4, aag8)

    # Combine branches by max and min.
    # Used in later blocks: aah4, aah5, aah6, aah8, aah9.
    aah0 = min(aag2, aag9)
    aah1 = min(aaf5, aah0)
    aah2 = min(aaa8, aah1)
    aah3 = min(zx2, aah2)
    aah4 = max(bb6, aah3)
    aah5 = max(g0, tc5)
    aah6 = min(fx4, aah5)
    aah7 = max(h1, fo3)
    aah8 = min(aah6, aah7)
    aah9 = max(ad3, ky6)

    # Combine branches by max and min.
    # Used in later blocks: aai2, aai3, aai9.
    aai0 = min(cd7, aah9)
    aai1 = min(aah8, aai0)
    aai2 = max(gv6, aai1)
    aai3 = max(n0, aab5)
    aai4 = max(ge8, aac6)
    aai5 = min(ad3, aai4)
    aai6 = min(aai3, aai5)
    aai7 = min(xb9, aai6)
    aai8 = max(a9, f4)
    aai9 = max(aai7, aai8)

    # Combine branches by max and min.
    # Used in later blocks: aaj0, aaj2, aaj7, aaj8, aaj9.
    aaj0 = min(ge8, zz5)
    aaj1 = max(gy1, aaj0)
    aaj2 = min(gx8, aaj1)
    aaj3 = max(b0, ek3)
    aaj4 = min(bo7, aaj3)
    aaj5 = min(kx5, aaj4)
    aaj6 = max(g6, ca0)
    aaj7 = max(aaj5, aaj6)
    aaj8 = max(ek3, mc4)
    aaj9 = min(et2, fx4)

    # Combine branches by max and min.
    # Used in later blocks: aak0, aak7, aak9.
    aak0 = max(ag7, aaj9)
    aak1 = max(d7, aak0)
    aak2 = min(aaj8, aak1)
    aak3 = min(aaj7, aak2)
    aak4 = min(aaj2, aak3)
    aak5 = min(aai9, aak4)
    aak6 = min(aai2, aak5)
    aak7 = max(b9, aak6)
    aak8 = max(f4, px5)
    aak9 = max(lx1, aak8)

    # Combine branches by max and min.
    # Used in later blocks: aal2, aal4, aal6, aal7, aal8, aal9.
    aal0 = min(px3, aak9)
    aal1 = min(aak7, aal0)
    aal2 = max(cf8, aal1)
    aal3 = min(bz8, vn0)
    aal4 = min(qk9, aal3)
    aal5 = min(cd6, hl4)
    aal6 = max(k5, cr9)
    aal7 = max(aal5, aal6)
    aal8 = min(ab5, ci3)
    aal9 = min(pp6, aal8)

    # Combine branches by max and min.
    # Used in later blocks: aam1, aam4, aam5, aam6, aam9.
    aam0 = min(aal7, aal9)
    aam1 = max(aal4, aam0)
    aam2 = min(hm5, rv4)
    aam3 = min(ku1, aam2)
    aam4 = max(er3, aam3)
    aam5 = max(a0, to0)
    aam6 = min(g6, ad4)
    aam7 = max(vn0, aam6)
    aam8 = min(ad5, aam7)
    aam9 = min(aam5, aam8)

    # Combine branches by max and min.
    # Used in later blocks: aan3, aan4, aan6, aan7, aan9.
    aan0 = min(aam4, aam9)
    aan1 = max(kh0, aan0)
    aan2 = min(aam1, aan1)
    aan3 = min(ug4, aan2)
    aan4 = max(cg3, aab4)
    aan5 = max(al1, kw9)
    aan6 = min(fh2, aan5)
    aan7 = max(it4, zw1)
    aan8 = max(l6, aan7)
    aan9 = min(aan6, aan8)

    # Linear forms: s3+s7+s8+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: aao1, aao2, aao3, aao9.
    aao0 = min(aan4, aan9)
    aao1 = max(aan3, aao0)
    aao2 = max(e4, ab5)
    aao3 = min(dj9, aao2)
    aao4 = max(h5, n0)
    aao5 = a4 + d1
    aao6 = max(m6, aao5)
    aao7 = min(aao4, aao6)
    aao8 = min(cg9, aao7)
    aao9 = min(aao3, aao8)

    # Linear forms: s4+s7+s8+s9+s10-s5, s3+s7+s8+s9+s10-s5.
    # Combine branches by max and min.
    # Used in later blocks: aap3, aap8, aap9.
    aap0 = min(g6, pn3)
    aap1 = max(ao0, aap0)
    aap2 = max(aao9, aap1)
    aap3 = e9 + f2
    aap4 = a4 + aap3
    aap5 = min(m0, aap4)
    aap6 = min(aap2, aap5)
    aap7 = min(aao1, aap6)
    aap8 = min(bf8, ez3)
    aap9 = max(aap7, aap8)

    # Combine branches by max and min.
    # Used in later blocks: aaq1, aaq8, aaq9.
    aaq0 = max(cg3, mc5)
    aaq1 = min(kx8, aaq0)
    aaq2 = min(ao4, aab0)
    aaq3 = max(aaq1, aaq2)
    aaq4 = max(aac7, aan7)
    aaq5 = min(aaq3, aaq4)
    aaq6 = min(ch7, uf5)
    aaq7 = max(aaq5, aaq6)
    aaq8 = min(dj8, aaq7)
    aaq9 = max(a0, gk2)

    # Combine branches by max and min.
    # Used in later blocks: aar0, aar3, aar4, aar5, aar6, aar9.
    aar0 = max(aaq8, aaq9)
    aar1 = min(px9, vv2)
    aar2 = max(ai4, pn7)
    aar3 = max(aar1, aar2)
    aar4 = min(jo7, th8)
    aar5 = max(ab6, hx8)
    aar6 = min(aj0, di7)
    aar7 = min(l4, cd6)
    aar8 = max(ay6, aar7)
    aar9 = min(aar6, aar8)

    # Combine branches by max and min.
    # Used in later blocks: aat5, aat8, aat9.
    aat0 = min(aai3, aar9)
    aat1 = max(hx3, aat0)
    aat2 = min(aar5, aat1)
    aat3 = min(aar4, aat2)
    aat4 = max(ag7, aat3)
    aat5 = min(jj6, kb2)
    aat6 = min(fd8, aat5)
    aat7 = max(fd3, aat6)
    aat8 = min(aat4, aat7)
    aat9 = max(g6, ek3)

    # Combine branches by max and min.
    # Used in later blocks: aau3, aau7, aau9.
    aau0 = min(xb7, aat9)
    aau1 = max(al1, aau0)
    aau2 = min(aao3, aau1)
    aau3 = max(ad3, ai4)
    aau4 = min(rv3, aau3)
    aau5 = min(aau2, aau4)
    aau6 = min(lx1, aau5)
    aau7 = max(f4, aau6)
    aau8 = min(aab3, aac6)
    aau9 = min(aau2, aau8)

    # Combine branches by max and min.
    # Used in later blocks: aav3, aav4, aav5, aav7, aav8, aav9.
    aav0 = max(a9, aau9)
    aav1 = min(dj5, gy1)
    aav2 = min(aav0, aav1)
    aav3 = min(aau7, aav2)
    aav4 = min(c7, ai6)
    aav5 = max(ey0, jk6)
    aav6 = min(aj8, gu3)
    aav7 = min(aae6, aav6)
    aav8 = max(u0, jk5)
    aav9 = min(ac3, jo3)

    # Combine branches by max and min.
    # Used in later blocks: aaw1, aaw9.
    aaw0 = min(aav8, aav9)
    aaw1 = min(aav7, aaw0)
    aaw2 = max(bg8, aaw1)
    aaw3 = min(aav5, aaw2)
    aaw4 = max(aav4, aaw3)
    aaw5 = max(aav3, aaw4)
    aaw6 = min(aat8, aaw5)
    aaw7 = min(aar3, aaw6)
    aaw8 = min(aar0, aaw7)
    aaw9 = min(aap9, aaw8)

    # Combine branches by max and min.
    # Used in later blocks: aax2, aax9.
    aax0 = min(aal2, aaw9)
    aax1 = min(aah4, aax0)
    aax2 = max(c4, aax1)
    aax3 = min(fr0, nj9)
    aax4 = min(iu2, aax3)
    aax5 = min(ag5, au2)
    aax6 = min(t9, aax5)
    aax7 = max(n8, aax6)
    aax8 = max(aax4, aax7)
    aax9 = min(ey5, aax8)

    # Combine branches by max and min.
    # Used in later blocks: aay6, aay8, aay9.
    aay0 = max(nd8, aam6)
    aay1 = max(mn8, aal6)
    aay2 = min(aay0, aay1)
    aay3 = max(ey0, aay2)
    aay4 = min(ni4, aay3)
    aay5 = min(aax9, aay4)
    aay6 = max(c7, aay5)
    aay7 = max(bq5, ge8)
    aay8 = min(n0, ad3)
    aay9 = min(aay7, aay8)

    # Combine branches by max and min.
    # Used in later blocks: aaz9.
    aaz0 = min(bq5, ne0)
    aaz1 = max(aay9, aaz0)
    aaz2 = min(aao3, aaz1)
    aaz3 = max(dj3, ru0)
    aaz4 = min(ao5, aaz3)
    aaz5 = max(ag8, aaz4)
    aaz6 = max(fm3, pb1)
    aaz7 = min(g6, aaz6)
    aaz8 = min(aaz5, aaz7)
    aaz9 = max(aaz2, aaz8)

    # Combine branches by max and min.
    # Used in later blocks: aba0, aba1, aba2, aba9.
    aba0 = min(bj6, hu4)
    aba1 = min(i2, aba0)
    aba2 = max(pb4, aav8)
    aba3 = min(ab5, pc6)
    aba4 = min(bq5, aba3)
    aba5 = min(aba2, aba4)
    aba6 = min(aba1, aba5)
    aba7 = max(qz3, aba6)
    aba8 = min(aaz9, aba7)
    aba9 = max(cl4, aba8)

    # Combine branches by max and min.
    # Used in later blocks: abb3, abb4, abb6, abb9.
    abb0 = min(ey8, pc5)
    abb1 = max(i3, abb0)
    abb2 = min(j0, abb1)
    abb3 = min(fd7, abb2)
    abb4 = max(ey7, abb3)
    abb5 = min(bq5, fv7)
    abb6 = max(dp3, abb5)
    abb7 = min(bz8, yh1)
    abb8 = max(v4, abb7)
    abb9 = min(hu8, abb8)

    # Combine branches by max and min.
    # Used in later blocks: abc3, abc7, abc9.
    abc0 = min(abb6, abb9)
    abc1 = min(abb4, abc0)
    abc2 = min(aba9, abc1)
    abc3 = max(bq9, abc2)
    abc4 = min(bj7, cr9)
    abc5 = min(aao3, abc4)
    abc6 = min(aba2, abc5)
    abc7 = max(cy5, abc6)
    abc8 = max(v4, ge8)
    abc9 = min(ch7, abc8)

    # Combine branches by max and min.
    # Used in later blocks: abd9.
    abd0 = max(cf8, cz5)
    abd1 = max(abc9, abd0)
    abd2 = max(a0, v4)
    abd3 = min(abd1, abd2)
    abd4 = min(abc7, abd3)
    abd5 = min(abc3, abd4)
    abd6 = min(aay6, abd5)
    abd7 = max(t6, abd6)
    abd8 = min(aax2, abd7)
    abd9 = max(e4, abd8)

    # Combine branches by max and min.
    # Used in later blocks: abe0, abe1, abe2, abe4, abe5, abe6, abe9.
    abe0 = max(bb6, ek2)
    abe1 = max(bb6, hk9)
    abe2 = max(w2, rw9)
    abe3 = min(de2, vo1)
    abe4 = max(s10, abe3)
    abe5 = max(e6, l5)
    abe6 = min(abe4, abe5)
    abe7 = max(vn7, abe6)
    abe8 = min(et3, tk6)
    abe9 = min(abe7, abe8)

    # Combine branches by max and min.
    # Used in later blocks: abf3, abf7, abf8, abf9.
    abf0 = min(abe2, abe9)
    abf1 = max(ai9, abf0)
    abf2 = min(abe1, abf1)
    abf3 = max(jc0, abf2)
    abf4 = max(aj0, pb4)
    abf5 = max(fq2, abf4)
    abf6 = max(db1, dp3)
    abf7 = min(abf5, abf6)
    abf8 = max(f8, dc5)
    abf9 = max(g6, k5)

    # Combine branches by max and min.
    # Used in later blocks: abg7, abg8, abg9.
    abg0 = min(abf8, abf9)
    abg1 = min(abf7, abg0)
    abg2 = min(abf3, abg1)
    abg3 = max(f7, abg2)
    abg4 = min(abe0, abg3)
    abg5 = max(ek3, abg4)
    abg6 = min(n8, abg5)
    abg7 = max(nj9, abg6)
    abg8 = min(h1, de2)
    abg9 = max(al2, yh1)

    # Combine branches by max and min.
    # Used in later blocks: abh1, abh4, abh7, abh8, abh9.
    abh0 = min(ee6, abg9)
    abh1 = min(abg8, abh0)
    abh2 = max(dp3, abh1)
    abh3 = min(ee4, abh2)
    abh4 = min(f5, n0)
    abh5 = min(bj6, abh4)
    abh6 = min(do7, abh5)
    abh7 = max(abh3, abh6)
    abh8 = min(ad5, al2)
    abh9 = min(ak1, abh8)

    # Combine branches by max and min.
    # Used in later blocks: abi1, abi8, abi9.
    abi0 = min(tk6, abh9)
    abi1 = min(gv2, aba0)
    abi2 = min(k0, abi1)
    abi3 = max(m0, abi2)
    abi4 = max(g6, go1)
    abi5 = min(f8, abi4)
    abi6 = min(nr0, abi5)
    abi7 = min(abi3, abi6)
    abi8 = max(abi0, abi7)
    abi9 = max(ew5, fx2)

    # Combine branches by max and min.
    # Used in later blocks: abj5, abj6, abj7, abj8, abj9.
    abj0 = max(aj7, rx6)
    abj1 = min(abi9, abj0)
    abj2 = min(abi8, abj1)
    abj3 = max(of7, abj2)
    abj4 = min(abh7, abj3)
    abj5 = min(f6, ed0)
    abj6 = max(abj4, abj5)
    abj7 = min(rm5, aat5)
    abj8 = max(fd3, abj7)
    abj9 = min(fi5, ng7)

    # Combine branches by max and min.
    # Used in later blocks: abk0, abk1, abk4, abk9.
    abk0 = max(j0, hz8)
    abk1 = min(gu6, abk0)
    abk2 = max(in9, abk1)
    abk3 = max(cq8, pk8)
    abk4 = min(yd4, ye7)
    abk5 = max(ey0, abk4)
    abk6 = min(abk3, abk5)
    abk7 = min(abk2, abk6)
    abk8 = min(abj9, abk7)
    abk9 = max(c7, abk8)

    # Combine branches by max and min.
    # Used in later blocks: abl4, abl7, abl8, abl9.
    abl0 = min(abj8, abk9)
    abl1 = min(abj6, abl0)
    abl2 = min(o8, ae6)
    abl3 = max(abl1, abl2)
    abl4 = max(a0, l3)
    abl5 = min(abl3, abl4)
    abl6 = min(abg7, abl5)
    abl7 = max(ag6, abl6)
    abl8 = max(fi6, oe2)
    abl9 = min(yj5, yl4)

    # Combine branches by max and min.
    # Used in later blocks: abm4, abm9.
    abm0 = min(fn4, hu5)
    abm1 = min(mz6, abm0)
    abm2 = min(k9, jl4)
    abm3 = max(v5, abm2)
    abm4 = max(abm1, abm3)
    abm5 = min(d4, at5)
    abm6 = min(ut5, abm5)
    abm7 = max(hl7, abm6)
    abm8 = min(rg2, abm7)
    abm9 = min(abm4, abm8)

    # Combine branches by max and min.
    # Used in later blocks: abn1, abn3, abn4, abn6, abn7, abn9.
    abn0 = min(abl9, abm9)
    abn1 = max(e4, abn0)
    abn2 = max(n6, ag2)
    abn3 = min(ey0, abn2)
    abn4 = max(br9, oj4)
    abn5 = max(t6, fx2)
    abn6 = max(abn4, abn5)
    abn7 = max(ab5, nz8)
    abn8 = min(fx2, abn7)
    abn9 = max(we7, abn8)

    # Combine branches by max and min.
    # Used in later blocks: abo7, abo8, abo9.
    abo0 = min(abn6, abn9)
    abo1 = min(e4, ye4)
    abo2 = max(i4, n0)
    abo3 = max(abo1, abo2)
    abo4 = min(ey4, abk4)
    abo5 = min(abo3, abo4)
    abo6 = min(abo0, abo5)
    abo7 = max(abn3, abo6)
    abo8 = min(q2, ip4)
    abo9 = max(ae7, abo4)

    # Combine branches by max and min.
    # Used in later blocks: abp0, abp1, abp7, abp8, abp9.
    abp0 = min(ac2, fe7)
    abp1 = min(w6, abp0)
    abp2 = min(ae5, abp1)
    abp3 = min(abo9, abp2)
    abp4 = max(abo8, abp3)
    abp5 = min(e1, dk9)
    abp6 = max(fx2, abp5)
    abp7 = min(abp4, abp6)
    abp8 = max(aj5, bb8)
    abp9 = max(af7, zz0)

    # Combine branches by max and min.
    # Used in later blocks: abq0, abq2, abq7, abq9.
    abq0 = min(t3, abp9)
    abq1 = min(abp8, abq0)
    abq2 = max(abp7, abq1)
    abq3 = min(ai2, pr7)
    abq4 = min(cq1, abk1)
    abq5 = max(abq3, abq4)
    abq6 = min(abn4, abq5)
    abq7 = max(j5, abq6)
    abq8 = min(g3, bb2)
    abq9 = min(w6, abq8)

    # Combine branches by max and min.
    # Used in later blocks: abr0, abr8, abr9.
    abr0 = min(ac3, abq9)
    abr1 = min(cr9, abr0)
    abr2 = min(abq7, abr1)
    abr3 = max(bt0, abr2)
    abr4 = min(abq2, abr3)
    abr5 = min(abo7, abr4)
    abr6 = min(abn1, abr5)
    abr7 = min(abl8, abr6)
    abr8 = max(g1, abr7)
    abr9 = min(g6, gv5)

    # Combine branches by max and min.
    # Used in later blocks: abt2, abt7, abt8, abt9.
    abt0 = max(bb8, cl1)
    abt1 = min(t3, abt0)
    abt2 = max(mj4, abt1)
    abt3 = max(m4, abt2)
    abt4 = min(i4, wn9)
    abt5 = min(abi1, abt4)
    abt6 = min(abt3, abt5)
    abt7 = max(a7, abt6)
    abt8 = min(bc2, hw5)
    abt9 = min(bd2, abt8)

    # Combine branches by max and min.
    # Used in later blocks: abu3, abu4, abu5, abu8, abu9.
    abu0 = max(am9, cl1)
    abu1 = min(nl2, abu0)
    abu2 = min(xi4, abu1)
    abu3 = max(f0, abu2)
    abu4 = min(abh4, abu3)
    abu5 = max(ee4, abu4)
    abu6 = min(dp3, abu5)
    abu7 = max(abt9, abu6)
    abu8 = min(f8, abu7)
    abu9 = min(nq5, abu8)

    # Combine branches by max and min.
    # Used in later blocks: abv5, abv8, abv9.
    abv0 = min(abt7, abu9)
    abv1 = max(at5, abv0)
    abv2 = min(abr9, abv1)
    abv3 = max(f0, abv2)
    abv4 = min(aah6, abh1)
    abv5 = min(ai9, ee4)
    abv6 = max(aj0, abv5)
    abv7 = max(abv4, abv6)
    abv8 = min(abv3, abv7)
    abv9 = min(a0, abj5)

    # Combine branches by max and min.
    # Used in later blocks: abw4, abw5, abw7, abw8, abw9.
    abw0 = min(h2, do2)
    abw1 = max(abv9, abw0)
    abw2 = max(abv8, abw1)
    abw3 = min(abr8, abw2)
    abw4 = max(y3, abw3)
    abw5 = max(f6, fw6)
    abw6 = max(ie6, lp5)
    abw7 = min(at5, abw6)
    abw8 = min(n0, cd4)
    abw9 = min(cp1, abw8)

    # Combine branches by max and min.
    # Used in later blocks: abx0, abx4, abx7, abx8, abx9.
    abx0 = max(abw7, abw9)
    abx1 = min(ft4, abx0)
    abx2 = max(e4, abx1)
    abx3 = min(abw5, abx2)
    abx4 = max(ag7, abx3)
    abx5 = min(cc1, fd7)
    abx6 = max(ed0, abx5)
    abx7 = min(my1, abx6)
    abx8 = min(fw1, lp5)
    abx9 = min(ec0, abw8)

    # Combine branches by max and min.
    # Used in later blocks: aby2, aby6, aby7, aby8, aby9.
    aby0 = min(of2, abx9)
    aby1 = max(fh0, aby0)
    aby2 = min(dk9, fz6)
    aby3 = min(aj0, yn3)
    aby4 = min(aby2, aby3)
    aby5 = max(cr0, aby4)
    aby6 = min(aby1, aby5)
    aby7 = min(do7, aao2)
    aby8 = max(ab5, al2)
    aby9 = min(fg4, aby8)

    # Combine branches by max and min.
    # Used in later blocks: abz2, abz3, abz4, abz9.
    abz0 = max(aby7, aby9)
    abz1 = min(aj0, abz0)
    abz2 = max(ym7, abz1)
    abz3 = max(ad3, ee4)
    abz4 = max(fh3, abz3)
    abz5 = min(dk0, ff2)
    abz6 = max(ee4, abz5)
    abz7 = min(e4, abz6)
    abz8 = max(ag8, abz7)
    abz9 = min(db1, abz8)

    # Combine branches by max and min.
    # Used in later blocks: aca4, aca8, aca9.
    aca0 = min(abz4, abz9)
    aca1 = min(abz2, aca0)
    aca2 = max(aby6, aca1)
    aca3 = min(abx8, aca2)
    aca4 = max(abx7, aca3)
    aca5 = min(qj4, rc1)
    aca6 = max(h2, aca5)
    aca7 = min(aam5, aca6)
    aca8 = max(ag8, aca7)
    aca9 = max(fu7, ll4)

    # Combine branches by max and min.
    # Used in later blocks: acb1, acb5, acb9.
    acb0 = min(aj0, ar0)
    acb1 = max(p0, acb0)
    acb2 = min(nu5, acb1)
    acb3 = min(aca9, acb2)
    acb4 = max(k9, acb3)
    acb5 = min(aca8, acb4)
    acb6 = min(do8, xu4)
    acb7 = min(aca9, acb6)
    acb8 = max(rx7, acb7)
    acb9 = min(nq8, acb8)

    # Combine branches by max and min.
    # Used in later blocks: acc9.
    acc0 = max(acb5, acb9)
    acc1 = min(hn0, ku1)
    acc2 = max(do3, acc1)
    acc3 = min(acc0, acc2)
    acc4 = min(a0, aav4)
    acc5 = max(acc3, acc4)
    acc6 = min(uf2, zl7)
    acc7 = max(aa1, acc6)
    acc8 = min(aap3, acc7)
    acc9 = min(acc5, acc8)

    # Combine branches by max and min.
    # Used in later blocks: acd3, acd4, acd8, acd9.
    acd0 = min(aca4, acc9)
    acd1 = min(fh5, tk8)
    acd2 = max(acd0, acd1)
    acd3 = min(abx4, acd2)
    acd4 = min(ac3, qb0)
    acd5 = min(ll4, nv6)
    acd6 = min(acd4, acd5)
    acd7 = max(bg8, acd6)
    acd8 = min(j1, acd7)
    acd9 = max(n6, af3)

    # Combine branches by max and min.
    # Used in later blocks: ace3, ace7, ace9.
    ace0 = min(t3, acd9)
    ace1 = min(aj0, abp1)
    ace2 = max(ace0, ace1)
    ace3 = min(ix3, yz0)
    ace4 = max(aj7, ace3)
    ace5 = min(ace2, ace4)
    ace6 = min(acd8, ace5)
    ace7 = max(acd3, ace6)
    ace8 = max(cf0, aao3)
    ace9 = min(aaf1, ace8)

    # Linear forms: s3+s4+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: acf0, acf3, acf5, acf6, acf9.
    acf0 = min(do4, ace9)
    acf1 = max(fd3, acf0)
    acf2 = min(ace7, acf1)
    acf3 = j1 - s9
    acf4 = min(ac8, acf3)
    acf5 = max(acf2, acf4)
    acf6 = max(ev4, acf5)
    acf7 = min(cg7, ei7)
    acf8 = min(acf6, acf7)
    acf9 = max(aa1, acf8)

    # Combine branches by max and min.
    # Used in later blocks: acg5, acg9.
    acg0 = min(ge9, gx8)
    acg1 = max(al2, acg0)
    acg2 = min(gy2, acg1)
    acg3 = min(hd6, acg2)
    acg4 = max(ai6, acg3)
    acg5 = min(en8, hl5)
    acg6 = max(de2, aay9)
    acg7 = min(rv5, acg6)
    acg8 = min(acg5, acg7)
    acg9 = min(acg4, acg8)

    # Combine branches by max and min.
    # Used in later blocks: ach0, ach2, ach9.
    ach0 = max(f4, acg9)
    ach1 = max(n7, xb8)
    ach2 = min(rv7, ach1)
    ach3 = max(bo0, ej4)
    ach4 = min(abe6, ach3)
    ach5 = min(tk6, ach4)
    ach6 = min(ach2, ach5)
    ach7 = max(ep2, ach6)
    ach8 = min(aak0, ach7)
    ach9 = min(ach0, ach8)

    # Combine branches by max and min.
    # Used in later blocks: aci0, aci1, aci3, aci9.
    aci0 = max(ai9, ach9)
    aci1 = max(k5, ek3)
    aci2 = max(m6, bo0)
    aci3 = min(ad7, aci2)
    aci4 = min(aci1, aci3)
    aci5 = max(e1, aci4)
    aci6 = min(de2, ev0)
    aci7 = min(aci5, aci6)
    aci8 = min(ae2, er2)
    aci9 = min(aci7, aci8)

    # Combine branches by max and min.
    # Used in later blocks: acj2, acj7, acj8, acj9.
    acj0 = min(ra2, vc5)
    acj1 = max(aci9, acj0)
    acj2 = max(abr9, acj1)
    acj3 = max(n0, aci3)
    acj4 = min(eu7, acj3)
    acj5 = min(ga6, acj4)
    acj6 = min(abh9, acj5)
    acj7 = max(e1, acj6)
    acj8 = max(ad5, fz2)
    acj9 = min(ca5, fg7)

    # Combine branches by max and min.
    # Used in later blocks: ack7, ack8, ack9.
    ack0 = min(fu7, hl6)
    ack1 = min(acj9, ack0)
    ack2 = min(acj8, ack1)
    ack3 = max(fw9, ack2)
    ack4 = max(fk6, wk8)
    ack5 = min(ack3, ack4)
    ack6 = min(acj7, ack5)
    ack7 = max(f8, ack6)
    ack8 = max(do2, ev1)
    ack9 = min(abf7, abh4)

    # Combine branches by max and min.
    # Used in later blocks: acl9.
    acl0 = min(e1, ag7)
    acl1 = max(dc4, acl0)
    acl2 = min(gf6, acl1)
    acl3 = min(acg5, acl2)
    acl4 = min(ack9, acl3)
    acl5 = max(fq2, acl4)
    acl6 = min(ack8, acl5)
    acl7 = min(ack7, acl6)
    acl8 = min(acj2, acl7)
    acl9 = min(aci0, acl8)

    # Combine branches by max and min.
    # Used in later blocks: acm0, acm3, acm4, acm5, acm8, acm9.
    acm0 = max(cf8, acl9)
    acm1 = min(nl6, abx0)
    acm2 = max(eu8, acm1)
    acm3 = max(bv4, pw2)
    acm4 = min(mp0, acm3)
    acm5 = min(acm2, acm4)
    acm6 = min(ej6, er5)
    acm7 = min(acm5, acm6)
    acm8 = max(a9, acm7)
    acm9 = max(al2, gz5)

    # Combine branches by max and min.
    # Used in later blocks: acn6, acn8, acn9.
    acn0 = min(gw5, aah8)
    acn1 = max(gv6, acn0)
    acn2 = min(acm9, acn1)
    acn3 = min(acm8, acn2)
    acn4 = max(ai6, acn3)
    acn5 = min(acm0, acn4)
    acn6 = max(f6, acn5)
    acn7 = max(cg3, acm5)
    acn8 = min(fi4, acn7)
    acn9 = min(mr0, qw5)

    # Combine branches by max and min.
    # Used in later blocks: aco0, aco8, aco9.
    aco0 = max(fk7, acn9)
    aco1 = max(d1, ga3)
    aco2 = min(ra9, aco1)
    aco3 = min(fd6, aco2)
    aco4 = min(eq9, aco3)
    aco5 = max(an9, aco4)
    aco6 = min(ap9, aco5)
    aco7 = min(aco0, aco6)
    aco8 = max(g6, aco7)
    aco9 = max(aj0, fo0)

    # Combine branches by max and min.
    # Used in later blocks: acp6, acp7, acp8, acp9.
    acp0 = min(er7, fm0)
    acp1 = min(aco9, acp0)
    acp2 = max(fi0, acp1)
    acp3 = min(zz1, acp2)
    acp4 = min(aco8, acp3)
    acp5 = min(acn8, acp4)
    acp6 = max(ed0, acp5)
    acp7 = min(c3, j5)
    acp8 = min(fg0, acp7)
    acp9 = min(ad8, acb1)

    # Combine branches by max and min.
    # Used in later blocks: acq1, acq4, acq8, acq9.
    acq0 = max(zz4, acp9)
    acq1 = max(acp8, acq0)
    acq2 = max(eu5, acq1)
    acq3 = max(ad7, cc0)
    acq4 = max(e1, l9)
    acq5 = min(acq3, acq4)
    acq6 = max(j5, acq5)
    acq7 = min(acq2, acq6)
    acq8 = max(k9, acq7)
    acq9 = max(ca6, cc0)

    # Combine branches by max and min.
    # Used in later blocks: acr1, acr8, acr9.
    acr0 = min(aj0, ge2)
    acr1 = max(l6, acr0)
    acr2 = min(d3, ar2)
    acr3 = min(al2, acr2)
    acr4 = min(gh8, acr3)
    acr5 = min(acr1, acr4)
    acr6 = max(er3, acr5)
    acr7 = min(acq9, acr6)
    acr8 = max(h2, acr7)
    acr9 = min(h7, av8)

    # Combine branches by max and min.
    # Used in later blocks: act2, act3, act9.
    act0 = max(d3, acr9)
    act1 = min(aby2, act0)
    act2 = max(zt3, act1)
    act3 = max(an9, ei6)
    act4 = min(en2, th6)
    act5 = max(cg3, act4)
    act6 = min(act3, act5)
    act7 = min(act2, act6)
    act8 = max(do2, act7)
    act9 = min(zx8, act8)

    # Combine branches by max and min.
    # Used in later blocks: acu6, acu8, acu9.
    acu0 = min(acr8, act9)
    acu1 = min(acq8, acu0)
    acu2 = max(d4, acu1)
    acu3 = min(i3, en1)
    acu4 = max(an9, acu3)
    acu5 = min(acu2, acu4)
    acu6 = max(a0, acu5)
    acu7 = min(ke4, te0)
    acu8 = min(fg6, acu7)
    acu9 = min(al5, aaf1)

    # Combine branches by max and min.
    # Used in later blocks: acv3, acv9.
    acv0 = max(acu8, acu9)
    acv1 = min(abj7, acv0)
    acv2 = max(fd3, acv1)
    acv3 = max(r3, qb0)
    acv4 = min(oj5, acv3)
    acv5 = min(aaw1, acv4)
    acv6 = max(bg8, acv5)
    acv7 = min(ey5, acv6)
    acv8 = max(c7, acv7)
    acv9 = min(acv2, acv8)

    # Combine branches by max and min.
    # Used in later blocks: acw4, acw5, acw6, acw9.
    acw0 = min(acu6, acv9)
    acw1 = min(acp6, acw0)
    acw2 = min(acn6, acw1)
    acw3 = min(acf9, acw2)
    acw4 = max(c4, acw3)
    acw5 = max(ia9, acf5)
    acw6 = max(bo0, fn4)
    acw7 = min(eq8, acw6)
    acw8 = min(acj9, acw7)
    acw9 = max(abx8, acw8)

    # Combine branches by max and min.
    # Used in later blocks: acx2, acx3, acx4, acx9.
    acx0 = max(f8, acv3)
    acx1 = min(acw9, acx0)
    acx2 = max(f6, acx1)
    acx3 = max(a0, h2)
    acx4 = max(h7, ki8)
    acx5 = min(bo1, acx4)
    acx6 = max(acx3, acx5)
    acx7 = min(i3, fv8)
    acx8 = max(ai9, acx7)
    acx9 = min(acx6, acx8)

    # Combine branches by max and min.
    # Used in later blocks: acy1, acy2, acy3, acy9.
    acy0 = min(acx2, acx9)
    acy1 = max(ai2, acy0)
    acy2 = max(eo8, mk3)
    acy3 = min(i3, hl4)
    acy4 = min(fg6, acy3)
    acy5 = max(ka2, acy4)
    acy6 = max(ee4, er3)
    acy7 = min(acy5, acy6)
    acy8 = min(hm6, ack9)
    acy9 = max(acy7, acy8)

    # Combine branches by max and min.
    # Used in later blocks: acz8, acz9.
    acz0 = min(acy2, acy9)
    acz1 = min(acy1, acz0)
    acz2 = max(ez3, acz1)
    acz3 = max(w2, vn0)
    acz4 = min(acz2, acz3)
    acz5 = min(acw5, acz4)
    acz6 = min(acw4, acz5)
    acz7 = min(abw4, acz6)
    acz8 = min(abl7, acz7)
    acz9 = max(b9, e3)

    # Combine branches by max and min.
    # Used in later blocks: ada0, ada5, ada9.
    ada0 = max(acz8, acz9)
    ada1 = max(h2, acq9)
    ada2 = max(g1, rz9)
    ada3 = min(ada1, ada2)
    ada4 = max(bc7, ada3)
    ada5 = max(m7, hi7)
    ada6 = min(i3, ada5)
    ada7 = max(ar0, do3)
    ada8 = max(ada6, ada7)
    ada9 = min(ada4, ada8)

    # Combine branches by max and min.
    # Used in later blocks: adb0, adb7, adb8, adb9.
    adb0 = min(qu0, ada9)
    adb1 = min(n8, ak4)
    adb2 = min(t2, io8)
    adb3 = max(h0, adb2)
    adb4 = min(c2, adb3)
    adb5 = max(adb1, adb4)
    adb6 = min(pg4, adb5)
    adb7 = min(adb0, adb6)
    adb8 = max(aa7, adb7)
    adb9 = max(iv8, pg6)

    # Combine branches by max and min.
    # Used in later blocks: adc2, adc5, adc6, adc8, adc9.
    adc0 = min(adb8, adb9)
    adc1 = min(om3, adc0)
    adc2 = max(gr2, adc1)
    adc3 = max(ia1, od8)
    adc4 = min(pj9, adc3)
    adc5 = max(bz0, adc4)
    adc6 = min(kc7, abq9)
    adc7 = min(ak4, jk5)
    adc8 = min(adc6, adc7)
    adc9 = max(b9, bt0)

    # Combine branches by max and min.
    # Used in later blocks: add0, add7, add8, add9.
    add0 = max(adc8, adc9)
    add1 = max(al1, ey0)
    add2 = min(bt0, add1)
    add3 = max(bo4, add2)
    add4 = max(bt0, adc6)
    add5 = min(add3, add4)
    add6 = min(abn7, add5)
    add7 = max(br9, add6)
    add8 = min(co8, abk0)
    add9 = min(ak4, cq1)

    # Combine branches by max and min.
    # Used in later blocks: ade5, ade8, ade9.
    ade0 = min(add8, add9)
    ade1 = max(ab6, ade0)
    ade2 = min(aj8, cx3)
    ade3 = min(bz7, gu2)
    ade4 = min(ade2, ade3)
    ade5 = min(ade1, ade4)
    ade6 = min(co9, hz8)
    ade7 = max(ai4, ade6)
    ade8 = min(ey1, ade7)
    ade9 = min(zr5, ade8)

    # Combine branches by max and min.
    # Used in later blocks: adf2, adf9.
    adf0 = min(cf0, nc9)
    adf1 = max(ade9, adf0)
    adf2 = max(ey0, ade8)
    adf3 = min(x3, pg9)
    adf4 = max(am4, adf3)
    adf5 = min(adf2, adf4)
    adf6 = min(adf1, adf5)
    adf7 = min(ade5, adf6)
    adf8 = min(add7, adf7)
    adf9 = min(add0, adf8)

    # Combine branches by max and min.
    # Used in later blocks: adg2, adg3, adg4, adg7, adg9.
    adg0 = min(adc5, adf9)
    adg1 = min(adc2, adg0)
    adg2 = max(g1, adg1)
    adg3 = min(j5, hl7)
    adg4 = max(ne8, adg3)
    adg5 = max(i4, adg4)
    adg6 = min(abm4, adg5)
    adg7 = max(p0, adg6)
    adg8 = min(r3, bq3)
    adg9 = max(cq5, adg8)

    # Linear forms: s1+s2+s7+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: adh4, adh5, adh6, adh8, adh9.
    adh0 = min(k5, adg9)
    adh1 = max(g5, adh0)
    adh2 = min(adg7, adh1)
    adh3 = max(i1, adh2)
    adh4 = min(yl0, adh3)
    adh5 = max(y6, il1)
    adh6 = min(aa2, adh5)
    adh7 = max(cz1, op1)
    adh8 = min(gr4, adh7)
    adh9 = i3 + jr8

    # Combine branches by max and min.
    # Used in later blocks: adi5, adi7, adi8, adi9.
    adi0 = min(av2, adh9)
    adi1 = min(adh8, adi0)
    adi2 = min(xj6, adi1)
    adi3 = max(bb7, adi2)
    adi4 = min(wl6, adi3)
    adi5 = max(bc9, adi4)
    adi6 = min(bj5, adi1)
    adi7 = max(a6, adi6)
    adi8 = max(ac1, op6)
    adi9 = max(h2, gr4)

    # Combine branches by max and min.
    # Used in later blocks: adj0, adj1, adj5, adj6, adj8, adj9.
    adj0 = min(yc6, adi9)
    adj1 = min(xw5, adj0)
    adj2 = max(adi8, adj1)
    adj3 = min(adi7, adj2)
    adj4 = min(adi5, adj3)
    adj5 = max(au1, adj4)
    adj6 = min(wk2, yg3)
    adj7 = min(gv8, adj6)
    adj8 = max(op6, adj7)
    adj9 = min(hw3, xz7)

    # Linear forms: s3+s4+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: adk1, adk7, adk9.
    adk0 = max(ib9, adj9)
    adk1 = am3 + bb8
    adk2 = max(da6, adk1)
    adk3 = min(adk0, adk2)
    adk4 = min(be5, adk3)
    adk5 = min(adj8, adk4)
    adk6 = min(adj5, adk5)
    adk7 = max(aw8, adk6)
    adk8 = min(ov7, adj6)
    adk9 = max(adk1, adk8)

    # Combine branches by max and min.
    # Used in later blocks: adl3, adl4, adl5, adl7, adl9.
    adl0 = max(j0, al0)
    adl1 = max(op1, adl0)
    adl2 = min(s9, adl1)
    adl3 = min(of7, adl2)
    adl4 = min(gr4, xn5)
    adl5 = max(co6, adl4)
    adl6 = min(adl3, adl5)
    adl7 = max(xr2, xz7)
    adl8 = max(adl6, adl7)
    adl9 = min(hw3, adl8)

    # Combine branches by max and min.
    # Used in later blocks: adm3, adm9.
    adm0 = min(op1, xx5)
    adm1 = min(dg4, adm0)
    adm2 = max(adl9, adm1)
    adm3 = min(pb6, yc9)
    adm4 = max(hw5, adh9)
    adm5 = min(wp5, adm4)
    adm6 = min(adm3, adm5)
    adm7 = max(nl5, adm6)
    adm8 = min(adm2, adm7)
    adm9 = min(adk9, adm8)

    # Combine branches by max and min.
    # Used in later blocks: adn1, adn5, adn6, adn7, adn9.
    adn0 = min(adk7, adm9)
    adn1 = max(ou7, adn0)
    adn2 = min(w4, al1)
    adn3 = min(yz8, adn2)
    adn4 = max(a7, adn3)
    adn5 = min(bc9, adn4)
    adn6 = max(cz5, op1)
    adn7 = min(vf8, adn6)
    adn8 = min(oz0, adn7)
    adn9 = max(bb7, adn8)

    # Combine branches by max and min.
    # Used in later blocks: ado3, ado8, ado9.
    ado0 = max(cp1, cp7)
    ado1 = min(ak4, ado0)
    ado2 = max(hw5, ado1)
    ado3 = min(wl6, ado2)
    ado4 = min(adn9, ado3)
    ado5 = max(adn5, ado4)
    ado6 = max(or6, adk1)
    ado7 = min(ado5, ado6)
    ado8 = max(cz5, ado7)
    ado9 = max(i3, pt0)

    # Combine branches by max and min.
    # Used in later blocks: adp2, adp5, adp6, adp9.
    adp0 = max(fv4, mq9)
    adp1 = min(tn2, adp0)
    adp2 = max(bt3, adp1)
    adp3 = min(au2, mr9)
    adp4 = min(adp2, adp3)
    adp5 = max(aw8, adp4)
    adp6 = max(j2, br4)
    adp7 = max(t9, cp1)
    adp8 = min(dg1, adp7)
    adp9 = max(adp6, adp8)

    # Combine branches by max and min.
    # Used in later blocks: adq2, adq6, adq7, adq8, adq9.
    adq0 = max(m0, kh3)
    adq1 = min(dy2, adq0)
    adq2 = min(adp9, adq1)
    adq3 = min(cq0, adq2)
    adq4 = min(adp5, adq3)
    adq5 = min(ado9, adq4)
    adq6 = max(g1, adq5)
    adq7 = min(hy6, xv8)
    adq8 = max(am2, op1)
    adq9 = min(nv7, adq8)

    # Combine branches by max and min.
    # Used in later blocks: adr3, adr9.
    adr0 = min(adq7, adq9)
    adr1 = max(a0, dl9)
    adr2 = max(adr0, adr1)
    adr3 = max(bj6, op6)
    adr4 = min(adk1, adr3)
    adr5 = max(f1, adr4)
    adr6 = max(yt8, adr5)
    adr7 = min(adr2, adr6)
    adr8 = min(adq6, adr7)
    adr9 = min(ado8, adr8)

    # Combine branches by max and min.
    # Used in later blocks: adt1, adt2, adt3, adt5, adt6, adt8, adt9.
    adt0 = min(adn1, adr9)
    adt1 = max(bb4, adt0)
    adt2 = max(i3, x3)
    adt3 = min(au2, adt2)
    adt4 = min(bm2, adt3)
    adt5 = max(a7, adt4)
    adt6 = max(aw7, ou9)
    adt7 = min(dg2, adt6)
    adt8 = max(bd5, adt7)
    adt9 = max(nr9, rx8)

    # Combine branches by max and min.
    # Used in later blocks: adu7, adu8, adu9.
    adu0 = min(adt8, adt9)
    adu1 = max(bb7, adu0)
    adu2 = min(ado3, adu1)
    adu3 = min(wb1, adu2)
    adu4 = max(bc9, adu3)
    adu5 = min(adt5, adu4)
    adu6 = min(ot0, adu5)
    adu7 = max(d7, adu6)
    adu8 = min(a7, xx5)
    adu9 = max(bb7, bd0)

    # Combine branches by max and min.
    # Used in later blocks: adv3, adv9.
    adv0 = min(ace3, adu9)
    adv1 = max(au1, adv0)
    adv2 = min(hw3, adv1)
    adv3 = max(am2, xq0)
    adv4 = min(yz5, adv3)
    adv5 = max(adv2, adv4)
    adv6 = min(adu8, adv5)
    adv7 = min(or9, adv6)
    adv8 = max(bm7, adv7)
    adv9 = min(adu7, adv8)

    # Combine branches by max and min.
    # Used in later blocks: adw1, adw2, adw3, adw4, adw5, adw7, adw9.
    adw0 = max(aw8, adv9)
    adw1 = min(adt1, adw0)
    adw2 = min(bg5, adw1)
    adw3 = min(i7, adw2)
    adw4 = max(aan7, acf3)
    adw5 = min(be6, adw4)
    adw6 = max(cl8, jr8)
    adw7 = min(adw5, adw6)
    adw8 = min(y9, be1)
    adw9 = max(i3, adw8)

    # Combine branches by max and min.
    # Used in later blocks: adx7, adx9.
    adx0 = max(adw7, adw9)
    adx1 = max(adw3, adx0)
    adx2 = min(w2, adx1)
    adx3 = max(be6, dy0)
    adx4 = min(cf0, adx3)
    adx5 = max(bw4, adx4)
    adx6 = max(adx2, adx5)
    adx7 = min(n6, adx6)
    adx8 = min(ie8, pd2)
    adx9 = min(le6, adx8)

    # Combine branches by max and min.
    # Used in later blocks: ady1, ady5, ady7, ady9.
    ady0 = min(adb7, adx9)
    ady1 = max(adx7, ady0)
    ady2 = min(v6, adw2)
    ady3 = max(be0, bh9)
    ady4 = max(adw5, ady3)
    ady5 = max(ady2, ady4)
    ady6 = min(v6, wd3)
    ady7 = max(bg8, ady6)
    ady8 = max(v5, al5)
    ady9 = min(gm3, ady8)

    # Combine branches by max and min.
    # Used in later blocks: adz9.
    adz0 = min(lh2, ady9)
    adz1 = max(ar5, adz0)
    adz2 = max(jm4, lf0)
    adz3 = min(adz1, adz2)
    adz4 = min(ady7, adz3)
    adz5 = max(y9, adz4)
    adz6 = min(gv1, adz5)
    adz7 = min(ady5, adz6)
    adz8 = min(ady1, adz7)
    adz9 = max(adh6, adz8)

    # Combine branches by max and min.
    # Used in later blocks: aea1, aea3, aea6, aea9.
    aea0 = min(adh4, adz9)
    aea1 = max(s3, aea0)
    aea2 = max(hx7, pl2)
    aea3 = max(pe5, aea2)
    aea4 = min(cq5, mg0)
    aea5 = max(a7, aea4)
    aea6 = min(mb4, nq5)
    aea7 = min(am4, aea6)
    aea8 = min(aea5, aea7)
    aea9 = max(cz5, aea8)

    # Combine branches by max and min.
    # Used in later blocks: aeb0, aeb1, aeb8, aeb9.
    aeb0 = max(ai3, am9)
    aeb1 = min(aea9, aeb0)
    aeb2 = max(bm7, pu7)
    aeb3 = min(aeb1, aeb2)
    aeb4 = min(aea3, aeb3)
    aeb5 = min(aea1, aeb4)
    aeb6 = min(pj3, aeb5)
    aeb7 = min(adg2, aeb6)
    aeb8 = max(f0, aeb7)
    aeb9 = max(u0, co6)

    # Linear forms: s3+s4+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: aec0, aec1, aec4, aec9.
    aec0 = max(my1, aeb9)
    aec1 = bb8 + bf7
    aec2 = max(ai4, aec1)
    aec3 = max(pu0, aec2)
    aec4 = min(aec0, aec3)
    aec5 = min(dp3, ou6)
    aec6 = max(ai4, op6)
    aec7 = min(bb2, bj7)
    aec8 = min(aec6, aec7)
    aec9 = max(aec5, aec8)

    # Combine branches by max and min.
    # Used in later blocks: aed0, aed1, aed4, aed8, aed9.
    aed0 = max(aec4, aec9)
    aed1 = max(bm7, jt1)
    aed2 = min(f0, co5)
    aed3 = max(a5, aed2)
    aed4 = max(ia9, aed3)
    aed5 = min(ox4, aed4)
    aed6 = min(oy0, pq7)
    aed7 = min(yn3, aed6)
    aed8 = max(aed5, aed7)
    aed9 = max(a5, ar6)

    # Combine branches by max and min.
    # Used in later blocks: aee7, aee8, aee9.
    aee0 = min(bk3, aed9)
    aee1 = max(pq7, aee0)
    aee2 = min(aed8, aee1)
    aee3 = max(ox2, aee2)
    aee4 = min(aed1, aee3)
    aee5 = min(aed0, aee4)
    aee6 = min(aeb8, aee5)
    aee7 = max(t6, aee6)
    aee8 = min(bb6, th8)
    aee9 = min(ae7, ni5)

    # Combine branches by max and min.
    # Used in later blocks: aef4, aef5, aef8, aef9.
    aef0 = min(jk3, aee9)
    aef1 = min(q2, ab1)
    aef2 = max(n6, aef1)
    aef3 = max(aef0, aef2)
    aef4 = min(bu9, aef3)
    aef5 = min(pw5, aeb1)
    aef6 = min(ia7, nd8)
    aef7 = min(aef5, aef6)
    aef8 = max(cf2, aef7)
    aef9 = min(d5, k0)

    # Combine branches by max and min.
    # Used in later blocks: aeg0, aeg4, aeg6, aeg8, aeg9.
    aeg0 = min(aw7, aef9)
    aeg1 = min(lu3, aeg0)
    aeg2 = min(aef8, aeg1)
    aeg3 = max(aee9, aeg2)
    aeg4 = max(aef4, aeg3)
    aeg5 = max(c7, nh9)
    aeg6 = min(zk0, aeg5)
    aeg7 = min(pb5, aeg6)
    aeg8 = max(bn8, aeg7)
    aeg9 = min(ey4, aeg8)

    # Combine branches by max and min.
    # Used in later blocks: aeh1, aeh6, aeh7, aeh8, aeh9.
    aeh0 = max(k5, jv8)
    aeh1 = min(dl9, aal6)
    aeh2 = min(pf7, aeh1)
    aeh3 = min(aeh0, aeh2)
    aeh4 = max(bx8, aeh3)
    aeh5 = min(aeg9, aeh4)
    aeh6 = max(ey0, aeh5)
    aeh7 = max(e4, zk0)
    aeh8 = min(fi8, aeh7)
    aeh9 = min(nd6, aeh8)

    # Combine branches by max and min.
    # Used in later blocks: aei4, aei5, aei9.
    aei0 = max(jf7, aeh9)
    aei1 = max(b9, kc8)
    aei2 = min(pe7, aei1)
    aei3 = min(aei0, aei2)
    aei4 = max(bn7, aei3)
    aei5 = min(kc8, pf7)
    aei6 = min(ea0, wg3)
    aei7 = min(bn9, aei6)
    aei8 = min(pg8, aei7)
    aei9 = max(kg1, aei8)

    # Combine branches by max and min.
    # Used in later blocks: aej0, aej1, aej4, aej9.
    aej0 = max(aei5, aei9)
    aej1 = min(j9, jh4)
    aej2 = min(ai4, aej1)
    aej3 = max(af7, aej2)
    aej4 = min(j9, jh8)
    aej5 = min(t9, jh4)
    aej6 = min(aej4, aej5)
    aej7 = max(pd9, aej6)
    aej8 = min(aej3, aej7)
    aej9 = max(n6, aej8)

    # Combine branches by max and min.
    # Used in later blocks: aek9.
    aek0 = min(jg7, ye7)
    aek1 = max(ab6, aek0)
    aek2 = max(ac1, ap1)
    aek3 = min(aek1, aek2)
    aek4 = min(aej9, aek3)
    aek5 = min(aej0, aek4)
    aek6 = min(ia3, nd7)
    aek7 = min(aek5, aek6)
    aek8 = min(aei4, aek7)
    aek9 = min(aeh6, aek8)

    # Combine branches by max and min.
    # Used in later blocks: ael1, ael2, ael3, ael4, ael5, ael6, ael9.
    ael0 = min(aeg4, aek9)
    ael1 = max(aee8, ael0)
    ael2 = max(bw4, ij0)
    ael3 = min(ii0, mg5)
    ael4 = min(cc7, rd3)
    ael5 = min(bf8, cf5)
    ael6 = max(m6, ne1)
    ael7 = min(ael5, ael6)
    ael8 = min(ael4, ael7)
    ael9 = min(nu8, ael8)

    # Combine branches by max and min.
    # Used in later blocks: aem2, aem7, aem9.
    aem0 = max(k9, bn7)
    aem1 = max(ael9, aem0)
    aem2 = max(ab6, nx0)
    aem3 = min(aed9, aem2)
    aem4 = min(aem1, aem3)
    aem5 = min(ael3, aem4)
    aem6 = min(ael2, aem5)
    aem7 = max(bm7, aem6)
    aem8 = max(a5, ai8)
    aem9 = min(ma3, aem8)

    # Combine branches by max and min.
    # Used in later blocks: aen1, aen2, aen7, aen9.
    aen0 = max(v0, xb8)
    aen1 = max(d5, nd8)
    aen2 = min(aj0, an0)
    aen3 = min(aen1, aen2)
    aen4 = min(aen0, aen3)
    aen5 = max(k9, aen4)
    aen6 = min(aem9, aen5)
    aen7 = max(dg3, aen6)
    aen8 = max(cg3, aem2)
    aen9 = min(aed9, aen8)

    # Combine branches by max and min.
    # Used in later blocks: aeo0, aeo2, aeo5, aeo9.
    aeo0 = max(au2, aen9)
    aeo1 = min(hh1, lz2)
    aeo2 = max(ce8, aeo1)
    aeo3 = min(e8, cc1)
    aeo4 = max(g1, ak7)
    aeo5 = max(aeo3, aeo4)
    aeo6 = max(c8, an0)
    aeo7 = min(hp8, aeo6)
    aeo8 = min(aeo5, aeo7)
    aeo9 = min(qh8, aeo8)

    # Combine branches by max and min.
    # Used in later blocks: aep7, aep9.
    aep0 = min(aeo2, aeo9)
    aep1 = min(aeo0, aep0)
    aep2 = min(aen7, aep1)
    aep3 = max(e4, aep2)
    aep4 = max(am6, gk2)
    aep5 = min(eh7, ki5)
    aep6 = min(zr6, aep5)
    aep7 = max(aae0, aep6)
    aep8 = min(aep4, aep7)
    aep9 = min(aep3, aep8)

    # Combine branches by max and min.
    # Used in later blocks: aeq0, aeq5, aeq6, aeq8, aeq9.
    aeq0 = max(cf2, aep9)
    aeq1 = max(f8, ak4)
    aeq2 = min(am4, aeq1)
    aeq3 = min(cf3, go1)
    aeq4 = min(eq9, aeq3)
    aeq5 = max(aeq2, aeq4)
    aeq6 = min(aj7, em1)
    aeq7 = min(vn0, aeq6)
    aeq8 = max(aj0, aeq7)
    aeq9 = min(ka8, aeq8)

    # Combine branches by max and min.
    # Used in later blocks: aer9.
    aer0 = min(aeq5, aeq9)
    aer1 = max(cz5, aer0)
    aer2 = min(jg4, nm0)
    aer3 = max(cj0, aer2)
    aer4 = min(aer1, aer3)
    aer5 = min(aeq0, aer4)
    aer6 = min(aem7, aer5)
    aer7 = min(ael1, aer6)
    aer8 = min(aee7, aer7)
    aer9 = max(ia9, aer8)

    # Combine branches by max and min.
    # Used in later blocks: aet2, aet7, aet9.
    aet0 = max(fk6, aeh7)
    aet1 = max(gb4, aet0)
    aet2 = min(c7, aet1)
    aet3 = min(kb3, ade8)
    aet4 = max(c6, aet3)
    aet5 = min(nc9, aet4)
    aet6 = min(ml2, of0)
    aet7 = max(bn8, aet6)
    aet8 = min(vx4, aet7)
    aet9 = max(aet5, aet8)

    # Combine branches by max and min.
    # Used in later blocks: aeu4, aeu5, aeu6, aeu9.
    aeu0 = max(ae7, aeh8)
    aeu1 = min(adf2, aeu0)
    aeu2 = min(aet9, aeu1)
    aeu3 = min(ni9, aeu2)
    aeu4 = min(nk6, ol5)
    aeu5 = max(aeu3, aeu4)
    aeu6 = max(cy7, add8)
    aeu7 = min(ab1, ag5)
    aeu8 = min(lo1, aeu7)
    aeu9 = max(kc0, aeu8)

    # Combine branches by max and min.
    # Used in later blocks: aev3, aev4, aev9.
    aev0 = max(lq2, aeu9)
    aev1 = min(aeu6, aev0)
    aev2 = min(aeu5, aev1)
    aev3 = max(ia9, aev2)
    aev4 = max(ak1, no2)
    aev5 = min(yk4, aev4)
    aev6 = min(bh1, aev5)
    aev7 = max(y3, aev6)
    aev8 = min(cm3, aev7)
    aev9 = max(adw4, aev8)

    # Combine branches by max and min.
    # Used in later blocks: aew2, aew7, aew9.
    aew0 = min(ez1, aaf0)
    aew1 = max(c4, aew0)
    aew2 = min(mr1, pk7)
    aew3 = max(cd3, aew2)
    aew4 = min(aew1, aew3)
    aew5 = min(aev9, aew4)
    aew6 = min(aev3, aew5)
    aew7 = max(aet2, aew6)
    aew8 = min(nm9, qd9)
    aew9 = max(t2, aew8)

    # Combine branches by max and min.
    # Used in later blocks: aex1, aex3, aex4, aex7, aex9.
    aex0 = min(ez3, aew9)
    aex1 = min(aew7, aex0)
    aex2 = min(ir7, ly9)
    aex3 = max(a7, aex2)
    aex4 = max(e8, l4)
    aex5 = min(ma9, aex4)
    aex6 = max(cj0, aex5)
    aex7 = min(dj4, ld5)
    aex8 = max(a5, aex7)
    aex9 = min(aex6, aex8)

    # Combine branches by max and min.
    # Used in later blocks: aey9.
    aey0 = min(aex3, aex9)
    aey1 = max(ag8, aey0)
    aey2 = max(f0, th2)
    aey3 = min(aj7, hp8)
    aey4 = max(h7, aey3)
    aey5 = min(jt1, ud0)
    aey6 = min(aey4, aey5)
    aey7 = min(aey2, aey6)
    aey8 = min(aey1, aey7)
    aey9 = max(aex1, aey8)

    # Combine branches by max and min.
    # Used in later blocks: aez1, aez2, aez3, aez6, aez9.
    aez0 = min(ie4, yd3)
    aez1 = max(a7, aez0)
    aez2 = min(al2, ay6)
    aez3 = min(vf9, aez2)
    aez4 = min(adh8, aez3)
    aez5 = min(xj5, aez4)
    aez6 = max(a6, aez5)
    aez7 = max(fx6, adk1)
    aez8 = min(hw3, aez7)
    aez9 = max(xk5, aez8)

    # Combine branches by max and min.
    # Used in later blocks: afa6, afa7, afa8, afa9.
    afa0 = max(al4, aez9)
    afa1 = max(al4, au7)
    afa2 = min(adj1, afa1)
    afa3 = max(xl2, afa2)
    afa4 = min(afa0, afa3)
    afa5 = min(aez6, afa4)
    afa6 = max(yh1, afa5)
    afa7 = max(e9, ld4)
    afa8 = max(aec1, afa7)
    afa9 = max(au7, abt8)

    # Combine branches by max and min.
    # Used in later blocks: afb5, afb9.
    afb0 = max(ao5, abg8)
    afb1 = min(xq2, afb0)
    afb2 = min(afa9, afb1)
    afb3 = min(afa8, afb2)
    afb4 = min(xl1, afb3)
    afb5 = max(dl9, afb4)
    afb6 = min(de2, op3)
    afb7 = min(gw0, afb6)
    afb8 = min(adn7, afb7)
    afb9 = max(g0, afb8)

    # Combine branches by max and min.
    # Used in later blocks: afc1, afc5, afc6, afc7, afc9.
    afc0 = max(hw3, adn6)
    afc1 = max(cp6, afc0)
    afc2 = min(afb9, afc1)
    afc3 = min(afb5, afc2)
    afc4 = min(afa6, afc3)
    afc5 = max(dp3, afc4)
    afc6 = min(g0, bf9)
    afc7 = max(a6, aec1)
    afc8 = min(afc6, afc7)
    afc9 = max(bj6, afc8)

    # Combine branches by max and min.
    # Used in later blocks: afd1, afd4, afd7, afd8, afd9.
    afd0 = min(ao5, afc9)
    afd1 = max(ee4, afd0)
    afd2 = max(gr4, adk1)
    afd3 = max(hw3, op1)
    afd4 = min(afd2, afd3)
    afd5 = max(bc2, afd4)
    afd6 = min(adu8, afd5)
    afd7 = max(t9, afd6)
    afd8 = max(dm8, adi8)
    afd9 = min(xz1, afd8)

    # Combine branches by max and min.
    # Used in later blocks: afe5, afe7, afe8, afe9.
    afe0 = min(dm6, afd9)
    afe1 = max(hw3, afe0)
    afe2 = min(afd7, afe1)
    afe3 = max(cm3, afe2)
    afe4 = min(afd1, afe3)
    afe5 = min(afc5, afe4)
    afe6 = min(lu9, yd0)
    afe7 = min(afe5, afe6)
    afe8 = max(cm3, afe7)
    afe9 = max(da5, adg4)

    # Combine branches by max and min.
    # Used in later blocks: aff1, aff4, aff9.
    aff0 = min(jv8, afe9)
    aff1 = max(i4, aff0)
    aff2 = min(ne7, oj1)
    aff3 = min(aff1, aff2)
    aff4 = max(bx8, aff3)
    aff5 = min(ab1, aff4)
    aff6 = max(bq3, aff5)
    aff7 = min(bw6, aff6)
    aff8 = min(afe8, aff7)
    aff9 = max(s3, aff8)

    # Combine branches by max and min.
    # Used in later blocks: afg0, afg7, afg9.
    afg0 = max(ay6, bm7)
    afg1 = min(aen2, afg0)
    afg2 = max(ca0, afg1)
    afg3 = max(ar6, hx0)
    afg4 = min(ael4, afg3)
    afg5 = max(a5, afg4)
    afg6 = min(afg2, afg5)
    afg7 = min(ael3, afg6)
    afg8 = min(cf3, ul3)
    afg9 = max(cr0, afg8)

    # Combine branches by max and min.
    # Used in later blocks: afh1, afh9.
    afh0 = min(afg7, afg9)
    afh1 = max(bm7, afh0)
    afh2 = max(mc8, aen9)
    afh3 = max(cr2, ml5)
    afh4 = max(b9, j0)
    afh5 = min(u0, afh4)
    afh6 = max(bb6, afh5)
    afh7 = min(uf6, afh6)
    afh8 = min(afh3, afh7)
    afh9 = min(afh2, afh8)

    # Combine branches by max and min.
    # Used in later blocks: afi4, afi6, afi7, afi8, afi9.
    afi0 = min(cr6, afh9)
    afi1 = min(afh1, afi0)
    afi2 = min(aff9, afi1)
    afi3 = min(g1, bm7)
    afi4 = max(afi2, afi3)
    afi5 = min(ak2, mg6)
    afi6 = max(cr3, afi5)
    afi7 = max(ce8, kr9)
    afi8 = max(la8, aem9)
    afi9 = max(e2, an0)

    # Combine branches by max and min.
    # Used in later blocks: afj3, afj9.
    afj0 = min(ci4, afi9)
    afj1 = max(u0, afj0)
    afj2 = min(ch7, la6)
    afj3 = max(a7, afj2)
    afj4 = max(cr0, afj3)
    afj5 = min(afj1, afj4)
    afj6 = min(afi8, afj5)
    afj7 = min(afi7, afj6)
    afj8 = min(afg7, afj7)
    afj9 = min(afi6, afj8)

    # Combine branches by max and min.
    # Used in later blocks: afk2, afk4, afk5, afk9.
    afk0 = max(g1, afj9)
    afk1 = min(afi4, afk0)
    afk2 = max(bz6, afk1)
    afk3 = min(aez1, afk2)
    afk4 = min(vn0, vx5)
    afk5 = min(gx6, vv8)
    afk6 = min(ml4, afk5)
    afk7 = max(afk4, afk6)
    afk8 = max(afk3, afk7)
    afk9 = min(aen7, afk8)

    # Combine branches by max and min.
    # Used in later blocks: afl0, afl4, afl6, afl9.
    afl0 = max(lb6, afk9)
    afl1 = min(j1, aea6)
    afl2 = max(bf6, afl1)
    afl3 = min(bc9, afl2)
    afl4 = max(qw0, afl3)
    afl5 = min(f8, pn0)
    afl6 = max(uu4, afl5)
    afl7 = min(cg3, zr9)
    afl8 = max(afk4, afl7)
    afl9 = max(aap8, afl8)

    # Combine branches by max and min.
    # Used in later blocks: afm2, afm3, afm7, afm9.
    afm0 = min(afl6, afl9)
    afm1 = min(afl4, afm0)
    afm2 = max(lc1, afm1)
    afm3 = max(s3, zp3)
    afm4 = max(cf8, afm3)
    afm5 = max(d7, ml7)
    afm6 = min(afm4, afm5)
    afm7 = max(bq4, afm6)
    afm8 = max(f8, ez3)
    afm9 = min(ed0, afm8)

    # Combine branches by max and min.
    # Used in later blocks: afn2, afn5, afn7, afn9.
    afn0 = min(afm7, afm9)
    afn1 = min(cg3, lw7)
    afn2 = max(afn0, afn1)
    afn3 = min(ed0, je9)
    afn4 = max(i1, afn3)
    afn5 = min(ay6, lv8)
    afn6 = min(hz9, afn5)
    afn7 = max(ui6, afn6)
    afn8 = min(uj2, afn7)
    afn9 = min(afn4, afn8)

    # Combine branches by max and min.
    # Used in later blocks: afo0, afo1, afo2, afo4, afo5, afo7, afo8, afo9.
    afo0 = max(cm3, afn9)
    afo1 = min(du3, mh6)
    afo2 = max(f4, cf8)
    afo3 = min(f8, ez3)
    afo4 = max(s3, dm1)
    afo5 = max(afo3, afo4)
    afo6 = max(cf9, rh0)
    afo7 = min(oh1, afo6)
    afo8 = max(aa9, afo2)
    afo9 = min(d7, afo8)

    # Combine branches by max and min.
    # Used in later blocks: afp2, afp9.
    afp0 = min(afo7, afo9)
    afp1 = max(bq3, tn9)
    afp2 = max(afp0, afp1)
    afp3 = max(afo5, afp2)
    afp4 = min(afo2, afp3)
    afp5 = max(afo1, afp4)
    afp6 = min(afo0, afp5)
    afp7 = min(jd0, afp6)
    afp8 = min(afn2, afp7)
    afp9 = max(s3, afp8)

    # Combine branches by max and min.
    # Used in later blocks: afq4, afq5, afq9.
    afq0 = min(afm2, afp9)
    afq1 = min(afl0, afq0)
    afq2 = min(bf6, px0)
    afq3 = max(dm1, afq2)
    afq4 = max(afq1, afq3)
    afq5 = min(ce4, zt0)
    afq6 = max(p0, hx8)
    afq7 = min(afj3, afq6)
    afq8 = min(aet7, afq7)
    afq9 = min(mj6, afq8)

    # Combine branches by max and min.
    # Used in later blocks: afr0, afr3, afr4, afr9.
    afr0 = max(afq5, afq9)
    afr1 = max(k5, ge4)
    afr2 = min(aex4, afr1)
    afr3 = min(di7, afr2)
    afr4 = max(dv5, afr3)
    afr5 = max(ah3, qv6)
    afr6 = max(ap3, ay6)
    afr7 = min(mk2, afr6)
    afr8 = max(e2, afr7)
    afr9 = min(afr5, afr8)

    # Combine branches by max and min.
    # Used in later blocks: aft5, aft6, aft8, aft9.
    aft0 = min(afr4, afr9)
    aft1 = min(aag4, aft0)
    aft2 = max(hx3, aft1)
    aft3 = min(fp8, aft2)
    aft4 = min(afr0, aft3)
    aft5 = max(c8, aft4)
    aft6 = max(k9, bm7)
    aft7 = min(ai4, bz5)
    aft8 = max(hl4, aft7)
    aft9 = max(cb3, cf3)

    # Combine branches by max and min.
    # Used in later blocks: afu5, afu8, afu9.
    afu0 = min(aft8, aft9)
    afu1 = min(ael4, afu0)
    afu2 = max(aft6, afu1)
    afu3 = min(aeo5, afu2)
    afu4 = max(lb4, afu3)
    afu5 = min(bb6, afu4)
    afu6 = min(hx7, aav7)
    afu7 = min(ph3, afu6)
    afu8 = max(bg8, afu7)
    afu9 = min(bw6, acf3)

    # Combine branches by max and min.
    # Used in later blocks: afv9.
    afv0 = max(fq9, afu9)
    afv1 = min(j0, afv0)
    afv2 = min(ah0, fa5)
    afv3 = max(afv1, afv2)
    afv4 = min(ey5, afv3)
    afv5 = min(afu8, afv4)
    afv6 = max(afu5, afv5)
    afv7 = min(eq4, rh7)
    afv8 = max(aeb0, afv7)
    afv9 = min(afv6, afv8)

    # Combine branches by max and min.
    # Used in later blocks: afw1, afw4, afw8, afw9.
    afw0 = min(afk2, afv9)
    afw1 = max(bq1, afw0)
    afw2 = max(ag8, mj4)
    afw3 = min(ak8, kx0)
    afw4 = max(dm1, afw3)
    afw5 = min(vx1, afw4)
    afw6 = min(zp0, afw5)
    afw7 = min(afw2, afw6)
    afw8 = max(bz6, afw7)
    afw9 = min(w2, vz8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: afx4, afx5, afx9.
    afx0 = max(bf6, afw9)
    afx1 = min(y3, fn8)
    afx2 = min(afx0, afx1)
    afx3 = max(a6, afx2)
    afx4 = min(e9, ab5)
    afx5 = max(ai9, afx4)
    afx6 = pz8 - cd6
    afx7 = min(afx5, afx6)
    afx8 = max(dm1, afx7)
    afx9 = min(afx3, afx8)

    # Combine branches by max and min.
    # Used in later blocks: afy0, afy2, afy3, afy6, afy7, afy8, afy9.
    afy0 = max(b9, afx9)
    afy1 = min(bg2, afy0)
    afy2 = max(ab5, jq1)
    afy3 = max(cg3, dm1)
    afy4 = min(afy2, afy3)
    afy5 = min(afy1, afy4)
    afy6 = max(cn4, afy5)
    afy7 = min(ai4, cf3)
    afy8 = min(ch9, afy7)
    afy9 = min(ch5, afy8)

    # Combine branches by max and min.
    # Used in later blocks: afz7, afz8, afz9.
    afz0 = max(am4, afy9)
    afz1 = min(az6, afn5)
    afz2 = min(afz0, afz1)
    afz3 = max(ai3, afz2)
    afz4 = min(cb2, hj7)
    afz5 = max(a7, afz4)
    afz6 = min(afz3, afz5)
    afz7 = max(ag8, afz6)
    afz8 = max(s3, fn1)
    afz9 = min(cg9, uf1)

    # Combine branches by max and min.
    # Used in later blocks: aga9.
    aga0 = min(ak1, afz9)
    aga1 = max(ab6, aga0)
    aga2 = min(afz8, aga1)
    aga3 = max(er3, aga2)
    aga4 = max(ai3, jk5)
    aga5 = min(en9, aga4)
    aga6 = min(aab0, aga5)
    aga7 = max(aac2, aga6)
    aga8 = min(kx7, aga7)
    aga9 = min(aga3, aga8)

    # Combine branches by max and min.
    # Used in later blocks: agb3, agb9.
    agb0 = min(afz7, aga9)
    agb1 = min(afy6, agb0)
    agb2 = min(afw8, agb1)
    agb3 = max(gk2, agb2)
    agb4 = max(hl4, aaf6)
    agb5 = min(act3, agb4)
    agb6 = min(aae1, agb5)
    agb7 = min(afo8, agb6)
    agb8 = min(acq4, agb7)
    agb9 = min(fp7, agb8)

    # Combine branches by max and min.
    # Used in later blocks: agc0, agc2, agc4, agc5, agc7, agc9.
    agc0 = max(al7, agb9)
    agc1 = max(cd1, ael5)
    agc2 = max(ec1, gc3)
    agc3 = min(bb0, agc2)
    agc4 = min(agc1, agc3)
    agc5 = max(e8, hx8)
    agc6 = min(ch1, agc5)
    agc7 = min(agc4, agc6)
    agc8 = min(afy7, agc7)
    agc9 = max(fk6, agc8)

    # Combine branches by max and min.
    # Used in later blocks: agd6, agd7, agd9.
    agd0 = min(acy3, agc7)
    agd1 = max(cc0, agd0)
    agd2 = min(e8, gd6)
    agd3 = max(ag9, agd2)
    agd4 = min(agd1, agd3)
    agd5 = min(agc9, agd4)
    agd6 = max(k9, agd5)
    agd7 = max(cj0, afr3)
    agd8 = min(acq9, agc5)
    agd9 = min(ht1, agd8)

    # Combine branches by max and min.
    # Used in later blocks: age0, age2, age3, age7, age9.
    age0 = min(ag9, nl4)
    age1 = max(afy9, age0)
    age2 = max(agd9, age1)
    age3 = min(l4, cp0)
    age4 = min(ge5, age3)
    age5 = min(cd2, age4)
    age6 = max(a5, hx3)
    age7 = max(age5, age6)
    age8 = min(m6, az2)
    age9 = max(ca0, age8)

    # Combine branches by max and min.
    # Used in later blocks: agf5, agf9.
    agf0 = min(age7, age9)
    agf1 = min(age2, agf0)
    agf2 = min(agd7, agf1)
    agf3 = min(ti1, agf2)
    agf4 = min(agd6, agf3)
    agf5 = max(bm7, agf4)
    agf6 = min(jr1, ly7)
    agf7 = max(bz8, agf6)
    agf8 = min(jg1, agf7)
    agf9 = min(ci9, agf8)

    # Combine branches by max and min.
    # Used in later blocks: agg1, agg5, agg8, agg9.
    agg0 = min(agf5, agf9)
    agg1 = max(ag7, agg0)
    agg2 = min(cf8, cg3)
    agg3 = max(ca0, agg2)
    agg4 = min(an9, agg3)
    agg5 = max(uf1, agg4)
    agg6 = min(b6, gk3)
    agg7 = min(ch6, agg6)
    agg8 = min(cf5, agg7)
    agg9 = max(ag8, am4)

    # Combine branches by max and min.
    # Used in later blocks: agh9.
    agh0 = max(agg8, agg9)
    agh1 = min(agg5, agh0)
    agh2 = min(ch4, agh1)
    agh3 = max(d4, agh2)
    agh4 = max(mm9, aal8)
    agh5 = min(dk1, mm6)
    agh6 = max(yr4, agh5)
    agh7 = min(agh4, agh6)
    agh8 = max(bz6, agh7)
    agh9 = min(agh3, agh8)

    # Combine branches by max and min.
    # Used in later blocks: agi9.
    agi0 = max(cz5, agh9)
    agi1 = min(abj8, aep7)
    agi2 = min(agi0, agi1)
    agi3 = min(agg1, agi2)
    agi4 = min(agc0, agi3)
    agi5 = min(agb3, agi4)
    agi6 = min(afw1, agi5)
    agi7 = min(aft5, agi6)
    agi8 = min(afq4, agi7)
    agi9 = max(c4, agi8)

    # Combine branches by max and min.
    # Used in later blocks: agj0, agj3, agj4, agj5, agj7, agj9.
    agj0 = max(hr8, xb0)
    agj1 = min(fo4, ia4)
    agj2 = max(n0, agj1)
    agj3 = min(dp6, agj2)
    agj4 = min(f0, agj3)
    agj5 = max(ax8, act3)
    agj6 = min(agj4, agj5)
    agj7 = max(ap2, agj6)
    agj8 = min(cv2, agj7)
    agj9 = min(me5, agj8)

    # Combine branches by max and min.
    # Used in later blocks: agk3, agk6, agk9.
    agk0 = max(f6, agj9)
    agk1 = min(agj0, agk0)
    agk2 = max(e1, agk1)
    agk3 = min(y9, agk2)
    agk4 = min(u8, pr3)
    agk5 = min(p0, gm3)
    agk6 = max(agk4, agk5)
    agk7 = min(ad4, aw8)
    agk8 = max(i5, agk7)
    agk9 = min(pt4, agk8)

    # Combine branches by max and min.
    # Used in later blocks: agl1, agl4, agl7, agl9.
    agl0 = max(cl1, cm7)
    agl1 = max(agk9, agl0)
    agl2 = min(v0, yk3)
    agl3 = min(agl1, agl2)
    agl4 = max(at5, agl3)
    agl5 = min(agk6, agl4)
    agl6 = max(ar6, agl5)
    agl7 = max(agk3, agl6)
    agl8 = max(cm3, fn4)
    agl9 = max(ib4, agl8)

    # Linear forms: s1+s4+s6+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: agm0, agm6, agm9.
    agm0 = g0 + ah0
    agm1 = max(of7, agm0)
    agm2 = min(afp2, agm1)
    agm3 = min(agl9, agm2)
    agm4 = max(ad4, agm3)
    agm5 = min(agl7, agm4)
    agm6 = max(b9, agm5)
    agm7 = max(k5, vn0)
    agm8 = min(agm6, agm7)
    agm9 = min(agi9, agm8)

    # Combine branches by max and min.
    # Used in later blocks: agn2, agn3, agn4, agn6, agn9.
    agn0 = min(aey9, agm9)
    agn1 = min(aer9, agn0)
    agn2 = max(s4, agn1)
    agn3 = max(s3, cj1)
    agn4 = max(i4, jv6)
    agn5 = min(dl9, agn4)
    agn6 = min(vj2, agn5)
    agn7 = min(jt5, aej1)
    agn8 = min(aeu9, agn7)
    agn9 = max(n4, agn8)

    # Combine branches by max and min.
    # Used in later blocks: ago1, ago3, ago8, ago9.
    ago0 = min(ib0, agn9)
    ago1 = max(n6, ago0)
    ago2 = min(i6, ia2)
    ago3 = max(bg0, ago2)
    ago4 = max(yr1, zy9)
    ago5 = min(s1, ago4)
    ago6 = min(dz2, fc9)
    ago7 = min(aev4, ago6)
    ago8 = max(ago5, ago7)
    ago9 = min(ap1, jn2)

    # Combine branches by max and min.
    # Used in later blocks: agp7, agp9.
    agp0 = max(bf1, ago9)
    agp1 = min(ago8, agp0)
    agp2 = min(ago3, agp1)
    agp3 = min(ago1, agp2)
    agp4 = max(agn6, agp3)
    agp5 = min(fa4, aff1)
    agp6 = min(agp4, agp5)
    agp7 = max(i3, agp6)
    agp8 = min(fc9, li9)
    agp9 = min(jn7, agp8)

    # Combine branches by max and min.
    # Used in later blocks: agq6, agq9.
    agq0 = max(acf3, agp9)
    agq1 = min(bb4, gm3)
    agq2 = max(s2, agq1)
    agq3 = min(ap1, agq2)
    agq4 = min(agq0, agq3)
    agq5 = max(t2, agq4)
    agq6 = max(fx5, lr2)
    agq7 = max(ao5, agq6)
    agq8 = min(aj7, agq7)
    agq9 = min(agq5, agq8)

    # Combine branches by max and min.
    # Used in later blocks: agr1, agr9.
    agr0 = max(bw5, agq9)
    agr1 = max(g5, m1)
    agr2 = min(k6, bm1)
    agr3 = max(d7, agr2)
    agr4 = min(h8, yj6)
    agr5 = min(agr3, agr4)
    agr6 = max(au1, agr5)
    agr7 = min(agr1, agr6)
    agr8 = min(agr0, agr7)
    agr9 = min(aff4, agr8)

    # Combine branches by max and min.
    # Used in later blocks: agt1, agt4, agt8, agt9.
    agt0 = min(agp7, agr9)
    agt1 = max(agn3, agt0)
    agt2 = min(ad8, mx6)
    agt3 = max(pk5, agt2)
    agt4 = min(aae2, agt3)
    agt5 = max(cy7, aew2)
    agt6 = min(dz2, agt5)
    agt7 = min(ni9, agt6)
    agt8 = max(aeu4, agt7)
    agt9 = min(bu5, aax9)

    # Combine branches by max and min.
    # Used in later blocks: agu9.
    agu0 = min(lo4, aeg9)
    agu1 = max(agt9, agu0)
    agu2 = max(h6, nd8)
    agu3 = min(mn9, agu2)
    agu4 = min(bo4, agu3)
    agu5 = min(aeg8, agu4)
    agu6 = max(ey0, agu5)
    agu7 = min(agu1, agu6)
    agu8 = min(agt8, agu7)
    agu9 = max(agt4, agu8)

    # Combine branches by max and min.
    # Used in later blocks: agv0, agv1, agv3, agv5, agv6, agv7, agv8, agv9.
    agv0 = min(fx4, rm3)
    agv1 = min(an0, aal8)
    agv2 = min(agv0, agv1)
    agv3 = max(bz8, agv2)
    agv4 = min(h6, aj7)
    agv5 = min(agv3, agv4)
    agv6 = min(ix5, abu3)
    agv7 = max(tq4, agv6)
    agv8 = max(wg2, agv7)
    agv9 = min(abb3, agv8)

    # Combine branches by max and min.
    # Used in later blocks: agw5, agw7, agw9.
    agw0 = min(m4, ph2)
    agw1 = min(di5, agw0)
    agw2 = min(aen1, agw1)
    agw3 = max(agv9, agw2)
    agw4 = min(acm3, agw3)
    agw5 = max(agv5, agw4)
    agw6 = min(ey4, aef5)
    agw7 = max(m0, agw6)
    agw8 = min(au2, jc6)
    agw9 = max(ag8, agw8)

    # Combine branches by max and min.
    # Used in later blocks: agx6, agx8, agx9.
    agx0 = max(ai8, cp6)
    agx1 = max(ab7, cg3)
    agx2 = min(agx0, agx1)
    agx3 = min(agw9, agx2)
    agx4 = min(agw7, agx3)
    agx5 = min(agw5, agx4)
    agx6 = max(cf2, agx5)
    agx7 = min(cp1, aab6)
    agx8 = max(yt3, agx7)
    agx9 = min(ch7, ael6)

    # Combine branches by max and min.
    # Used in later blocks: agy9.
    agy0 = min(agv1, agx9)
    agy1 = min(acm3, agy0)
    agy2 = max(bn7, agy1)
    agy3 = min(ii2, agy2)
    agy4 = max(f1, agy3)
    agy5 = min(agx8, agy4)
    agy6 = min(agx6, agy5)
    agy7 = min(agu9, agy6)
    agy8 = min(agt1, agy7)
    agy9 = max(ia9, agy8)

    # Combine branches by max and min.
    # Used in later blocks: agz1, agz2, agz4, agz5, agz9.
    agz0 = min(cq1, gm3)
    agz1 = max(or2, agz0)
    agz2 = min(xh8, agz1)
    agz3 = min(j2, ac6)
    agz4 = min(om0, agz3)
    agz5 = max(x6, ja7)
    agz6 = min(bd4, gm3)
    agz7 = min(agz5, agz6)
    agz8 = max(j2, agz7)
    agz9 = min(ai2, agz8)

    # Combine branches by max and min.
    # Used in later blocks: aha3, aha9.
    aha0 = max(v0, agz9)
    aha1 = min(aw8, aha0)
    aha2 = max(o7, aha1)
    aha3 = min(n6, aha2)
    aha4 = min(oq8, aha3)
    aha5 = max(agz4, aha4)
    aha6 = min(b8, j2)
    aha7 = max(ai2, aha6)
    aha8 = min(aha5, aha7)
    aha9 = max(c7, aha8)

    # Combine branches by max and min.
    # Used in later blocks: ahb2, ahb4, ahb5, ahb7, ahb8, ahb9.
    ahb0 = max(aw8, bp3)
    ahb1 = max(gm3, kh0)
    ahb2 = min(ahb0, ahb1)
    ahb3 = min(uz7, ahb2)
    ahb4 = max(al5, ahb3)
    ahb5 = max(ii6, aha3)
    ahb6 = min(i4, u8)
    ahb7 = max(i3, ahb6)
    ahb8 = max(bt6, ahb7)
    ahb9 = min(aej4, ahb8)

    # Combine branches by max and min.
    # Used in later blocks: ahc4, ahc9.
    ahc0 = min(ahb5, ahb9)
    ahc1 = min(ahb4, ahc0)
    ahc2 = min(aha9, ahc1)
    ahc3 = min(agz2, ahc2)
    ahc4 = max(fk5, ahc3)
    ahc5 = max(r3, adt3)
    ahc6 = min(eg5, hx0)
    ahc7 = min(ahc5, ahc6)
    ahc8 = max(nf0, ahc7)
    ahc9 = min(h1, ahc8)

    # Combine branches by max and min.
    # Used in later blocks: ahd9.
    ahd0 = max(ey0, ahc9)
    ahd1 = max(bn7, adg7)
    ahd2 = max(cf2, adg3)
    ahd3 = min(a9, ahd2)
    ahd4 = min(ahd1, ahd3)
    ahd5 = min(ahd0, ahd4)
    ahd6 = max(i4, ahd5)
    ahd7 = min(aeh9, ahd6)
    ahd8 = min(ahc4, ahd7)
    ahd9 = max(y3, ahd8)

    # Combine branches by max and min.
    # Used in later blocks: ahe3, ahe8, ahe9.
    ahe0 = max(an0, my1)
    ahe1 = min(ahd9, ahe0)
    ahe2 = min(agy9, ahe1)
    ahe3 = max(bb6, ahe2)
    ahe4 = max(bb6, pw0)
    ahe5 = max(ne1, ahe4)
    ahe6 = min(aeg0, ahe5)
    ahe7 = min(aba1, ahe6)
    ahe8 = max(aef4, ahe7)
    ahe9 = min(m4, ac8)

    # Combine branches by max and min.
    # Used in later blocks: ahf3, ahf5, ahf9.
    ahf0 = max(pv9, ahe9)
    ahf1 = min(ng7, ahf0)
    ahf2 = min(abq0, ahf1)
    ahf3 = min(acf6, ahf2)
    ahf4 = max(bx8, kx1)
    ahf5 = max(b9, w2)
    ahf6 = min(dz2, ahf5)
    ahf7 = min(ahf4, ahf6)
    ahf8 = min(abp0, ahf7)
    ahf9 = min(jk7, ahf8)

    # Combine branches by max and min.
    # Used in later blocks: ahg0, ahg1, ahg2, ahg3, ahg8, ahg9.
    ahg0 = max(ahf3, ahf9)
    ahg1 = max(io2, abl9)
    ahg2 = max(t6, ahg1)
    ahg3 = max(j2, y3)
    ahg4 = min(bd4, cl1)
    ahg5 = max(ahg3, ahg4)
    ahg6 = min(agq6, ahg5)
    ahg7 = min(al5, xh7)
    ahg8 = max(ahg6, ahg7)
    ahg9 = min(ab3, agn4)

    # Combine branches by max and min.
    # Used in later blocks: ahh5, ahh9.
    ahh0 = min(iz2, ahg9)
    ahh1 = min(je4, ahh0)
    ahh2 = min(ahg8, ahh1)
    ahh3 = max(bb6, ahh2)
    ahh4 = max(c2, zz1)
    ahh5 = min(ac8, ahh4)
    ahh6 = min(hu9, zl9)
    ahh7 = max(ahh5, ahh6)
    ahh8 = min(zh2, ahh7)
    ahh9 = min(ahh3, ahh8)

    # Combine branches by max and min.
    # Used in later blocks: ahi2, ahi9.
    ahi0 = max(n4, ahh9)
    ahi1 = min(ahg2, ahi0)
    ahi2 = max(b9, ahi1)
    ahi3 = min(lu4, nc9)
    ahi4 = max(bb6, ahi3)
    ahi5 = min(hz7, ni0)
    ahi6 = min(ct1, ahi5)
    ahi7 = max(bg0, ahi6)
    ahi8 = min(ahi4, ahi7)
    ahi9 = max(bn6, ahi8)

    # Combine branches by max and min.
    # Used in later blocks: ahj5, ahj9.
    ahj0 = max(t6, abr0)
    ahj1 = max(bt1, ahj0)
    ahj2 = min(dx0, ahj1)
    ahj3 = min(ahi9, ahj2)
    ahj4 = max(fr0, ahh5)
    ahj5 = max(f3, bb6)
    ahj6 = max(jl2, ahj5)
    ahj7 = min(it8, ahj6)
    ahj8 = min(ahj4, ahj7)
    ahj9 = max(ahj3, ahj8)

    # Combine branches by max and min.
    # Used in later blocks: ahk8, ahk9.
    ahk0 = min(cr6, aeh1)
    ahk1 = max(bx8, ahk0)
    ahk2 = min(ahf5, ahk1)
    ahk3 = max(ey0, ahk2)
    ahk4 = min(ahj9, ahk3)
    ahk5 = min(ahi2, ahk4)
    ahk6 = min(ahg0, ahk5)
    ahk7 = min(ahe8, ahk6)
    ahk8 = max(t2, ahk7)
    ahk9 = min(rx4, ace3)

    # Combine branches by max and min.
    # Used in later blocks: ahl5, ahl6, ahl9.
    ahl0 = min(oi5, ahk9)
    ahl1 = max(ab6, ahl0)
    ahl2 = min(un9, abt2)
    ahl3 = max(kq6, ahl2)
    ahl4 = min(ahl1, ahl3)
    ahl5 = max(b3, ahl4)
    ahl6 = max(aw8, pu4)
    ahl7 = min(tm3, xi7)
    ahl8 = max(ab6, ahl7)
    ahl9 = min(rx8, ahl8)

    # Combine branches by max and min.
    # Used in later blocks: ahm9.
    ahm0 = min(ahl6, ahl9)
    ahm1 = min(rp7, ahm0)
    ahm2 = max(oo0, ahm1)
    ahm3 = min(o7, w4)
    ahm4 = max(cz5, ahm3)
    ahm5 = min(ahm2, ahm4)
    ahm6 = min(ahl5, ahm5)
    ahm7 = max(f0, ahm6)
    ahm8 = min(hw7, td9)
    ahm9 = min(ahm7, ahm8)

    # Combine branches by max and min.
    # Used in later blocks: ahn0, ahn1, ahn5, ahn8, ahn9.
    ahn0 = max(f6, ahm9)
    ahn1 = max(c7, ih4)
    ahn2 = min(km6, pt3)
    ahn3 = min(x3, ec1)
    ahn4 = max(br4, ahn3)
    ahn5 = max(ahn2, ahn4)
    ahn6 = min(ig4, ih2)
    ahn7 = max(c7, ahn6)
    ahn8 = min(rr1, ahn7)
    ahn9 = max(bt4, gh2)

    # Combine branches by max and min.
    # Used in later blocks: aho0, aho3, aho9.
    aho0 = max(i4, bt3)
    aho1 = min(b3, aho0)
    aho2 = min(i4, bb8)
    aho3 = max(aj4, aho2)
    aho4 = max(aho1, aho3)
    aho5 = min(ahn9, aho4)
    aho6 = max(ai4, aho5)
    aho7 = min(ahn8, aho6)
    aho8 = min(ahn5, aho7)
    aho9 = min(ahn1, aho8)

    # Combine branches by max and min.
    # Used in later blocks: ahp6, ahp9.
    ahp0 = max(aa7, aho9)
    ahp1 = max(b3, p6)
    ahp2 = min(od7, ahp1)
    ahp3 = max(m0, bw0)
    ahp4 = max(ahp2, ahp3)
    ahp5 = min(ahp0, ahp4)
    ahp6 = max(g1, ahp5)
    ahp7 = max(by2, jd7)
    ahp8 = max(bn6, xi1)
    ahp9 = min(ahp7, ahp8)

    # Combine branches by max and min.
    # Used in later blocks: ahq9.
    ahq0 = max(bq9, ahp9)
    ahq1 = max(c4, bx4)
    ahq2 = min(by5, ahq1)
    ahq3 = min(oq8, ahq2)
    ahq4 = min(ahq0, ahq3)
    ahq5 = max(b3, ahq4)
    ahq6 = min(be0, fd0)
    ahq7 = max(bq0, ahq6)
    ahq8 = min(ahq5, ahq7)
    ahq9 = max(h0, ahq8)

    # Combine branches by max and min.
    # Used in later blocks: ahr4, ahr6, ahr7, ahr8, ahr9.
    ahr0 = min(jr8, lg2)
    ahr1 = max(i3, ahr0)
    ahr2 = min(j3, ek3)
    ahr3 = min(ahr1, ahr2)
    ahr4 = max(be0, ahr3)
    ahr5 = min(x4, agz1)
    ahr6 = min(ahr4, ahr5)
    ahr7 = min(bv0, cl5)
    ahr8 = min(v6, cq1)
    ahr9 = max(bu9, ahr8)

    # Combine branches by max and min.
    # Used in later blocks: aht9.
    aht0 = min(cp5, ahr9)
    aht1 = min(ahr7, aht0)
    aht2 = max(ahr6, aht1)
    aht3 = max(a7, lq7)
    aht4 = min(aht2, aht3)
    aht5 = max(i3, aht4)
    aht6 = min(hx3, lr2)
    aht7 = min(aht5, aht6)
    aht8 = min(ahq9, aht7)
    aht9 = max(f0, aht8)

    # Combine branches by max and min.
    # Used in later blocks: ahu2, ahu9.
    ahu0 = min(na5, or5)
    ahu1 = min(aht9, ahu0)
    ahu2 = max(eg4, ahu1)
    ahu3 = max(bn8, by9)
    ahu4 = min(cf0, cq1)
    ahu5 = max(bx9, ahu4)
    ahu6 = min(bx7, ahu5)
    ahu7 = max(b3, ahu6)
    ahu8 = min(ahu3, ahu7)
    ahu9 = max(x3, ahu8)

    # Combine branches by max and min.
    # Used in later blocks: ahv3, ahv9.
    ahv0 = max(bt6, cj6)
    ahv1 = min(fx0, ahv0)
    ahv2 = min(m0, ahv1)
    ahv3 = min(ahu9, ahv2)
    ahv4 = max(aa5, ig7)
    ahv5 = min(bn8, lr7)
    ahv6 = max(k2, ahv5)
    ahv7 = min(ahv4, ahv6)
    ahv8 = min(i2, v3)
    ahv9 = min(ahv7, ahv8)

    # Combine branches by max and min.
    # Used in later blocks: ahw2, ahw5, ahw9.
    ahw0 = min(pr5, ahv9)
    ahw1 = max(g1, ahw0)
    ahw2 = max(ahv3, ahw1)
    ahw3 = min(bn7, by9)
    ahw4 = max(j4, ahw3)
    ahw5 = min(bd4, ahw4)
    ahw6 = max(m1, cb3)
    ahw7 = min(ahb7, ahw6)
    ahw8 = min(j4, ahw7)
    ahw9 = max(bt5, ahw8)

    # Combine branches by max and min.
    # Used in later blocks: ahx3, ahx9.
    ahx0 = min(hy5, ahw9)
    ahx1 = max(ahw5, ahx0)
    ahx2 = max(m0, lq5)
    ahx3 = min(f4, ahx2)
    ahx4 = min(ahx1, ahx3)
    ahx5 = max(bu4, ahx4)
    ahx6 = min(na4, ahr4)
    ahx7 = max(bp9, ahx6)
    ahx8 = min(ahx5, ahx7)
    ahx9 = max(be1, ahx8)

    # Combine branches by max and min.
    # Used in later blocks: ahy9.
    ahy0 = max(j2, lr1)
    ahy1 = max(am2, ahy0)
    ahy2 = min(pk8, ahy1)
    ahy3 = min(aeg6, ahy2)
    ahy4 = min(lr9, ahy3)
    ahy5 = min(ahx9, ahy4)
    ahy6 = min(ahw2, ahy5)
    ahy7 = min(ahu2, ahy6)
    ahy8 = max(f3, bn3)
    ahy9 = max(ahy7, ahy8)

    # Combine branches by max and min.
    # Used in later blocks: ahz4, ahz6, ahz9.
    ahz0 = min(ahp6, ahy9)
    ahz1 = min(ahn0, ahz0)
    ahz2 = min(aa2, nh6)
    ahz3 = max(e3, ahz2)
    ahz4 = max(ahz1, ahz3)
    ahz5 = min(bx1, ih3)
    ahz6 = max(c7, ahz5)
    ahz7 = max(bn6, ahr8)
    ahz8 = min(do4, ahz7)
    ahz9 = max(af4, ahz8)

    # Combine branches by max and min.
    # Used in later blocks: aia9.
    aia0 = min(ii8, ahz9)
    aia1 = min(ahz6, aia0)
    aia2 = max(f3, aia1)
    aia3 = min(lc8, le2)
    aia4 = max(dy5, aia3)
    aia5 = min(bw8, aia4)
    aia6 = max(bt7, aia5)
    aia7 = min(kg5, aia6)
    aia8 = min(aia2, aia7)
    aia9 = min(dz1, aia8)

    # Combine branches by max and min.
    # Used in later blocks: aib0, aib3, aib5, aib9.
    aib0 = max(b3, aia9)
    aib1 = max(dy6, ze3)
    aib2 = min(ahn8, aib1)
    aib3 = max(aa2, aib2)
    aib4 = min(eg4, jd8)
    aib5 = max(lg5, aib4)
    aib6 = max(bt3, bt7)
    aib7 = min(kq1, aib6)
    aib8 = max(ag4, aib7)
    aib9 = min(bp9, aib8)

    # Combine branches by max and min.
    # Used in later blocks: aic6, aic9.
    aic0 = min(aib5, aib9)
    aic1 = max(aj4, aic0)
    aic2 = min(gt8, aic1)
    aic3 = min(ai7, cl1)
    aic4 = max(n5, aic3)
    aic5 = min(c4, aic4)
    aic6 = max(bn5, aic5)
    aic7 = min(xi4, aic6)
    aic8 = min(aic2, aic7)
    aic9 = max(cn4, aic8)

    # Combine branches by max and min.
    # Used in later blocks: aid5, aid6, aid9.
    aid0 = min(ahn9, aic9)
    aid1 = min(aib3, aid0)
    aid2 = min(aib0, aid1)
    aid3 = max(e4, aid2)
    aid4 = max(aw8, adi8)
    aid5 = min(aid3, aid4)
    aid6 = max(of6, aid5)
    aid7 = max(il9, kf5)
    aid8 = min(aid6, aid7)
    aid9 = max(bx8, aid8)

    # Combine branches by max and min.
    # Used in later blocks: aie1, aie6, aie7, aie8, aie9.
    aie0 = max(kf6, li4)
    aie1 = max(bn6, ie7)
    aie2 = min(aie0, aie1)
    aie3 = min(aid9, aie2)
    aie4 = min(bn4, jl6)
    aie5 = max(s3, aie4)
    aie6 = max(aie3, aie5)
    aie7 = min(h7, i5)
    aie8 = max(bn4, aie7)
    aie9 = min(i7, k9)

    # Combine branches by max and min.
    # Used in later blocks: aif1, aif7, aif9.
    aif0 = min(aie8, aie9)
    aif1 = min(c4, j5)
    aif2 = max(ai7, aif1)
    aif3 = min(cm6, aif2)
    aif4 = min(bt5, jl6)
    aif5 = max(p0, lg5)
    aif6 = max(aif4, aif5)
    aif7 = max(aif3, aif6)
    aif8 = min(ag4, aif7)
    aif9 = max(aif0, aif8)

    # Combine branches by max and min.
    # Used in later blocks: aig9.
    aig0 = max(lf8, agl4)
    aig1 = min(aif9, aig0)
    aig2 = min(aie6, aig1)
    aig3 = max(b3, aig2)
    aig4 = min(u8, aie7)
    aig5 = max(s4, aig4)
    aig6 = max(ai4, or3)
    aig7 = min(aig5, aig6)
    aig8 = max(bt5, aig7)
    aig9 = min(aig3, aig8)

    # Combine branches by max and min.
    # Used in later blocks: aih0, aih3, aih5, aih9.
    aih0 = max(ie7, aig9)
    aih1 = min(if0, ii8)
    aih2 = min(ahn1, aih1)
    aih3 = max(ahj5, aih2)
    aih4 = min(dx8, jf2)
    aih5 = max(agn3, aih4)
    aih6 = min(o2, x6)
    aih7 = max(b3, aih6)
    aih8 = min(w9, aih7)
    aih9 = max(p9, aih8)

    # Combine branches by max and min.
    # Used in later blocks: aii6, aii7, aii9.
    aii0 = max(k2, od5)
    aii1 = min(aih9, aii0)
    aii2 = max(il0, aii1)
    aii3 = min(aa8, aii2)
    aii4 = min(aih5, aii3)
    aii5 = min(aih3, aii4)
    aii6 = max(m0, aii5)
    aii7 = min(ea0, lo5)
    aii8 = min(gm3, aii7)
    aii9 = max(kr2, aii8)

    # Combine branches by max and min.
    # Used in later blocks: aij5, aij7, aij9.
    aij0 = max(m2, kh2)
    aij1 = max(aic6, aij0)
    aij2 = min(aii7, aij1)
    aij3 = max(bp9, aij2)
    aij4 = min(aii9, aij3)
    aij5 = max(kl0, aij4)
    aij6 = min(x3, bp9)
    aij7 = max(ic2, aij6)
    aij8 = min(bl3, or2)
    aij9 = max(j2, aij8)

    # Combine branches by max and min.
    # Used in later blocks: aik7, aik8, aik9.
    aik0 = max(s4, aj3)
    aik1 = min(aij9, aik0)
    aik2 = max(ao5, aik1)
    aik3 = min(aij7, aik2)
    aik4 = min(aij5, aik3)
    aik5 = min(aii6, aik4)
    aik6 = min(aih0, aik5)
    aik7 = max(e4, aik6)
    aik8 = max(ic1, aho3)
    aik9 = min(bk8, in1)

    # Linear forms: s3+s4+s6+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ail4, ail6, ail7, ail9.
    ail0 = min(aik8, aik9)
    ail1 = min(agl1, ail0)
    ail2 = max(g1, ail1)
    ail3 = min(cn2, ail2)
    ail4 = max(s4, ail3)
    ail5 = min(pu6, ud6)
    ail6 = max(g0, ail5)
    ail7 = min(a7, adk1)
    ail8 = f0 + bj2
    ail9 = min(a9, ail8)

    # Combine branches by max and min.
    # Used in later blocks: aim1, aim8, aim9.
    aim0 = min(bb3, wy6)
    aim1 = max(ail9, aim0)
    aim2 = max(j0, zl5)
    aim3 = min(ec2, hw6)
    aim4 = min(ox9, aim3)
    aim5 = max(cr0, aim4)
    aim6 = min(aim2, aim5)
    aim7 = max(cp5, aim6)
    aim8 = min(a7, adq7)
    aim9 = min(aim7, aim8)

    # Combine branches by max and min.
    # Used in later blocks: ain0, ain3, ain6, ain8, ain9.
    ain0 = min(aim1, aim9)
    ain1 = max(ail7, ain0)
    ain2 = min(op8, ov6)
    ain3 = min(hx0, lm7)
    ain4 = min(t9, ain3)
    ain5 = max(ain2, ain4)
    ain6 = max(ain1, ain5)
    ain7 = min(bd0, lv7)
    ain8 = max(op1, ain7)
    ain9 = min(y2, op0)

    # Combine branches by max and min.
    # Used in later blocks: aio9.
    aio0 = min(ain8, ain9)
    aio1 = max(bc9, aio0)
    aio2 = min(agv7, aio1)
    aio3 = min(ain6, aio2)
    aio4 = max(bd4, aio3)
    aio5 = min(ac1, adq8)
    aio6 = max(hw3, aio5)
    aio7 = min(aio4, aio6)
    aio8 = min(ail6, aio7)
    aio9 = max(cm3, aio8)

    # Combine branches by max and min.
    # Used in later blocks: aip0, aip9.
    aip0 = max(x3, ar6)
    aip1 = min(v6, aif1)
    aip2 = min(ai7, aie1)
    aip3 = max(aip1, aip2)
    aip4 = min(kr2, aip3)
    aip5 = max(aip0, aip4)
    aip6 = min(lk4, or4)
    aip7 = min(aip5, aip6)
    aip8 = max(bt5, aip7)
    aip9 = min(aif7, aip8)

    # Combine branches by max and min.
    # Used in later blocks: aiq0, aiq5, aiq9.
    aiq0 = max(bb6, aip9)
    aiq1 = min(ay6, in6)
    aiq2 = min(kp7, ow8)
    aiq3 = max(aiq1, aiq2)
    aiq4 = min(ain0, aiq3)
    aiq5 = max(aec1, aiq4)
    aiq6 = min(c0, afc1)
    aiq7 = min(cr0, dm9)
    aiq8 = max(aw7, aiq7)
    aiq9 = max(aiq6, aiq8)

    # Linear forms: s3+s4+s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: air2, air9.
    air0 = min(adi8, adv3)
    air1 = max(am9, air0)
    air2 = b3 + xy1
    air3 = min(f0, j2)
    air4 = max(air2, air3)
    air5 = min(air1, air4)
    air6 = min(aiq9, air5)
    air7 = min(aiq5, air6)
    air8 = min(aiq0, air7)
    air9 = min(adw1, air8)

    # Combine branches by max and min.
    # Used in later blocks: ait4, ait8, ait9.
    ait0 = min(aio9, air9)
    ait1 = min(ail4, ait0)
    ait2 = min(aik7, ait1)
    ait3 = min(ahz4, ait2)
    ait4 = max(bn2, ait3)
    ait5 = min(ar9, fb9)
    ait6 = max(a6, ait5)
    ait7 = min(bh2, ait6)
    ait8 = max(ca0, ait7)
    ait9 = max(vq0, ait8)

    # Linear forms: s1+s3+s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: aiu0, aiu1, aiu9.
    aiu0 = h4 + bb6
    aiu1 = min(f1, aiu0)
    aiu2 = max(g6, dm1)
    aiu3 = min(vq4, aiu2)
    aiu4 = min(aag5, aiu3)
    aiu5 = min(zl9, aiu4)
    aiu6 = max(aiu1, aiu5)
    aiu7 = max(az3, bc9)
    aiu8 = min(aiu6, aiu7)
    aiu9 = min(ait9, aiu8)

    # Combine branches by max and min.
    # Used in later blocks: aiv0, aiv5, aiv7, aiv8, aiv9.
    aiv0 = max(e9, aiu9)
    aiv1 = min(y3, uj7)
    aiv2 = min(yo0, agv0)
    aiv3 = max(aiv1, aiv2)
    aiv4 = min(lv6, aiv3)
    aiv5 = max(bq1, aiv4)
    aiv6 = min(c9, dj9)
    aiv7 = min(mr1, aiv6)
    aiv8 = max(ca6, hr5)
    aiv9 = min(cr0, aiv8)

    # Combine branches by max and min.
    # Used in later blocks: aiw1, aiw9.
    aiw0 = min(ach0, aiv9)
    aiw1 = max(aiv7, aiw0)
    aiw2 = min(o9, agq6)
    aiw3 = min(ag8, ge8)
    aiw4 = min(xh6, aiw3)
    aiw5 = min(ht6, aiw4)
    aiw6 = min(zw8, aiw5)
    aiw7 = min(mu8, aiw6)
    aiw8 = max(aiw2, aiw7)
    aiw9 = min(aeq6, aiw8)

    # Combine branches by max and min.
    # Used in later blocks: aix4, aix5, aix8, aix9.
    aix0 = min(aiw1, aiw9)
    aix1 = min(aiv5, aix0)
    aix2 = max(g0, aix1)
    aix3 = min(aiv0, aix2)
    aix4 = max(pn7, aix3)
    aix5 = min(ga3, zz5)
    aix6 = min(ew5, aix5)
    aix7 = min(fx4, aix6)
    aix8 = max(mj3, aix7)
    aix9 = min(n1, he5)

    # Linear forms: s1+s4+s6+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: aiy1, aiy2, aiy4, aiy6, aiy8, aiy9.
    aiy0 = max(el2, aix9)
    aiy1 = s4 + ap1
    aiy2 = min(aiy0, aiy1)
    aiy3 = min(ag9, aiy2)
    aiy4 = max(fe1, aiy3)
    aiy5 = max(an3, bh2)
    aiy6 = min(hy6, aiy5)
    aiy7 = min(b6, ej4)
    aiy8 = min(fu6, aiy7)
    aiy9 = min(t7, aiy8)

    # Combine branches by max and min.
    # Used in later blocks: aiz0, aiz9.
    aiz0 = min(ad3, aiy9)
    aiz1 = min(eo0, aiz0)
    aiz2 = min(aiy6, aiz1)
    aiz3 = max(h6, aiz2)
    aiz4 = min(aiy4, aiz3)
    aiz5 = min(fg7, fu1)
    aiz6 = min(abu4, aiz5)
    aiz7 = max(ap2, aiz6)
    aiz8 = min(d7, aiz7)
    aiz9 = max(aiz4, aiz8)

    # Combine branches by max and min.
    # Used in later blocks: aja3, aja5, aja6, aja9.
    aja0 = max(ax8, ec3)
    aja1 = min(b6, ld6)
    aja2 = min(zz5, aja1)
    aja3 = min(aja0, aja2)
    aja4 = min(abu4, aja3)
    aja5 = max(ee4, aja4)
    aja6 = min(b7, acd4)
    aja7 = min(le1, aja6)
    aja8 = max(mv3, xv5)
    aja9 = max(aja7, aja8)

    # Linear forms: s1+s4+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ajb0, ajb1, ajb2, ajb5, ajb9.
    ajb0 = min(an3, fu9)
    ajb1 = max(ac1, ag9)
    ajb2 = max(y2, ee4)
    ajb3 = min(ajb1, ajb2)
    ajb4 = max(ajb0, ajb3)
    ajb5 = a6 + ah0
    ajb6 = min(b8, ah7)
    ajb7 = max(ajb5, ajb6)
    ajb8 = min(tq1, ajb7)
    ajb9 = min(ajb4, ajb8)

    # Combine branches by max and min.
    # Used in later blocks: ajc4, ajc5, ajc6, ajc7, ajc9.
    ajc0 = min(aja9, ajb9)
    ajc1 = min(aja5, ajc0)
    ajc2 = min(aiz9, ajc1)
    ajc3 = min(aix8, ajc2)
    ajc4 = max(ag7, ajc3)
    ajc5 = max(ag9, ft9)
    ajc6 = min(fv3, ajc5)
    ajc7 = max(ag8, kh9)
    ajc8 = min(ll8, aby8)
    ajc9 = min(ajc7, ajc8)

    # Linear forms: s1+s4+s6+s7+s8+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ajd4, ajd5, ajd6, ajd9.
    ajd0 = min(im8, ajc9)
    ajd1 = max(fd3, ajd0)
    ajd2 = min(ajc6, ajd1)
    ajd3 = min(ajc4, ajd2)
    ajd4 = max(f6, ajd3)
    ajd5 = k0 + bj2
    ajd6 = min(f1, ajd5)
    ajd7 = max(m6, rv5)
    ajd8 = min(zz7, ajd7)
    ajd9 = min(agj3, ajd8)

    # Combine branches by max and min.
    # Used in later blocks: aje2, aje3, aje8, aje9.
    aje0 = max(f4, ajd9)
    aje1 = min(y3, aje0)
    aje2 = max(a7, aje1)
    aje3 = min(jf9, wt5)
    aje4 = min(hb4, aje3)
    aje5 = min(aiy8, aje4)
    aje6 = max(au1, aje5)
    aje7 = min(abu5, aje6)
    aje8 = max(ag8, aje7)
    aje9 = max(f0, m6)

    # Combine branches by max and min.
    # Used in later blocks: ajf5, ajf9.
    ajf0 = min(k9, mw3)
    ajf1 = max(a0, ajf0)
    ajf2 = min(k9, qx9)
    ajf3 = max(aat9, ajf2)
    ajf4 = min(ajf1, ajf3)
    ajf5 = max(aje9, ajf4)
    ajf6 = max(f6, ad7)
    ajf7 = min(fv8, ajf6)
    ajf8 = min(aje3, ajf7)
    ajf9 = max(g6, ajf8)

    # Linear forms: s1+s4+s6+s7+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ajg5, ajg6, ajg8, ajg9.
    ajg0 = min(cf7, ajf9)
    ajg1 = min(ajf5, ajg0)
    ajg2 = min(aje8, ajg1)
    ajg3 = min(agj7, ajg2)
    ajg4 = min(aje2, ajg3)
    ajg5 = max(ajd6, ajg4)
    ajg6 = b3 + h4
    ajg7 = min(b8, zv8)
    ajg8 = max(ajg6, ajg7)
    ajg9 = min(dk9, hp5)

    # Combine branches by max and min.
    # Used in later blocks: ajh2, ajh3, ajh5, ajh6, ajh7, ajh9.
    ajh0 = min(e0, ar8)
    ajh1 = min(ajg9, ajh0)
    ajh2 = max(kq6, ajh1)
    ajh3 = min(o9, ec0)
    ajh4 = max(c9, fo3)
    ajh5 = min(d5, rv2)
    ajh6 = max(h2, ajh5)
    ajh7 = min(ajh4, ajh6)
    ajh8 = max(h1, ajh7)
    ajh9 = min(ajh3, ajh8)

    # Combine branches by max and min.
    # Used in later blocks: aji1, aji2, aji3, aji4, aji8, aji9.
    aji0 = max(zy3, ajh9)
    aji1 = min(ajh2, aji0)
    aji2 = min(ajg8, aji1)
    aji3 = max(agm0, aji2)
    aji4 = max(c9, aaj0)
    aji5 = min(ax8, aby2)
    aji6 = min(aji4, aji5)
    aji7 = min(ni0, aji6)
    aji8 = max(cg3, aji7)
    aji9 = min(aj0, bo0)

    # Combine branches by max and min.
    # Used in later blocks: ajj2, ajj3, ajj5, ajj9.
    ajj0 = max(j5, aji9)
    ajj1 = min(fk4, ajj0)
    ajj2 = max(cg3, ajj1)
    ajj3 = min(mk2, ug2)
    ajj4 = min(ajj2, ajj3)
    ajj5 = max(g6, ajj4)
    ajj6 = min(fy1, qj4)
    ajj7 = min(ajh7, ajj6)
    ajj8 = max(h2, ag8)
    ajj9 = max(ajj7, ajj8)

    # Combine branches by max and min.
    # Used in later blocks: ajk2, ajk5, ajk8, ajk9.
    ajk0 = min(ajj5, ajj9)
    ajk1 = min(aji8, ajk0)
    ajk2 = min(d5, cc9)
    ajk3 = max(m6, ajk2)
    ajk4 = max(aw1, ek3)
    ajk5 = min(ajk3, ajk4)
    ajk6 = min(g7, ajk5)
    ajk7 = min(dq3, ajk6)
    ajk8 = max(ajk1, ajk7)
    ajk9 = max(n0, il9)

    # Combine branches by max and min.
    # Used in later blocks: ajl7, ajl9.
    ajl0 = min(aji4, ajk9)
    ajl1 = max(ajh5, ajk5)
    ajl2 = max(ajl0, ajl1)
    ajl3 = min(dh5, aby8)
    ajl4 = min(ajl2, ajl3)
    ajl5 = min(hd6, ajl4)
    ajl6 = max(f4, h6)
    ajl7 = max(ajl5, ajl6)
    ajl8 = max(ab5, fx2)
    ajl9 = min(ir0, ajl8)

    # Combine branches by max and min.
    # Used in later blocks: ajm6, ajm9.
    ajm0 = min(ev6, ajl9)
    ajm1 = max(y3, ajm0)
    ajm2 = min(em7, ajm1)
    ajm3 = min(ajl7, ajm2)
    ajm4 = min(ajk8, ajm3)
    ajm5 = min(zz1, ajm4)
    ajm6 = max(g1, ajm5)
    ajm7 = max(a7, m6)
    ajm8 = max(ch7, ek3)
    ajm9 = min(ajm7, ajm8)

    # Combine branches by max and min.
    # Used in later blocks: ajn9.
    ajn0 = max(bz8, ajm9)
    ajn1 = min(qq3, agj5)
    ajn2 = max(a0, ajn1)
    ajn3 = min(ajn0, ajn2)
    ajn4 = min(ajm6, ajn3)
    ajn5 = min(aji3, ajn4)
    ajn6 = min(ajg5, ajn5)
    ajn7 = min(ajd4, ajn6)
    ajn8 = min(aix4, ajn7)
    ajn9 = max(b9, ajn8)

    # Combine branches by max and min.
    # Used in later blocks: ajo9.
    ajo0 = min(b6, ay6)
    ajo1 = min(eu8, ajo0)
    ajo2 = min(t7, ajo1)
    ajo3 = min(gw7, ajo2)
    ajo4 = min(ai3, ajb2)
    ajo5 = max(ag7, ajo4)
    ajo6 = max(ajo3, ajo5)
    ajo7 = min(aae1, ajo6)
    ajo8 = min(uh0, ajo7)
    ajo9 = max(am9, ajo8)

    # Combine branches by max and min.
    # Used in later blocks: ajp1, ajp3, ajp7, ajp8, ajp9.
    ajp0 = min(ajn9, ajo9)
    ajp1 = max(e1, ajp0)
    ajp2 = max(ah3, ui8)
    ajp3 = min(at5, ajp2)
    ajp4 = min(fn7, gw5)
    ajp5 = max(cg3, ajp4)
    ajp6 = min(fo0, ajp5)
    ajp7 = max(g0, ajp6)
    ajp8 = max(ah3, ai0)
    ajp9 = min(s9, ajp8)

    # Linear forms: s2+s3+s4+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ajq3, ajq9.
    ajq0 = min(u7, ad7)
    ajq1 = min(afa7, ajq0)
    ajq2 = max(ajp9, ajq1)
    ajq3 = f0 + i1
    ajq4 = min(di3, ajq3)
    ajq5 = max(ah1, ajq4)
    ajq6 = min(d9, aw9)
    ajq7 = max(nl7, ajq6)
    ajq8 = min(ajq5, ajq7)
    ajq9 = min(ajq2, ajq8)

    # Combine branches by max and min.
    # Used in later blocks: ajr1, ajr7, ajr9.
    ajr0 = max(ag7, ajq9)
    ajr1 = min(ch9, ajr0)
    ajr2 = max(uj2, ajr1)
    ajr3 = min(ae0, ll0)
    ajr4 = min(fl5, ajr3)
    ajr5 = max(er3, ajr4)
    ajr6 = max(cf8, agg5)
    ajr7 = min(fh1, ajr6)
    ajr8 = min(ajr5, ajr7)
    ajr9 = min(ajr2, ajr8)

    # Combine branches by max and min.
    # Used in later blocks: ajt1, ajt9.
    ajt0 = min(ajp7, ajr9)
    ajt1 = max(ajp3, ajt0)
    ajt2 = max(ag9, dm1)
    ajt3 = min(gd5, ajt2)
    ajt4 = max(ad5, ajt3)
    ajt5 = min(zr4, ajt4)
    ajt6 = max(hi6, ajt5)
    ajt7 = min(bp0, act3)
    ajt8 = min(hj2, ajt7)
    ajt9 = min(ajt6, ajt8)

    # Combine branches by max and min.
    # Used in later blocks: aju1, aju3, aju5, aju6, aju9.
    aju0 = min(ajt1, ajt9)
    aju1 = max(b9, aju0)
    aju2 = max(l4, jg6)
    aju3 = min(aar6, aju2)
    aju4 = max(cj0, acp7)
    aju5 = max(aju3, aju4)
    aju6 = max(a7, cc7)
    aju7 = max(l4, aju6)
    aju8 = min(hi5, aju7)
    aju9 = max(aaq1, aju8)

    # Combine branches by max and min.
    # Used in later blocks: ajv3, ajv4, ajv9.
    ajv0 = min(jg1, aar4)
    ajv1 = min(aju9, ajv0)
    ajv2 = min(aju5, ajv1)
    ajv3 = max(ag7, ajv2)
    ajv4 = max(cg3, aaa9)
    ajv5 = max(t6, my1)
    ajv6 = min(ajv4, ajv5)
    ajv7 = max(a7, ajv6)
    ajv8 = min(aan6, ajv7)
    ajv9 = min(afy0, ajv8)

    # Combine branches by max and min.
    # Used in later blocks: ajw6, ajw8, ajw9.
    ajw0 = max(gk2, ajv9)
    ajw1 = max(cg1, px2)
    ajw2 = min(fv1, ajw1)
    ajw3 = min(ajw0, ajw2)
    ajw4 = min(ajv3, ajw3)
    ajw5 = min(aju1, ajw4)
    ajw6 = max(d4, ajw5)
    ajw7 = min(c7, ir6)
    ajw8 = max(g1, ajw7)
    ajw9 = min(go4, ki9)

    # Combine branches by max and min.
    # Used in later blocks: ajx6, ajx9.
    ajx0 = max(at5, ajw9)
    ajx1 = max(o9, em7)
    ajx2 = min(ut4, ajx1)
    ajx3 = min(ajx0, ajx2)
    ajx4 = max(fn4, ajx3)
    ajx5 = min(hi7, ajx4)
    ajx6 = max(ma8, ajx5)
    ajx7 = max(fa0, hi7)
    ajx8 = min(ca0, ajx7)
    ajx9 = max(aji9, ajx8)

    # Combine branches by max and min.
    # Used in later blocks: ajy8, ajy9.
    ajy0 = min(ka6, ajx9)
    ajy1 = max(t6, fn0)
    ajy2 = min(dk1, ajy1)
    ajy3 = max(at5, ajy2)
    ajy4 = min(xd2, aex7)
    ajy5 = max(g1, ajy4)
    ajy6 = min(ajy3, ajy5)
    ajy7 = min(ajy0, ajy6)
    ajy8 = max(bq1, ajy7)
    ajy9 = max(y3, dw3)

    # Combine branches by max and min.
    # Used in later blocks: ajz6, ajz8, ajz9.
    ajz0 = min(ajy8, ajy9)
    ajz1 = min(ajx6, ajz0)
    ajz2 = max(vp4, ajz1)
    ajz3 = min(ajw8, ajz2)
    ajz4 = min(ajw6, ajz3)
    ajz5 = max(c0, ajz4)
    ajz6 = min(y9, ajz5)
    ajz7 = min(fj9, adb0)
    ajz8 = max(aa7, ajz7)
    ajz9 = min(fk3, nc3)

    # Combine branches by max and min.
    # Used in later blocks: aka8, aka9.
    aka0 = min(ajz8, ajz9)
    aka1 = min(m2, agz5)
    aka2 = min(t3, cp5)
    aka3 = max(ahg3, aka2)
    aka4 = max(aka1, aka3)
    aka5 = min(nz7, pk8)
    aka6 = min(aka4, aka5)
    aka7 = min(ahb2, aka6)
    aka8 = max(aka0, aka7)
    aka9 = min(a9, gm7)

    # Combine branches by max and min.
    # Used in later blocks: akb5, akb6, akb9.
    akb0 = max(lg8, aka9)
    akb1 = max(pd3, agq6)
    akb2 = min(akb0, akb1)
    akb3 = min(aka8, akb2)
    akb4 = min(pj8, akb3)
    akb5 = max(ajz6, akb4)
    akb6 = max(cf8, dq6)
    akb7 = min(afx5, akb6)
    akb8 = min(kv0, akb7)
    akb9 = max(er3, akb8)

    # Combine branches by max and min.
    # Used in later blocks: akc3, akc4, akc6, akc9.
    akc0 = max(i3, yb0)
    akc1 = min(fm7, akc0)
    akc2 = min(akb9, akc1)
    akc3 = min(lm2, akc2)
    akc4 = max(cm1, akc3)
    akc5 = min(cy8, akc4)
    akc6 = max(cj3, akc5)
    akc7 = max(ax0, akc6)
    akc8 = min(ac1, akc7)
    akc9 = max(adp6, akc8)

    # Combine branches by max and min.
    # Used in later blocks: akd7, akd8, akd9.
    akd0 = max(cp6, oq9)
    akd1 = min(lr1, akd0)
    akd2 = max(cp2, akd1)
    akd3 = min(i3, akd2)
    akd4 = min(lr1, pr8)
    akd5 = min(je0, akd4)
    akd6 = min(agz2, akd5)
    akd7 = max(akd3, akd6)
    akd8 = min(bh9, ahb5)
    akd9 = min(on7, te9)

    # Combine branches by max and min.
    # Used in later blocks: ake9.
    ake0 = max(bz6, akd9)
    ake1 = max(hx8, hy0)
    ake2 = max(u0, adq2)
    ake3 = min(co5, lu9)
    ake4 = min(ake2, ake3)
    ake5 = min(ake1, ake4)
    ake6 = min(ake0, ake5)
    ake7 = min(akd8, ake6)
    ake8 = min(akd7, ake7)
    ake9 = min(akc9, ake8)

    # Combine branches by max and min.
    # Used in later blocks: akf2, akf3, akf4, akf7, akf8, akf9.
    akf0 = max(g0, ake9)
    akf1 = min(air2, akf0)
    akf2 = max(e9, akf1)
    akf3 = min(bd4, aec1)
    akf4 = max(m4, n1)
    akf5 = max(ag7, bc9)
    akf6 = max(e1, akf5)
    akf7 = max(akf4, akf6)
    akf8 = min(a6, akf7)
    akf9 = min(iw2, adp2)

    # Combine branches by max and min.
    # Used in later blocks: akg3, akg8, akg9.
    akg0 = max(g0, akf9)
    akg1 = min(al5, aho0)
    akg2 = min(akg0, akg1)
    akg3 = max(i3, akg2)
    akg4 = max(bt3, cp1)
    akg5 = min(zk0, akg4)
    akg6 = max(g0, akg5)
    akg7 = min(my1, akg6)
    akg8 = max(ry0, akg7)
    akg9 = max(ab1, bq3)

    # Combine branches by max and min.
    # Used in later blocks: akh2, akh7, akh8, akh9.
    akh0 = max(bq9, adt2)
    akh1 = min(pw1, akh0)
    akh2 = min(akg9, akh1)
    akh3 = max(cf2, akh2)
    akh4 = min(au2, akh3)
    akh5 = min(akg8, akh4)
    akh6 = min(akg3, akh5)
    akh7 = max(aw8, akh6)
    akh8 = max(gt8, kb0)
    akh9 = min(yz8, akh8)

    # Combine branches by max and min.
    # Used in later blocks: aki0, aki3, aki6, aki9.
    aki0 = max(g5, akh9)
    aki1 = max(i3, jd7)
    aki2 = min(bc1, aki1)
    aki3 = max(br4, aki2)
    aki4 = min(al1, bz6)
    aki5 = max(u0, aki4)
    aki6 = min(agr1, aki5)
    aki7 = min(m1, u0)
    aki8 = max(my1, aki7)
    aki9 = min(ain3, aki8)

    # Combine branches by max and min.
    # Used in later blocks: akj5, akj9.
    akj0 = min(aki6, aki9)
    akj1 = min(ahb8, akj0)
    akj2 = min(aki3, akj1)
    akj3 = min(aki0, akj2)
    akj4 = min(akh7, akj3)
    akj5 = max(akf8, akj4)
    akj6 = max(j0, adk1)
    akj7 = min(bc9, akj6)
    akj8 = max(cp5, akj7)
    akj9 = max(xr3, akj8)

    # Combine branches by max and min.
    # Used in later blocks: akk7, akk9.
    akk0 = min(akd8, akj9)
    akk1 = min(akj5, akk0)
    akk2 = max(akf3, akk1)
    akk3 = min(akf2, akk2)
    akk4 = max(bb4, akk3)
    akk5 = min(afc7, aid5)
    akk6 = min(akk4, akk5)
    akk7 = max(bn3, akk6)
    akk8 = max(bb0, agv3)
    akk9 = min(vq0, akk8)

    # Combine branches by max and min.
    # Used in later blocks: akl3, akl9.
    akl0 = min(pn6, ajg9)
    akl1 = max(aji1, akl0)
    akl2 = min(aim8, akl1)
    akl3 = max(akk9, akl2)
    akl4 = min(mu4, agj4)
    akl5 = max(vq4, akl4)
    akl6 = min(g6, akl5)
    akl7 = max(hb5, akl6)
    akl8 = min(ug6, ajm9)
    akl9 = min(akl7, akl8)

    # Combine branches by max and min.
    # Used in later blocks: akm1, akm6, akm9.
    akm0 = max(aiu1, aji2)
    akm1 = max(akl9, akm0)
    akm2 = min(cg3, db1)
    akm3 = max(c9, akm2)
    akm4 = min(rv3, akm3)
    akm5 = min(mu5, akm4)
    akm6 = max(ahx3, akm5)
    akm7 = max(hn5, ajk2)
    akm8 = max(ir0, xh6)
    akm9 = min(akm7, akm8)

    # Combine branches by max and min.
    # Used in later blocks: akn3, akn9.
    akn0 = min(akm6, akm9)
    akn1 = max(g1, akn0)
    akn2 = min(wl6, aja3)
    akn3 = max(bc9, akn2)
    akn4 = min(aj7, dz8)
    akn5 = min(akn3, akn4)
    akn6 = min(aju9, akn5)
    akn7 = max(aat8, afx5)
    akn8 = max(akn6, akn7)
    akn9 = min(akn1, akn8)

    # Combine branches by max and min.
    # Used in later blocks: ako2, ako6, ako8, ako9.
    ako0 = min(akm1, akn9)
    ako1 = min(akl3, ako0)
    ako2 = max(pn7, ako1)
    ako3 = max(ai5, aay8)
    ako4 = min(b0, ako3)
    ako5 = min(aiy6, ako4)
    ako6 = max(cm3, ako5)
    ako7 = min(aj7, abz3)
    ako8 = max(n7, ako7)
    ako9 = max(pq6, zl6)

    # Combine branches by max and min.
    # Used in later blocks: akp2, akp3, akp8, akp9.
    akp0 = min(ako8, ako9)
    akp1 = min(ako6, akp0)
    akp2 = max(b9, akp1)
    akp3 = max(dg5, ajr7)
    akp4 = min(ax8, cm3)
    akp5 = max(b8, akp4)
    akp6 = min(cf7, akp5)
    akp7 = min(fu8, akp6)
    akp8 = max(b9, akp7)
    akp9 = max(bc1, ajb0)

    # Combine branches by max and min.
    # Used in later blocks: akq1, akq2, akq3, akq9.
    akq0 = min(akp8, akp9)
    akq1 = min(akp3, akq0)
    akq2 = min(ar8, mq8)
    akq3 = max(ajb5, akq2)
    akq4 = min(au7, akq3)
    akq5 = max(an3, akq4)
    akq6 = max(e9, ag9)
    akq7 = min(hf1, akq6)
    akq8 = min(akq5, akq7)
    akq9 = max(m5, akq8)

    # Combine branches by max and min.
    # Used in later blocks: akr3, akr7, akr9.
    akr0 = max(aj0, akq9)
    akr1 = min(fw2, akr0)
    akr2 = min(akq1, akr1)
    akr3 = max(ap2, akr2)
    akr4 = max(h1, aj0)
    akr5 = min(cf3, akr4)
    akr6 = min(aiy9, akr5)
    akr7 = max(cz5, akr6)
    akr8 = max(cm3, ew5)
    akr9 = min(ai6, akr8)

    # Combine branches by max and min.
    # Used in later blocks: akt2, akt3, akt4, akt6, akt8, akt9.
    akt0 = max(h1, akr9)
    akt1 = min(abf9, akt0)
    akt2 = min(akr7, akt1)
    akt3 = max(bh2, akt2)
    akt4 = min(wd7, ach2)
    akt5 = min(fg5, akt4)
    akt6 = max(a6, akt5)
    akt7 = min(b8, al4)
    akt8 = max(ej4, akt7)
    akt9 = max(ai6, az4)

    # Combine branches by max and min.
    # Used in later blocks: aku7, aku9.
    aku0 = min(tc7, akt9)
    aku1 = min(akt8, aku0)
    aku2 = max(ad3, aku1)
    aku3 = min(wl7, aku2)
    aku4 = max(bc9, aku3)
    aku5 = min(akt6, aku4)
    aku6 = min(akt3, aku5)
    aku7 = min(ai9, mm5)
    aku8 = min(g7, aku7)
    aku9 = max(aku6, aku8)

    # Combine branches by max and min.
    # Used in later blocks: akv9.
    akv0 = min(akr3, aku9)
    akv1 = min(aj0, aix5)
    akv2 = min(abn6, akv1)
    akv3 = max(akv0, akv2)
    akv4 = max(am4, akt2)
    akv5 = min(ah3, dm4)
    akv6 = max(g6, akv5)
    akv7 = min(aah5, akv6)
    akv8 = min(akv4, akv7)
    akv9 = min(akv3, akv8)

    # Combine branches by max and min.
    # Used in later blocks: akw2, akw5, akw8, akw9.
    akw0 = min(akp2, akv9)
    akw1 = min(f6, abl4)
    akw2 = max(akw0, akw1)
    akw3 = min(mn8, act2)
    akw4 = max(a0, b9)
    akw5 = max(akw3, akw4)
    akw6 = min(l4, ah3)
    akw7 = min(rv2, akw6)
    akw8 = max(m6, akw7)
    akw9 = max(zz5, aju6)

    # Combine branches by max and min.
    # Used in later blocks: akx6, akx7, akx8, akx9.
    akx0 = min(cj7, akw9)
    akx1 = min(mk4, akx0)
    akx2 = min(akw8, akx1)
    akx3 = max(hx3, akx2)
    akx4 = min(t6, akx3)
    akx5 = min(akw5, akx4)
    akx6 = max(a7, akx5)
    akx7 = min(zz5, aju3)
    akx8 = min(yy9, aau3)
    akx9 = min(ai9, cj0)

    # Combine branches by max and min.
    # Used in later blocks: aky1, aky8, aky9.
    aky0 = max(akx8, akx9)
    aky1 = max(akx7, aky0)
    aky2 = max(hk7, jo2)
    aky3 = min(av9, afy8)
    aky4 = min(aky2, aky3)
    aky5 = min(ga4, aiz0)
    aky6 = max(aky4, aky5)
    aky7 = min(cc7, aky6)
    aky8 = max(age0, aky7)
    aky9 = max(ah3, ca0)

    # Linear forms: s1+s4+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: akz9.
    akz0 = min(aje9, aky9)
    akz1 = max(hx8, akz0)
    akz2 = min(aj0, akz1)
    akz3 = min(agc4, akz2)
    akz4 = max(ug2, akz3)
    akz5 = s7 + ag8
    akz6 = max(ay6, akz5)
    akz7 = min(akz4, akz6)
    akz8 = min(aky8, akz7)
    akz9 = min(aky1, akz8)

    # Combine branches by max and min.
    # Used in later blocks: ala1, ala4, ala9.
    ala0 = min(akx6, akz9)
    ala1 = max(bm7, ala0)
    ala2 = max(g6, aco0)
    ala3 = min(xa9, ala2)
    ala4 = max(b9, ala3)
    ala5 = min(eq9, jy9)
    ala6 = max(n0, ala5)
    ala7 = min(ly7, ala6)
    ala8 = max(am4, hx3)
    ala9 = max(ala7, ala8)

    # Combine branches by max and min.
    # Used in later blocks: alb0, alb9.
    alb0 = min(j5, cf3)
    alb1 = max(hx8, ajj3)
    alb2 = min(abn6, alb1)
    alb3 = max(alb0, alb2)
    alb4 = max(l4, ajv4)
    alb5 = min(ajh6, alb4)
    alb6 = min(alb3, alb5)
    alb7 = min(ala9, alb6)
    alb8 = min(ala4, alb7)
    alb9 = max(g1, alb8)

    # Linear forms: s1+s2+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: alc0, alc7, alc8, alc9.
    alc0 = y1 - j0
    alc1 = max(dl9, alc0)
    alc2 = min(cy5, alc1)
    alc3 = max(vn4, alc2)
    alc4 = min(aj7, alc3)
    alc5 = max(vp5, alc4)
    alc6 = min(fd3, alc5)
    alc7 = max(aj0, alc6)
    alc8 = max(aj0, aii7)
    alc9 = min(f0, m4)

    # Combine branches by max and min.
    # Used in later blocks: ald9.
    ald0 = min(ff2, alc9)
    ald1 = min(alc8, ald0)
    ald2 = max(ee4, ald1)
    ald3 = max(on4, acx3)
    ald4 = min(ald2, ald3)
    ald5 = min(alc7, ald4)
    ald6 = min(alb9, ald5)
    ald7 = min(ala1, ald6)
    ald8 = min(akw2, ald7)
    ald9 = max(fk6, ald8)

    # Combine branches by max and min.
    # Used in later blocks: ale9.
    ale0 = min(n9, z1)
    ale1 = max(bb6, ale0)
    ale2 = min(ea8, ig7)
    ale3 = min(ale1, ale2)
    ale4 = min(it0, ale3)
    ale5 = max(adh5, ale4)
    ale6 = max(ax0, akc3)
    ale7 = min(ale5, ale6)
    ale8 = min(ald9, ale7)
    ale9 = min(ako2, ale8)

    # Combine branches by min.
    # Used in later blocks: alf9.
    alf0 = min(akk7, ale9)
    alf1 = min(akb5, alf0)
    alf2 = min(ajp1, alf1)
    alf3 = min(ait4, alf2)
    alf4 = min(ahk8, alf3)
    alf5 = min(ahe3, alf4)
    alf6 = min(agn2, alf5)
    alf7 = min(ada0, alf6)
    alf8 = min(abd9, alf7)
    alf9 = min(zo0, alf8)

    # Linear forms: s1+s3+s4-s0, s1+s2+s3-s0.
    # Combine branches by max and min.
    # Used in later blocks: alg1, alg2, alg3, alg5, alg8, alg9.
    alg0 = min(pz7, alf9)
    alg1 = max(s6, alg0)
    alg2 = max(cc0, wn1)
    alg3 = ay7 - j0
    alg4 = min(s10, alg3)
    alg5 = s2 + b9
    alg6 = min(al1, alg5)
    alg7 = max(alg4, alg6)
    alg8 = max(acm4, alg7)
    alg9 = min(hc5, mp5)

    # Linear forms: s1+s2+s3+s9+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: alh2, alh3, alh9.
    alh0 = min(alg8, alg9)
    alh1 = min(cg3, co6)
    alh2 = max(alh0, alh1)
    alh3 = a4 + bn1
    alh4 = min(xx3, alh3)
    alh5 = max(yj0, alh4)
    alh6 = min(n1, yj0)
    alh7 = max(alg5, alh6)
    alh8 = min(ov0, alh7)
    alh9 = min(alh5, alh8)

    # Linear forms: s1+s2+s3+s6-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ali1, ali7, ali9.
    ali0 = min(yg4, alh9)
    ali1 = s2 + b1
    ali2 = max(jw6, ali1)
    ali3 = max(ali0, ali2)
    ali4 = min(alh2, ali3)
    ali5 = min(alg2, ali4)
    ali6 = max(t9, bf7)
    ali7 = max(ali5, ali6)
    ali8 = max(s10, bb0)
    ali9 = min(e6, ali8)

    # Linear forms: s1+s3+s4+s9-s0, s1+s3+s4+s6+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: alj2, alj5, alj7, alj8, alj9.
    alj0 = min(pa0, ali9)
    alj1 = max(c5, d0)
    alj2 = max(alj0, alj1)
    alj3 = max(d0, ba1)
    alj4 = min(di3, alj3)
    alj5 = max(c5, alj4)
    alj6 = max(alg3, alj5)
    alj7 = min(alj2, alj6)
    alj8 = s3 + ag8
    alj9 = n6 + bb8

    # Linear forms: s1+s3+s4+s6-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: alk9.
    alk0 = max(ge8, alj9)
    alk1 = min(alj8, alk0)
    alk2 = max(l4, alk1)
    alk3 = min(j0, alk2)
    alk4 = min(alj7, alk3)
    alk5 = max(ez3, alk4)
    alk6 = min(ali7, alk5)
    alk7 = s6 + hf6
    alk8 = max(alk6, alk7)
    alk9 = min(alg1, alk8)

    # Linear forms: s1+s3+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: all0, all1, all3, all5, all7, all9.
    all0 = max(b1, alk9)
    all1 = h5 - b0
    all2 = max(s8, gk2)
    all3 = max(bj1, all2)
    all4 = min(aj7, gj1)
    all5 = min(go0, all4)
    all6 = max(ej4, ld0)
    all7 = min(e9, all6)
    all8 = min(k1, bc6)
    all9 = max(all7, all8)

    # Combine branches by max and min.
    # Used in later blocks: alm1, alm3, alm7, alm8, alm9.
    alm0 = min(j0, all9)
    alm1 = max(all5, alm0)
    alm2 = max(m4, ap2)
    alm3 = max(he7, alm2)
    alm4 = min(am4, aq3)
    alm5 = min(alm3, alm4)
    alm6 = min(ad7, lo5)
    alm7 = max(alm5, alm6)
    alm8 = max(a6, gv7)
    alm9 = min(bh5, nq4)

    # Combine branches by max and min.
    # Used in later blocks: aln0, aln5, aln6, aln9.
    aln0 = max(ax1, alm9)
    aln1 = min(alm8, aln0)
    aln2 = min(ait8, aln1)
    aln3 = min(alm7, aln2)
    aln4 = min(alm1, aln3)
    aln5 = max(cz5, aln4)
    aln6 = max(cc7, zu4)
    aln7 = max(hx3, afk5)
    aln8 = min(l4, ia9)
    aln9 = min(aln7, aln8)

    # Combine branches by max and min.
    # Used in later blocks: alo0, alo2, alo9.
    alo0 = max(f0, aln9)
    alo1 = min(aln6, alo0)
    alo2 = max(a7, alo1)
    alo3 = max(cc6, vv8)
    alo4 = min(cc8, gx6)
    alo5 = min(aj0, alo4)
    alo6 = min(pg7, alo5)
    alo7 = min(alo3, alo6)
    alo8 = max(b1, alo7)
    alo9 = max(pr1, alo8)

    # Linear forms: s1+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: alp0, alp1, alp9.
    alp0 = min(ar7, wl6)
    alp1 = s6 + ag8
    alp2 = max(alp0, alp1)
    alp3 = max(ag9, bb0)
    alp4 = min(jg2, alp3)
    alp5 = min(alp2, alp4)
    alp6 = min(alo9, alp5)
    alp7 = min(ud5, alp6)
    alp8 = min(alo2, alp7)
    alp9 = max(bm7, alp8)

    # Combine branches by max and min.
    # Used in later blocks: alq7, alq8, alq9.
    alq0 = min(ba2, cf3)
    alq1 = max(b1, bq1)
    alq2 = max(alq0, alq1)
    alq3 = max(k9, hx8)
    alq4 = min(alq2, alq3)
    alq5 = max(am4, alq4)
    alq6 = min(az9, age3)
    alq7 = max(hx3, alq6)
    alq8 = min(alq5, alq7)
    alq9 = max(am0, ia9)

    # Combine branches by max and min.
    # Used in later blocks: alr3, alr7, alr9.
    alr0 = min(m5, aci1)
    alr1 = min(acr1, alr0)
    alr2 = max(hx3, alr1)
    alr3 = min(ca0, alr2)
    alr4 = max(hd4, alr3)
    alr5 = min(alq9, alr4)
    alr6 = min(alq8, alr5)
    alr7 = max(g1, alr6)
    alr8 = min(au8, ax1)
    alr9 = min(alo0, alr8)

    # Combine branches by max and min.
    # Used in later blocks: alt5, alt6, alt8, alt9.
    alt0 = max(cj0, alr9)
    alt1 = min(alr7, alt0)
    alt2 = min(alp9, alt1)
    alt3 = min(aln5, alt2)
    alt4 = min(all3, alt3)
    alt5 = max(al0, alt4)
    alt6 = min(mn1, rw7)
    alt7 = min(ah3, alt6)
    alt8 = max(ao6, alt7)
    alt9 = min(ah3, aq5)

    # Combine branches by max and min.
    # Used in later blocks: alu8, alu9.
    alu0 = min(akt4, alt9)
    alu1 = min(gn4, alu0)
    alu2 = max(a6, alu1)
    alu3 = min(bo7, hp7)
    alu4 = max(ai3, alu3)
    alu5 = min(alu2, alu4)
    alu6 = min(alt8, alu5)
    alu7 = max(ca0, alu6)
    alu8 = min(h6, alu7)
    alu9 = min(et0, iz2)

    # Combine branches by max and min.
    # Used in later blocks: alv1, alv3, alv9.
    alv0 = min(agm6, alu9)
    alv1 = max(alu8, alv0)
    alv2 = max(ax5, ca2)
    alv3 = max(k1, on3)
    alv4 = min(db0, ajp8)
    alv5 = max(h4, alv4)
    alv6 = min(alv3, alv5)
    alv7 = max(hf6, alv6)
    alv8 = min(alv2, alv7)
    alv9 = min(pu8, alv8)

    # Combine branches by max and min.
    # Used in later blocks: alw9.
    alw0 = min(alt6, alv9)
    alw1 = max(e3, alw0)
    alw2 = min(au9, av3)
    alw3 = min(em9, alw2)
    alw4 = max(b9, alw3)
    alw5 = min(aiy4, alw4)
    alw6 = min(akq9, alw5)
    alw7 = max(an9, alw6)
    alw8 = min(nd6, alw7)
    alw9 = min(alw1, alw8)

    # Combine branches by max and min.
    # Used in later blocks: alx1, alx3, alx9.
    alx0 = min(alv1, alw9)
    alx1 = max(d7, alx0)
    alx2 = max(b8, aft6)
    alx3 = min(qc9, alx2)
    alx4 = min(f0, bf5)
    alx5 = min(ly9, alx4)
    alx6 = max(alx3, alx5)
    alx7 = min(f2, alx6)
    alx8 = min(aje2, alx7)
    alx9 = max(f1, alx8)

    # Combine branches by max and min.
    # Used in later blocks: aly3, aly4, aly9.
    aly0 = min(f4, ia9)
    aly1 = max(au3, aly0)
    aly2 = min(alx9, aly1)
    aly3 = max(aa9, aly2)
    aly4 = max(dm0, zu8)
    aly5 = max(hx8, alr3)
    aly6 = max(cy5, dm1)
    aly7 = min(l7, aly6)
    aly8 = min(afn7, aly7)
    aly9 = min(aly5, aly8)

    # Combine branches by max and min.
    # Used in later blocks: alz1, alz2, alz7, alz8, alz9.
    alz0 = min(aly4, aly9)
    alz1 = max(e4, alz0)
    alz2 = max(ca0, afg0)
    alz3 = max(aag3, acf0)
    alz4 = min(mb3, aln9)
    alz5 = min(alz3, alz4)
    alz6 = min(wp5, aed4)
    alz7 = max(alz5, alz6)
    alz8 = max(a7, v4)
    alz9 = max(bq7, alz8)

    # Combine branches by max and min.
    # Used in later blocks: ama9.
    ama0 = min(afo8, alz9)
    ama1 = min(alq7, ama0)
    ama2 = min(alz7, ama1)
    ama3 = max(b2, ama2)
    ama4 = min(alz2, ama3)
    ama5 = min(alz1, ama4)
    ama6 = min(aly3, ama5)
    ama7 = min(alx1, ama6)
    ama8 = max(s7, ama7)
    ama9 = min(alt5, ama8)

    # Combine branches by max and min.
    # Used in later blocks: amb0, amb2, amb5, amb6, amb8, amb9.
    amb0 = max(all1, ama9)
    amb1 = max(av2, bc1)
    amb2 = min(ao5, amb1)
    amb3 = max(he5, tk0)
    amb4 = min(fx8, amb3)
    amb5 = min(hf3, amb4)
    amb6 = min(amb2, amb5)
    amb7 = max(vf2, amb6)
    amb8 = min(dm7, amb7)
    amb9 = min(fd3, hc3)

    # Combine branches by max and min.
    # Used in later blocks: amc0, amc1, amc4, amc7, amc9.
    amc0 = max(ax4, amb9)
    amc1 = min(ah6, xu5)
    amc2 = max(av2, amc1)
    amc3 = min(ah3, oz8)
    amc4 = max(ajb5, amc3)
    amc5 = min(ajc5, amc4)
    amc6 = min(amc2, amc5)
    amc7 = max(l5, amc6)
    amc8 = min(tk1, amb6)
    amc9 = min(amc7, amc8)

    # Combine branches by max and min.
    # Used in later blocks: amd3, amd6, amd8, amd9.
    amd0 = max(an9, amc9)
    amd1 = min(amc0, amd0)
    amd2 = min(amb8, amd1)
    amd3 = max(co6, amd2)
    amd4 = min(s10, amc7)
    amd5 = min(d3, ax0)
    amd6 = max(amd4, amd5)
    amd7 = min(b6, av7)
    amd8 = max(he5, amd7)
    amd9 = min(s8, ac1)

    # Linear forms: s2+s3+s8+s9-s0, s2+s3+s6+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: ame0, ame5, ame6, ame7, ame8, ame9.
    ame0 = max(co6, fx9)
    ame1 = min(amd9, ame0)
    ame2 = max(r2, ame1)
    ame3 = min(amd8, ame2)
    ame4 = min(amd6, ame3)
    ame5 = max(el2, ame4)
    ame6 = s3 + br4
    ame7 = a7 + c4
    ame8 = min(ame6, ame7)
    ame9 = min(fx8, wo6)

    # Linear forms: s2+s3+s4+s7+s8-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: amf0, amf5, amf6, amf9.
    amf0 = max(ame8, ame9)
    amf1 = max(lo8, amf0)
    amf2 = min(d6, amf1)
    amf3 = min(ame5, amf2)
    amf4 = min(amd3, amf3)
    amf5 = max(bf7, amf4)
    amf6 = c7 + aw8
    amf7 = min(n1, ll5)
    amf8 = min(te3, amf7)
    amf9 = max(cx0, amf8)

    # Linear forms: s2+s3+s4+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: amg0, amg4, amg6, amg9.
    amg0 = max(amf6, amf9)
    amg1 = min(n1, aw9)
    amg2 = max(g4, amg1)
    amg3 = min(m3, eb8)
    amg4 = min(amg2, amg3)
    amg5 = m0 + bd4
    amg6 = min(s10, cx2)
    amg7 = min(b6, amg6)
    amg8 = max(co6, amg7)
    amg9 = min(amg5, amg8)

    # Linear forms: s2+s3+s4+s7+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: amh6, amh9.
    amh0 = max(amg4, amg9)
    amh1 = m0 + aw8
    amh2 = max(te3, amh1)
    amh3 = min(amh0, amh2)
    amh4 = max(dw0, amh3)
    amh5 = min(amg0, amh4)
    amh6 = max(ax0, amh5)
    amh7 = max(ah4, ax0)
    amh8 = min(ac1, ld2)
    amh9 = min(amh7, amh8)

    # Combine branches by max and min.
    # Used in later blocks: ami2, ami5, ami7, ami9.
    ami0 = min(aw6, amh9)
    ami1 = max(l5, aj7)
    ami2 = max(ami0, ami1)
    ami3 = min(ah4, ar3)
    ami4 = max(av2, co6)
    ami5 = max(ami3, ami4)
    ami6 = min(ame0, ami5)
    ami7 = max(agm0, ami6)
    ami8 = min(r2, hp5)
    ami9 = min(lo5, ami8)

    # Linear forms: s2+s3+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: amj1, amj3, amj9.
    amj0 = max(ai3, ami9)
    amj1 = max(av2, qw1)
    amj2 = s3 + bp9
    amj3 = max(ap2, amj2)
    amj4 = max(fu0, amj3)
    amj5 = min(amj1, amj4)
    amj6 = min(amj0, amj5)
    amj7 = min(ami7, amj6)
    amj8 = min(ami2, amj7)
    amj9 = min(amh6, amj8)

    # Linear forms: s1+s6+s7+s8+s9+s10-s0, s1+s3+s10-s0-s4-s5, s1+s6+s7+s8+s9-s0, s1+s3+s9-s0-s4-s5.
    # Combine branches by max and min.
    # Used in later blocks: amk1, amk2, amk5, amk9.
    amk0 = min(amf5, amj9)
    amk1 = max(am9, amk0)
    amk2 = s6 + cx2
    amk3 = k5 - a5
    amk4 = min(amk2, amk3)
    amk5 = s6 + h4
    amk6 = k5 - e8
    amk7 = min(amk5, amk6)
    amk8 = max(dw0, amk7)
    amk9 = max(amk4, amk8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: aml3, aml4, aml5, aml8, aml9.
    aml0 = s4 + amk9
    aml1 = min(amk1, aml0)
    aml2 = min(amb0, aml1)
    aml3 = max(qy6, aml2)
    aml4 = max(fd3, aja6)
    aml5 = max(hb3, vf2)
    aml6 = min(s9, mi1)
    aml7 = min(fd3, all3)
    aml8 = max(aml6, aml7)
    aml9 = min(s9, b7)

    # Combine branches by max and min.
    # Used in later blocks: amm3, amm6, amm7, amm8, amm9.
    amm0 = max(vf2, aml9)
    amm1 = min(aml8, amm0)
    amm2 = max(la6, amm1)
    amm3 = min(aml5, amm2)
    amm4 = min(ac1, amm3)
    amm5 = max(vf2, amm4)
    amm6 = min(aml4, amm5)
    amm7 = max(l5, amm6)
    amm8 = max(s10, vo1)
    amm9 = max(e6, ke0)

    # Combine branches by max and min.
    # Used in later blocks: amn0, amn4, amn7, amn8, amn9.
    amn0 = min(ajq3, amm9)
    amn1 = min(we6, amn0)
    amn2 = min(amm8, amn1)
    amn3 = min(vj4, amn2)
    amn4 = max(aj7, amn3)
    amn5 = min(wj2, xu6)
    amn6 = max(db1, amn5)
    amn7 = min(wp0, amn6)
    amn8 = max(l5, amn7)
    amn9 = max(db1, amb2)

    # Combine branches by max and min.
    # Used in later blocks: amo6, amo7, amo9.
    amo0 = max(e6, xu4)
    amo1 = min(amn9, amo0)
    amo2 = min(vj2, amo1)
    amo3 = min(amn8, amo2)
    amo4 = max(cy5, amo3)
    amo5 = min(amn4, amo4)
    amo6 = max(co6, amo5)
    amo7 = max(vl4, vq4)
    amo8 = max(n1, vl3)
    amo9 = min(a8, amo8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: amp3, amp9.
    amp0 = min(akf8, amo9)
    amp1 = min(amo7, amp0)
    amp2 = min(amo6, amp1)
    amp3 = max(bf7, amp2)
    amp4 = max(db3, ali9)
    amp5 = max(co6, amp4)
    amp6 = s5 + jt1
    amp7 = max(g4, amp6)
    amp8 = min(vl6, amp7)
    amp9 = min(amp5, amp8)

    # Combine branches by max and min.
    # Used in later blocks: amq4, amq9.
    amq0 = max(lb6, amp9)
    amq1 = min(nl8, amq0)
    amq2 = min(amp3, amq1)
    amq3 = min(amm7, amq2)
    amq4 = max(vn4, amq3)
    amq5 = max(az0, dr6)
    amq6 = min(wp0, amq5)
    amq7 = max(s7, hf6)
    amq8 = max(amq6, amq7)
    amq9 = min(aiu0, amq8)

    # Combine branches by max and min.
    # Used in later blocks: amr1, amr7, amr9.
    amr0 = min(amq4, amq9)
    amr1 = max(an3, amr0)
    amr2 = max(hf6, alv3)
    amr3 = min(b8, ax5)
    amr4 = max(k9, amr3)
    amr5 = min(amr2, amr4)
    amr6 = min(pm5, amr5)
    amr7 = max(g0, amr6)
    amr8 = min(gr7, hw3)
    amr9 = max(lo7, amr8)

    # Combine branches by max and min.
    # Used in later blocks: amt0, amt5, amt8, amt9.
    amt0 = min(ac3, he5)
    amt1 = min(aq9, amt0)
    amt2 = min(amr9, amt1)
    amt3 = min(fx9, agc2)
    amt4 = max(ame8, amt3)
    amt5 = max(amt2, amt4)
    amt6 = min(ad3, he5)
    amt7 = min(aw5, amt6)
    amt8 = max(fd3, amt7)
    amt9 = max(ah4, bc1)

    # Combine branches by max and min.
    # Used in later blocks: amu3, amu4, amu9.
    amu0 = min(amb5, amt9)
    amu1 = max(an9, amu0)
    amu2 = min(amt8, amu1)
    amu3 = max(s9, amu2)
    amu4 = max(bc9, he5)
    amu5 = max(k1, amg6)
    amu6 = min(ah4, amu5)
    amu7 = min(fd3, fx8)
    amu8 = max(al0, amu7)
    amu9 = max(amu6, amu8)

    # Combine branches by max and min.
    # Used in later blocks: amv6, amv8, amv9.
    amv0 = min(amu4, amu9)
    amv1 = max(aj7, amv0)
    amv2 = min(bj5, amv1)
    amv3 = min(amu3, amv2)
    amv4 = min(hg3, amv3)
    amv5 = min(amt5, amv4)
    amv6 = max(uu2, amv5)
    amv7 = min(fk5, akq2)
    amv8 = max(alx3, amv7)
    amv9 = min(all9, amt0)

    # Combine branches by max and min.
    # Used in later blocks: amw1, amw5, amw7, amw9.
    amw0 = min(pl5, amv9)
    amw1 = max(aj7, amw0)
    amw2 = min(ap0, gj0)
    amw3 = max(hy8, amw2)
    amw4 = min(qe1, amw3)
    amw5 = max(an9, amw4)
    amw6 = min(m4, ad7)
    amw7 = max(ame7, amw6)
    amw8 = max(am4, hq0)
    amw9 = min(aq2, amw8)

    # Combine branches by max and min.
    # Used in later blocks: amx9.
    amx0 = max(k9, amw9)
    amx1 = min(amw7, amx0)
    amx2 = min(aw0, hq6)
    amx3 = max(k9, amx2)
    amx4 = min(gv7, amx3)
    amx5 = max(a6, amx4)
    amx6 = min(alm3, amx5)
    amx7 = min(amx1, amx6)
    amx8 = min(amw5, amx7)
    amx9 = min(amw1, amx8)

    # Linear forms: s1+s4+s7+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: amy0, amy6, amy7, amy8, amy9.
    amy0 = max(s8, amx9)
    amy1 = min(hf0, pa0)
    amy2 = max(c5, amy1)
    amy3 = max(f5, alp1)
    amy4 = min(ch9, amy3)
    amy5 = min(amy2, amy4)
    amy6 = max(zl5, amy5)
    amy7 = max(ah4, amj1)
    amy8 = s4 + jr8
    amy9 = min(d0, he5)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: amz9.
    amz0 = max(amy8, amy9)
    amz1 = max(mi5, amz0)
    amz2 = max(aiy2, amz1)
    amz3 = a4 + zm5
    amz4 = min(amz2, amz3)
    amz5 = min(amy7, amz4)
    amz6 = min(amy6, amz5)
    amz7 = min(amy0, amz6)
    amz8 = min(amv8, amz7)
    amz9 = min(amv6, amz8)

    # Combine branches by max and min.
    # Used in later blocks: ana6, ana8, ana9.
    ana0 = min(amr7, amz9)
    ana1 = max(qy6, ana0)
    ana2 = max(f5, aiy1)
    ana3 = min(ana1, ana2)
    ana4 = min(vu6, ana3)
    ana5 = min(amr1, ana4)
    ana6 = max(cm3, ana5)
    ana7 = max(ai6, wn1)
    ana8 = min(ld4, ana7)
    ana9 = max(ao5, ana8)

    # Combine branches by max and min.
    # Used in later blocks: anb3, anb9.
    anb0 = max(ai6, wj0)
    anb1 = min(e6, ew5)
    anb2 = max(au7, anb1)
    anb3 = min(ay8, dl1)
    anb4 = min(db1, lw9)
    anb5 = min(mp9, anb4)
    anb6 = min(anb3, anb5)
    anb7 = min(anb2, anb6)
    anb8 = min(anb0, anb7)
    anb9 = min(ana9, anb8)

    # Combine branches by max and min.
    # Used in later blocks: anc0, anc2, anc6, anc9.
    anc0 = max(rw8, anb9)
    anc1 = min(vg2, abe6)
    anc2 = min(wd6, anc1)
    anc3 = max(abv5, anc2)
    anc4 = min(mm5, anc3)
    anc5 = min(agv8, anc4)
    anc6 = max(g0, anc5)
    anc7 = min(al2, vg2)
    anc8 = min(wl2, anc7)
    anc9 = max(vi0, anc8)

    # Combine branches by max and min.
    # Used in later blocks: and3, and9.
    and0 = min(anc6, anc9)
    and1 = min(an7, and0)
    and2 = min(anc0, and1)
    and3 = max(aj0, and2)
    and4 = min(fe4, rm9)
    and5 = max(a7, and4)
    and6 = min(cv7, aez3)
    and7 = min(da1, and6)
    and8 = max(ai3, and7)
    and9 = min(and5, and8)

    # Combine branches by max and min.
    # Used in later blocks: ane1, ane3, ane5, ane8, ane9.
    ane0 = min(and3, and9)
    ane1 = max(s7, ane0)
    ane2 = max(mi1, wo2)
    ane3 = min(b7, ane2)
    ane4 = max(b8, abg8)
    ane5 = min(ar9, ane4)
    ane6 = min(anb3, ane5)
    ane7 = min(ane3, ane6)
    ane8 = max(cy5, ane7)
    ane9 = min(an0, vg4)

    # Combine branches by max and min.
    # Used in later blocks: anf9.
    anf0 = max(g0, ane9)
    anf1 = min(ane8, anf0)
    anf2 = max(ew5, anf1)
    anf3 = max(d7, dm1)
    anf4 = min(v0, anf3)
    anf5 = max(zr5, anf4)
    anf6 = min(cx5, anf5)
    anf7 = min(a7, vf2)
    anf8 = max(anf6, anf7)
    anf9 = min(anf2, anf8)

    # Combine branches by max and min.
    # Used in later blocks: ang1, ang7, ang8, ang9.
    ang0 = min(cf0, ta1)
    ang1 = max(anf9, ang0)
    ang2 = min(at7, ee4)
    ang3 = min(g0, anb3)
    ang4 = max(ang2, ang3)
    ang5 = min(qb9, wo5)
    ang6 = min(ang4, ang5)
    ang7 = max(an3, ang6)
    ang8 = max(aez3, amc1)
    ang9 = min(h1, ang8)

    # Combine branches by max and min.
    # Used in later blocks: anh5, anh9.
    anh0 = max(x2, ang9)
    anh1 = min(ang7, anh0)
    anh2 = min(bi5, anh1)
    anh3 = min(ang1, anh2)
    anh4 = min(ane1, anh3)
    anh5 = max(s8, anh4)
    anh6 = min(di6, vg4)
    anh7 = max(a6, anh6)
    anh8 = min(bi0, anh7)
    anh9 = max(an3, anh8)

    # Combine branches by max and min.
    # Used in later blocks: ani4, ani8, ani9.
    ani0 = min(vg7, anh9)
    ani1 = min(wn0, ani0)
    ani2 = max(az3, ani1)
    ani3 = min(anh5, ani2)
    ani4 = max(hf6, ani3)
    ani5 = max(bf6, ta0)
    ani6 = min(am2, ajj2)
    ani7 = max(ly2, ani6)
    ani8 = min(ani5, ani7)
    ani9 = max(vp6, adb0)

    # Combine branches by max and min.
    # Used in later blocks: anj1, anj2, anj9.
    anj0 = min(va2, acw6)
    anj1 = min(acp9, anj0)
    anj2 = max(eq6, alc7)
    anj3 = min(hj4, hq4)
    anj4 = max(aku7, anj3)
    anj5 = max(ce9, rm5)
    anj6 = min(ii6, anj5)
    anj7 = max(s6, m4)
    anj8 = max(anj6, anj7)
    anj9 = min(anj4, anj8)

    # Combine branches by max and min.
    # Used in later blocks: ank7, ank9.
    ank0 = min(anj2, anj9)
    ank1 = max(anj1, ank0)
    ank2 = min(fg1, lz9)
    ank3 = max(f8, ank2)
    ank4 = min(ank1, ank3)
    ank5 = min(ani9, ank4)
    ank6 = min(ani8, ank5)
    ank7 = max(e3, ank6)
    ank8 = min(fn6, afo5)
    ank9 = max(tn9, ank8)

    # Combine branches by max and min.
    # Used in later blocks: anl2, anl8, anl9.
    anl0 = min(ank7, ank9)
    anl1 = min(ani4, anl0)
    anl2 = max(j8, anl1)
    anl3 = min(vw5, akq3)
    anl4 = min(me5, anl3)
    anl5 = max(f1, anl4)
    anl6 = max(ap9, au1)
    anl7 = max(agm0, anl6)
    anl8 = min(anl5, anl7)
    anl9 = max(s7, qy6)

    # Combine branches by max and min.
    # Used in later blocks: anm0, anm1, anm7, anm8, anm9.
    anm0 = max(anl8, anl9)
    anm1 = min(a0, g1)
    anm2 = min(kh1, yd5)
    anm3 = max(s3, anm2)
    anm4 = max(c3, og3)
    anm5 = min(ada9, anm4)
    anm6 = min(anm3, anm5)
    anm7 = max(bq1, anm6)
    anm8 = min(aj0, fk4)
    anm9 = min(cg3, ed0)

    # Combine branches by max and min.
    # Used in later blocks: ann9.
    ann0 = max(afo4, anm9)
    ann1 = min(anm8, ann0)
    ann2 = min(ye7, ann1)
    ann3 = max(e4, ann2)
    ann4 = min(fh9, lc3)
    ann5 = min(th3, acp7)
    ann6 = max(ann4, ann5)
    ann7 = min(ca8, ann6)
    ann8 = min(ann3, ann7)
    ann9 = max(at5, ann8)

    # Combine branches by max and min.
    # Used in later blocks: ano9.
    ano0 = min(zx6, acq1)
    ano1 = min(ann9, ano0)
    ano2 = min(afm3, ano1)
    ano3 = max(g1, ano2)
    ano4 = min(em7, ajj2)
    ano5 = max(e4, ano4)
    ano6 = min(ano3, ano5)
    ano7 = max(d4, ano6)
    ano8 = min(anm7, ano7)
    ano9 = max(anm1, ano8)

    # Combine branches by max and min.
    # Used in later blocks: anp7, anp9.
    anp0 = min(e6, vk5)
    anp1 = max(fn4, aku7)
    anp2 = max(anp0, anp1)
    anp3 = min(aeq8, anp2)
    anp4 = min(fg0, anm8)
    anp5 = max(anp3, anp4)
    anp6 = min(ad5, anp5)
    anp7 = max(ez3, anp6)
    anp8 = min(ip1, yf1)
    anp9 = max(c7, anp8)

    # Combine branches by max and min.
    # Used in later blocks: anq4, anq8, anq9.
    anq0 = max(i0, vq1)
    anq1 = min(anp9, anq0)
    anq2 = min(anp7, anq1)
    anq3 = min(ano9, anq2)
    anq4 = max(e3, anq3)
    anq5 = min(gh9, afy3)
    anq6 = max(abu4, anq5)
    anq7 = min(acp7, anq6)
    anq8 = max(at5, anq7)
    anq9 = min(ew9, mk2)

    # Combine branches by max and min.
    # Used in later blocks: anr1, anr4, anr7, anr8, anr9.
    anr0 = max(p0, anq9)
    anr1 = max(f0, bh7)
    anr2 = min(aa1, anr1)
    anr3 = max(dm1, anr2)
    anr4 = min(anr0, anr3)
    anr5 = min(anq8, anr4)
    anr6 = min(ly1, anr5)
    anr7 = max(ed0, anr6)
    anr8 = max(adh4, afo4)
    anr9 = min(ka6, ada5)

    # Combine branches by max and min.
    # Used in later blocks: ant9.
    ant0 = max(bo0, anr9)
    ant1 = min(aiv8, ant0)
    ant2 = min(anr8, ant1)
    ant3 = min(c0, e4)
    ant4 = max(ia9, ant3)
    ant5 = max(ant2, ant4)
    ant6 = min(ahg1, ant5)
    ant7 = min(anr7, ant6)
    ant8 = min(anq4, ant7)
    ant9 = min(anm0, ant8)

    # Combine branches by max and min.
    # Used in later blocks: anu1, anu9.
    anu0 = min(anl2, ant9)
    anu1 = max(b9, anu0)
    anu2 = max(d5, cg6)
    anu3 = min(ew5, anu2)
    anu4 = max(g0, anu3)
    anu5 = max(mi1, xu4)
    anu6 = min(ec2, anu5)
    anu7 = max(az3, anu6)
    anu8 = min(aag5, anu7)
    anu9 = min(anu4, anu8)

    # Combine branches by max and min.
    # Used in later blocks: anv3, anv9.
    anv0 = max(ax0, anu9)
    anv1 = min(vn9, anv0)
    anv2 = min(anu1, anv1)
    anv3 = max(al0, anv2)
    anv4 = min(cr9, hg8)
    anv5 = max(he4, anv4)
    anv6 = max(aa9, fe5)
    anv7 = max(ia9, anv6)
    anv8 = min(jz7, anv7)
    anv9 = min(anv5, anv8)

    # Combine branches by max and min.
    # Used in later blocks: anw1, anw8, anw9.
    anw0 = min(akc4, anv9)
    anw1 = max(e4, anw0)
    anw2 = max(cr0, iy0)
    anw3 = min(rr4, anw2)
    anw4 = max(h6, an0)
    anw5 = min(rc3, anw4)
    anw6 = min(anw3, anw5)
    anw7 = max(aip0, anw6)
    anw8 = min(vd3, anw7)
    anw9 = max(n7, ki7)

    # Combine branches by max and min.
    # Used in later blocks: anx9.
    anx0 = max(jz5, kb2)
    anx1 = min(anw9, anx0)
    anx2 = min(tn8, anx1)
    anx3 = max(ia9, anx2)
    anx4 = max(n5, bn3)
    anx5 = min(anx3, anx4)
    anx6 = min(anw8, anx5)
    anx7 = min(anw1, anx6)
    anx8 = min(id0, anx7)
    anx9 = max(bq1, anx8)

    # Combine branches by max and min.
    # Used in later blocks: any6, any7, any9.
    any0 = min(da8, ki7)
    any1 = min(dm0, any0)
    any2 = max(jr8, any1)
    any3 = min(al2, any2)
    any4 = min(rq5, any3)
    any5 = max(h2, cf0)
    any6 = max(any4, any5)
    any7 = max(i7, ur5)
    any8 = min(u7, ye6)
    any9 = min(ft8, any8)

    # Combine branches by max and min.
    # Used in later blocks: anz9.
    anz0 = max(jr8, any9)
    anz1 = min(fu2, anz0)
    anz2 = min(any7, anz1)
    anz3 = max(at5, anz2)
    anz4 = max(an9, dm1)
    anz5 = min(ee6, fe6)
    anz6 = max(h2, anz5)
    anz7 = min(anz4, anz6)
    anz8 = min(ui7, anz7)
    anz9 = min(anz3, anz8)

    # Combine branches by max and min.
    # Used in later blocks: aoa4, aoa9.
    aoa0 = max(e4, anz9)
    aoa1 = max(x3, alb0)
    aoa2 = min(yz8, aoa1)
    aoa3 = max(at7, aoa2)
    aoa4 = max(k1, anr1)
    aoa5 = min(kk9, aoa4)
    aoa6 = min(aoa3, aoa5)
    aoa7 = min(aoa0, aoa6)
    aoa8 = min(any6, aoa7)
    aoa9 = max(gm3, aoa8)

    # Combine branches by max and min.
    # Used in later blocks: aob4, aob9.
    aob0 = min(ar7, qp3)
    aob1 = max(gm2, aob0)
    aob2 = min(aoa9, aob1)
    aob3 = min(anx9, aob2)
    aob4 = max(g1, aob3)
    aob5 = min(h3, u7)
    aob6 = max(f0, aob5)
    aob7 = min(em8, tq8)
    aob8 = min(aob6, aob7)
    aob9 = min(anh9, aob8)

    # Combine branches by max and min.
    # Used in later blocks: aoc7, aoc9.
    aoc0 = max(s9, aob9)
    aoc1 = min(f1, dr6)
    aoc2 = max(afw4, aoc1)
    aoc3 = max(ana8, aoc2)
    aoc4 = min(aoc0, aoc3)
    aoc5 = max(at5, aoc4)
    aoc6 = min(lj3, aoc5)
    aoc7 = max(p0, aoc6)
    aoc8 = max(y2, bh7)
    aoc9 = min(anr4, aoc8)

    # Combine branches by max and min.
    # Used in later blocks: aod0, aod9.
    aod0 = max(dr6, aoc9)
    aod1 = min(ic2, lx4)
    aod2 = min(tu7, aod1)
    aod3 = max(bf6, aod2)
    aod4 = min(zc6, aod3)
    aod5 = max(i4, ia9)
    aod6 = min(tt6, aod5)
    aod7 = min(aod4, aod6)
    aod8 = max(a7, aod7)
    aod9 = min(ew5, aod8)

    # Combine branches by max and min.
    # Used in later blocks: aoe3, aoe4, aoe9.
    aoe0 = max(e9, aod9)
    aoe1 = min(aod0, aoe0)
    aoe2 = min(aoc7, aoe1)
    aoe3 = max(bm7, aoe2)
    aoe4 = max(s8, xj4)
    aoe5 = min(ti6, alz8)
    aoe6 = min(on6, aoe5)
    aoe7 = max(e3, dw0)
    aoe8 = max(qy6, aoe7)
    aoe9 = max(aoe6, aoe8)

    # Combine branches by max and min.
    # Used in later blocks: aof9.
    aof0 = max(bc9, aoa4)
    aof1 = min(l2, aof0)
    aof2 = max(vq1, aof1)
    aof3 = max(jg0, vm8)
    aof4 = min(pq9, aof3)
    aof5 = min(aof2, aof4)
    aof6 = min(aoe9, aof5)
    aof7 = min(aoe4, aof6)
    aof8 = min(aoe3, aof7)
    aof9 = min(aob4, aof8)

    # Linear forms: s2+s4+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: aog1, aog9.
    aog0 = max(al0, aof9)
    aog1 = s4 + c4
    aog2 = max(da7, jp7)
    aog3 = min(aog1, aog2)
    aog4 = max(m5, lb6)
    aog5 = max(of6, aog4)
    aog6 = max(aog3, aog5)
    aog7 = min(aog0, aog6)
    aog8 = max(hf6, aog7)
    aog9 = min(anv3, aog8)

    # Combine branches by max and min.
    # Used in later blocks: aoh2, aoh7, aoh8, aoh9.
    aoh0 = min(ana6, aog9)
    aoh1 = min(aml3, aoh0)
    aoh2 = max(jj9, aoh1)
    aoh3 = max(fj4, je1)
    aoh4 = min(ij9, aoh3)
    aoh5 = max(aj3, aoh4)
    aoh6 = min(afe7, aoh5)
    aoh7 = max(g0, aoh6)
    aoh8 = max(g5, cl2)
    aoh9 = min(adm3, aoh8)

    # Combine branches by max and min.
    # Used in later blocks: aoi9.
    aoi0 = min(aki6, aoh9)
    aoi1 = min(aoh7, aoi0)
    aoi2 = max(a6, aoi1)
    aoi3 = min(ai3, afd4)
    aoi4 = max(aw7, aoi3)
    aoi5 = max(hw5, aec1)
    aoi6 = min(xl2, aoi5)
    aoi7 = min(aoi4, aoi6)
    aoi8 = min(aoi2, aoi7)
    aoi9 = max(bn3, aoi8)

    # Combine branches by max and min.
    # Used in later blocks: aoj4, aoj6, aoj8, aoj9.
    aoj0 = min(w4, aoh8)
    aoj1 = max(cz5, ail7)
    aoj2 = max(aoj0, aoj1)
    aoj3 = max(j0, bb9)
    aoj4 = min(aoj2, aoj3)
    aoj5 = max(j0, dm8)
    aoj6 = min(bj6, aoj5)
    aoj7 = min(g0, gr4)
    aoj8 = max(aoj6, aoj7)
    aoj9 = min(au7, mn0)

    # Combine branches by max and min.
    # Used in later blocks: aok1, aok2, aok5, aok9.
    aok0 = min(aoj8, aoj9)
    aok1 = max(aoj4, aok0)
    aok2 = min(an8, aw7)
    aok3 = max(in2, aoj6)
    aok4 = min(dm5, aok3)
    aok5 = max(ab6, aok4)
    aok6 = max(ai4, jb7)
    aok7 = min(hw5, aok6)
    aok8 = max(dp3, aok7)
    aok9 = min(aok5, aok8)

    # Combine branches by max and min.
    # Used in later blocks: aol4, aol7, aol8, aol9.
    aol0 = max(hw5, aok9)
    aol1 = max(cz6, dp4)
    aol2 = min(aol0, aol1)
    aol3 = max(bj6, aol2)
    aol4 = max(aok2, aol3)
    aol5 = max(cz1, yh1)
    aol6 = min(bd0, aol5)
    aol7 = max(hz6, aol6)
    aol8 = min(ak4, dm8)
    aol9 = max(hw5, aol8)

    # Combine branches by max and min.
    # Used in later blocks: aom8, aom9.
    aom0 = min(aez2, aol9)
    aom1 = min(xz2, adn7)
    aom2 = min(aom0, aom1)
    aom3 = min(aol7, aom2)
    aom4 = min(aol4, aom3)
    aom5 = max(ai3, aom4)
    aom6 = min(aok1, aom5)
    aom7 = min(afe5, aom6)
    aom8 = max(f6, aom7)
    aom9 = min(vb8, aok9)

    # Combine branches by max and min.
    # Used in later blocks: aon3, aon4, aon5, aon7, aon8, aon9.
    aon0 = max(aec1, aom9)
    aon1 = min(aom8, aon0)
    aon2 = min(aoi9, aon1)
    aon3 = max(s7, aon2)
    aon4 = max(j1, bn3)
    aon5 = min(al2, ar9)
    aon6 = min(xj7, aon5)
    aon7 = max(j1, am4)
    aon8 = min(a6, aon7)
    aon9 = max(aon6, aon8)

    # Combine branches by max and min.
    # Used in later blocks: aoo6, aoo9.
    aoo0 = max(bd0, aon9)
    aoo1 = min(em8, jp4)
    aoo2 = min(adj0, aoo1)
    aoo3 = min(aoo0, aoo2)
    aoo4 = max(at5, aoo3)
    aoo5 = min(aon4, aoo4)
    aoo6 = max(s9, aoo5)
    aoo7 = max(ay6, oq3)
    aoo8 = min(cf3, aoo7)
    aoo9 = min(yg4, aoo8)

    # Combine branches by max and min.
    # Used in later blocks: aop3, aop4, aop9.
    aop0 = max(hw3, aoo9)
    aop1 = min(bc4, aop0)
    aop2 = min(aoo6, aop1)
    aop3 = max(bm7, aop2)
    aop4 = min(f0, be5)
    aop5 = min(adq8, aop4)
    aop6 = min(j5, aop5)
    aop7 = max(op6, aop6)
    aop8 = min(yg2, aop7)
    aop9 = max(f1, aop8)

    # Linear forms: s4+s7+s8+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: aoq4, aoq9.
    aoq0 = min(xw5, aop9)
    aoq1 = max(bd9, xk6)
    aoq2 = min(xk4, aoq1)
    aoq3 = max(di3, aoq2)
    aoq4 = s4 + y8
    aoq5 = max(aw3, aoq4)
    aoq6 = min(xl4, aoq5)
    aoq7 = min(aoq3, aoq6)
    aoq8 = min(aon9, aoq7)
    aoq9 = max(aoq0, aoq8)

    # Combine branches by max and min.
    # Used in later blocks: aor6, aor9.
    aor0 = min(ar9, po3)
    aor1 = max(al2, abg8)
    aor2 = min(aor0, aor1)
    aor3 = max(ai3, aor2)
    aor4 = min(d7, aor3)
    aor5 = min(ao5, aor0)
    aor6 = max(aor4, aor5)
    aor7 = max(adt6, aor6)
    aor8 = min(aon5, aor7)
    aor9 = max(a9, aor8)

    # Combine branches by max and min.
    # Used in later blocks: aot4, aot7, aot8, aot9.
    aot0 = max(oq3, aor6)
    aot1 = min(am4, aez1)
    aot2 = min(aot0, aot1)
    aot3 = min(aor9, aot2)
    aot4 = max(bd0, afc6)
    aot5 = min(hw5, vh2)
    aot6 = min(aot4, aot5)
    aot7 = max(aot3, aot6)
    aot8 = max(au7, mr2)
    aot9 = max(d7, xq0)

    # Combine branches by max and min.
    # Used in later blocks: aou0, aou8, aou9.
    aou0 = min(xn5, aot9)
    aou1 = min(aot8, aou0)
    aou2 = min(xl0, ane5)
    aou3 = min(aou1, aou2)
    aou4 = max(dl9, aou3)
    aou5 = min(xk1, xk6)
    aou6 = min(aou4, aou5)
    aou7 = max(am2, aou6)
    aou8 = max(yg7, aou7)
    aou9 = min(xl5, aot4)

    # Combine branches by max and min.
    # Used in later blocks: aov5, aov9.
    aov0 = min(abu4, aou9)
    aov1 = max(ee4, aov0)
    aov2 = min(adt5, aov1)
    aov3 = min(aou8, aov2)
    aov4 = min(aot7, aov3)
    aov5 = max(f6, aov4)
    aov6 = min(bd1, fv6)
    aov7 = max(aj3, aov6)
    aov8 = max(ai7, aw7)
    aov9 = min(aov7, aov8)

    # Combine branches by max and min.
    # Used in later blocks: aow3, aow5, aow9.
    aow0 = min(pf3, zk0)
    aow1 = min(aov9, aow0)
    aow2 = min(bd3, aow1)
    aow3 = max(g0, aow2)
    aow4 = min(gw4, yc4)
    aow5 = max(aj3, aow4)
    aow6 = max(bn6, hz6)
    aow7 = min(fx2, aow6)
    aow8 = min(pf1, aow7)
    aow9 = min(yl2, aow8)

    # Combine branches by max and min.
    # Used in later blocks: aox2, aox9.
    aox0 = min(akh2, aow9)
    aox1 = min(aow5, aox0)
    aox2 = max(aon8, aox1)
    aox3 = max(f0, xk6)
    aox4 = min(dl9, aox3)
    aox5 = min(xl4, aol8)
    aox6 = min(xq0, aox5)
    aox7 = min(xt0, aox6)
    aox8 = max(aox4, aox7)
    aox9 = min(kp6, aox8)

    # Combine branches by max and min.
    # Used in later blocks: aoy2, aoy6, aoy9.
    aoy0 = min(aox2, aox9)
    aoy1 = min(aow3, aoy0)
    aoy2 = max(bn3, aoy1)
    aoy3 = min(dp3, adr3)
    aoy4 = min(bd5, yh1)
    aoy5 = max(e3, aoy4)
    aoy6 = max(aoy3, aoy5)
    aoy7 = max(bj6, mr2)
    aoy8 = min(aop4, aoy7)
    aoy9 = min(tw9, aoy8)

    # Combine branches by max and min.
    # Used in later blocks: aoz9.
    aoz0 = max(op6, aoy9)
    aoz1 = min(afd8, aoz0)
    aoz2 = min(aoy6, aoz1)
    aoz3 = max(bb7, aoz2)
    aoz4 = min(nl3, aon7)
    aoz5 = min(aoz3, aoz4)
    aoz6 = max(am9, aoz5)
    aoz7 = min(aoy2, aoz6)
    aoz8 = min(aov5, aoz7)
    aoz9 = max(s8, aoz8)

    # Combine branches by max and min.
    # Used in later blocks: apa8, apa9.
    apa0 = min(bd0, aoj9)
    apa1 = max(au1, apa0)
    apa2 = min(bn3, apa1)
    apa3 = max(s9, apa2)
    apa4 = max(s10, aa9)
    apa5 = min(ar9, apa4)
    apa6 = max(ai3, apa5)
    apa7 = min(apa3, apa6)
    apa8 = max(ow8, apa7)
    apa9 = min(bc9, iq2)

    # Combine branches by max and min.
    # Used in later blocks: apb2, apb3, apb7, apb9.
    apb0 = min(j5, alp0)
    apb1 = max(xo5, apb0)
    apb2 = max(apa9, apb1)
    apb3 = min(fv0, hw5)
    apb4 = max(cj0, apb3)
    apb5 = min(s10, oz2)
    apb6 = max(co6, apb5)
    apb7 = max(xq8, apb6)
    apb8 = min(jg1, apb7)
    apb9 = min(apb4, apb8)

    # Combine branches by max and min.
    # Used in later blocks: apc6, apc7, apc9.
    apc0 = min(apb2, apb9)
    apc1 = min(apa8, apc0)
    apc2 = min(aoz9, apc1)
    apc3 = min(aoq9, apc2)
    apc4 = min(aop3, apc3)
    apc5 = min(aon3, apc4)
    apc6 = max(al0, apc5)
    apc7 = max(aw3, bj2)
    apc8 = max(bf7, dp3)
    apc9 = min(aec0, apc8)

    # Linear forms: s1+s2+s6+s7+s8+s9+s10-s0-s5, s3+s6+s7+s8+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: apd6, apd8, apd9.
    apd0 = min(apc7, apc9)
    apd1 = max(ff6, apd0)
    apd2 = min(qv9, apd1)
    apd3 = min(aid6, apd2)
    apd4 = max(ym9, apd3)
    apd5 = min(apc6, apd4)
    apd6 = max(bn2, apd5)
    apd7 = s1 + l4
    apd8 = min(e3, apd7)
    apd9 = s8 + bb2

    # Combine branches by max and min.
    # Used in later blocks: ape1, ape7, ape9.
    ape0 = min(aok5, apd9)
    ape1 = max(aj7, ape0)
    ape2 = min(fg1, yf8)
    ape3 = max(do2, ov1)
    ape4 = min(alc9, ape3)
    ape5 = min(yn4, ape4)
    ape6 = min(ape2, ape5)
    ape7 = max(f8, ape6)
    ape8 = min(op0, xy6)
    ape9 = max(dp3, ape8)

    # Combine branches by max and min.
    # Used in later blocks: apf9.
    apf0 = min(ox5, aba0)
    apf1 = min(oy2, apf0)
    apf2 = max(bb9, cr0)
    apf3 = max(apf1, apf2)
    apf4 = max(xa7, xo5)
    apf5 = min(bk3, apf4)
    apf6 = min(apf3, apf5)
    apf7 = min(ape9, apf6)
    apf8 = min(ape7, apf7)
    apf9 = min(ape1, apf8)

    # Combine branches by max and min.
    # Used in later blocks: apg0, apg3, apg6, apg9.
    apg0 = max(ox2, apf9)
    apg1 = min(mh4, abh8)
    apg2 = min(aoj8, apg1)
    apg3 = max(abu8, apg2)
    apg4 = min(yh4, aez1)
    apg5 = min(f0, np6)
    apg6 = max(apg4, apg5)
    apg7 = min(au7, bj5)
    apg8 = min(yf8, apg7)
    apg9 = max(oo9, apg8)

    # Linear forms: s2+s3+s4+s6+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: aph8, aph9.
    aph0 = min(abh7, apg9)
    aph1 = min(apg6, aph0)
    aph2 = min(apg3, aph1)
    aph3 = max(f6, aph2)
    aph4 = min(apg0, aph3)
    aph5 = max(apd8, aph4)
    aph6 = min(yn9, aph5)
    aph7 = min(apd6, aph6)
    aph8 = max(y3, aph7)
    aph9 = m0 + bb8

    # Linear forms: s2+s3+s4+s6-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: api0, api1, api2, api3, api5, api9.
    api0 = aph9 - s9
    api1 = min(ba0, fv1)
    api2 = min(cn3, uc3)
    api3 = min(uc6, api2)
    api4 = max(g9, l5)
    api5 = max(d4, api4)
    api6 = min(akb6, api5)
    api7 = min(api3, api6)
    api8 = max(co6, api7)
    api9 = min(amf9, api8)

    # Combine branches by max and min.
    # Used in later blocks: apj2, apj8, apj9.
    apj0 = max(api1, api9)
    apj1 = min(ajr1, apj0)
    apj2 = max(bf7, apj1)
    apj3 = min(d9, ajc7)
    apj4 = max(ai2, apj3)
    apj5 = min(kk8, apj4)
    apj6 = min(api3, apj5)
    apj7 = max(s10, apj6)
    apj8 = min(ll8, apj7)
    apj9 = min(s8, amk5)

    # Linear forms: s2+s3+s4+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: apk0, apk7, apk9.
    apk0 = max(apj8, apj9)
    apk1 = s3 + i1
    apk2 = max(kk8, apk1)
    apk3 = max(cx2, aph9)
    apk4 = min(s9, apk3)
    apk5 = min(apk2, apk4)
    apk6 = min(alj5, apk5)
    apk7 = max(dw0, apk6)
    apk8 = max(h4, ll6)
    apk9 = min(cx2, apk8)

    # Linear forms: s2+s3+s4+s6+s8-s0-s5, s2+s3+s4+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: apl9.
    apl0 = c7 + bb8
    apl1 = max(apk9, apl0)
    apl2 = s2 + bd4
    apl3 = min(apl1, apl2)
    apl4 = min(kk8, ll7)
    apl5 = max(apl3, apl4)
    apl6 = max(n1, amg0)
    apl7 = min(amk2, apl6)
    apl8 = min(apl5, apl7)
    apl9 = min(apk7, apl8)

    # Linear forms: s1+s2+s4+s8+s10-s0-s5, s1+s2+s3+s8+s10-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: apm2, apm3, apm4, apm5, apm9.
    apm0 = min(apk0, apl9)
    apm1 = min(apj2, apm0)
    apm2 = max(api0, apm1)
    apm3 = min(co6, xo4)
    apm4 = c7 + ab5
    apm5 = a4 + apm4
    apm6 = min(xo5, apm5)
    apm7 = min(am3, gt9)
    apm8 = max(apm6, apm7)
    apm9 = min(yg7, apm8)

    # Linear forms: s1+s2+s3+s7-s0-s5, s1+s2+s4+s7+s10-s0-s5, s1+s2+s3+s7+s10-s0-s5.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: apn0, apn1, apn3, apn4, apn5, apn6, apn9.
    apn0 = max(apm3, apm9)
    apn1 = s2 + all1
    apn2 = min(apm5, apn1)
    apn3 = s9 + apn2
    apn4 = max(ov0, apn3)
    apn5 = min(n1, xm8)
    apn6 = t2 + ab5
    apn7 = a4 + apn6
    apn8 = min(apn5, apn7)
    apn9 = max(g4, apn8)

    # Linear forms: s1+s2+s4+s8+s9-s0-s5, s1+s2+s3+s8+s9-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: apo3, apo8, apo9.
    apo0 = min(yn2, alh3)
    apo1 = max(gt9, apo0)
    apo2 = min(apn9, apo1)
    apo3 = c7 + ag8
    apo4 = a4 + apo3
    apo5 = min(bj2, apo4)
    apo6 = max(apo2, apo5)
    apo7 = min(apn4, apo6)
    apo8 = min(apn0, apo7)
    apo9 = max(yk5, apn1)

    # Linear forms: s1+s4+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: app9.
    app0 = max(apo8, apo9)
    app1 = max(ajq3, amk5)
    app2 = max(fd3, app1)
    app3 = min(mi7, app2)
    app4 = s4 + ah0
    app5 = max(app3, app4)
    app6 = min(app0, app5)
    app7 = min(aoq4, apb3)
    app8 = max(app6, app7)
    app9 = min(apm2, app8)

    # Combine branches by max and min.
    # Used in later blocks: apq0, apq1, apq9.
    apq0 = max(ah0, app9)
    apq1 = min(ax0, mr2)
    apq2 = max(fd3, apq1)
    apq3 = min(xk6, apq2)
    apq4 = max(gr4, apq3)
    apq5 = min(s9, xn5)
    apq6 = max(xk6, apq5)
    apq7 = min(aml8, apq6)
    apq8 = max(op1, apq7)
    apq9 = min(apq4, apq8)

    # Combine branches by max and min.
    # Used in later blocks: apr1, apr2, apr7, apr9.
    apr0 = min(ac1, apq9)
    apr1 = max(xk6, apr0)
    apr2 = min(aez9, afd4)
    apr3 = max(xr8, amn7)
    apr4 = min(adl4, apr3)
    apr5 = max(xq2, apr4)
    apr6 = min(apr2, apr5)
    apr7 = max(dl9, apr6)
    apr8 = min(ac1, xn5)
    apr9 = max(fd3, apr8)

    # Combine branches by max and min.
    # Used in later blocks: apt2, apt6, apt7, apt9.
    apt0 = min(apr7, apr9)
    apt1 = min(apr1, apt0)
    apt2 = max(l5, apt1)
    apt3 = min(aj7, dn1)
    apt4 = min(jb7, vi6)
    apt5 = min(xm9, apt4)
    apt6 = max(apt3, apt5)
    apt7 = max(xq2, amn9)
    apt8 = max(gr3, hw5)
    apt9 = min(xt0, apt8)

    # Linear forms: s1+s2+s4+s7-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: apu2, apu9.
    apu0 = min(apt7, apt9)
    apu1 = max(dl9, apu0)
    apu2 = e3 + y3
    apu3 = max(s10, apu2)
    apu4 = max(hw5, xq8)
    apu5 = min(ajq3, apu4)
    apu6 = min(apu3, apu5)
    apu7 = min(apu1, apu6)
    apu8 = min(apt6, apu7)
    apu9 = min(apt2, apu8)

    # Linear forms: s1+s2+s7+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: apv4, apv6, apv9.
    apv0 = s2 + v6
    apv1 = max(g4, apv0)
    apv2 = min(bb3, apv1)
    apv3 = min(apn5, apv2)
    apv4 = max(xu3, apv3)
    apv5 = min(co6, apv4)
    apv6 = max(apu9, apv5)
    apv7 = min(t5, xu7)
    apv8 = max(xm3, apv7)
    apv9 = min(akf7, apv8)

    # Linear forms: s1+s2+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: apw1, apw9.
    apw0 = min(apv6, apv9)
    apw1 = max(bf7, apw0)
    apw2 = max(vi5, xp0)
    apw3 = s2 + i7
    apw4 = max(be5, apw3)
    apw5 = min(xu8, air2)
    apw6 = min(apw4, apw5)
    apw7 = min(apv4, apw6)
    apw8 = min(apw2, apw7)
    apw9 = max(xn5, apw8)

    # Combine branches by max and min.
    # Used in later blocks: apx7, apx8, apx9.
    apx0 = max(hw5, yg7)
    apx1 = max(am3, apm4)
    apx2 = max(s10, xq2)
    apx3 = min(apx1, apx2)
    apx4 = min(apx0, apx3)
    apx5 = max(apm3, apx4)
    apx6 = min(apw9, apx5)
    apx7 = max(aec1, apx6)
    apx8 = min(apo3, apx5)
    apx9 = min(apn5, apn6)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: apy9.
    apy0 = max(g4, apx9)
    apy1 = min(oy0, apy0)
    apy2 = max(apx8, apy1)
    apy3 = apn3 - a4
    apy4 = max(ov1, apy3)
    apy5 = min(apb7, apy4)
    apy6 = min(apy2, apy5)
    apy7 = max(ox2, apy6)
    apy8 = max(bj3, bn1)
    apy9 = min(apy7, apy8)

    # Linear forms: s3+s4+s6+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: apz9.
    apz0 = max(apu2, apy9)
    apz1 = min(apx7, apz0)
    apz2 = min(apw1, apz1)
    apz3 = max(alc0, apz2)
    apz4 = s3 + gu0
    apz5 = max(ba0, lv6)
    apz6 = max(my1, apz5)
    apz7 = max(apz4, apz6)
    apz8 = min(apz3, apz7)
    apz9 = min(apq0, apz8)

    # Combine branches by max and min.
    # Used in later blocks: aqa1, aqa7, aqa9.
    aqa0 = min(aph8, apz9)
    aqa1 = max(bb8, aqa0)
    aqa2 = min(bj4, api2)
    aqa3 = min(y3, ie3)
    aqa4 = max(aqa2, aqa3)
    aqa5 = min(qq2, aqa4)
    aqa6 = min(n5, y8)
    aqa7 = max(aqa5, aqa6)
    aqa8 = min(fm7, api5)
    aqa9 = max(s7, aqa8)

    # Combine branches by max and min.
    # Used in later blocks: aqb2, aqb3, aqb9.
    aqb0 = min(rc1, aqa9)
    aqb1 = min(aqa7, aqb0)
    aqb2 = max(api0, aqb1)
    aqb3 = max(bf6, cy8)
    aqb4 = min(i3, bn2)
    aqb5 = max(aqb3, aqb4)
    aqb6 = min(akh8, aqb5)
    aqb7 = max(bj4, aqb6)
    aqb8 = min(do1, aqb7)
    aqb9 = max(hf6, aqb8)

    # Combine branches by max and min.
    # Used in later blocks: aqc1, aqc4, aqc5, aqc9.
    aqc0 = min(aqb2, aqb9)
    aqc1 = max(s8, aqc0)
    aqc2 = max(k8, hf9)
    aqc3 = max(tk2, vf2)
    aqc4 = min(aqc2, aqc3)
    aqc5 = max(ax1, api0)
    aqc6 = min(im3, aqc5)
    aqc7 = min(co0, aqc6)
    aqc8 = max(ax0, aqc7)
    aqc9 = min(aqc4, aqc8)

    # Combine branches by max and min.
    # Used in later blocks: aqd0, aqd3, aqd9.
    aqd0 = max(ag7, aqc9)
    aqd1 = min(cj5, fn7)
    aqd2 = min(kj0, aqd1)
    aqd3 = max(s8, aqd2)
    aqd4 = max(q1, ja0)
    aqd5 = min(hn2, qe5)
    aqd6 = min(aqd4, aqd5)
    aqd7 = min(s6, acx4)
    aqd8 = max(aqd6, aqd7)
    aqd9 = min(eo8, aqd8)

    # Combine branches by max and min.
    # Used in later blocks: aqe3, aqe4, aqe7, aqe9.
    aqe0 = max(s7, aqd9)
    aqe1 = min(aqd3, aqe0)
    aqe2 = min(jt0, aqe1)
    aqe3 = max(ba0, aqe2)
    aqe4 = max(h4, ax0)
    aqe5 = max(f1, y2)
    aqe6 = max(cf8, aqe5)
    aqe7 = max(ag8, aqe6)
    aqe8 = min(afy2, aqe7)
    aqe9 = max(c0, aqe8)

    # Linear forms: s1+s3+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: aqf6, aqf7, aqf9.
    aqf0 = min(aqe4, aqe9)
    aqf1 = max(s6, ad4)
    aqf2 = max(aqf0, aqf1)
    aqf3 = min(aqe3, aqf2)
    aqf4 = min(aqd0, aqf3)
    aqf5 = min(aqc1, aqf4)
    aqf6 = max(al0, aqf5)
    aqf7 = a8 - j0
    aqf8 = max(aq1, lb4)
    aqf9 = min(lb6, aqf8)

    # Linear forms: s1+s3+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: aqg3, aqg9.
    aqg0 = s3 + fc9
    aqg1 = max(dl1, aqg0)
    aqg2 = min(alj2, aqg1)
    aqg3 = max(aqf9, aqg2)
    aqg4 = min(mq7, amm3)
    aqg5 = max(adl3, anc2)
    aqg6 = min(wj3, aqg5)
    aqg7 = min(s8, ai8)
    aqg8 = max(aqg6, aqg7)
    aqg9 = max(aqg4, aqg8)

    # Combine branches by max and min.
    # Used in later blocks: aqh1, aqh6, aqh9.
    aqh0 = max(ao4, abe6)
    aqh1 = min(ax2, lp1)
    aqh2 = max(la6, ane3)
    aqh3 = min(wj6, aqh2)
    aqh4 = min(aqh1, aqh3)
    aqh5 = min(aqh0, aqh4)
    aqh6 = max(ak7, aqh5)
    aqh7 = min(fd3, hb3)
    aqh8 = min(xu4, aqh7)
    aqh9 = max(al0, aqh8)

    # Combine branches by max and min.
    # Used in later blocks: aqi9.
    aqi0 = min(mi1, aqh9)
    aqi1 = max(aj7, aqi0)
    aqi2 = min(ao0, ax0)
    aqi3 = min(aqi1, aqi2)
    aqi4 = max(abe5, aqi3)
    aqi5 = min(wp2, aqi4)
    aqi6 = min(aqh6, aqi5)
    aqi7 = min(aqg9, aqi6)
    aqi8 = max(bf7, aqi7)
    aqi9 = min(aqg3, aqi8)

    # Combine branches by max and min.
    # Used in later blocks: aqj0, aqj8, aqj9.
    aqj0 = max(aqf7, aqi9)
    aqj1 = min(gh5, zv9)
    aqj2 = min(py7, aqj1)
    aqj3 = max(cf8, aqj2)
    aqj4 = max(hf6, jf4)
    aqj5 = min(zw1, aqj4)
    aqj6 = min(aqj3, aqj5)
    aqj7 = min(akc6, aqj6)
    aqj8 = max(e3, aqj7)
    aqj9 = min(y2, qe4)

    # Combine branches by max and min.
    # Used in later blocks: aqk9.
    aqk0 = max(aqb3, aqj9)
    aqk1 = max(bc9, agv6)
    aqk2 = max(a7, cy8)
    aqk3 = min(aqk1, aqk2)
    aqk4 = max(ia9, aqk3)
    aqk5 = min(aqk0, aqk4)
    aqk6 = max(s4, aqk5)
    aqk7 = min(ajg6, aqk6)
    aqk8 = min(aqj8, aqk7)
    aqk9 = max(afx4, aqk8)

    # Combine branches by max and min.
    # Used in later blocks: aql9.
    aql0 = min(e9, ax8)
    aql1 = max(j7, aql0)
    aql2 = min(f5, ah3)
    aql3 = min(vi8, aql2)
    aql4 = min(aql1, aql3)
    aql5 = max(s9, aql4)
    aql6 = min(al0, aql5)
    aql7 = min(ff2, aql1)
    aql8 = max(ee4, aql7)
    aql9 = max(aql6, aql8)

    # Combine branches by max and min.
    # Used in later blocks: aqm5, aqm9.
    aqm0 = min(a6, aql9)
    aqm1 = max(k5, cx3)
    aqm2 = max(u7, hf6)
    aqm3 = min(aqm1, aqm2)
    aqm4 = min(ld3, aqm3)
    aqm5 = max(aqm0, aqm4)
    aqm6 = min(ah5, ec3)
    aqm7 = min(ajb5, akn3)
    aqm8 = max(aqm6, aqm7)
    aqm9 = min(ajb1, aqm8)

    # Combine branches by max and min.
    # Used in later blocks: aqn6, aqn7, aqn9.
    aqn0 = min(aqm5, aqm9)
    aqn1 = max(ag7, aqn0)
    aqn2 = max(mr0, vl9)
    aqn3 = min(aqe7, aqn2)
    aqn4 = min(ajc6, aqn3)
    aqn5 = min(aqn1, aqn4)
    aqn6 = max(bf7, aqn5)
    aqn7 = max(rv2, ug7)
    aqn8 = min(bb0, zv8)
    aqn9 = max(g0, aqn8)

    # Combine branches by max and min.
    # Used in later blocks: aqo3, aqo6, aqo9.
    aqo0 = max(jy8, aqn9)
    aqo1 = min(aqc4, aqo0)
    aqo2 = min(aqn7, aqo1)
    aqo3 = min(e9, ac1)
    aqo4 = min(eo0, aqo3)
    aqo5 = max(aqo2, aqo4)
    aqo6 = min(ba0, aqo5)
    aqo7 = max(aq6, vq0)
    aqo8 = max(bf7, co6)
    aqo9 = min(aqo7, aqo8)

    # Linear forms: s3+s4+s7+s9+s10-s0.
    # Combine branches by max and min.
    # Used in later blocks: aqp3, aqp4, aqp9.
    aqp0 = min(s9, k9)
    aqp1 = max(pa1, aqp0)
    aqp2 = min(cx3, aqp1)
    aqp3 = max(aqo9, aqp2)
    aqp4 = max(xn1, xz8)
    aqp5 = max(xv2, xx5)
    aqp6 = s7 + hw5
    aqp7 = min(aqp5, aqp6)
    aqp8 = max(xm3, aqp7)
    aqp9 = min(t5, aqp8)

    # Combine branches by max and min.
    # Used in later blocks: aqq8, aqq9.
    aqq0 = min(aqp4, aqp9)
    aqq1 = min(yg5, aqq0)
    aqq2 = max(ow8, xh6)
    aqq3 = max(aqq1, aqq2)
    aqq4 = min(aqp3, aqq3)
    aqq5 = max(ba0, aqq4)
    aqq6 = max(s8, k5)
    aqq7 = min(aqq5, aqq6)
    aqq8 = max(aqo6, aqq7)
    aqq9 = min(ft9, hf4)

    # Linear forms: s2+s3+s6+s8-s0.
    # Combine branches by max and min.
    # Used in later blocks: aqr9.
    aqr0 = s3 + ai7
    aqr1 = max(an9, aqr0)
    aqr2 = max(aqq9, aqr1)
    aqr3 = max(s6, fd3)
    aqr4 = min(amj3, aqr3)
    aqr5 = max(fq5, aqr4)
    aqr6 = min(aqr2, aqr5)
    aqr7 = min(aqq8, aqr6)
    aqr8 = min(aqn6, aqr7)
    aqr9 = max(e1, aqr8)

    # Linear forms: s2+s3+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: aqt9.
    aqt0 = max(ajh3, alj5)
    aqt1 = max(g4, av7)
    aqt2 = min(aq7, aqt1)
    aqt3 = max(ame6, aqt2)
    aqt4 = s3 + bn6
    aqt5 = max(ap9, aqt4)
    aqt6 = min(a6, ajd5)
    aqt7 = min(aqt5, aqt6)
    aqt8 = min(aqt3, aqt7)
    aqt9 = min(aqt0, aqt8)

    # Linear forms: s2+s3+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: aqu5, aqu6, aqu8, aqu9.
    aqu0 = max(agm0, aqt9)
    aqu1 = min(aqr9, aqu0)
    aqu2 = min(aqk9, aqu1)
    aqu3 = min(aqj0, aqu2)
    aqu4 = min(aqf6, aqu3)
    aqu5 = d6 - j0
    aqu6 = max(aqu4, aqu5)
    aqu7 = max(d6, amy8)
    aqu8 = min(bf7, aqu7)
    aqu9 = max(ac1, amm6)

    # Combine branches by max and min.
    # Used in later blocks: aqv9.
    aqv0 = max(he5, amf0)
    aqv1 = max(fy0, abz3)
    aqv2 = max(ap2, de2)
    aqv3 = min(fd3, aqv2)
    aqv4 = max(ff2, aqv3)
    aqv5 = min(aqc5, aqv4)
    aqv6 = min(aqv1, aqv5)
    aqv7 = min(amb8, aqv6)
    aqv8 = min(aqv0, aqv7)
    aqv9 = min(aqu9, aqv8)

    # Combine branches by max and min.
    # Used in later blocks: aqw0, aqw3, aqw4, aqw5, aqw9.
    aqw0 = max(l5, aqv9)
    aqw1 = max(hw5, alc0)
    aqw2 = min(ah4, aqw1)
    aqw3 = min(vn6, aqw2)
    aqw4 = max(api0, aqw3)
    aqw5 = min(ld2, we6)
    aqw6 = min(s8, aqw5)
    aqw7 = max(ad3, aqw6)
    aqw8 = min(all7, aqw7)
    aqw9 = max(ee4, aqw8)

    # Combine branches by max and min.
    # Used in later blocks: aqx8, aqx9.
    aqx0 = min(vz2, aqw5)
    aqx1 = max(aj7, aqx0)
    aqx2 = max(ah4, amn0)
    aqx3 = max(ap2, ang8)
    aqx4 = min(aqx2, aqx3)
    aqx5 = min(aqx1, aqx4)
    aqx6 = min(aqw9, aqx5)
    aqx7 = min(aqw4, aqx6)
    aqx8 = max(co6, aqx7)
    aqx9 = min(ap2, bc9)

    # Combine branches by max and min.
    # Used in later blocks: aqy0, aqy9.
    aqy0 = min(alm8, aqx9)
    aqy1 = min(ad3, lo5)
    aqy2 = max(ah4, ax8)
    aqy3 = min(ap3, aqo3)
    aqy4 = min(aqy2, aqy3)
    aqy5 = min(amc4, aqy4)
    aqy6 = min(abe4, aqy5)
    aqy7 = max(aqy1, aqy6)
    aqy8 = max(age0, akf4)
    aqy9 = min(aqy7, aqy8)

    # Combine branches by max and min.
    # Used in later blocks: aqz9.
    aqz0 = max(aqy0, aqy9)
    aqz1 = max(ed8, ajq3)
    aqz2 = min(fx6, vz5)
    aqz3 = min(aqz1, aqz2)
    aqz4 = max(cx0, api0)
    aqz5 = max(aqz3, aqz4)
    aqz6 = min(cf7, aqz5)
    aqz7 = min(aqz0, aqz6)
    aqz8 = min(aqx8, aqz7)
    aqz9 = min(aqw0, aqz8)

    # Combine branches by max and min.
    # Used in later blocks: ara5, ara9.
    ara0 = max(aqu8, aqz9)
    ara1 = max(ap3, ajc5)
    ara2 = min(ami5, ara1)
    ara3 = max(zl5, ara2)
    ara4 = min(ara0, ara3)
    ara5 = max(aqu5, ara4)
    ara6 = max(s10, lv6)
    ara7 = min(aqw3, ara6)
    ara8 = max(d0, ara7)
    ara9 = min(hu4, ara8)

    # Linear forms: s1+s2+s3+s4-s0-s5.
    # Combine branches by max and min.
    # Used in later blocks: arb4, arb9.
    arb0 = min(gt9, ara9)
    arb1 = max(ali1, arb0)
    arb2 = max(d0, alg5)
    arb3 = min(arb1, arb2)
    arb4 = max(c5, arb3)
    arb5 = max(co8, alg5)
    arb6 = max(bm3, ali1)
    arb7 = y3 + cn4
    arb8 = min(arb6, arb7)
    arb9 = min(arb5, arb8)

    # Linear forms: s1+s2+s6-s0, s1+s2+s4+s6-s0-s5.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: arc3, arc4, arc6, arc7, arc8, arc9.
    arc0 = max(ey8, arb9)
    arc1 = s9 + arc0
    arc2 = min(arb4, arc1)
    arc3 = max(yk5, arc2)
    arc4 = t5 - j0
    arc5 = min(yh5, apq9)
    arc6 = max(aeb9, arc5)
    arc7 = min(ov9, yh9)
    arc8 = b3 + y3
    arc9 = max(ng8, arc8)

    # Combine branches by max and min.
    # Used in later blocks: ard0, ard5, ard9.
    ard0 = max(arc7, arc9)
    ard1 = max(ec3, lv6)
    ard2 = min(aq1, ard1)
    ard3 = min(aln0, ard2)
    ard4 = min(apr2, ard3)
    ard5 = max(adk1, ard4)
    ard6 = max(s10, adh9)
    ard7 = min(adl5, amd9)
    ard8 = min(ard6, ard7)
    ard9 = max(dg2, ard8)

    # Combine branches by max and min.
    # Used in later blocks: are3, are9.
    are0 = max(op1, aou0)
    are1 = min(aqh1, are0)
    are2 = min(ard9, are1)
    are3 = max(op6, are2)
    are4 = min(dg2, gv8)
    are5 = min(ax0, are4)
    are6 = max(n1, are5)
    are7 = min(op1, are6)
    are8 = min(s8, bd5)
    are9 = max(are7, are8)

    # Linear forms: s1+s2+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: arf6, arf7, arf9.
    arf0 = max(adl9, are9)
    arf1 = min(be5, arf0)
    arf2 = min(are3, arf1)
    arf3 = min(ard5, arf2)
    arf4 = min(ard0, arf3)
    arf5 = min(arc6, arf4)
    arf6 = max(bf7, arf5)
    arf7 = max(c5, ara9)
    arf8 = s2 + fc9
    arf9 = max(bf9, arf8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: arg1, arg9.
    arg0 = min(arf7, arf9)
    arg1 = max(aec1, arg0)
    arg2 = max(co7, arc8)
    arg3 = max(lr6, yh5)
    arg4 = min(arg2, arg3)
    arg5 = s9 + arg4
    arg6 = max(arc8, arf7)
    arg7 = max(yh5, alj5)
    arg8 = min(arg6, arg7)
    arg9 = min(arg5, arg8)

    # Combine branches by max and min.
    # Used in later blocks: arh9.
    arh0 = min(arg1, arg9)
    arh1 = max(ox2, arh0)
    arh2 = max(adh9, adj8)
    arh3 = max(aj7, apq1)
    arh4 = min(adl7, arh3)
    arh5 = min(arh2, arh4)
    arh6 = max(l5, arh5)
    arh7 = min(amr9, arh6)
    arh8 = max(hw5, arh7)
    arh9 = min(arh1, arh8)

    # Combine branches by max and min.
    # Used in later blocks: ari9.
    ari0 = min(arf6, arh9)
    ari1 = max(arc4, ari0)
    ari2 = min(arc3, ari1)
    ari3 = min(ara5, ari2)
    ari4 = max(fk6, ari3)
    ari5 = min(dj7, aac4)
    ari6 = max(aog1, ari5)
    ari7 = min(ari4, ari6)
    ari8 = min(aqu6, ari7)
    ari9 = min(aqa1, ari8)

    # Linear forms: s0+s5.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: arj5, arj6.
    arj0 = min(aoh2, ari9)
    arj1 = min(all0, arj0)
    arj2 = max(jk1, qy6)
    arj3 = max(api0, arj2)
    arj4 = arj3 - s6
    arj5 = max(arj1, arj4)
    arj6 = s0 + s5

    # output
    L = arj5 + arj6
    return L
