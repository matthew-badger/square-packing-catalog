# L10-PL-001: computes L_10
# Model: PL. Gates: 1779 (+: 107, -: 139, max: 710, min: 823). Depth: 127
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L10(s0, s1, s2, s3, s4, s5, s6, s7, s8, s9):
    # Linear forms: s4+s6, s4+s6-s8, s7+s9, s5+s7+s9, s5+s7+s9-s0, s3+s5+s7+s9-s0, s3+s5+s7-s0, s3+s4+s5+s6+s7-s0-s8, s3+s4+s5+s6-s0-s8, s5+s6+s7+s9-s0.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s4 + s6
    a1 = a0 - s8
    a2 = s7 + s9
    a3 = s5 + a2
    a4 = a3 - s0
    a5 = s3 + a4
    a6 = a5 - s9
    a7 = a1 + a6
    a8 = a7 - s7
    a9 = s6 + a4

    # Linear forms: s3+s5+s6+s7+s9-s0, s3+s5+s6-s0, s2+s3+s5+s6-s0, s2+s3+s5+s6-s0-s8, s6+s7, s6+s7-s8, s6+s9, s2+s5+s7+s9-s0, s2+s5+s9-s0, s2+s9.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s3 + a9
    b1 = b0 - a2
    b2 = s2 + b1
    b3 = b2 - s8
    b4 = s6 + s7
    b5 = b4 - s8
    b6 = s6 + s9
    b7 = s2 + a4
    b8 = b7 - s7
    b9 = s2 + s9

    # Linear forms: s2+s9-s8, s4+s5+s6+s7+s9-s0, s5+s9, s4+s6+s7-s0, s2+s4+s6+s7+s9-s0-s8, s2+s6+s7+s9-s0-s8, s5+s9-s8.
    # Combine branches by min.
    # Combine values by addition or subtraction.
    # Used in later blocks: c0, c1, c2, c3, c4, c5, c6, c7, c8, c9.
    c0 = b9 - s8
    c1 = a0 + a4
    c2 = s5 + s9
    c3 = c1 - c2
    c4 = c0 + c3
    c5 = c4 - s4
    c6 = min(b8, c5)
    c7 = s1 + c6
    c8 = min(b6, c7)
    c9 = c2 - s8

    # Linear forms: s4+s7+s9, s4+s7+s9-s0, s3+s4+s7+s9-s0, s3+s4+s6+s7+s9-s0, s4+s9, s3+s6+s7-s0, s2+s3+s6+s7+s9-s0-s8, s2+s3+s6+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: d0, d1, d2, d3, d4, d5, d6, d7, d8, d9.
    d0 = s4 + a2
    d1 = d0 - s0
    d2 = s3 + d1
    d3 = s6 + d2
    d4 = s4 + s9
    d5 = d3 - d4
    d6 = c0 + d5
    d7 = d6 - s7
    d8 = max(c9, d7)
    d9 = min(c8, d8)

    # Linear forms: s5+s6+s7+s9-s0-s8, s1+s5+s6+s7+s9-s0-s8, s4+s5+s9-s0, s1+s4+s5+s9-s0, s1+s5+s6+s7+s9-s0.
    # Combine branches by min.
    # Combine values by addition or subtraction.
    # Used in later blocks: e0, e1, e2, e3, e4, e5, e6, e7, e8, e9.
    e0 = min(b5, d9)
    e1 = a9 - s8
    e2 = s1 + e1
    e3 = c1 - b4
    e4 = s1 + e3
    e5 = s1 + a9
    e6 = min(c9, e5)
    e7 = s4 + e6
    e8 = min(e4, e7)
    e9 = min(e2, e8)

    # Linear forms: s2+s7+s9-s0, s1+s2+s7+s9-s0, s1+s2+s3+s4+s5+s6+s7+s9-s0-s0-s8, s4+s7, s5+s6+s9-s0, s3+s5+s6+s9-s0, s2+s4+s7+s9-s0, s2+s4+s9-s0, s1+s2+s4+s9-s0.
    # Combine branches by min.
    # Used in later blocks: f0, f1, f2, f3, f4, f5, f6, f7, f8, f9.
    f0 = min(e0, e9)
    f1 = b7 - s5
    f2 = s1 + f1
    f3 = a8 + f2
    f4 = s4 + s7
    f5 = c1 - f4
    f6 = s3 + f5
    f7 = s2 + d1
    f8 = f7 - s7
    f9 = s1 + f8

    # Linear forms: s1+s2+s4+s9-s0-s8, s4+s9-s8, s1+s4+s7+s9-s0, s1+s4+s6+s7+s9-s0, s1+s6+s9-s0, s1+s3+s6+s9-s0, s1+s3+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: g1, g2, g3, g4, g5, g6, g7, g8, g9.
    g0 = f9 - s8
    g1 = d4 - s8
    g2 = s1 + d1
    g3 = s6 + g2
    g4 = g3 - f4
    g5 = s3 + g4
    g6 = g5 - s9
    g7 = max(g1, g6)
    g8 = min(g0, g7)
    g9 = min(f6, g8)

    # Linear forms: s1+s2+s4-s0, s5+s6+s7-s0, s2+s5+s6+s7-s0, s1+s3+s4+s9-s0-s8, s2+s4+s5+s9-s0, s2+s4+s5+s9-s0-s8, s1+s2+s5+s9-s0, s1+s2-s0, s3+s7.
    # Combine values by addition or subtraction.
    # Used in later blocks: h0, h1, h2, h3, h4, h5, h6, h7, h8, h9.
    h0 = f3 - g9
    h1 = f9 - s9
    h2 = c1 - d4
    h3 = s2 + h2
    h4 = f3 - h3
    h5 = s2 + e3
    h6 = h5 - s8
    h7 = s1 + b8
    h8 = h7 - c2
    h9 = s3 + s7

    # Linear forms: s3+s7-s8, s1+s5+s6+s7-s0, s2+s3+s4+s9-s0-s8, s5+s7, s5+s7-s8, s1+s2+s5+s7-s0-s8, s3+s5+s9-s0, s3+s4+s5+s6+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: i0, i1, i2, i4, i5, i7, i8, i9.
    i0 = h9 - s8
    i1 = s1 + h2
    i2 = f3 - i1
    i3 = min(d2, i2)
    i4 = s5 + s7
    i5 = i4 - s8
    i6 = h8 + i5
    i7 = max(i3, i6)
    i8 = a5 - s7
    i9 = a1 + i8

    # Linear forms: s1+s2+s5+s9-s0-s8, s6+s9-s8, s2+s4+s6+s7+s9-s0, s2+s6+s9-s0, s1+s2+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: j0, j1, j3, j4, j5, j6, j7, j8, j9.
    j0 = max(s9, i9)
    j1 = h7 - s8
    j2 = min(g1, j1)
    j3 = b6 - s8
    j4 = min(a2, j3)
    j5 = max(j2, j4)
    j6 = min(j0, j5)
    j7 = s6 + f7
    j8 = j7 - f4
    j9 = s1 + j8

    # Linear forms: s1+s2+s7-s0, s1+s2+s3+s4+s5+s6+s7-s0-s0-s8, s3+s7+s9-s0, s1+s3+s7+s9-s0, s1+s3+s7-s0, s2+s4+s5+s6-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: k0, k1, k2, k3, k4, k5, k6, k7, k8, k9.
    k0 = min(j6, j9)
    k1 = max(i7, k0)
    k2 = k1 - s5
    k3 = max(d4, k2)
    k4 = f2 - s9
    k5 = a8 + k4
    k6 = a5 - s5
    k7 = s1 + k6
    k8 = k7 - s9
    k9 = k5 - k8

    # Linear forms: s5+s7+s9-s8, s2+s3+s5+s9-s0, s2+s3+s5-s0, s1+s4+s9-s0, s3+s9, s1+s4+s5+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: l0, l1, l2, l3, l4, l5, l6, l7, l8, l9.
    l0 = min(c0, i2)
    l1 = s7 + c9
    l2 = min(l0, l1)
    l3 = s2 + i8
    l4 = l3 - s9
    l5 = g2 - s7
    l6 = min(c0, l5)
    l7 = max(l4, l6)
    l8 = s3 + s9
    l9 = e4 - s8

    # Linear forms: s1+s4+s7+s9-s0-s8, s2+s3+s9-s0, s2+s5+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: m0, m3, m5, m6, m7, m8, m9.
    m0 = min(l8, l9)
    m1 = min(l7, m0)
    m2 = min(l2, m1)
    m3 = max(k2, m2)
    m4 = max(k9, m3)
    m5 = g2 - s8
    m6 = max(h3, m5)
    m7 = min(m4, m6)
    m8 = l3 - s5
    m9 = s2 + f5

    # Linear forms: s4+s7+s9-s8, s2+s3+s7+s9-s0, s2+s3+s7+s9-s0-s8, s1+s5+s7+s9-s0, s1+s5+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: n0, n1, n3, n4, n5, n6, n7, n8, n9.
    n0 = min(h4, m9)
    n1 = max(m8, n0)
    n2 = max(m7, n1)
    n3 = min(k3, n2)
    n4 = max(i0, n3)
    n5 = s7 + g1
    n6 = s2 + k6
    n7 = n6 - s8
    n8 = s1 + a4
    n9 = n8 - s9

    # Linear forms: s1+s4+s5+s6+s7-s0-s8, s1+s4+s5-s0-s8, s1+s5+s6+s9-s0-s8, s1+s5+s6-s0, s2+s3+s4+s7-s0-s8, s2+s5+s6+s7+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: o0, o2, o3, o4, o5, o6, o7, o8, o9.
    o0 = a1 + n9
    o1 = o0 - b4
    o2 = max(n7, o1)
    o3 = e2 - s7
    o4 = e5 - a2
    o5 = k5 - o4
    o6 = min(o3, o5)
    o7 = max(o2, o6)
    o8 = c0 + h2
    o9 = max(o7, o8)

    # Linear forms: s3+s9-s8, s1+s6+s7-s0, s1+s3+s6+s7+s9-s0-s8, s1+s3+s6+s9-s0-s8, s4+s6+s9-s0, s1+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: p0, p2, p3, p4, p5, p6, p7, p8, p9.
    p0 = min(n5, o9)
    p1 = min(n4, p0)
    p2 = max(h8, p1)
    p3 = l8 - s8
    p4 = g3 - d4
    p5 = p3 + p4
    p6 = p5 - s7
    p7 = c1 - i4
    p8 = s1 + p7
    p9 = max(p6, p8)

    # Linear forms: s2+s4+s5-s0, s1+s2+s9-s0, s1+s4+s7-s0.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: q0, q2, q3, q4, q5, q6, q7, q8, q9.
    q0 = p9 - s9
    q1 = min(p2, q0)
    q2 = max(h6, q1)
    q3 = i7 - s7
    q4 = h5 - s9
    q5 = max(p3, q4)
    q6 = h7 - s5
    q7 = g2 - s9
    q8 = max(o8, q7)
    q9 = min(q6, q8)

    # Linear forms: s1+s3+s5+s9-s0, s1+s3+s9-s0, s2+s3+s5+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: r2, r6, r7, r8, r9.
    r0 = min(q5, q9)
    r1 = min(q3, r0)
    r2 = min(q2, r1)
    r3 = max(h6, o4)
    r4 = min(n8, r3)
    r5 = min(r2, r4)
    r6 = s1 + i8
    r7 = r6 - s5
    r8 = max(r5, r7)
    r9 = l3 - s8

    # Combine branches by max and min.
    # Used in later blocks: t0, t2, t3, t4, t8, t9.
    t0 = min(c0, r9)
    t1 = max(h8, t0)
    t2 = max(s3, h6)
    t3 = max(d4, o3)
    t4 = min(t2, t3)
    t5 = max(n9, t4)
    t6 = min(t1, t5)
    t7 = min(r8, t6)
    t8 = max(s4, t7)
    t9 = min(h4, t8)

    # Linear forms: s1+s5+s6+s7-s0-s8, s2+s3+s4-s0, s1+s3+s5+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: u0, u1, u2, u3, u4, u5, u6, u7, u8, u9.
    u0 = max(s5, t9)
    u1 = o0 - s4
    u2 = k5 - u1
    u3 = min(g2, u2)
    u4 = max(c9, u3)
    u5 = max(s5, f1)
    u6 = max(f7, p6)
    u7 = min(u0, u6)
    u8 = r6 - s8
    u9 = max(u7, u8)

    # Linear forms: s5+s6+s9-s8, s1+s3+s5-s0.
    # Combine branches by max and min.
    # Used in later blocks: v2, v3, v4, v5, v9.
    v0 = min(p3, u9)
    v1 = max(u5, v0)
    v2 = s5 + j3
    v3 = max(s7, l5)
    v4 = r6 - s9
    v5 = max(v3, v4)
    v6 = min(g1, h4)
    v7 = max(v5, v6)
    v8 = min(v2, v7)
    v9 = min(v1, v8)

    # Linear forms: s1+s3+s4-s0, s1+s2+s7+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: w0, w1, w2, w3, w4, w5, w6, w7, w8, w9.
    w0 = max(u4, v9)
    w1 = f3 - o8
    w2 = max(w0, w1)
    w3 = min(u0, w2)
    w4 = max(f5, i0)
    w5 = f2 - s8
    w6 = min(n5, w5)
    w7 = min(c0, d0)
    w8 = min(d4, w7)
    w9 = min(p3, w8)

    # Linear forms: s1+s3+s5-s0-s8, s1+s2+s6+s9-s0-s8, s1+s2+s6+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: x0, x1, x3, x4, x5, x7, x8, x9.
    x0 = min(f2, w8)
    x1 = min(p6, x0)
    x2 = min(w9, x1)
    x3 = v4 - s8
    x4 = max(x2, x3)
    x5 = h8 + j3
    x6 = b9 + p4
    x7 = min(s4, x6)
    x8 = max(d2, e0)
    x9 = min(x7, x8)

    # Linear forms: s3+s4+s7-s0, s5+s6, s5+s6-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: y0, y1, y2, y3, y4, y5, y8, y9.
    y0 = max(n6, x9)
    y1 = min(x5, y0)
    y2 = d2 - s9
    y3 = s5 + s6
    y4 = y3 - s8
    y5 = max(k8, y4)
    y6 = min(h9, y5)
    y7 = s9 + y6
    y8 = min(c0, y7)
    y9 = max(y2, y8)

    # Linear forms: s1+s4+s6+s7+s9-s0-s8, s1+s4+s6+s9-s0-s8, s1+s5+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: z0, z1, z2, z3, z4, z6, z7, z8, z9.
    z0 = j3 + q7
    z1 = z0 - s7
    z2 = max(x9, z1)
    z3 = n8 - s7
    z4 = max(o2, z3)
    z5 = max(z2, z4)
    z6 = min(y9, z5)
    z7 = max(y1, z6)
    z8 = max(q3, x9)
    z9 = min(z7, z8)

    # Linear forms: s1+s4+s6+s7-s0-s8, s2+s3+s6+s7-s0-s8, s3+s5-s8.
    # Combine branches by max and min.
    # Used in later blocks: aa1, aa2, aa3, aa4, aa5, aa6, aa7, aa8, aa9.
    aa0 = min(x0, z9)
    aa1 = max(x4, aa0)
    aa2 = o0 - s5
    aa3 = min(h7, j3)
    aa4 = min(l0, n6)
    aa5 = max(aa3, aa4)
    aa6 = d6 - s9
    aa7 = a7 - c3
    aa8 = min(c2, aa7)
    aa9 = max(aa6, aa8)

    # Linear forms: s4+s6+s9-s8.
    # Combine branches by max and min.
    # Used in later blocks: ab0, ab1, ab2, ab5, ab6, ab7, ab8, ab9.
    ab0 = s4 + j3
    ab1 = min(p8, ab0)
    ab2 = min(n5, ab1)
    ab3 = max(u3, ab2)
    ab4 = min(aa9, ab3)
    ab5 = min(aa5, ab4)
    ab6 = min(aa2, ab5)
    ab7 = max(q2, ab6)
    ab8 = min(l0, u8)
    ab9 = min(b7, ab8)

    # Combine branches by max and min.
    # Used in later blocks: ac1, ac5, ac6, ac8, ac9.
    ac0 = min(ab7, ab9)
    ac1 = max(h6, p6)
    ac2 = max(ac0, ac1)
    ac3 = min(p0, ab6)
    ac4 = max(w8, ac3)
    ac5 = min(v2, w7)
    ac6 = min(aa4, ac5)
    ac7 = min(ac4, ac6)
    ac8 = min(ac2, ac7)
    ac9 = min(aa1, ac8)

    # Combine branches by max and min.
    # Used in later blocks: ad0, ad1, ad2, ad3, ad4, ad5, ad7, ad8, ad9.
    ad0 = max(w6, ac9)
    ad1 = min(w4, ad0)
    ad2 = min(o2, ad1)
    ad3 = max(m0, ad2)
    ad4 = max(c9, r7)
    ad5 = min(y9, ad4)
    ad6 = min(w6, ad5)
    ad7 = min(ad3, ad6)
    ad8 = max(w3, ad7)
    ad9 = max(h1, ad8)

    # Linear forms: s1+s2+s4-s0-s8, s3+s6-s8.
    # Combine branches by max and min.
    # Used in later blocks: ae2, ae3, ae4, ae6, ae7, ae8, ae9.
    ae0 = min(h0, ad9)
    ae1 = min(f9, j6)
    ae2 = max(ae0, ae1)
    ae3 = h1 - s8
    ae4 = min(e1, j8)
    ae5 = min(i8, ae4)
    ae6 = min(w4, ae5)
    ae7 = min(h2, k6)
    ae8 = i9 - e3
    ae9 = min(ae7, ae8)

    # Linear forms: s1+s3+s7+s9-s0-s8, s2+s7-s8.
    # Combine branches by max and min.
    # Used in later blocks: af1, af3, af4, af6, af7, af8, af9.
    af0 = min(ae6, ae9)
    af1 = max(ae3, af0)
    af2 = min(b6, g1)
    af3 = k7 - s8
    af4 = max(af2, af3)
    af5 = min(w4, af4)
    af6 = max(s4, af5)
    af7 = c4 - p7
    af8 = max(af6, af7)
    af9 = min(u5, af8)

    # Linear forms: s1+s3+s6+s7-s0-s8, s2+s5+s6+s7+s9-s0, s6+s7+s8+s9-s0, s2+s5-s8, s4+s5+s6+s7-s0, s1+s2+s3-s0-s8, s4+s5+s7+s9-s0, s4+s5+s7+s9-s0-s8, s3+s4+s5+s7+s9-s0-s8.
    # Combine branches by max.
    # Used in later blocks: ag0, ag1, ag2, ag3, ag4, ag5, ag6, ag7, ag8, ag9.
    ag0 = max(af1, af9)
    ag1 = p5 - s9
    ag2 = s2 + a9
    ag3 = b0 - aa7
    ag4 = ag2 - ag3
    ag5 = c1 - s9
    ag6 = k5 - ag5
    ag7 = s4 + a4
    ag8 = ag7 - s8
    ag9 = s3 + ag8

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: ah1, ah2, ah3, ah6, ah8, ah9.
    ah0 = min(s6, j9)
    ah1 = max(ag9, ah0)
    ah2 = ah1 - a4
    ah3 = min(ag6, ah2)
    ah4 = max(e3, w4)
    ah5 = min(ah3, ah4)
    ah6 = min(ag4, ah5)
    ah7 = min(g1, g3)
    ah8 = min(l3, ah7)
    ah9 = max(ah6, ah8)

    # Linear forms: s2+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: ai0, ai2, ai3, ai4, ai6, ai7, ai9.
    ai0 = max(a1, d1)
    ai1 = max(f7, ab2)
    ai2 = min(a3, t0)
    ai3 = s2 + p7
    ai4 = min(ai2, ai3)
    ai5 = max(r7, ab0)
    ai6 = min(ai4, ai5)
    ai7 = min(ai1, ai6)
    ai8 = max(k9, aa7)
    ai9 = min(o3, ai8)

    # Linear forms: s1+s7+s9-s0, s1+s6+s7+s9-s0, s1+s4+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: aj0, aj1, aj2, aj3, aj4, aj6, aj7, aj9.
    aj0 = min(a2, g1)
    aj1 = max(d8, aj0)
    aj2 = n8 - s5
    aj3 = s6 + aj2
    aj4 = min(aj1, aj3)
    aj5 = min(ai9, aj4)
    aj6 = max(m8, aj5)
    aj7 = o0 - s6
    aj8 = min(d7, aj7)
    aj9 = f3 - aj8

    # Linear forms: s1+s2+s6+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ak0, ak1, ak2, ak3, ak4, ak5, ak6, ak7, ak8, ak9.
    ak0 = max(s9, l9)
    ak1 = min(aj9, ak0)
    ak2 = max(aj6, ak1)
    ak3 = min(aa7, ak2)
    ak4 = max(m8, o3)
    ak5 = max(ak3, ak4)
    ak6 = b5 + h8
    ak7 = min(ak5, ak6)
    ak8 = max(n7, ak7)
    ak9 = min(ai7, ak8)

    # Linear forms: s2+s4+s6+s9-s0-s8, s3+s4+s6+s7+s9-s0-s8, s4+s6+s7+s9-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: al0, al1, al2, al4, al5, al6, al7, al8, al9.
    al0 = max(ai0, ak9)
    al1 = max(ae9, al0)
    al2 = c4 - s7
    al3 = min(ai2, al2)
    al4 = max(i4, al3)
    al5 = b0 - al4
    al6 = min(h2, al5)
    al7 = max(i0, p7)
    al8 = c3 + p3
    al9 = al8 - s3

    # Combine branches by max and min.
    # Used in later blocks: am1, am2, am3, am4, am5, am7, am9.
    am0 = min(al7, al9)
    am1 = min(al6, am0)
    am2 = min(af1, am1)
    am3 = min(al1, am2)
    am4 = max(s3, am3)
    am5 = min(ah9, am4)
    am6 = max(u7, ac1)
    am7 = min(am5, am6)
    am8 = min(b6, g7)
    am9 = min(am7, am8)

    # Linear forms: s2+s6+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: an0, an1, an2, an3, an4, an5, an6, an7, an9.
    an0 = max(u5, am9)
    an1 = max(s6, l0)
    an2 = min(u3, an1)
    an3 = min(s4, an2)
    an4 = max(k8, an3)
    an5 = max(r9, an4)
    an6 = s6 + f1
    an7 = min(s3, b4)
    an8 = max(p3, an7)
    an9 = max(an6, an8)

    # Linear forms: s1+s4+s5+s6-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: ao1, ao2, ao4, ao5, ao6, ao8, ao9.
    ao0 = min(an5, an9)
    ao1 = max(s5, ao0)
    ao2 = min(u3, af4)
    ao3 = max(x3, ao2)
    ao4 = min(l2, ao3)
    ao5 = max(l4, ao4)
    ao6 = o0 - s7
    ao7 = min(b4, ao6)
    ao8 = s9 + ao7
    ao9 = min(ad4, ao8)

    # Linear forms: s1+s3+s6-s0-s8, s1+s2+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ap0, ap1, ap2, ap4, ap6, ap7, ap8, ap9.
    ap0 = p5 - a2
    ap1 = j1 - s5
    ap2 = max(p3, ap1)
    ap3 = min(aj6, ap2)
    ap4 = max(ap0, ap3)
    ap5 = min(e4, ao8)
    ap6 = min(t0, ap5)
    ap7 = max(r7, v2)
    ap8 = min(p6, ap7)
    ap9 = min(ap6, ap8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: aq0, aq3, aq6, aq7, aq8, aq9.
    aq0 = min(an9, ap9)
    aq1 = min(k3, aq0)
    aq2 = min(ap4, aq1)
    aq3 = max(p3, aq2)
    aq4 = min(ao9, aq3)
    aq5 = max(b4, aq4)
    aq6 = min(ao5, aq5)
    aq7 = min(ao1, aq6)
    aq8 = max(h3, aq7)
    aq9 = aq8 - s8

    # Linear forms: s3+s4+s5-s0, s1+s2+s3+s4+s5+s7-s0-s0, s2+s4+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: ar0, ar2, ar3, ar4, ar5, ar6, ar8, ar9.
    ar0 = a7 - b5
    ar1 = k4 + ar0
    ar2 = max(aq9, ar1)
    ar3 = min(n0, ar2)
    ar4 = f3 - ar3
    ar5 = k5 - g6
    ar6 = max(k9, ap1)
    ar7 = min(p6, ar6)
    ar8 = max(ar5, ar7)
    ar9 = max(h6, ag1)

    # Linear forms: s2+s3+s4+s6-s0-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: at2, at7, at8, at9.
    at0 = min(p5, ar9)
    at1 = min(ar8, at0)
    at2 = s8 + at1
    at3 = max(k7, at2)
    at4 = min(ar4, at3)
    at5 = min(an0, at4)
    at6 = min(w2, at5)
    at7 = max(ag1, at6)
    at8 = max(g8, at7)
    at9 = k5 - n9

    # Combine branches by max and min.
    # Used in later blocks: au0, au3, au5, au6, au7, au8, au9.
    au0 = min(at8, at9)
    au1 = min(x8, au0)
    au2 = max(ag0, au1)
    au3 = min(ae2, au2)
    au4 = min(k7, y8)
    au5 = min(o8, au4)
    au6 = min(l8, au5)
    au7 = min(e9, au6)
    au8 = min(h5, au4)
    au9 = min(n0, au8)

    # Linear forms: s2+s5+s6-s0, s1+s3+s4-s0-s8, s4+s7-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: av0, av3, av4, av5, av6, av7, av8, av9.
    av0 = ag2 - a2
    av1 = max(i0, av0)
    av2 = s9 + av1
    av3 = min(p6, av2)
    av4 = k5 - h3
    av5 = max(b8, av4)
    av6 = f4 - s8
    av7 = min(c2, p3)
    av8 = min(ak5, av7)
    av9 = min(e6, av8)

    # Combine branches by max and min.
    # Used in later blocks: aw0, aw4, aw6, aw9.
    aw0 = max(i1, av9)
    aw1 = max(av6, aw0)
    aw2 = max(av5, aw1)
    aw3 = min(i4, aw2)
    aw4 = min(an4, aw3)
    aw5 = max(c2, ad5)
    aw6 = max(aw4, aw5)
    aw7 = min(l1, aw6)
    aw8 = max(av3, aw7)
    aw9 = min(au9, aw8)

    # Linear forms: s1+s4+s5-s0.
    # Combine branches by max and min.
    # Used in later blocks: ax0, ax2, ax3, ax4, ax5, ax6, ax7, ax8, ax9.
    ax0 = max(q7, ap1)
    ax1 = max(av3, ax0)
    ax2 = min(d6, ah8)
    ax3 = max(ap1, ax2)
    ax4 = max(l4, ax3)
    ax5 = max(ax1, ax4)
    ax6 = o0 - b5
    ax7 = min(k8, ax6)
    ax8 = min(ak2, av3)
    ax9 = max(n0, aq3)

    # Linear forms: s2+s4+s6+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ay1, ay3, ay4, ay5, ay6, ay7, ay8, ay9.
    ay0 = min(ax8, ax9)
    ay1 = max(ax7, ay0)
    ay2 = max(a1, c3)
    ay3 = max(r9, ay2)
    ay4 = c4 - s9
    ay5 = max(ay3, ay4)
    ay6 = max(af3, ai3)
    ay7 = max(k8, ay6)
    ay8 = min(aj1, ay7)
    ay9 = max(o9, ay8)

    # Linear forms: s1+s3+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: az0, az3, az6, az7, az8, az9.
    az0 = min(y8, ay9)
    az1 = min(ay5, az0)
    az2 = min(ay1, az1)
    az3 = max(h9, az2)
    az4 = min(au5, ax8)
    az5 = max(y3, y5)
    az6 = max(az4, az5)
    az7 = s1 + d5
    az8 = min(s2, az7)
    az9 = min(at2, av8)

    # Linear forms: s3+s4+s5+s9-s0.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: ba0, ba1, ba2, ba5, ba6, ba7, ba8, ba9.
    ba0 = max(az8, az9)
    ba1 = max(al5, ba0)
    ba2 = s3 + e3
    ba3 = min(c9, ba2)
    ba4 = min(ao8, ba3)
    ba5 = max(b4, ba4)
    ba6 = max(ap4, ba5)
    ba7 = d3 - ba6
    ba8 = max(aq9, ba7)
    ba9 = u6 - s9

    # Linear forms: s2+s4+s7+s9-s0-s8, s3+s5+s6+s9-s0-s8, s3+s4+s7+s9-s0-s8, s2+s5+s6+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: bb1, bb4, bb7, bb9.
    bb0 = f7 - s8
    bb1 = max(b1, bb0)
    bb2 = min(ba9, bb1)
    bb3 = i9 - s4
    bb4 = max(bb2, bb3)
    bb5 = d2 - s8
    bb6 = max(av0, bb5)
    bb7 = o8 - s7
    bb8 = max(y2, bb7)
    bb9 = min(bb6, bb8)

    # Linear forms: s3+s5+s6+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: bc1, bc4, bc6, bc7, bc9.
    bc0 = a7 - s4
    bc1 = max(f8, bc0)
    bc2 = min(bb9, bc1)
    bc3 = min(bb4, bc2)
    bc4 = min(ba8, bc3)
    bc5 = min(a9, bc4)
    bc6 = min(h8, ao6)
    bc7 = max(bc5, bc6)
    bc8 = max(ba1, bc7)
    bc9 = min(h3, bc8)

    # Combine branches by max and min.
    # Used in later blocks: bd0, bd1, bd5, bd9.
    bd0 = min(az6, bc9)
    bd1 = min(az3, bd0)
    bd2 = max(k8, aw9)
    bd3 = min(bd1, bd2)
    bd4 = min(ax5, bd3)
    bd5 = max(ad5, bd4)
    bd6 = min(z1, ax9)
    bd7 = max(aj6, bd6)
    bd8 = max(o8, w9)
    bd9 = min(bd7, bd8)

    # Combine branches by max and min.
    # Used in later blocks: be0, be2, be3, be6, be9.
    be0 = max(q7, bd9)
    be1 = min(af4, ak1)
    be2 = max(be0, be1)
    be3 = min(av3, ay3)
    be4 = max(an4, be3)
    be5 = max(be2, be4)
    be6 = min(bd5, be5)
    be7 = min(aa8, be6)
    be8 = max(aw9, be7)
    be9 = min(an2, be8)

    # Combine branches by max and min.
    # Used in later blocks: bf1, bf2, bf3, bf5, bf7, bf8, bf9.
    bf0 = min(q8, ak3)
    bf1 = max(b5, o5)
    bf2 = min(f4, bf1)
    bf3 = max(ap2, bf2)
    bf4 = min(l0, be0)
    bf5 = min(ar3, bf4)
    bf6 = min(bf3, bf5)
    bf7 = max(bf0, bf6)
    bf8 = min(be9, bf7)
    bf9 = max(au7, bf8)

    # Combine branches by max and min.
    # Used in later blocks: bg0, bg1, bg3, bg4, bg9.
    bg0 = min(af3, bf9)
    bg1 = max(am4, bg0)
    bg2 = max(h6, n0)
    bg3 = max(af6, bg2)
    bg4 = max(m8, x7)
    bg5 = min(bg3, bg4)
    bg6 = max(ad2, bg5)
    bg7 = min(ao2, bg6)
    bg8 = min(bg1, bg7)
    bg9 = max(t2, bg8)

    # Linear forms: s4+s6+s7-s8, s1+s5+s6+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: bh0, bh1, bh3, bh4, bh5, bh6, bh8, bh9.
    bh0 = max(aa7, am3)
    bh1 = max(am2, bh0)
    bh2 = s4 + b5
    bh3 = min(bh1, bh2)
    bh4 = max(ap1, bh3)
    bh5 = s1 + f5
    bh6 = max(p6, bh5)
    bh7 = max(at9, bh6)
    bh8 = min(bh4, bh7)
    bh9 = min(bg9, bh8)

    # Combine branches by max and min.
    # Used in later blocks: bi1, bi2, bi3, bi5, bi6, bi7, bi8, bi9.
    bi0 = max(af3, bh9)
    bi1 = min(ab0, bi0)
    bi2 = max(m8, bi1)
    bi3 = min(ab5, bi2)
    bi4 = max(aj7, bi3)
    bi5 = min(n5, bi4)
    bi6 = max(s7, ax6)
    bi7 = min(u2, bi6)
    bi8 = max(g4, i5)
    bi9 = max(ac6, bi8)

    # Linear forms: s2+s3+s6-s0, s3+s4+s5+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: bj0, bj2, bj3, bj6, bj7, bj8, bj9.
    bj0 = min(e4, y0)
    bj1 = min(p3, z0)
    bj2 = min(bj0, bj1)
    bj3 = b2 - s5
    bj4 = min(ah1, aj0)
    bj5 = min(z2, bj4)
    bj6 = max(bj3, bj5)
    bj7 = min(k1, bj6)
    bj8 = s4 + a6
    bj9 = min(x7, bj8)

    # Linear forms: s1+s4+s6+s7-s0.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: bk0, bk1, bk3, bk9.
    bk0 = max(k0, bj9)
    bk1 = s5 + bk0
    bk2 = g3 + bk1
    bk3 = s1 + c3
    bk4 = bk1 + bk3
    bk5 = max(h4, bk4)
    bk6 = max(d0, w1)
    bk7 = min(bk5, bk6)
    bk8 = min(bk2, bk7)
    bk9 = bk8 - s4

    # Combine branches by max and min.
    # Used in later blocks: bl1, bl2, bl6, bl7, bl9.
    bl0 = min(v3, bk9)
    bl1 = max(bj7, bl0)
    bl2 = min(p8, bl1)
    bl3 = min(z1, au5)
    bl4 = max(l2, bl3)
    bl5 = max(bl2, bl4)
    bl6 = min(ab8, bl5)
    bl7 = min(bj2, bl6)
    bl8 = min(h3, bh1)
    bl9 = max(ap2, bl8)

    # Combine branches by max and min.
    # Used in later blocks: bm0, bm1, bm3, bm4, bm5, bm6, bm9.
    bm0 = max(e8, an6)
    bm1 = min(au8, bm0)
    bm2 = min(m5, bm1)
    bm3 = min(bl9, bm2)
    bm4 = max(q5, bm3)
    bm5 = min(a2, bm4)
    bm6 = max(q4, bm5)
    bm7 = max(bl7, bm6)
    bm8 = min(bi9, bm7)
    bm9 = max(bi7, bm8)

    # Linear forms: s6+s7+s9-s8, s1+s2+s6-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: bn1, bn2, bn3, bn4, bn6, bn7, bn8, bn9.
    bn0 = max(c4, ao9)
    bn1 = min(t0, bn0)
    bn2 = s7 + j3
    bn3 = max(d7, z3)
    bn4 = min(bn2, bn3)
    bn5 = max(o4, bn4)
    bn6 = max(aj4, bn5)
    bn7 = k5 - bj8
    bn8 = max(l5, bn7)
    bn9 = min(y3, bn8)

    # Combine branches by max and min.
    # Used in later blocks: bo0, bo1, bo2, bo4, bo6, bo8, bo9.
    bo0 = max(ap1, bn9)
    bo1 = min(a3, bj3)
    bo2 = max(aj2, bo1)
    bo3 = min(bo0, bo2)
    bo4 = min(bn6, bo3)
    bo5 = max(p3, bo4)
    bo6 = min(d8, au8)
    bo7 = min(ap6, bo6)
    bo8 = min(bo5, bo7)
    bo9 = max(bm1, bo8)

    # Combine branches by max and min.
    # Used in later blocks: bp0, bp1, bp2, bp3, bp4, bp5, bp8, bp9.
    bp0 = min(bn1, bo9)
    bp1 = min(w9, bm5)
    bp2 = max(bp0, bp1)
    bp3 = max(o6, aq3)
    bp4 = min(bp2, bp3)
    bp5 = min(al8, ap2)
    bp6 = min(ba2, bp5)
    bp7 = min(bp4, bp6)
    bp8 = max(k4, bp7)
    bp9 = max(x5, bp8)

    # Linear forms: s4+s5+s6-s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: bq0, bq1, bq3, bq4, bq5, bq6, bq7, bq8, bq9.
    bq0 = min(bg4, bp9)
    bq1 = ar9 - s6
    bq2 = s4 + y4
    bq3 = max(bq1, bq2)
    bq4 = bq3 - s6
    bq5 = max(t0, aj2)
    bq6 = min(l1, bq5)
    bq7 = min(bh0, bq6)
    bq8 = min(bh6, bq7)
    bq9 = min(ah6, bh1)

    # Combine branches by max and min.
    # Used in later blocks: br0, br4, br6, br7, br8, br9.
    br0 = max(aj0, bq9)
    br1 = min(ae7, ag8)
    br2 = min(br0, br1)
    br3 = min(bq8, br2)
    br4 = max(bq4, br3)
    br5 = max(ar5, br4)
    br6 = max(bq0, br5)
    br7 = min(al4, br6)
    br8 = max(a6, al2)
    br9 = max(br0, br8)

    # Combine branches by max and min.
    # Used in later blocks: bt0, bt2, bt5, bt6, bt8, bt9.
    bt0 = max(o4, br9)
    bt1 = min(ba5, bt0)
    bt2 = max(br7, bt1)
    bt3 = max(v2, bt2)
    bt4 = min(bm9, bt3)
    bt5 = min(bi5, bt4)
    bt6 = max(n8, av5)
    bt7 = min(bq5, bt6)
    bt8 = max(an3, bt7)
    bt9 = max(av6, bt8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: bu2, bu4, bu6, bu7, bu8, bu9.
    bu0 = min(ao4, bt9)
    bu1 = max(ai9, bo1)
    bu2 = max(bu0, bu1)
    bu3 = max(bt5, bu2)
    bu4 = min(ac5, bq5)
    bu5 = min(bu3, bu4)
    bu6 = max(n9, bu5)
    bu7 = max(d7, aw4)
    bu8 = min(ba0, bu7)
    bu9 = o9 - a4

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: bv0, bv3, bv4, bv5, bv6, bv7, bv8, bv9.
    bv0 = max(a4, bu9)
    bv1 = min(e1, bv0)
    bv2 = max(bu8, bv1)
    bv3 = min(af8, bv2)
    bv4 = min(br0, bv3)
    bv5 = min(br4, bv4)
    bv6 = min(j0, aa3)
    bv7 = d6 - bv6
    bv8 = min(aj0, bj2)
    bv9 = max(bv7, bv8)

    # Combine branches by max and min.
    # Used in later blocks: bw0, bw5, bw6, bw8, bw9.
    bw0 = max(aj7, bo0)
    bw1 = min(aw9, bw0)
    bw2 = max(p0, bw1)
    bw3 = min(u3, z6)
    bw4 = min(bw2, bw3)
    bw5 = max(q7, bw4)
    bw6 = max(h8, aj7)
    bw7 = min(g2, bw6)
    bw8 = min(ar6, bw7)
    bw9 = max(p2, bw8)

    # Combine branches by max and min.
    # Used in later blocks: bx0, bx4, bx5, bx6, bx9.
    bx0 = max(v3, bc9)
    bx1 = min(bw9, bx0)
    bx2 = max(ad2, bx1)
    bx3 = min(bw5, bx2)
    bx4 = max(y3, bx3)
    bx5 = min(q0, bm9)
    bx6 = min(v2, z9)
    bx7 = max(bc9, bx6)
    bx8 = max(bx1, bx7)
    bx9 = min(bx5, bx8)

    # Combine branches by max and min.
    # Used in later blocks: by1, by2, by3, by4, by9.
    by0 = max(bv7, bx9)
    by1 = min(bx4, by0)
    by2 = max(bn4, by1)
    by3 = min(z8, af7)
    by4 = max(am1, by3)
    by5 = min(bn8, by4)
    by6 = max(d9, by5)
    by7 = min(bl2, by6)
    by8 = min(by2, by7)
    by9 = max(bv9, by8)

    # Combine branches by max and min.
    # Used in later blocks: bz5, bz8, bz9.
    bz0 = min(d8, z1)
    bz1 = max(ba6, bz0)
    bz2 = max(q0, ah6)
    bz3 = min(bz1, bz2)
    bz4 = max(bg4, bz3)
    bz5 = max(z8, bq9)
    bz6 = min(a4, bz5)
    bz7 = max(s3, bn7)
    bz8 = max(bz6, bz7)
    bz9 = min(bz4, bz8)

    # Combine branches by max and min.
    # Used in later blocks: ca1, ca2, ca6, ca7, ca8, ca9.
    ca0 = min(by9, bz9)
    ca1 = max(bv5, ca0)
    ca2 = max(ae8, bb7)
    ca3 = min(ca1, ca2)
    ca4 = max(b8, ca3)
    ca5 = min(an1, ca4)
    ca6 = max(bq4, ca5)
    ca7 = max(d7, ca6)
    ca8 = min(aa8, ca7)
    ca9 = max(z6, ca8)

    # Linear forms: s1+s9-s8, s1+s5-s8.
    # Combine branches by max and min.
    # Used in later blocks: cb0, cb2, cb3, cb5, cb6, cb7, cb8, cb9.
    cb0 = z0 - c3
    cb1 = min(al2, cb0)
    cb2 = min(ca9, cb1)
    cb3 = min(f8, cb2)
    cb4 = o0 - c3
    cb5 = min(am4, cb4)
    cb6 = max(cb3, cb5)
    cb7 = max(ad5, al2)
    cb8 = max(l0, aj2)
    cb9 = min(cb7, cb8)

    # Combine branches by max and min.
    # Used in later blocks: cc2, cc3, cc4, cc8, cc9.
    cc0 = max(ai6, au9)
    cc1 = min(cb9, cc0)
    cc2 = max(br9, cc1)
    cc3 = max(bt5, bv7)
    cc4 = max(s3, f1)
    cc5 = max(av8, bk3)
    cc6 = min(e3, ae4)
    cc7 = max(s1, cc6)
    cc8 = min(cc5, cc7)
    cc9 = min(cc4, cc8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: cd0, cd1, cd2, cd4, cd5, cd6, cd7, cd8, cd9.
    cd0 = max(x1, bd0)
    cd1 = max(ae6, bn7)
    cd2 = min(l7, n5)
    cd3 = max(d8, cd2)
    cd4 = min(ab9, cc3)
    cd5 = min(cd3, cd4)
    cd6 = min(a9, cb0)
    cd7 = max(q6, al8)
    cd8 = cd7 - s9
    cd9 = max(b8, cd8)

    # Linear forms: s3+s4+s6+s9-s0.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: ce1, ce2, ce3, ce8, ce9.
    ce0 = min(r9, cd9)
    ce1 = min(cd6, ce0)
    ce2 = max(ae7, ce1)
    ce3 = s3 + p7
    ce4 = max(b7, ce3)
    ce5 = ce4 - s8
    ce6 = min(b7, ce3)
    ce7 = ce6 - s9
    ce8 = max(ce5, ce7)
    ce9 = min(bb4, ce8)

    # Combine branches by max and min.
    # Used in later blocks: cf1, cf2, cf4, cf7, cf9.
    cf0 = max(i0, ce9)
    cf1 = min(ce2, cf0)
    cf2 = max(p3, z1)
    cf3 = min(b7, bw0)
    cf4 = max(cf2, cf3)
    cf5 = max(k2, l5)
    cf6 = min(b6, m5)
    cf7 = max(i0, cf6)
    cf8 = min(bn4, cf7)
    cf9 = min(cf5, cf8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: cg0, cg4, cg5, cg9.
    cg0 = max(h8, cf9)
    cg1 = min(z3, bc1)
    cg2 = min(cf1, cg1)
    cg3 = min(cg0, cg2)
    cg4 = max(s3, cg3)
    cg5 = c3 + cg4
    cg6 = min(f4, y3)
    cg7 = min(q9, ac5)
    cg8 = min(ax8, cg7)
    cg9 = max(cg6, cg8)

    # Linear forms: s3+s4+s5+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ch0, ch1, ch2, ch3, ch4, ch8, ch9.
    ch0 = max(d2, cg9)
    ch1 = min(cg5, ch0)
    ch2 = i9 - s6
    ch3 = max(q6, ch2)
    ch4 = min(e7, ch3)
    ch5 = min(d3, av7)
    ch6 = min(ch4, ch5)
    ch7 = min(am5, ch6)
    ch8 = max(ch1, ch7)
    ch9 = min(x7, ce3)

    # Combine branches by max and min.
    # Used in later blocks: ci2, ci3, ci9.
    ci0 = min(l1, x0)
    ci1 = min(w5, ci0)
    ci2 = max(ch9, ci1)
    ci3 = min(bp1, ci2)
    ci4 = min(cd7, ci3)
    ci5 = max(aa6, ci4)
    ci6 = min(bp8, br0)
    ci7 = min(ci5, ci6)
    ci8 = max(c6, ar0)
    ci9 = max(ci7, ci8)

    # Linear forms: s2+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: cj0, cj2, cj3, cj6, cj7, cj8, cj9.
    cj0 = min(ch8, ci9)
    cj1 = min(br8, cj0)
    cj2 = max(c5, cj1)
    cj3 = j7 - d4
    cj4 = max(i5, r9)
    cj5 = max(cg5, cj4)
    cj6 = max(bz5, ch2)
    cj7 = min(cj5, cj6)
    cj8 = min(b0, p3)
    cj9 = min(ch4, cj8)

    # Linear forms: s3+s6+s7+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: ck0, ck1, ck3, ck9.
    ck0 = min(cj7, cj9)
    ck1 = max(cj3, ck0)
    ck2 = s6 + k6
    ck3 = min(c0, h6)
    ck4 = min(ck2, ck3)
    ck5 = min(ce8, ck4)
    ck6 = min(ck1, ck5)
    ck7 = min(cj2, ck6)
    ck8 = min(d5, an7)
    ck9 = max(ck7, ck8)

    # Combine branches by max and min.
    # Used in later blocks: cl1, cl3, cl5, cl6, cl7, cl8, cl9.
    cl0 = min(bc4, ck9)
    cl1 = max(a1, cl0)
    cl2 = min(ak0, cl1)
    cl3 = max(d8, cl2)
    cl4 = max(ab1, cd5)
    cl5 = min(cl3, cl4)
    cl6 = min(cf4, cl5)
    cl7 = max(r9, cb5)
    cl8 = max(cl6, cl7)
    cl9 = min(p9, ab8)

    # Linear forms: s1+s7-s8.
    # Combine branches by max and min.
    # Used in later blocks: cm2, cm6, cm7, cm8, cm9.
    cm0 = min(f7, cl9)
    cm1 = min(cl8, cm0)
    cm2 = max(cf1, cm1)
    cm3 = max(cd5, cm2)
    cm4 = min(ad3, bx6)
    cm5 = min(cm3, cm4)
    cm6 = max(ba9, cm5)
    cm7 = z0 - p7
    cm8 = max(bg0, cb7)
    cm9 = max(ae8, ap1)

    # Combine branches by max and min.
    # Used in later blocks: cn5, cn9.
    cn0 = max(bk1, cm9)
    cn1 = min(ap6, bm0)
    cn2 = min(cn0, cn1)
    cn3 = min(cm8, cn2)
    cn4 = max(b4, cn3)
    cn5 = min(bg1, cn4)
    cn6 = min(h9, bk3)
    cn7 = min(bi6, cn6)
    cn8 = min(bi5, bv8)
    cn9 = max(cn7, cn8)

    # Combine branches by max and min.
    # Used in later blocks: co1, co4, co6, co7, co9.
    co0 = max(cn5, cn9)
    co1 = min(aq8, co0)
    co2 = min(bc7, co1)
    co3 = min(ba1, cm9)
    co4 = max(f5, co3)
    co5 = max(co2, co4)
    co6 = min(cm7, co5)
    co7 = max(af8, co6)
    co8 = min(b9, cd6)
    co9 = min(i2, co8)

    # Combine branches by max and min.
    # Used in later blocks: cp1, cp6, cp7, cp9.
    cp0 = min(ay3, co9)
    cp1 = max(h2, cp0)
    cp2 = min(bb1, cp1)
    cp3 = max(s2, cp2)
    cp4 = min(cc8, cp3)
    cp5 = min(co7, cp4)
    cp6 = min(cm6, cp5)
    cp7 = max(cd1, cp6)
    cp8 = max(p6, cd4)
    cp9 = min(ac8, cp8)

    # Combine branches by max and min.
    # Used in later blocks: cq0, cq1, cq5, cq6, cq7, cq9.
    cq0 = max(by1, cp9)
    cq1 = min(l8, cb8)
    cq2 = min(ba7, cq1)
    cq3 = max(ad7, cg9)
    cq4 = min(ba0, cq3)
    cq5 = max(cq2, cq4)
    cq6 = max(bw8, cq5)
    cq7 = max(k8, q4)
    cq8 = min(ax2, bn2)
    cq9 = min(u4, cq8)

    # Linear forms: s2+s3+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: cr0, cr2, cr4, cr7, cr9.
    cr0 = f3 - p8
    cr1 = max(q7, cr0)
    cr2 = max(ak1, cr1)
    cr3 = max(cb9, cq9)
    cr4 = min(bt8, cr3)
    cr5 = min(t9, cr4)
    cr6 = max(aa3, cr5)
    cr7 = min(av7, cr6)
    cr8 = max(q3, am1)
    cr9 = max(ba7, cr8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: ct9.
    ct0 = min(f8, ae3)
    ct1 = min(i8, ag6)
    ct2 = min(m8, x3)
    ct3 = max(ct1, ct2)
    ct4 = max(ct0, ct3)
    ct5 = min(av5, ct4)
    ct6 = min(cr9, ct5)
    ct7 = max(e3, ct6)
    ct8 = s6 + ct7
    ct9 = min(cr7, ct8)

    # Combine branches by max and min.
    # Used in later blocks: cu2, cu3, cu5, cu6, cu8, cu9.
    cu0 = max(cr2, ct9)
    cu1 = min(cq9, cu0)
    cu2 = max(l4, cu1)
    cu3 = min(bi2, bu4)
    cu4 = max(cu2, cu3)
    cu5 = min(cq7, cu4)
    cu6 = max(bp4, cu5)
    cu7 = min(c2, cu6)
    cu8 = max(bf5, cu7)
    cu9 = min(cq6, cu8)

    # Combine branches by max and min.
    # Used in later blocks: cv0, cv3, cv5, cv6, cv7, cv9.
    cv0 = max(f4, cu9)
    cv1 = max(ac5, bw6)
    cv2 = max(v2, af3)
    cv3 = min(b7, cv2)
    cv4 = max(aa8, cv3)
    cv5 = min(cv1, cv4)
    cv6 = min(l1, bh5)
    cv7 = max(cv5, cv6)
    cv8 = min(l0, ap7)
    cv9 = min(cv7, cv8)

    # Combine branches by max and min.
    # Used in later blocks: cw0, cw1, cw4, cw6, cw9.
    cw0 = min(ak8, cv9)
    cw1 = min(c2, cw0)
    cw2 = max(g6, cw1)
    cw3 = max(o8, bh9)
    cw4 = min(cv5, cw3)
    cw5 = min(bf7, cw4)
    cw6 = max(q0, cw5)
    cw7 = min(bc9, cw6)
    cw8 = max(br9, cw7)
    cw9 = min(cw2, cw8)

    # Combine branches by max and min.
    # Used in later blocks: cx3, cx4, cx6, cx9.
    cx0 = max(z1, cw9)
    cx1 = min(cd0, cx0)
    cx2 = min(cv0, cx1)
    cx3 = min(cq0, cx2)
    cx4 = max(s3, cx3)
    cx5 = max(n8, bp3)
    cx6 = min(ai4, cx5)
    cx7 = min(v9, ak1)
    cx8 = max(cx6, cx7)
    cx9 = min(g5, cx8)

    # Linear forms: s1+s5+s7+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: cy0, cy2, cy3, cy4, cy6, cy9.
    cy0 = max(al4, cx9)
    cy1 = min(cx4, cy0)
    cy2 = max(g6, cy1)
    cy3 = n8 - s8
    cy4 = max(q5, cy3)
    cy5 = min(bm6, cy4)
    cy6 = min(ax4, cy5)
    cy7 = max(ax6, cy6)
    cy8 = max(l7, ay5)
    cy9 = min(cy7, cy8)

    # Combine branches by max and min.
    # Used in later blocks: cz0, cz1, cz9.
    cz0 = min(cy2, cy9)
    cz1 = min(ba0, cz0)
    cz2 = min(aj6, an6)
    cz3 = max(cz1, cz2)
    cz4 = min(m0, ap8)
    cz5 = min(y8, cz4)
    cz6 = max(bd1, cz5)
    cz7 = min(ag2, cz6)
    cz8 = min(cz3, cz7)
    cz9 = max(aq9, cz8)

    # Combine branches by max and min.
    # Used in later blocks: da0, da4, da6, da9.
    da0 = min(cp7, cz9)
    da1 = min(al9, da0)
    da2 = max(s2, da1)
    da3 = min(by4, da2)
    da4 = max(cb3, da3)
    da5 = min(cd0, da4)
    da6 = max(l6, da5)
    da7 = min(ar3, cw0)
    da8 = min(da6, da7)
    da9 = max(cc9, da8)

    # Linear forms: s1+s6-s8.
    # Combine branches by max and min.
    # Used in later blocks: db0, db1, db3, db7, db8, db9.
    db0 = min(cc3, da9)
    db1 = max(s1, db0)
    db2 = z0 - d1
    db3 = min(cg4, db2)
    db4 = max(au6, bn1)
    db5 = min(af3, ao8)
    db6 = min(ch4, db5)
    db7 = min(db4, db6)
    db8 = min(c4, db7)
    db9 = min(cq1, db8)

    # Combine branches by max and min.
    # Used in later blocks: dc2, dc6, dc7, dc8, dc9.
    dc0 = max(db3, db9)
    dc1 = max(c8, cr0)
    dc2 = min(dc0, dc1)
    dc3 = max(bu9, dc2)
    dc4 = min(cp1, dc3)
    dc5 = min(cc2, dc4)
    dc6 = min(db1, dc5)
    dc7 = max(s1, af9)
    dc8 = max(bv3, ce1)
    dc9 = max(e3, cm9)

    # Linear forms: s2+s4+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: dd1, dd4, dd5, dd6, dd8, dd9.
    dd0 = min(i8, dc9)
    dd1 = min(dc8, dd0)
    dd2 = max(cl1, dd1)
    dd3 = min(dc7, dd2)
    dd4 = max(s2, dd3)
    dd5 = max(dc6, dd4)
    dd6 = j7 - a2
    dd7 = min(al4, dd6)
    dd8 = min(dd5, dd7)
    dd9 = max(cc2, dd8)

    # Combine branches by max and min.
    # Used in later blocks: de1, de2, de4, de6, de8, de9.
    de0 = min(bj3, dd9)
    de1 = max(af6, de0)
    de2 = max(h8, cw4)
    de3 = min(bh9, ca9)
    de4 = max(q7, de3)
    de5 = min(c2, ay6)
    de6 = min(w6, de5)
    de7 = max(g6, de6)
    de8 = min(k4, de7)
    de9 = min(bf3, de8)

    # Linear forms: s2+s3+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: df5, df6, df7, df8, df9.
    df0 = min(bm4, cb7)
    df1 = max(r2, df0)
    df2 = min(de9, df1)
    df3 = min(de4, df2)
    df4 = min(de2, df3)
    df5 = max(aa6, df4)
    df6 = s2 + d5
    df7 = max(j5, df6)
    df8 = min(ba2, df7)
    df9 = max(df5, df8)

    # Linear forms: s1+s2+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: dg8, dg9.
    dg0 = max(bp5, cd2)
    dg1 = min(b6, r6)
    dg2 = s6 + h8
    dg3 = max(g7, dg2)
    dg4 = min(dg1, dg3)
    dg5 = min(dg0, dg4)
    dg6 = min(z7, dg5)
    dg7 = min(df9, dg6)
    dg8 = max(bi8, dg7)
    dg9 = min(bl1, dg1)

    # Combine branches by max and min.
    # Used in later blocks: dh8, dh9.
    dh0 = max(ah1, dg9)
    dh1 = max(j1, z7)
    dh2 = max(ce3, cr0)
    dh3 = min(av7, bn2)
    dh4 = min(dh2, dh3)
    dh5 = min(y0, dh4)
    dh6 = min(dh1, dh5)
    dh7 = min(dh0, dh6)
    dh8 = min(dg8, dh7)
    dh9 = max(bq4, dh8)

    # Combine branches by max and min.
    # Used in later blocks: di0, di1, di6, di9.
    di0 = min(ca2, dh9)
    di1 = min(ab7, ah3)
    di2 = min(bb9, co9)
    di3 = min(al6, cp6)
    di4 = max(di2, di3)
    di5 = min(a9, aj2)
    di6 = max(by3, di5)
    di7 = min(ai9, di6)
    di8 = min(cl8, di7)
    di9 = min(di4, di8)

    # Combine branches by max and min.
    # Used in later blocks: dj1, dj9.
    dj0 = min(bh1, ck3)
    dj1 = max(cb9, dj0)
    dj2 = min(bu4, dj1)
    dj3 = min(y5, br9)
    dj4 = max(dj2, dj3)
    dj5 = min(a2, cf2)
    dj6 = max(cm9, dj5)
    dj7 = max(bz8, cf7)
    dj8 = min(dj6, dj7)
    dj9 = min(dj4, dj8)

    # Combine branches by max and min.
    # Used in later blocks: dk3, dk4, dk5, dk6, dk7, dk9.
    dk0 = min(br8, dj9)
    dk1 = min(di9, dk0)
    dk2 = max(cm9, dk1)
    dk3 = max(bp2, cu2)
    dk4 = max(bn2, dk3)
    dk5 = min(dk2, dk4)
    dk6 = max(di1, dk5)
    dk7 = min(bj0, dk6)
    dk8 = min(v9, be3)
    dk9 = min(dk7, dk8)

    # Combine branches by max and min.
    # Used in later blocks: dl0, dl3, dl7, dl8, dl9.
    dl0 = max(bv9, dk9)
    dl1 = max(di0, dl0)
    dl2 = min(de1, dl1)
    dl3 = max(h6, dl2)
    dl4 = max(ae8, cd5)
    dl5 = max(by2, ca7)
    dl6 = min(aw6, dl5)
    dl7 = min(dl4, dl6)
    dl8 = max(dl3, dl7)
    dl9 = min(br4, bv0)

    # Combine branches by max and min.
    # Used in later blocks: dm0, dm2, dm4, dm6, dm9.
    dm0 = max(an7, dl9)
    dm1 = min(dl8, dm0)
    dm2 = max(cb6, dm1)
    dm3 = max(n7, n9)
    dm4 = max(v3, cu2)
    dm5 = min(ap4, dm4)
    dm6 = max(ax0, dm5)
    dm7 = min(bp3, dm6)
    dm8 = max(dm3, dm7)
    dm9 = max(dm2, dm8)

    # Combine branches by max and min.
    # Used in later blocks: dn3, dn5, dn6, dn9.
    dn0 = max(an0, bi8)
    dn1 = min(z4, aj3)
    dn2 = min(y8, dn1)
    dn3 = max(b5, dn2)
    dn4 = max(v9, dn3)
    dn5 = min(dn0, dn4)
    dn6 = max(cq7, dn5)
    dn7 = max(bq0, cy4)
    dn8 = min(o2, ax0)
    dn9 = min(dn7, dn8)

    # Combine branches by max and min.
    # Used in later blocks: do1, do3, do5, do8, do9.
    do0 = max(w4, dn9)
    do1 = min(dn6, do0)
    do2 = max(aj1, do1)
    do3 = min(dm9, do2)
    do4 = min(bh8, do3)
    do5 = max(q4, do4)
    do6 = min(dl3, dl7)
    do7 = min(do5, do6)
    do8 = max(aa2, do7)
    do9 = min(z4, bo9)

    # Combine branches by max and min.
    # Used in later blocks: dp1, dp5, dp9.
    dp0 = min(az7, cc4)
    dp1 = min(de1, dp0)
    dp2 = min(w9, dp1)
    dp3 = max(do9, dp2)
    dp4 = min(bm5, dp3)
    dp5 = max(bj6, dp4)
    dp6 = max(n1, af3)
    dp7 = min(bl6, dp6)
    dp8 = min(w0, dp7)
    dp9 = max(dp5, dp8)

    # Combine branches by max and min.
    # Used in later blocks: dq2, dq6, dq8, dq9.
    dq0 = max(ae8, bf8)
    dq1 = min(dp9, dq0)
    dq2 = max(q7, dq1)
    dq3 = min(d1, f5)
    dq4 = max(ck9, dq3)
    dq5 = min(cl1, dq4)
    dq6 = max(bv4, dq5)
    dq7 = min(bg1, dq6)
    dq8 = min(dp1, dq7)
    dq9 = min(au6, bi3)

    # Combine branches by max and min.
    # Used in later blocks: dr4, dr5, dr7, dr8, dr9.
    dr0 = max(dq8, dq9)
    dr1 = min(cl5, cm8)
    dr2 = max(al4, dr1)
    dr3 = min(dr0, dr2)
    dr4 = max(bx5, dr3)
    dr5 = min(be6, co6)
    dr6 = min(cf4, dr5)
    dr7 = max(bx0, dr6)
    dr8 = min(t9, cv3)
    dr9 = max(d2, l9)

    # Combine branches by max and min.
    # Used in later blocks: dt4, dt9.
    dt0 = max(g8, ag7)
    dt1 = min(a5, dt0)
    dt2 = max(j1, dt1)
    dt3 = min(dr9, dt2)
    dt4 = max(dr8, dt3)
    dt5 = min(be9, dt4)
    dt6 = min(d8, au5)
    dt7 = max(dt5, dt6)
    dt8 = min(cu8, dt7)
    dt9 = max(an4, dt8)

    # Combine branches by max and min.
    # Used in later blocks: du5, du7, du8, du9.
    du0 = min(u2, dt9)
    du1 = min(dr7, du0)
    du2 = min(dr4, du1)
    du3 = min(dq2, du2)
    du4 = min(do8, du3)
    du5 = max(aj2, du4)
    du6 = min(v3, bm3)
    du7 = max(w9, du6)
    du8 = max(dp5, du7)
    du9 = max(br6, do1)

    # Combine branches by max and min.
    # Used in later blocks: dv3, dv7, dv9.
    dv0 = min(bh4, bn3)
    dv1 = min(du9, dv0)
    dv2 = max(bx5, dv1)
    dv3 = min(bi1, ch3)
    dv4 = min(az0, dv3)
    dv5 = max(h8, dv4)
    dv6 = min(dv2, dv5)
    dv7 = max(cb6, dv6)
    dv8 = max(bc6, dv4)
    dv9 = min(a0, dv8)

    # Combine branches by max and min.
    # Used in later blocks: dw0, dw1, dw3, dw9.
    dw0 = max(i4, ap1)
    dw1 = min(df7, dw0)
    dw2 = max(dv9, dw1)
    dw3 = max(y5, ay8)
    dw4 = min(bd5, dw3)
    dw5 = min(dw2, dw4)
    dw6 = min(dv7, dw5)
    dw7 = min(du8, dw6)
    dw8 = max(ar5, dw7)
    dw9 = min(df5, dw8)

    # Linear forms: s5+s6+s7-s8.
    # Combine branches by max and min.
    # Used in later blocks: dx1, dx3, dx4, dx8, dx9.
    dx0 = min(du5, dw9)
    dx1 = max(aq9, dx0)
    dx2 = max(bn3, de9)
    dx3 = min(z8, dx2)
    dx4 = s5 + b5
    dx5 = max(ay1, be2)
    dx6 = min(bz8, dx5)
    dx7 = max(dx4, dx6)
    dx8 = min(i0, dx7)
    dx9 = min(k9, o4)

    # Combine branches by max and min.
    # Used in later blocks: dy2, dy3, dy9.
    dy0 = min(ba6, dx9)
    dy1 = max(dk6, dy0)
    dy2 = min(aj4, dy1)
    dy3 = max(cy6, dy2)
    dy4 = min(cr4, dy3)
    dy5 = max(h6, dy4)
    dy6 = max(v2, do3)
    dy7 = min(bt6, dy6)
    dy8 = max(ca8, dy7)
    dy9 = min(dy5, dy8)

    # Linear forms: s3+s4+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: dz2, dz4, dz7, dz9.
    dz0 = max(dx8, dy9)
    dz1 = min(al0, dz0)
    dz2 = max(cb6, dz1)
    dz3 = a7 - s6
    dz4 = max(j8, dz3)
    dz5 = max(am5, av5)
    dz6 = max(aa6, ap2)
    dz7 = min(cj6, dz6)
    dz8 = max(ck1, dz7)
    dz9 = min(dz5, dz8)

    # Combine branches by max and min.
    # Used in later blocks: ea1, ea2, ea3, ea5, ea7, ea9.
    ea0 = max(bj9, dz9)
    ea1 = min(dz4, ea0)
    ea2 = min(dz2, ea1)
    ea3 = max(s4, f6)
    ea4 = min(al6, bv4)
    ea5 = max(co4, ea4)
    ea6 = max(bx5, ea5)
    ea7 = min(k4, ea6)
    ea8 = max(ea3, ea7)
    ea9 = min(cb5, ea8)

    # Linear forms: s3+s5+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: eb0, eb1, eb2, eb4, eb6, eb9.
    eb0 = max(ea2, ea9)
    eb1 = s3 + h2
    eb2 = min(cc4, eb1)
    eb3 = max(q6, eb2)
    eb4 = min(an5, eb3)
    eb5 = min(bj8, dw0)
    eb6 = max(d9, eb5)
    eb7 = min(dq8, eb6)
    eb8 = max(cl3, eb7)
    eb9 = min(eb4, eb8)

    # Combine branches by max and min.
    # Used in later blocks: ec1, ec3, ec6, ec9.
    ec0 = min(eb0, eb9)
    ec1 = max(dx3, ec0)
    ec2 = min(aw6, dm2)
    ec3 = max(bn7, ec2)
    ec4 = min(ca1, ea5)
    ec5 = min(cx3, ec4)
    ec6 = max(ca6, ec5)
    ec7 = max(dc9, ec6)
    ec8 = min(bh8, ec7)
    ec9 = max(cb2, ec8)

    # Combine branches by max and min.
    # Used in later blocks: ed0, ed5, ed9.
    ed0 = max(d8, bg3)
    ed1 = max(d8, ai4)
    ed2 = min(bp0, ed1)
    ed3 = min(ad1, ed2)
    ed4 = max(q4, ed3)
    ed5 = max(dj9, ed4)
    ed6 = max(ak0, cx6)
    ed7 = min(r9, ed6)
    ed8 = min(dx8, ed7)
    ed9 = max(dm6, ed8)

    # Combine branches by max and min.
    # Used in later blocks: ee2, ee3, ee8, ee9.
    ee0 = max(ck3, ed9)
    ee1 = max(dq6, ee0)
    ee2 = min(s2, ee1)
    ee3 = max(a1, bv7)
    ee4 = min(ay3, ca8)
    ee5 = max(ee3, ee4)
    ee6 = min(ee2, ee5)
    ee7 = max(cd1, ee6)
    ee8 = min(ed5, ee7)
    ee9 = min(bq7, ee8)

    # Combine branches by max and min.
    # Used in later blocks: ef3, ef5, ef7, ef9.
    ef0 = min(bi1, cb7)
    ef1 = max(ee9, ef0)
    ef2 = min(ed0, ef1)
    ef3 = min(bu7, do1)
    ef4 = max(q4, ef3)
    ef5 = max(ef2, ef4)
    ef6 = max(aj1, bq7)
    ef7 = min(dj1, ef6)
    ef8 = min(dv3, ef7)
    ef9 = max(i4, ef8)

    # Combine branches by max and min.
    # Used in later blocks: eg9.
    eg0 = min(ci2, ed0)
    eg1 = max(bo1, eg0)
    eg2 = min(ef9, eg1)
    eg3 = min(ef5, eg2)
    eg4 = min(ec9, eg3)
    eg5 = min(dd5, eg4)
    eg6 = min(ec3, eg5)
    eg7 = min(ec1, eg6)
    eg8 = max(k2, eg7)
    eg9 = min(dx1, eg8)

    # Combine branches by max and min.
    # Used in later blocks: eh0, eh2, eh8, eh9.
    eh0 = max(a1, eg9)
    eh1 = max(aa6, dm9)
    eh2 = max(bn4, br6)
    eh3 = min(u6, bq6)
    eh4 = min(y1, eh3)
    eh5 = min(cv7, eh4)
    eh6 = min(eh2, eh5)
    eh7 = max(dx9, eh6)
    eh8 = min(eh1, eh7)
    eh9 = max(bi8, bv7)

    # Combine branches by max and min.
    # Used in later blocks: ei1, ei2, ei4, ei9.
    ei0 = max(eh8, eh9)
    ei1 = max(ak4, bt2)
    ei2 = max(dw1, dx4)
    ei3 = max(ah2, ei2)
    ei4 = min(cm2, ei3)
    ei5 = max(w8, ei4)
    ei6 = min(ak7, ei5)
    ei7 = max(bt0, ei6)
    ei8 = min(ei1, ei7)
    ei9 = min(ei0, ei8)

    # Combine branches by max and min.
    # Used in later blocks: ej0, ej3, ej5, ej6, ej7, ej9.
    ej0 = max(a1, ei9)
    ej1 = max(bw6, cv6)
    ej2 = min(du7, ej1)
    ej3 = max(ee3, ej2)
    ej4 = max(ax6, ej3)
    ej5 = min(ej0, ej4)
    ej6 = min(q5, dl0)
    ej7 = max(ax3, ej6)
    ej8 = min(cd9, ej7)
    ej9 = max(aa2, ej8)

    # Combine branches by max and min.
    # Used in later blocks: ek9.
    ek0 = min(cy6, ej9)
    ek1 = max(dm0, ek0)
    ek2 = min(bt9, cu5)
    ek3 = max(bv3, ek2)
    ek4 = max(ai7, du7)
    ek5 = min(ek3, ek4)
    ek6 = max(aw4, ek5)
    ek7 = min(ek1, ek6)
    ek8 = min(dl3, ek7)
    ek9 = min(ej5, ek8)

    # Combine branches by max and min.
    # Used in later blocks: el2, el6, el7, el9.
    el0 = max(do9, ek9)
    el1 = min(dz2, el0)
    el2 = max(dd6, el1)
    el3 = max(cd8, dk6)
    el4 = min(ef7, ei4)
    el5 = min(el3, el4)
    el6 = max(ca2, el5)
    el7 = max(f7, ch0)
    el8 = max(i1, ai0)
    el9 = max(aj6, el8)

    # Combine branches by max and min.
    # Used in later blocks: em0, em4, em9.
    em0 = max(f4, cb7)
    em1 = min(el9, em0)
    em2 = min(el7, em1)
    em3 = min(el6, em2)
    em4 = max(ba9, em3)
    em5 = max(al2, ca8)
    em6 = min(ap9, di0)
    em7 = max(ck3, em6)
    em8 = min(em5, em7)
    em9 = min(dk7, em8)

    # Combine branches by max and min.
    # Used in later blocks: en2, en6, en7, en9.
    en0 = max(ee3, em9)
    en1 = min(ai2, de6)
    en2 = max(bj7, en1)
    en3 = min(en0, en2)
    en4 = min(em4, en3)
    en5 = min(el2, en4)
    en6 = max(u1, en5)
    en7 = max(dq8, dx3)
    en8 = max(ax6, ee3)
    en9 = max(bq8, en8)

    # Combine branches by max and min.
    # Used in later blocks: eo9.
    eo0 = min(en2, en9)
    eo1 = min(ee8, eo0)
    eo2 = min(br0, dd1)
    eo3 = max(eo1, eo2)
    eo4 = min(ea7, em0)
    eo5 = max(ee2, eo4)
    eo6 = min(dd4, eo5)
    eo7 = min(eo3, eo6)
    eo8 = min(en7, eo7)
    eo9 = max(a4, eo8)

    # Combine branches by max and min.
    # Used in later blocks: ep1, ep2, ep4, ep6, ep9.
    ep0 = min(ec6, eo9)
    ep1 = max(k2, ep0)
    ep2 = max(s5, cr7)
    ep3 = max(n8, cv6)
    ep4 = min(cq1, ep3)
    ep5 = min(ar2, ep4)
    ep6 = max(dt4, ep5)
    ep7 = min(z1, cr0)
    ep8 = max(k5, ep7)
    ep9 = min(bk3, ep8)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: eq9.
    eq0 = min(ep6, ep9)
    eq1 = min(u1, bh5)
    eq2 = min(i2, eq1)
    eq3 = max(o7, eq2)
    eq4 = min(ao6, eq3)
    eq5 = max(eq0, eq4)
    eq6 = f3 - eq5
    eq7 = max(ag5, eq6)
    eq8 = min(ep2, eq7)
    eq9 = max(bo2, eq8)

    # Combine branches by max and min.
    # Used in later blocks: er1, er2, er3, er5, er9.
    er0 = min(dm4, eq9)
    er1 = max(aa6, er0)
    er2 = max(do5, er1)
    er3 = max(bu6, dp5)
    er4 = min(dw0, dz7)
    er5 = max(ah3, er4)
    er6 = max(n5, p6)
    er7 = min(ai4, er6)
    er8 = min(bt8, er7)
    er9 = min(ak7, er8)

    # Combine branches by max and min.
    # Used in later blocks: et8, et9.
    et0 = min(er5, er9)
    et1 = max(n9, et0)
    et2 = min(l0, aj6)
    et3 = min(ea7, et2)
    et4 = min(dy2, et3)
    et5 = max(ar5, et4)
    et6 = min(et1, et5)
    et7 = max(p4, ae8)
    et8 = max(et6, et7)
    et9 = max(bo6, er9)

    # Combine branches by max and min.
    # Used in later blocks: eu1, eu6, eu8, eu9.
    eu0 = min(t3, et9)
    eu1 = max(k8, eu0)
    eu2 = min(et8, eu1)
    eu3 = min(er3, eu2)
    eu4 = min(ej0, eu3)
    eu5 = min(er2, eu4)
    eu6 = max(ay4, eu5)
    eu7 = max(ax7, ej7)
    eu8 = min(be0, eu7)
    eu9 = max(ah3, eu8)

    # Combine branches by max and min.
    # Used in later blocks: ev4, ev6, ev7, ev8, ev9.
    ev0 = min(eu6, eu9)
    ev1 = max(ba8, ev0)
    ev2 = min(ep1, ev1)
    ev3 = min(en6, ev2)
    ev4 = max(av6, ev3)
    ev5 = max(ah6, ax6)
    ev6 = max(ev4, ev5)
    ev7 = min(bn7, dd5)
    ev8 = max(ac9, ev7)
    ev9 = max(ad1, ak7)

    # Combine branches by max and min.
    # Used in later blocks: ew7, ew9.
    ew0 = min(x1, ev9)
    ew1 = max(de8, ew0)
    ew2 = min(bj0, cl9)
    ew3 = min(ad0, ew2)
    ew4 = max(ax6, ew3)
    ew5 = min(ew1, ew4)
    ew6 = min(ev8, ew5)
    ew7 = max(bv7, ew6)
    ew8 = min(da4, di6)
    ew9 = max(s3, ew8)

    # Combine branches by max and min.
    # Used in later blocks: ex7, ex9.
    ex0 = min(cq5, ew9)
    ex1 = min(ew7, ex0)
    ex2 = min(ev6, ex1)
    ex3 = max(k2, ex2)
    ex4 = max(aq9, cx3)
    ex5 = min(ex3, ex4)
    ex6 = min(eh0, ex5)
    ex7 = max(av6, ex6)
    ex8 = min(cu3, db8)
    ex9 = max(cd8, ex8)

    # Combine branches by max and min.
    # Used in later blocks: ey1, ey2, ey6, ey9.
    ey0 = min(bo4, ex9)
    ey1 = max(dp1, ey0)
    ey2 = max(b4, bo8)
    ey3 = min(dw3, ey2)
    ey4 = min(ey1, ey3)
    ey5 = min(dp5, ey4)
    ey6 = max(ar5, ey5)
    ey7 = min(t8, dw1)
    ey8 = min(dy3, ey7)
    ey9 = max(aa6, ey8)

    # Combine branches by max and min.
    # Used in later blocks: ez9.
    ez0 = max(bg4, cu3)
    ez1 = min(ep4, ez0)
    ez2 = max(o4, ez1)
    ez3 = min(da6, ez2)
    ez4 = max(db3, ez3)
    ez5 = min(cu6, cy0)
    ez6 = min(ez4, ez5)
    ez7 = min(ey9, ez6)
    ez8 = min(ey6, ez7)
    ez9 = max(ay4, ez8)

    # Linear forms: s2+s4+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: fa0, fa3, fa8, fa9.
    fa0 = s2 + c3
    fa1 = min(p5, dg9)
    fa2 = max(ag1, fa1)
    fa3 = max(am7, fa2)
    fa4 = min(j7, av7)
    fa5 = min(fa3, fa4)
    fa6 = max(fa0, fa5)
    fa7 = max(ei2, ej6)
    fa8 = min(fa6, fa7)
    fa9 = max(bo1, ci3)

    # Combine branches by max and min.
    # Used in later blocks: fb0, fb9.
    fb0 = min(ay8, ce3)
    fb1 = max(ba2, ba5)
    fb2 = min(k4, fb1)
    fb3 = max(fb0, fb2)
    fb4 = min(ey2, fb3)
    fb5 = min(am5, fb4)
    fb6 = min(fa9, fb5)
    fb7 = min(dk3, ea1)
    fb8 = max(fb6, fb7)
    fb9 = min(cj0, fb8)

    # Combine branches by max and min.
    # Used in later blocks: fc4, fc5, fc7, fc9.
    fc0 = max(af1, cd8)
    fc1 = max(fb9, fc0)
    fc2 = min(fa8, fc1)
    fc3 = min(ez9, fc2)
    fc4 = min(ev4, fc3)
    fc5 = max(av4, fc4)
    fc6 = max(bc6, cw1)
    fc7 = max(aq8, fa0)
    fc8 = min(fc6, fc7)
    fc9 = min(cn9, fc8)

    # Combine branches by max and min.
    # Used in later blocks: fd0, fd1, fd8, fd9.
    fd0 = max(ap1, fc9)
    fd1 = min(ei1, ey1)
    fd2 = max(ak1, fd1)
    fd3 = min(t3, fd2)
    fd4 = max(fd0, fd3)
    fd5 = min(n3, fd4)
    fd6 = max(s4, fd5)
    fd7 = min(eu8, fd6)
    fd8 = max(dx4, fd7)
    fd9 = max(au0, dr8)

    # Combine branches by max and min.
    # Used in later blocks: fe9.
    fe0 = max(fd1, fd9)
    fe1 = max(i4, cl6)
    fe2 = min(g3, fe1)
    fe3 = min(db0, fe2)
    fe4 = min(fe0, fe3)
    fe5 = max(aa2, fe4)
    fe6 = max(o5, z1)
    fe7 = min(fe5, fe6)
    fe8 = min(fd8, fe7)
    fe9 = min(fc5, fe8)

    # Linear forms: s2+s3+s4+s5-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: ff0, ff5, ff9.
    ff0 = min(ex7, fe9)
    ff1 = max(bu6, ff0)
    ff2 = max(m5, o4)
    ff3 = min(ed9, ff2)
    ff4 = min(ff1, ff3)
    ff5 = k5 - p4
    ff6 = min(ax6, ff5)
    ff7 = min(h4, o5)
    ff8 = max(ff6, ff7)
    ff9 = max(ff4, ff8)

    # Combine branches by max and min.
    # Used in later blocks: fg5, fg8, fg9.
    fg0 = min(au3, ff9)
    fg1 = max(f0, fg0)
    fg2 = min(cw6, eu1)
    fg3 = max(be2, fg2)
    fg4 = max(ev4, fg3)
    fg5 = min(fg1, fg4)
    fg6 = max(b5, fg5)
    fg7 = max(u1, at9)
    fg8 = min(fg6, fg7)
    fg9 = max(bi3, ff5)

    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: fh8, fh9.
    fh0 = min(fg5, fg9)
    fh1 = max(v3, fh0)
    fh2 = max(at9, cy3)
    fh3 = min(ff5, fh2)
    fh4 = s8 + fh3
    fh5 = max(aj3, fh4)
    fh6 = min(aw0, fh5)
    fh7 = min(fh1, fh6)
    fh8 = max(fg8, fh7)
    fh9 = min(ah8, ak5)

    # Linear forms: s3+s4+s5+s6-s0.
    # Combine branches by max and min.
    # Used in later blocks: fi6, fi7, fi9.
    fi0 = max(cn9, fh9)
    fi1 = max(bm0, df6)
    fi2 = min(b2, fi1)
    fi3 = max(g2, fi2)
    fi4 = min(ad8, fi3)
    fi5 = min(fi0, fi4)
    fi6 = max(aa2, fi5)
    fi7 = s4 + b1
    fi8 = max(f2, fi7)
    fi9 = max(ak6, fi8)

    # Combine branches by max and min.
    # Used in later blocks: fj2, fj4, fj8, fj9.
    fj0 = min(fi6, fi9)
    fj1 = min(fh8, fj0)
    fj2 = max(b3, fj1)
    fj3 = max(ak6, au3)
    fj4 = min(ba6, fj3)
    fj5 = max(bv7, dh8)
    fj6 = min(am5, cj7)
    fj7 = min(fj5, fj6)
    fj8 = max(ag0, fj7)
    fj9 = max(a2, fi7)

    # Linear forms: s1+s2+s5-s0, s1+s2+s3-s0.
    # Combine branches by max and min.
    # Used in later blocks: fk2, fk8, fk9.
    fk0 = min(eb6, fj9)
    fk1 = max(fb0, fk0)
    fk2 = h7 - s9
    fk3 = max(g8, fk2)
    fk4 = min(fk1, fk3)
    fk5 = min(fj8, fk4)
    fk6 = max(b5, fk5)
    fk7 = min(fj4, fk6)
    fk8 = max(ae3, fk7)
    fk9 = s3 + h8

    # Linear forms: s1+s2+s3+s9-s0.
    # Combine branches by max and min.
    # Used in later blocks: fl3, fl6, fl8, fl9.
    fl0 = max(c1, fk9)
    fl1 = s1 + m8
    fl2 = min(j6, fl1)
    fl3 = min(fl0, fl2)
    fl4 = max(bq0, fl3)
    fl5 = min(c7, fl4)
    fl6 = max(a7, fl5)
    fl7 = max(i7, bv6)
    fl8 = max(ch1, fl7)
    fl9 = min(ea3, fk2)

    # Linear forms: s3+s5+s6+s7+s9-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: fm3, fm9.
    fm0 = max(bl1, fl9)
    fm1 = min(bk0, fm0)
    fm2 = min(fl8, fm1)
    fm3 = max(ak6, fm2)
    fm4 = min(i9, u2)
    fm5 = h2 + p3
    fm6 = max(fm4, fm5)
    fm7 = min(w9, fm6)
    fm8 = min(y1, fm7)
    fm9 = max(bv9, fm8)

    # Combine branches by max and min.
    # Used in later blocks: fn9.
    fn0 = min(i9, x5)
    fn1 = max(q6, fn0)
    fn2 = min(l0, cj8)
    fn3 = min(t4, fn2)
    fn4 = min(fn1, fn3)
    fn5 = max(eb2, fn4)
    fn6 = max(o2, fi7)
    fn7 = min(fn5, fn6)
    fn8 = min(fm9, fn7)
    fn9 = max(av6, fn8)

    # Linear forms: s1+s2+s3+s7-s0-s8, s1+s2+s6+s7-s0.
    # Combine branches by max and min.
    # Used in later blocks: fo9.
    fo0 = max(bf2, fl9)
    fo1 = h8 + i0
    fo2 = max(ag5, fo1)
    fo3 = min(fo0, fo2)
    fo4 = max(fl3, fo3)
    fo5 = s1 + cj3
    fo6 = max(df8, fo5)
    fo7 = min(fo4, fo6)
    fo8 = min(fn9, fo7)
    fo9 = min(fm3, fo8)

    # Combine branches by max and min.
    # Used in later blocks: fp4, fp5, fp7, fp8, fp9.
    fp0 = min(fl6, fo9)
    fp1 = min(fk8, fp0)
    fp2 = max(q3, fp1)
    fp3 = min(fj2, fp2)
    fp4 = max(a8, fp3)
    fp5 = max(x3, ff0)
    fp6 = max(b3, bw8)
    fp7 = max(bm5, fp6)
    fp8 = min(ap0, bq3)
    fp9 = max(db1, fc4)

    # Combine branches by max and min.
    # Used in later blocks: fq3, fq9.
    fq0 = min(ap6, cb7)
    fq1 = max(b4, fq0)
    fq2 = min(ay7, fq1)
    fq3 = min(dd9, fq2)
    fq4 = max(ck0, eb1)
    fq5 = min(aq6, cg4)
    fq6 = min(fq4, fq5)
    fq7 = max(ev7, fq6)
    fq8 = min(dk5, fq7)
    fq9 = min(fq3, fq8)

    # Combine branches by max and min.
    # Used in later blocks: fr0, fr1, fr2, fr3, fr4, fr9.
    fr0 = max(k2, fq9)
    fr1 = max(cl7, cz0)
    fr2 = max(cd8, dc2)
    fr3 = max(bh3, dk3)
    fr4 = max(k8, p3)
    fr5 = min(bc7, bk1)
    fr6 = max(ba5, fr5)
    fr7 = min(fr4, fr6)
    fr8 = max(db7, fr7)
    fr9 = min(fc7, fr8)

    # Combine branches by max and min.
    # Used in later blocks: ft3, ft6, ft9.
    ft0 = min(fr3, fr9)
    ft1 = max(ax3, ft0)
    ft2 = min(fr2, ft1)
    ft3 = min(fr1, ft2)
    ft4 = max(aj7, fq3)
    ft5 = min(ft3, ft4)
    ft6 = max(ay4, ft5)
    ft7 = max(be2, dk4)
    ft8 = min(fr4, ft7)
    ft9 = min(co1, ft8)

    # Combine branches by max and min.
    # Used in later blocks: fu8, fu9.
    fu0 = max(ak1, ft9)
    fu1 = min(dr5, fu0)
    fu2 = min(ft6, fu1)
    fu3 = max(aq9, fu2)
    fu4 = min(fr0, fu3)
    fu5 = min(fp9, fu4)
    fu6 = max(fp8, fu5)
    fu7 = min(fp7, fu6)
    fu8 = max(bq4, fu7)
    fu9 = max(o9, y3)

    # Combine branches by max and min.
    # Used in later blocks: fv4, fv9.
    fv0 = min(aq0, fu9)
    fv1 = max(an7, bn2)
    fv2 = max(fv0, fv1)
    fv3 = min(dl0, fv2)
    fv4 = max(aj7, fv3)
    fv5 = max(aa2, ft3)
    fv6 = min(ay3, fv5)
    fv7 = max(cr2, fv6)
    fv8 = min(ag1, fv7)
    fv9 = max(cz1, fv8)

    # Combine branches by max and min.
    # Used in later blocks: fw5, fw6, fw9.
    fw0 = min(dx8, fv9)
    fw1 = min(fv4, fw0)
    fw2 = max(af7, di9)
    fw3 = min(da0, fw2)
    fw4 = max(ap0, fw3)
    fw5 = max(fw1, fw4)
    fw6 = max(m3, dd8)
    fw7 = min(eb4, fd0)
    fw8 = max(ay4, fw7)
    fw9 = min(bd5, fw8)

    # Linear forms: s1+s3+s5+s7-s0-s8.
    # Combine branches by max and min.
    # Used in later blocks: fx6, fx9.
    fx0 = max(aq9, fw9)
    fx1 = min(fw6, fx0)
    fx2 = max(ae8, fx1)
    fx3 = min(fw5, fx2)
    fx4 = min(fu8, fx3)
    fx5 = min(fp5, fx4)
    fx6 = max(y4, fx5)
    fx7 = s7 + x3
    fx8 = min(g5, j4)
    fx9 = max(fx7, fx8)

    # Combine branches by max and min.
    # Used in later blocks: fy9.
    fy0 = min(fa3, fx9)
    fy1 = min(u6, cn9)
    fy2 = max(fy0, fy1)
    fy3 = min(bf1, fy2)
    fy4 = max(fa8, fx9)
    fy5 = min(az7, fy4)
    fy6 = max(u9, dg9)
    fy7 = max(fy5, fy6)
    fy8 = min(v5, fy7)
    fy9 = max(fy3, fy8)

    # Combine branches by max and min.
    # Used in later blocks: fz7, fz9.
    fz0 = min(p2, de4)
    fz1 = max(t2, fz0)
    fz2 = min(m6, bf3)
    fz3 = min(fz1, fz2)
    fz4 = max(ai0, fz3)
    fz5 = min(ej3, fz4)
    fz6 = min(fy9, fz5)
    fz7 = max(x4, fz6)
    fz8 = min(dn3, eh2)
    fz9 = min(ef3, fz8)

    # Combine branches by max and min.
    # Used in later blocks: ga7, ga8, ga9.
    ga0 = max(p4, fz9)
    ga1 = min(cg0, ga0)
    ga2 = max(cc4, ga1)
    ga3 = min(bv7, ga2)
    ga4 = min(fj4, ga3)
    ga5 = max(dn5, ga4)
    ga6 = min(at7, ga5)
    ga7 = max(av5, ga6)
    ga8 = max(b5, aq7)
    ga9 = min(bu2, ef3)

    # Combine branches by max and min.
    # Used in later blocks: gb9.
    gb0 = max(i5, ga9)
    gb1 = min(ga8, gb0)
    gb2 = max(bq1, gb1)
    gb3 = min(er1, gb2)
    gb4 = max(ao6, gb3)
    gb5 = min(ga7, gb4)
    gb6 = min(fz7, gb5)
    gb7 = max(k9, gb6)
    gb8 = max(o0, bk9)
    gb9 = min(gb7, gb8)

    # Linear forms: s0+s8.
    # Combine branches by max and min.
    # Combine values by addition or subtraction.
    # Used in later blocks: gc6, gc7.
    gc0 = min(fx6, gb9)
    gc1 = min(fp4, gc0)
    gc2 = max(s1, ag3)
    gc3 = max(ax6, gc2)
    gc4 = max(u2, gc3)
    gc5 = gc4 - s8
    gc6 = max(gc1, gc5)
    gc7 = s0 + s8

    # output
    L = gc6 + gc7
    return L
