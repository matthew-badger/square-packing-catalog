# L10-DC-001: computes L_10
# Model: DC. Gates: 4149 (+: 2497, -: 1, max: 1651, min: 0). Depth: 72
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L10(s0, s1, s2, s3, s4, s5, s6, s7, s8, s9):
    # Sums of side lengths: s4+s5, s3+s6, s3+s4+s5+s6, s0+s8, s0+s3, s0+s3+s7, s0+s3+s6+s7, s0+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s4 + s5
    a1 = s3 + s6
    a2 = a0 + a1
    a3 = s0 + s8
    a4 = max(a2, a3)
    a5 = s0 + s3
    a6 = s7 + a5
    a7 = s6 + a6
    a8 = a4 + a7
    a9 = s0 + s6

    # Sums of side lengths: s3+s5, s1+s3+s5, s1+s3+s5+s7, s1+s2+s3+s5+s7, s1+s2+s3+s5+s7+s8, s1+s2, s1+s2+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b7, b8, b9.
    b0 = max(a4, a9)
    b1 = s3 + s5
    b2 = s1 + b1
    b3 = s7 + b2
    b4 = s2 + b3
    b5 = s8 + b4
    b6 = b0 + b5
    b7 = max(a8, b6)
    b8 = s1 + s2
    b9 = s8 + b8

    # Sums of side lengths: s1+s6, s1+s2+s6, s7+s8, s1+s7+s8, s1+s6+s7+s8, s1+s2+s7, s1+s2+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: c1, c2, c3, c4, c5, c6, c7, c8, c9.
    c0 = max(s0, b9)
    c1 = s1 + s6
    c2 = s2 + c1
    c3 = s7 + s8
    c4 = s1 + c3
    c5 = s6 + c4
    c6 = max(c2, c5)
    c7 = c0 + c6
    c8 = s7 + b8
    c9 = s5 + c8

    # Sums of side lengths: s4+s8, s4+s7+s8, s3+s4+s7+s8, s3+s4+s6+s7+s8, s1+s2+s3+s4+s6+s7+s8, s2+s9, s1+s2+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: d0, d2, d3, d4, d5, d6, d7, d8, d9.
    d0 = c7 + c9
    d1 = a9 + c6
    d2 = s4 + s8
    d3 = s7 + d2
    d4 = s3 + d3
    d5 = s6 + d4
    d6 = b8 + d5
    d7 = max(d1, d6)
    d8 = s2 + s9
    d9 = s1 + d8

    # Sums of side lengths: s1+s2+s8+s9, s0+s9, s0+s3+s9, s6+s8, s2+s7, s2+s6+s7+s8, s2+s5+s6+s7+s8, s1+s2+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: e0, e2, e3, e4, e5, e6, e7, e8, e9.
    e0 = s8 + d9
    e1 = d7 + e0
    e2 = max(d0, e1)
    e3 = s0 + s9
    e4 = s3 + e3
    e5 = s6 + s8
    e6 = s2 + s7
    e7 = e5 + e6
    e8 = s5 + e7
    e9 = s1 + e8

    # Sums of side lengths: s0+s1+s2+s3+s5+s6+s7+s8+s9, s0+s3+s5, s0+s3+s5+s8, s1+s2+s3+s5+s8+s9, s3+s6+s7+s8, s1+s2+s3+s6+s7+s8, s3+s9.
    # Take maxima of the preceding terms.
    # Used in later blocks: f0, f1, f2, f3, f5, f6, f7, f8, f9.
    f0 = e4 + e9
    f1 = s5 + a5
    f2 = s8 + f1
    f3 = max(a7, f2)
    f4 = b1 + e0
    f5 = a1 + c3
    f6 = b8 + f5
    f7 = max(f4, f6)
    f8 = max(f3, f7)
    f9 = s3 + s9

    # Sums of side lengths: s3+s7+s8+s9, s3+s4+s7+s8+s9, s0+s6+s8, s0+s1+s2+s6+s8, s4+s7, s3+s4+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: g0, g1, g3, g4, g5, g6, g7, g8, g9.
    g0 = c3 + f9
    g1 = s4 + g0
    g2 = f8 + g1
    g3 = max(f0, g2)
    g4 = e2 + g3
    g5 = s8 + a9
    g6 = b8 + g5
    g7 = max(s0, d9)
    g8 = s4 + s7
    g9 = b1 + g8

    # Sums of side lengths: s0+s4+s8, s0+s4+s8+s9, s0+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: h1, h2, h3, h4, h5, h6, h9.
    h0 = g7 + g9
    h1 = max(g6, h0)
    h2 = s4 + a3
    h3 = s9 + h2
    h4 = s7 + h3
    h5 = h1 + h4
    h6 = g4 + h5
    h7 = e2 + f8
    h8 = c7 + g3
    h9 = max(h7, h8)

    # Sums of side lengths: s0+s4+s7, s0+s4+s7+s8, s0+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: i1, i2, i4, i8, i9.
    i0 = h5 + h9
    i1 = s0 + g8
    i2 = s8 + i1
    i3 = g7 + i2
    i4 = max(s4, c3)
    i5 = h1 + i4
    i6 = max(i3, i5)
    i7 = g4 + i6
    i8 = max(i0, i7)
    i9 = s7 + a3

    # Sums of side lengths: s0+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: j1, j6, j8, j9.
    j0 = i8 + i9
    j1 = max(h6, j0)
    j2 = b7 + j1
    j3 = a4 + f0
    j4 = max(c9, d5)
    j5 = b7 + j4
    j6 = max(j3, j5)
    j7 = i8 + j6
    j8 = max(j2, j7)
    j9 = s7 + g5

    # Sums of side lengths: s0+s3+s6+s7+s8, s1+s2+s3+s5+s6, s5+s9, s0+s3+s4, s0+s3+s4+s5+s9, s0+s3+s4+s6+s7+s8, s1+s3.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: k0, k1, k2, k3, k4, k5, k6, k7, k8, k9.
    k0 = s3 + j9
    k1 = b1 + c2
    k2 = max(b5, k1)
    k3 = max(k0, k2)
    k4 = s5 + s9
    k5 = s4 + a5
    k6 = k4 + k5
    k7 = k3 + k6
    k8 = s0 + d5
    k9 = s1 + s3

    # Sums of side lengths: s1+s3+s7+s8, s5+s6, s2+s5+s6, s1+s2+s3+s5+s6+s7+s8, s1+s2+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: l0, l1, l2, l3, l5, l6, l7, l9.
    l0 = c3 + k9
    l1 = s5 + s6
    l2 = s2 + l1
    l3 = l0 + l2
    l4 = max(k8, l3)
    l5 = k2 + l4
    l6 = s0 + k3
    l7 = s6 + c8
    l8 = l6 + l7
    l9 = max(l5, l8)

    # Sums of side lengths: s1+s9, s0+s1+s9, s2+s3, s0+s1+s2+s3+s9, s4+s6+s7+s8, s0+s1+s2+s3+s4+s6+s7+s8+s9, s1+s2+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: m0, m1, m2, m3, m4, m5, m6, m7, m8, m9.
    m0 = max(k7, l9)
    m1 = s1 + s9
    m2 = s0 + m1
    m3 = s2 + s3
    m4 = m2 + m3
    m5 = s6 + d3
    m6 = m4 + m5
    m7 = a4 + m6
    m8 = k3 + m7
    m9 = s8 + c2

    # Sums of side lengths: s0+s3+s4+s5, s0+s3+s4+s5+s6+s8, s0+s1+s2+s3+s4+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: n4, n6, n7, n8, n9.
    n0 = max(a4, m9)
    n1 = g9 + l6
    n2 = n0 + n1
    n3 = a4 + l5
    n4 = max(n2, n3)
    n5 = d4 + n4
    n6 = max(m8, n5)
    n7 = s4 + f1
    n8 = e5 + n7
    n9 = d9 + n8

    # Sums of side lengths: s0+s1+s2+s3+s4+s5+s6+s7+s8+s9, s1+s7+s9, s2+s3+s5+s6, s1+s2+s3+s5+s6+s7+s9.
    # Combine sums used by the two convex outputs.
    # Used in later blocks: o0, o2, o3, o5, o6, o7, o8, o9.
    o0 = s7 + n9
    o1 = n6 + o0
    o2 = m0 + o1
    o3 = j8 + o2
    o4 = k6 + l9
    o5 = n6 + o4
    o6 = m6 + n4
    o7 = s7 + m1
    o8 = s3 + l2
    o9 = o7 + o8

    # Sums of side lengths: s1+s2+s5, s1+s2+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: p4, p6, p7, p9.
    p0 = max(n7, o9)
    p1 = n6 + p0
    p2 = max(o6, p1)
    p3 = m0 + p2
    p4 = max(o5, p3)
    p5 = j1 + j6
    p6 = s5 + b8
    p7 = s8 + p6
    p8 = j8 + p7
    p9 = max(p5, p8)

    # Sums of side lengths: s3+s6+s8+s9, s3+s5+s6+s8+s9, s1+s2+s7+s8, s6+s9, s1+s2+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: q1, q2, q3, q4, q5, q6, q7, q8, q9.
    q0 = p4 + p9
    q1 = max(o3, q0)
    q2 = e5 + f9
    q3 = s5 + q2
    q4 = max(h2, q3)
    q5 = max(p7, q4)
    q6 = s2 + c4
    q7 = s6 + s9
    q8 = b8 + q7
    q9 = max(q6, q8)

    # Sums of side lengths: s3+s4+s6+s7, s3+s4+s5+s6+s7, s0+s6+s7, s2+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: r1, r2, r3, r5, r6, r7, r8, r9.
    r0 = h2 + q9
    r1 = max(h2, q9)
    r2 = a1 + g8
    r3 = s5 + r2
    r4 = r1 + r3
    r5 = max(r0, r4)
    r6 = q5 + r5
    r7 = p7 + q4
    r8 = s7 + a9
    r9 = g8 + m3

    # Sums of side lengths: s0+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: t0, t4, t5, t8, t9.
    t0 = max(r8, r9)
    t1 = q5 + t0
    t2 = max(r7, t1)
    t3 = r1 + t2
    t4 = max(r6, t3)
    t5 = s8 + e3
    t6 = t4 + t5
    t7 = r5 + t2
    t8 = max(t6, t7)
    t9 = q1 + t8

    # Sums of side lengths: s1+s3+s4+s8, s5+s6+s7, s0+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: u2, u4, u5, u6, u7, u8, u9.
    u0 = o2 + p9
    u1 = l7 + q1
    u2 = max(u0, u1)
    u3 = t4 + u2
    u4 = max(t9, u3)
    u5 = max(a2, b9)
    u6 = o0 + u5
    u7 = d2 + k9
    u8 = s7 + l1
    u9 = s0 + u8

    # Sums of side lengths: s0+s1+s3+s4+s5+s6+s7+s8, s0+s1+s2+s3+s4+s5+s6+s7+s8, s1+s2+s3+s5+s6+s7, s5+s8, s5+s6+s8, s4+s5+s6+s7+s8, s1+s2+s4+s5+s6+s7+s8, s1+s4, s1+s2+s4.
    # Take maxima of the preceding terms.
    # Used in later blocks: v0, v1, v2, v3, v4, v5, v6, v7, v8, v9.
    v0 = u7 + u9
    v1 = s2 + v0
    v2 = s6 + b4
    v3 = s5 + s8
    v4 = s6 + v3
    v5 = g8 + v4
    v6 = b8 + v5
    v7 = max(v2, v6)
    v8 = s1 + s4
    v9 = s2 + v8

    # Sums of side lengths: s0+s1+s2+s4, s0+s1+s8, s0+s1+s5+s6+s7+s8, s3+s4+s5+s7+s8, s0+s3+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: w0, w1, w2, w3, w5, w9.
    w0 = s0 + v9
    w1 = s1 + a3
    w2 = u8 + w1
    w3 = s5 + d4
    w4 = s0 + w3
    w5 = max(w2, w4)
    w6 = max(w0, w5)
    w7 = max(v7, w6)
    w8 = u5 + w7
    w9 = max(v1, w8)

    # Sums of side lengths: s3+s4+s5+s8, s3+s4+s5+s6+s8, s2+s3+s7+s9, s2+s4+s8, s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: x0, x1, x2, x3, x5, x6, x7, x8, x9.
    x0 = b1 + d2
    x1 = s6 + x0
    x2 = e6 + f9
    x3 = max(x1, x2)
    x4 = w9 + x3
    x5 = max(u6, x4)
    x6 = s2 + d2
    x7 = s9 + u8
    x8 = max(x6, x7)
    x9 = o0 + x8

    # Sums of side lengths: s0+s6+s9, s0+s6+s8+s9, s0+s4+s6+s8+s9, s0+s1+s2+s4+s5+s6+s7+s8+s9, s0+s1, s0+s1+s6, s0+s1+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: y0, y1, y2, y3, y4, y5, y6, y9.
    y0 = s0 + q7
    y1 = s8 + y0
    y2 = s4 + y1
    y3 = c9 + y2
    y4 = s0 + s1
    y5 = s6 + y4
    y6 = a0 + y5
    y7 = max(c8, g9)
    y8 = a3 + y7
    y9 = max(v7, y8)

    # Sums of side lengths: s2+s3+s8, s2+s3+s7+s8, s3+s5+s6+s9, s0+s3+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: z2, z3, z4, z6, z7, z8, z9.
    z0 = max(y6, y9)
    z1 = x8 + z0
    z2 = max(y3, z1)
    z3 = s8 + m3
    z4 = s7 + z3
    z5 = z2 + z4
    z6 = max(x9, z5)
    z7 = b1 + q7
    z8 = max(i1, z7)
    z9 = s8 + a5

    # Sums of side lengths: s2+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aa5, aa6, aa9.
    aa0 = z8 + z9
    aa1 = z6 + aa0
    aa2 = z2 + aa0
    aa3 = max(a5, z8)
    aa4 = z6 + aa3
    aa5 = max(aa2, aa4)
    aa6 = c3 + d8
    aa7 = aa5 + aa6
    aa8 = max(aa1, aa7)
    aa9 = o8 + aa8

    # Sums of side lengths: s3+s5+s6+s7, s3+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ab1, ab2, ab3, ab6, ab9.
    ab0 = x5 + aa9
    ab1 = max(b9, o8)
    ab2 = s3 + u8
    ab3 = s8 + ab2
    ab4 = x5 + ab3
    ab5 = u6 + x3
    ab6 = max(ab4, ab5)
    ab7 = ab1 + ab6
    ab8 = aa5 + ab7
    ab9 = max(ab0, ab8)

    # Sums of side lengths: s2+s3+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ac2, ac4, ac7, ac9.
    ac0 = i1 + ab9
    ac1 = aa9 + ab6
    ac2 = max(ac0, ac1)
    ac3 = u4 + ac2
    ac4 = s9 + z3
    ac5 = u4 + ac4
    ac6 = t8 + u2
    ac7 = max(ac5, ac6)
    ac8 = ab9 + ac7
    ac9 = max(ac3, ac8)

    # Sums of side lengths: s1+s2+s3+s8, s4+s6+s7+s8+s9, s1+s4+s8+s9, s0+s2+s3+s5+s6+s8, s1+s2+s3+s4+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ad1, ad2, ad4, ad5, ad6, ad7, ad8, ad9.
    ad0 = s3 + b9
    ad1 = s9 + m5
    ad2 = max(r2, ad1)
    ad3 = s5 + ad2
    ad4 = max(ad0, ad3)
    ad5 = d2 + m1
    ad6 = max(c8, ad5)
    ad7 = a3 + o8
    ad8 = b8 + g9
    ad9 = max(ad7, ad8)

    # Sums of side lengths: s1+s5+s8+s9, s2+s3+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ae1, ae2, ae3, ae4, ae5, ae6, ae7, ae8, ae9.
    ae0 = a6 + ad9
    ae1 = max(o0, ae0)
    ae2 = m1 + v3
    ae3 = m3 + q7
    ae4 = max(ae2, ae3)
    ae5 = r8 + ae4
    ae6 = s9 + ae5
    ae7 = ae1 + ae6
    ae8 = ad6 + ae7
    ae9 = ad9 + ae6

    # Sums of side lengths: s0+s6+s7+s9, s1+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: af0, af1, af5, af7, af8, af9.
    af0 = s9 + r8
    af1 = max(ae4, af0)
    af2 = ae1 + af1
    af3 = max(ae9, af2)
    af4 = ad6 + af3
    af5 = max(ae7, af4)
    af6 = b9 + af5
    af7 = max(ae8, af6)
    af8 = max(ac4, af0)
    af9 = s5 + v8

    # Sums of side lengths: s1+s4+s5+s8, s1+s5+s7+s9, s1+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ag0, ag1, ag2, ag3, ag5, ag6, ag7, ag9.
    ag0 = s8 + af9
    ag1 = max(r9, ag0)
    ag2 = f0 + ag1
    ag3 = s5 + o7
    ag4 = max(ac4, ag3)
    ag5 = s4 + c4
    ag6 = max(d9, ag5)
    ag7 = ag4 + ag6
    ag8 = max(ag4, ag6)
    ag9 = x2 + ag8

    # Sums of side lengths: s0+s2+s3+s5, s1+s5+s6+s7+s8, s1+s3+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ah0, ah3, ah4, ah5, ah6, ah7, ah8, ah9.
    ah0 = max(ag7, ag9)
    ah1 = a6 + ah0
    ah2 = x2 + ag7
    ah3 = max(ah1, ah2)
    ah4 = ag2 + ah3
    ah5 = af8 + ah4
    ah6 = ag2 + ah0
    ah7 = s2 + f1
    ah8 = s5 + c5
    ah9 = s3 + ah8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ai0, ai6, ai8, ai9.
    ai0 = max(ah7, ah9)
    ai1 = ag1 + ai0
    ai2 = max(v1, ai1)
    ai3 = ah3 + ai2
    ai4 = max(ah6, ai3)
    ai5 = af8 + ai4
    ai6 = max(ah4, ai5)
    ai7 = c5 + ai6
    ai8 = max(ah5, ai7)
    ai9 = af7 + ai8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aj2, aj4, aj7, aj8, aj9.
    aj0 = af7 + ai6
    aj1 = af5 + ai8
    aj2 = max(aj0, aj1)
    aj3 = z9 + aj2
    aj4 = max(ai9, aj3)
    aj5 = max(a5, b8)
    aj6 = max(z3, aj5)
    aj7 = aj4 + aj6
    aj8 = j9 + aj6
    aj9 = max(d9, e4)

    # Sums of side lengths: s0+s2+s3+s4+s5+s6+s7+s8, s0+s2+s3+s4+s5+s6+s7+s8+s9, s0+s5, s0+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ak3, ak4, ak5, ak6, ak7, ak8, ak9.
    ak0 = z3 + aj9
    ak1 = max(aj8, ak0)
    ak2 = aj2 + ak1
    ak3 = max(aj7, ak2)
    ak4 = g8 + ad7
    ak5 = s9 + ak4
    ak6 = ak3 + ak5
    ak7 = aj4 + ak1
    ak8 = s0 + s5
    ak9 = s9 + ak8

    # Sums of side lengths: s2+s4+s5, s2+s3+s4+s5, s0+s2+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: al1, al2, al3, al4, al7, al8, al9.
    al0 = ak3 + ak9
    al1 = max(ak7, al0)
    al2 = s2 + a0
    al3 = s3 + al2
    al4 = s2 + r8
    al5 = max(al3, al4)
    al6 = al1 + al5
    al7 = max(ak6, al6)
    al8 = j9 + al7
    al9 = ak5 + al1

    # Sums of side lengths: s0+s4+s9, s1+s2+s3, s0+s5+s7, s0+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: am0, am1, am2, am3, am4, am5, am7, am8, am9.
    am0 = max(al8, al9)
    am1 = s4 + e3
    am2 = s2 + k9
    am3 = max(am1, am2)
    am4 = z9 + am3
    am5 = max(z9, am3)
    am6 = aa6 + am5
    am7 = max(am4, am6)
    am8 = s7 + ak8
    am9 = s8 + am8

    # Sums of side lengths: s2+s3+s5+s9, s3+s4+s8+s9, s3+s4+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: an0, an1, an3, an4, an5, an6, an9.
    an0 = k4 + m3
    an1 = max(d5, an0)
    an2 = max(am9, an1)
    an3 = am7 + an2
    an4 = am9 + an1
    an5 = d2 + f9
    an6 = s6 + an5
    an7 = max(am8, an6)
    an8 = an2 + an7
    an9 = max(an4, an8)

    # Sums of side lengths: s2+s3+s7, s2+s3+s5+s7, s2+s3+s5+s8, s4+s6, s3+s4+s6+s9, s3+s4+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ao1, ao2, ao3, ao4, ao5, ao6, ao7, ao9.
    ao0 = am5 + an9
    ao1 = max(an3, ao0)
    ao2 = s3 + e6
    ao3 = s5 + ao2
    ao4 = max(an6, ao3)
    ao5 = s5 + z3
    ao6 = s4 + s6
    ao7 = f9 + ao6
    ao8 = s7 + ao7
    ao9 = max(ao5, ao8)

    # Sums of side lengths: s0+s1+s5+s6, s0+s1+s2+s5+s6, s2+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ap2, ap3, ap4, ap6, ap8, ap9.
    ap0 = max(m9, am1)
    ap1 = o0 + ap0
    ap2 = c1 + ak8
    ap3 = s2 + ap2
    ap4 = max(o9, ap3)
    ap5 = ap0 + ap4
    ap6 = max(o0, ap5)
    ap7 = q8 + ap6
    ap8 = max(ap1, ap7)
    ap9 = a1 + e6

    # Sums of side lengths: s3+s4+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aq3, aq4, aq9.
    aq0 = s5 + an5
    aq1 = max(ap9, aq0)
    aq2 = ap8 + aq1
    aq3 = ao9 + aq2
    aq4 = y1 + aq3
    aq5 = ap6 + aq1
    aq6 = max(ap8, aq5)
    aq7 = ao9 + aq6
    aq8 = max(aq2, aq7)
    aq9 = y1 + aq8

    # Sums of side lengths: s0+s1+s5, s0+s1+s4+s5+s7, s0+s1+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ar0, ar2, ar3, ar4, ar5, ar6, ar7, ar8, ar9.
    ar0 = max(aq3, aq9)
    ar1 = am8 + ar0
    ar2 = max(aq4, ar1)
    ar3 = max(k8, ap4)
    ar4 = s5 + y4
    ar5 = g8 + ar4
    ar6 = s9 + ar5
    ar7 = max(ad8, ar6)
    ar8 = max(g6, ar7)
    ar9 = ar3 + ar8

    # Sums of side lengths: s1+s2+s3+s4+s5+s8, s1+s3+s6, s1+s3+s4+s6, s1+s2+s3+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: at0, at1, at2, at4, at5, at6, at7, at8, at9.
    at0 = o0 + ar9
    at1 = ar2 + at0
    at2 = ao4 + at1
    at3 = g6 + ar3
    at4 = ar7 + at3
    at5 = m3 + ag0
    at6 = s6 + k9
    at7 = s4 + at6
    at8 = e6 + at7
    at9 = max(v6, at8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: au9.
    au0 = max(y6, at9)
    au1 = max(at5, au0)
    au2 = ar9 + au1
    au3 = k8 + ap4
    au4 = ar8 + au3
    au5 = max(au2, au4)
    au6 = max(at4, au5)
    au7 = ar2 + au6
    au8 = ar0 + at0
    au9 = max(au7, au8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: av5, av6, av8, av9.
    av0 = ao4 + au9
    av1 = max(at1, av0)
    av2 = z4 + av1
    av3 = max(at2, av2)
    av4 = max(g1, am2)
    av5 = av3 + av4
    av6 = ao1 + av5
    av7 = av1 + av4
    av8 = max(av3, av7)
    av9 = am7 + an9

    # Sums of side lengths: s0+s5+s8, s0+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aw3, aw6, aw8, aw9.
    aw0 = av8 + av9
    aw1 = max(av6, aw0)
    aw2 = am0 + aw1
    aw3 = s0 + v3
    aw4 = aw1 + aw3
    aw5 = av5 + av9
    aw6 = max(aw4, aw5)
    aw7 = al7 + aw6
    aw8 = max(aw2, aw7)
    aw9 = c3 + e3

    # Sums of side lengths: s0+s4+s6, s0+s1+s4+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ax2, ax3, ax4, ax5, ax6, ax8, ax9.
    ax0 = max(x1, aw9)
    ax1 = max(ar5, at8)
    ax2 = y1 + ax1
    ax3 = ax0 + ax2
    ax4 = s4 + a9
    ax5 = c4 + ax4
    ax6 = max(ax1, ax5)
    ax7 = ax0 + ax6
    ax8 = max(ax2, ax7)
    ax9 = w3 + ax8

    # Sums of side lengths: s0+s3+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ay2, ay5, ay6, ay9.
    ay0 = max(ax3, ax9)
    ay1 = s5 + k0
    ay2 = max(l3, ay1)
    ay3 = p7 + ay2
    ay4 = max(o0, ay3)
    ay5 = ay0 + ay4
    ay6 = aw8 + ay5
    ay7 = ax8 + ay4
    ay8 = ay0 + ay2
    ay9 = max(ay7, ay8)

    # Sums of side lengths: s0+s1+s2+s3+s4+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: az6, az7, az8, az9.
    az0 = am0 + aw6
    az1 = ay9 + az0
    az2 = max(ay6, az1)
    az3 = ad4 + az2
    az4 = ay5 + az0
    az5 = r8 + az2
    az6 = max(az4, az5)
    az7 = max(az3, az6)
    az8 = k6 + l7
    az9 = max(ap3, ay2)

    # Sums of side lengths: s1+s2+s3+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ba4, ba6, ba7, ba9.
    ba0 = ak8 + az9
    ba1 = max(az8, ba0)
    ba2 = at5 + ba1
    ba3 = b1 + ba1
    ba4 = s1 + al3
    ba5 = az9 + ba4
    ba6 = max(ba3, ba5)
    ba7 = max(i9, ak9)
    ba8 = ba6 + ba7
    ba9 = max(ba2, ba8)

    # Sums of side lengths: s1+s2+s4+s7, s1+s2+s3+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bb0, bb2, bb7, bb8, bb9.
    bb0 = e6 + v8
    bb1 = max(ab3, bb0)
    bb2 = b8 + d4
    bb3 = b0 + bb2
    bb4 = max(a8, bb3)
    bb5 = bb1 + bb4
    bb6 = max(m7, bb5)
    bb7 = ba9 + bb6
    bb8 = ba9 + bb4
    bb9 = ba6 + bb6

    # Sums of side lengths: s1+s2+s3+s7, s0+s1+s2+s3, s0+s4+s5+s6+s7, s1+s2+s3+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bc0, bc2, bc3, bc5, bc6, bc7, bc8, bc9.
    bc0 = max(bb8, bb9)
    bc1 = l7 + bc0
    bc2 = max(bb7, bc1)
    bc3 = a4 + o0
    bc4 = s7 + am2
    bc5 = max(v5, bc4)
    bc6 = a5 + b8
    bc7 = am8 + ao6
    bc8 = z4 + af9
    bc9 = max(bc7, bc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bd5, bd6, bd9.
    bd0 = max(bc6, bc9)
    bd1 = a4 + bd0
    bd2 = max(v1, bd1)
    bd3 = bc5 + bd2
    bd4 = max(bc3, bd3)
    bd5 = bc2 + bd4
    bd6 = az7 + bd5
    bd7 = bc0 + bd4
    bd8 = bc2 + bd2
    bd9 = max(bd7, bd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: be5, be7, be9.
    be0 = ad4 + az6
    be1 = bd9 + be0
    be2 = max(bd6, be1)
    be3 = v9 + be2
    be4 = bd5 + be0
    be5 = max(be3, be4)
    be6 = ac9 + be5
    be7 = ac2 + ac7
    be8 = be2 + be7
    be9 = max(be6, be8)

    # Sums of side lengths: s2+s4+s5+s6, s1+s2+s4+s6, s1+s2+s4+s5+s6, s1+s2+s4+s5+s6+s9, s2+s5+s6+s8, s2+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bf0, bf1, bf2, bf3, bf4, bf5, bf7, bf8, bf9.
    bf0 = s4 + l2
    bf1 = s6 + v9
    bf2 = s5 + bf1
    bf3 = s9 + bf2
    bf4 = max(y6, bf3)
    bf5 = max(k1, bf4)
    bf6 = ac4 + bf5
    bf7 = max(az8, bf6)
    bf8 = s2 + v4
    bf9 = s9 + bf8

    # Sums of side lengths: s4+s6+s8+s9, s0+s1+s3+s4, s0+s1+s3+s4+s8, s0+s2+s3+s5+s6, s1+s3+s4.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bg0, bg1, bg2, bg5, bg6, bg7, bg8, bg9.
    bg0 = d2 + q7
    bg1 = max(a6, bg0)
    bg2 = max(bf9, bg1)
    bg3 = bf5 + bg2
    bg4 = max(bf7, bg3)
    bg5 = o0 + bg4
    bg6 = s1 + k5
    bg7 = s8 + bg6
    bg8 = a5 + l2
    bg9 = s4 + k9

    # Sums of side lengths: s5+s6+s7+s8, s1+s3+s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bh0, bh1, bh2, bh6, bh9.
    bh0 = c3 + l1
    bh1 = bg9 + bh0
    bh2 = max(bg8, bh1)
    bh3 = max(bg7, bh2)
    bh4 = bf7 + bg2
    bh5 = bh3 + bh4
    bh6 = max(bg5, bh5)
    bh7 = ag5 + bh6
    bh8 = o0 + bh4
    bh9 = max(bh7, bh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bi2, bi3, bi7, bi9.
    bi0 = max(z3, bf8)
    bi1 = max(h2, bi0)
    bi2 = max(ac4, bf9)
    bi3 = i1 + bi2
    bi4 = h3 + bi0
    bi5 = max(a6, c8)
    bi6 = bi1 + bi5
    bi7 = max(bi4, bi6)
    bi8 = max(bi3, bi7)
    bi9 = bi1 + bi8

    # Sums of side lengths: s1+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bj3, bj5, bj6, bj7, bj8, bj9.
    bj0 = bh9 + bi9
    bj1 = bi3 + bi7
    bj2 = b9 + bi9
    bj3 = max(bj1, bj2)
    bj4 = bh6 + bj3
    bj5 = max(bj0, bj4)
    bj6 = max(i2, aj9)
    bj7 = max(s0, c1)
    bj8 = bj6 + bj7
    bj9 = s1 + g8

    # Sums of side lengths: s1+s4+s7+s9, s0+s3+s6, s0+s1+s3+s6+s9, s1+s2+s4+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bk0, bk2, bk4, bk5, bk7, bk8, bk9.
    bk0 = s9 + bj9
    bk1 = bj8 + bk0
    bk2 = s0 + a1
    bk3 = m1 + bk2
    bk4 = e8 + bj7
    bk5 = max(bk3, bk4)
    bk6 = bj6 + bk5
    bk7 = max(bk1, bk6)
    bk8 = max(d9, e8)
    bk9 = p7 + ao6

    # Sums of side lengths: s1+s3+s4+s5+s6+s8, s2+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bl1, bl2, bl6, bl7, bl8, bl9.
    bl0 = bk8 + bk9
    bl1 = c1 + x0
    bl2 = max(bg8, bl1)
    bl3 = bk8 + bl2
    bl4 = max(n9, bl3)
    bl5 = max(bl0, bl4)
    bl6 = ao2 + bl5
    bl7 = h3 + bl6
    bl8 = d2 + e6
    bl9 = bl4 + bl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bm0, bm2, bm3, bm4, bm7, bm9.
    bm0 = max(bl6, bl9)
    bm1 = z4 + bm0
    bm2 = max(bl7, bm1)
    bm3 = bk7 + bm2
    bm4 = bj5 + bm3
    bm5 = bh9 + bj3
    bm6 = z9 + bj5
    bm7 = max(bm5, bm6)
    bm8 = max(bj8, bk5)
    bm9 = bm2 + bm8

    # Sums of side lengths: s0+s4+s5, s0+s2+s4+s5, s0+s2+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bn3, bn6, bn7, bn8, bn9.
    bn0 = bk7 + bm0
    bn1 = max(bm9, bn0)
    bn2 = bm7 + bn1
    bn3 = max(bm4, bn2)
    bn4 = i1 + bn3
    bn5 = bm3 + bm7
    bn6 = max(bn4, bn5)
    bn7 = s4 + ak8
    bn8 = s2 + bn7
    bn9 = c3 + bn8

    # Sums of side lengths: s0+s1+s3+s5+s6, s0+s1+s3+s4+s5+s6+s7+s8+s9, s1+s3+s8, s1+s3+s6+s8, s0+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bo0, bo1, bo2, bo3, bo4, bo5, bo6, bo7, bo8, bo9.
    bo0 = a1 + ar4
    bo1 = max(o9, bo0)
    bo2 = max(bn9, bo1)
    bo3 = e3 + bh1
    bo4 = bo2 + bo3
    bo5 = s8 + k9
    bo6 = s6 + bo5
    bo7 = max(am1, bo6)
    bo8 = d2 + am8
    bo9 = bo1 + bo8

    # Sums of side lengths: s1+s4+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bp0, bp1, bp6, bp7, bp8, bp9.
    bp0 = max(s3, q7)
    bp1 = s5 + bj9
    bp2 = bo2 + bp1
    bp3 = bp0 + bp2
    bp4 = max(bo9, bp3)
    bp5 = bo7 + bp4
    bp6 = max(bo4, bp5)
    bp7 = f0 + bp6
    bp8 = max(r8, v5)
    bp9 = max(aw3, bp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bq0, bq1, bq2, bq4, bq6, bq8, bq9.
    bq0 = s2 + bp9
    bq1 = max(f7, bq0)
    bq2 = bo4 + bo7
    bq3 = bq1 + bq2
    bq4 = max(bp7, bq3)
    bq5 = max(a9, bo6)
    bq6 = max(s3, c3)
    bq7 = bq5 + bq6
    bq8 = bq4 + bq7
    bq9 = b3 + bq7

    # Sums of side lengths: s1+s3+s7, s1+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: br0, br3, br6, br7, br8, br9.
    br0 = y5 + bq6
    br1 = max(bb2, br0)
    br2 = q2 + br1
    br3 = max(bq9, br2)
    br4 = bp6 + br3
    br5 = bq1 + br4
    br6 = max(bq8, br5)
    br7 = s7 + k9
    br8 = s6 + br7
    br9 = br6 + br8

    # Sums of side lengths: s1+s3+s6+s7+s8, s0+s2+s3+s5+s8+s9, s0+s2+s3+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bt1, bt3, bt4, bt5, bt6, bt7, bt8, bt9.
    bt0 = bq4 + br3
    bt1 = max(br9, bt0)
    bt2 = t0 + br6
    bt3 = max(bt1, bt2)
    bt4 = s6 + l0
    bt5 = max(t5, bt4)
    bt6 = ac4 + ak8
    bt7 = m3 + am8
    bt8 = max(bt6, bt7)
    bt9 = s1 + bt8

    # Sums of side lengths: s0+s2+s8, s2+s4+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bu1, bu2, bu4, bu5, bu7, bu8, bu9.
    bu0 = bt5 + bt9
    bu1 = max(e3, br8)
    bu2 = s2 + a3
    bu3 = bu1 + bu2
    bu4 = max(bt9, bu3)
    bu5 = s4 + e7
    bu6 = bu4 + bu5
    bu7 = max(bu0, bu6)
    bu8 = bt3 + bu7
    bu9 = t0 + bt1

    # Sums of side lengths: s1+s3+s5+s8, s1+s3+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bv0, bv6, bv7, bv8, bv9.
    bv0 = k9 + v3
    bv1 = max(i9, bv0)
    bv2 = bt3 + bv1
    bv3 = max(bu9, bv2)
    bv4 = bu4 + bv3
    bv5 = max(bu8, bv4)
    bv6 = bn6 + bv5
    bv7 = s9 + b2
    bv8 = bv5 + bv7
    bv9 = bu7 + bv3

    # Sums of side lengths: s1+s4+s6+s7, s2+s3+s6+s8+s9, s1+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bw2, bw5, bw6, bw8, bw9.
    bw0 = max(bv8, bv9)
    bw1 = bn3 + bw0
    bw2 = max(bv6, bw1)
    bw3 = b2 + bw2
    bw4 = bn6 + bw0
    bw5 = max(bw3, bw4)
    bw6 = s6 + bj9
    bw7 = s6 + ac4
    bw8 = c3 + af9
    bw9 = max(bw7, bw8)

    # Sums of side lengths: s0+s1+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bx0, bx1, bx2, bx3, bx4, bx9.
    bx0 = max(a3, af9)
    bx1 = o0 + bx0
    bx2 = bw9 + bx1
    bx3 = c1 + i1
    bx4 = max(l3, bx3)
    bx5 = max(ah7, bx4)
    bx6 = bx0 + bx5
    bx7 = max(v1, bx6)
    bx8 = bw9 + bx7
    bx9 = max(bx1, bx8)

    # Sums of side lengths: s1+s4+s6+s8, s1+s4+s6+s7+s8, s4+s5+s7+s9, s1+s2+s4+s5+s7+s8+s9, s1+s2+s3+s4+s5+s6+s7+s8+s9, s2+s3+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: by0, by1, by3, by4, by5, by6, by7, by8, by9.
    by0 = e5 + v8
    by1 = s7 + by0
    by2 = bx9 + by1
    by3 = max(bx2, by2)
    by4 = g8 + k4
    by5 = b9 + by4
    by6 = a1 + by5
    by7 = max(ap9, bk0)
    by8 = s8 + ap9
    by9 = by7 + by8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bz1, bz4, bz9.
    bz0 = max(by6, by9)
    bz1 = by3 + bz0
    bz2 = max(c2, e0)
    bz3 = s7 + bz2
    bz4 = max(x1, bz3)
    bz5 = by3 + by7
    bz6 = bx9 + bz0
    bz7 = max(bz5, bz6)
    bz8 = bz4 + bz7
    bz9 = max(bz1, bz8)

    # Sums of side lengths: s1+s7+s8+s9, s1+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ca0, ca2, ca4, ca5, ca6, ca7, ca9.
    ca0 = max(z9, bn7)
    ca1 = max(bv7, ca0)
    ca2 = aw3 + ca1
    ca3 = bv7 + ca0
    ca4 = max(ca2, ca3)
    ca5 = c3 + m1
    ca6 = max(ao2, ca5)
    ca7 = c1 + v3
    ca8 = ca6 + ca7
    ca9 = max(d6, ca8)

    # Sums of side lengths: s1+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cb0, cb1, cb3, cb6, cb7, cb8, cb9.
    cb0 = s5 + c4
    cb1 = max(af9, cb0)
    cb2 = ca9 + cb1
    cb3 = a9 + cb1
    cb4 = max(bc8, cb3)
    cb5 = ca6 + cb4
    cb6 = max(cb2, cb5)
    cb7 = bp1 + cb6
    cb8 = ca9 + cb4
    cb9 = s9 + cb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cc2, cc3, cc5, cc8, cc9.
    cc0 = max(cb7, cb9)
    cc1 = max(u7, ak9)
    cc2 = cc0 + cc1
    cc3 = max(f7, ap2)
    cc4 = o0 + cc3
    cc5 = cc2 + cc4
    cc6 = cb6 + cc1
    cc7 = max(cc0, cc6)
    cc8 = cc4 + cc7
    cc9 = i4 + am2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cd0, cd3, cd5, cd8, cd9.
    cd0 = l1 + cc9
    cd1 = cc3 + cd0
    cd2 = f7 + y6
    cd3 = s3 + bq0
    cd4 = cc3 + cd3
    cd5 = max(cd2, cd4)
    cd6 = max(cd1, cd5)
    cd7 = cc2 + cd6
    cd8 = max(cc8, cd7)
    cd9 = ag0 + cd8

    # Sums of side lengths: s1+s3+s4+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ce2, ce6, ce9.
    ce0 = max(cc5, cd9)
    ce1 = ca4 + ce0
    ce2 = s9 + bg9
    ce3 = max(aw3, ce2)
    ce4 = ca2 + ce3
    ce5 = cd8 + ce4
    ce6 = max(ce1, ce5)
    ce7 = i9 + ce6
    ce8 = ce0 + ce4
    ce9 = max(ce7, ce8)

    # Sums of side lengths: s1+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cf2, cf7, cf9.
    cf0 = bz9 + ce9
    cf1 = bz1 + bz4
    cf2 = d2 + o7
    cf3 = bz9 + cf2
    cf4 = max(cf1, cf3)
    cf5 = ce6 + cf4
    cf6 = max(cf0, cf5)
    cf7 = bw6 + cf6
    cf8 = ce9 + cf4
    cf9 = max(cf7, cf8)

    # Sums of side lengths: s3+s4+s5+s9, s0+s2+s7, s0+s2+s3+s4+s5+s7+s9, s2+s4+s6+s8, s1+s4+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cg0, cg1, cg2, cg3, cg4, cg5, cg7, cg8, cg9.
    cg0 = bw6 + cf9
    cg1 = a0 + f9
    cg2 = s0 + e6
    cg3 = cg1 + cg2
    cg4 = max(a6, bn7)
    cg5 = s6 + x6
    cg6 = cg4 + cg5
    cg7 = max(cg3, cg6)
    cg8 = l0 + cg7
    cg9 = m1 + ao6

    # Sums of side lengths: s0+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ch2, ch4, ch5, ch7, ch9.
    ch0 = max(i1, cg9)
    ch1 = z4 + cg4
    ch2 = max(cg7, ch1)
    ch3 = ch0 + ch2
    ch4 = max(cg8, ch3)
    ch5 = s6 + ak9
    ch6 = d3 + bj7
    ch7 = max(ch5, ch6)
    ch8 = cg9 + ch7
    ch9 = s0 + ch8

    # Sums of side lengths: s0+s4+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ci0, ci6, ci7, ci9.
    ci0 = e3 + ao6
    ci1 = max(ch7, ci0)
    ci2 = max(bk0, ca7)
    ci3 = bj7 + ci2
    ci4 = ci1 + ci3
    ci5 = max(ch9, ci4)
    ci6 = ch4 + ci5
    ci7 = ch9 + ci2
    ci8 = max(al3, cb0)
    ci9 = ci5 + ci8

    # Sums of side lengths: s2+s3+s4+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cj0, cj2, cj3, cj4, cj6, cj9.
    cj0 = max(ci7, ci9)
    cj1 = ch2 + cj0
    cj2 = max(ci6, cj1)
    cj3 = m3 + ao6
    cj4 = max(ad5, cj3)
    cj5 = max(g1, v9)
    cj6 = max(cj4, cj5)
    cj7 = aw3 + cj6
    cj8 = cj4 + cj5
    cj9 = max(cj7, cj8)

    # Sums of side lengths: s1+s5+s6+s9, s1+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ck0, ck1, ck5, ck6, ck9.
    ck0 = l1 + m1
    ck1 = s8 + ck0
    ck2 = max(e8, ck1)
    ck3 = ag0 + ck2
    ck4 = max(by6, ck3)
    ck5 = cj9 + ck4
    ck6 = cj2 + ck5
    ck7 = cj9 + ck2
    ck8 = cj6 + ck4
    ck9 = max(ck7, ck8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cl2, cl5, cl7, cl9.
    cl0 = ch4 + cj0
    cl1 = ck9 + cl0
    cl2 = max(ck6, cl1)
    cl3 = r8 + cl2
    cl4 = ck5 + cl0
    cl5 = max(cl3, cl4)
    cl6 = al3 + cb6
    cl7 = max(cb9, cl6)
    cl8 = max(r8, by1)
    cl9 = max(h2, cl8)

    # Sums of side lengths: s0+s1+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cm1, cm3, cm4, cm9.
    cm0 = max(af0, cl9)
    cm1 = v8 + aw3
    cm2 = cm0 + cm1
    cm3 = cl7 + cm2
    cm4 = max(i9, ad5)
    cm5 = cb6 + cm2
    cm6 = max(s0, v8)
    cm7 = cl9 + cm6
    cm8 = cl7 + cm7
    cm9 = max(cm5, cm8)

    # Sums of side lengths: s2+s3+s4, s0+s2+s3+s4.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cn1, cn2, cn3, cn4, cn7, cn9.
    cn0 = cm4 + cm9
    cn1 = max(cm3, cn0)
    cn2 = s4 + m3
    cn3 = max(o7, cn2)
    cn4 = s2 + k5
    cn5 = max(d6, cn4)
    cn6 = bx0 + cn5
    cn7 = max(v1, cn6)
    cn8 = ah8 + cn7
    cn9 = max(bx1, cn8)

    # Sums of side lengths: s1+s2+s3+s4+s5+s7+s8+s9, s2+s3+s4+s8, s2+s2+s3+s3+s4+s4+s6+s8, s1+s6+s8+s9, s1+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: co1, co2, co4, co6, co7, co9.
    co0 = cn3 + cn9
    co1 = ao5 + bk0
    co2 = s3 + x6
    co3 = cj3 + co2
    co4 = max(co1, co3)
    co5 = cn7 + co4
    co6 = max(co0, co5)
    co7 = e5 + m1
    co8 = s7 + co7
    co9 = co6 + co8

    # Sums of side lengths: s1+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cp3, cp7, cp9.
    cp0 = cn9 + co4
    cp1 = max(co9, cp0)
    cp2 = cn1 + cp1
    cp3 = s1 + u8
    cp4 = max(cj3, cp3)
    cp5 = cn1 + co6
    cp6 = cm9 + cp1
    cp7 = max(cp5, cp6)
    cp8 = cp4 + cp7
    cp9 = max(cp2, cp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cq7, cq9.
    cq0 = cl5 + cp9
    cq1 = cg0 + cq0
    cq2 = cl5 + cp7
    cq3 = cl2 + cp9
    cq4 = max(cq2, cq3)
    cq5 = cg0 + cq4
    cq6 = cf7 + cq0
    cq7 = max(cq5, cq6)
    cq8 = o8 + cq7
    cq9 = max(cq1, cq8)

    # Sums of side lengths: s0+s1+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cr0, cr1, cr2, cr4, cr5, cr9.
    cr0 = bw5 + cq9
    cr1 = e3 + cp3
    cr2 = max(bg8, cr1)
    cr3 = max(d6, cr2)
    cr4 = at5 + cr3
    cr5 = af0 + cr4
    cr6 = d6 + cr2
    cr7 = max(bx4, cm1)
    cr8 = cr3 + cr7
    cr9 = max(cr6, cr8)

    # Sums of side lengths: s0+s2+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ct1, ct2, ct4, ct5, ct6, ct8, ct9.
    ct0 = ao5 + cr9
    ct1 = max(cr5, ct0)
    ct2 = s0 + e8
    ct3 = max(cr2, ct2)
    ct4 = max(c4, cn2)
    ct5 = s9 + ct4
    ct6 = max(g5, ct5)
    ct7 = ct3 + ct6
    ct8 = max(o0, ct7)
    ct9 = max(at7, bf9)

    # Sums of side lengths: s2+s4+s8+s9, s2+s4+s6+s9, s1+s2+s3+s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cu0, cu1, cu2, cu3, cu4, cu5, cu6, cu7, cu8, cu9.
    cu0 = max(q3, bf1)
    cu1 = d2 + d8
    cu2 = max(b2, cu1)
    cu3 = max(p6, an5)
    cu4 = cu2 + cu3
    cu5 = d8 + ao6
    cu6 = l0 + cu5
    cu7 = cu4 + cu6
    cu8 = cu0 + cu7
    cu9 = ct9 + cu8

    # Sums of side lengths: s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cv4, cv9.
    cv0 = bj9 + cu4
    cv1 = max(cu2, cu3)
    cv2 = am2 + cv1
    cv3 = max(cu4, cv2)
    cv4 = s9 + d3
    cv5 = cv3 + cv4
    cv6 = max(cv0, cv5)
    cv7 = cu0 + cv6
    cv8 = max(cu7, cv7)
    cv9 = ct9 + cv8

    # Sums of side lengths: s5+s6+s8+s9, s4+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cw0, cw1, cw4, cw5, cw7, cw8, cw9.
    cw0 = max(cu8, cv9)
    cw1 = s9 + v4
    cw2 = s4 + cw1
    cw3 = cw0 + cw2
    cw4 = max(cu9, cw3)
    cw5 = ct8 + cw4
    cw6 = y0 + ct8
    cw7 = o9 + ct6
    cw8 = h2 + cw7
    cw9 = max(cw6, cw8)

    # Sums of side lengths: s1+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cx5, cx7, cx8, cx9.
    cx0 = cw0 + cw9
    cx1 = max(cw5, cx0)
    cx2 = ct1 + cx1
    cx3 = ao3 + cx1
    cx4 = cw4 + cw9
    cx5 = max(cx3, cx4)
    cx6 = cr9 + cx5
    cx7 = max(cx2, cx6)
    cx8 = c4 + k4
    cx9 = max(bg9, cx8)

    # Sums of side lengths: s1+s3+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cy0, cy2, cy3, cy4, cy5, cy7, cy8, cy9.
    cy0 = max(an0, cx9)
    cy1 = h2 + cy0
    cy2 = an0 + cx9
    cy3 = max(cy1, cy2)
    cy4 = max(cr4, cr9)
    cy5 = s9 + bo5
    cy6 = cy4 + cy5
    cy7 = max(cr5, cy6)
    cy8 = cy3 + cy7
    cy9 = o0 + cy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cz4, cz6, cz8, cz9.
    cz0 = max(w2, at8)
    cz1 = cy8 + cz0
    cz2 = cy0 + cy7
    cz3 = cy3 + cy4
    cz4 = max(cz2, cz3)
    cz5 = o0 + cz4
    cz6 = max(cz1, cz5)
    cz7 = aw3 + cz6
    cz8 = max(cy9, cz7)
    cz9 = cx7 + cz8

    # Sums of side lengths: s2+s3+s4+s8+s9, s2+s3+s4+s7+s8, s1+s4+s6+s8+s9, s2+s3+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: da0, da2, da3, da4, da5, da6, da7, da8, da9.
    da0 = ct1 + cx5
    da1 = cz6 + da0
    da2 = max(cz9, da1)
    da3 = max(r9, ah8)
    da4 = s9 + co2
    da5 = max(da3, da4)
    da6 = d2 + ao2
    da7 = max(ck1, da6)
    da8 = s6 + ad5
    da9 = s8 + ao3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: db2, db3, db4, db9.
    db0 = max(da8, da9)
    db1 = by6 + db0
    db2 = da7 + db1
    db3 = da5 + db2
    db4 = max(x2, af9)
    db5 = db0 + db4
    db6 = max(by6, db5)
    db7 = da7 + db6
    db8 = max(db1, db7)
    db9 = da5 + db8

    # Sums of side lengths: s2+s3+s7+s8+s9, s3+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dc0, dc1, dc3, dc4, dc5, dc6, dc7, dc8, dc9.
    dc0 = max(db2, db9)
    dc1 = s7 + ac4
    dc2 = dc0 + dc1
    dc3 = max(db3, dc2)
    dc4 = max(e8, at7)
    dc5 = max(y0, da3)
    dc6 = b1 + c3
    dc7 = max(v9, dc6)
    dc8 = max(d4, p6)
    dc9 = dc7 + dc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dd0, dd1, dd2, dd3, dd9.
    dd0 = d6 + dc9
    dd1 = dc5 + dd0
    dd2 = dc4 + dd1
    dd3 = max(t5, an0)
    dd4 = max(dc7, dc8)
    dd5 = bb2 + dd4
    dd6 = max(d3, v8)
    dd7 = dc9 + dd6
    dd8 = max(dd5, dd7)
    dd9 = dc5 + dd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: de5, de8, de9.
    de0 = max(dd0, dd9)
    de1 = dc4 + de0
    de2 = max(dd1, de1)
    de3 = dd3 + de2
    de4 = max(dd2, de3)
    de5 = dc3 + de4
    de6 = dc3 + de2
    de7 = dc0 + de4
    de8 = max(de6, de7)
    de9 = v5 + de8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: df0, df4, df6, df7, df8, df9.
    df0 = max(de5, de9)
    df1 = da2 + df0
    df2 = cz8 + da0
    df3 = i9 + da2
    df4 = max(df2, df3)
    df5 = de8 + df4
    df6 = max(df1, df5)
    df7 = max(l0, y1)
    df8 = ah3 + df7
    df9 = max(o9, bg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dg2, dg4, dg8, dg9.
    dg0 = br7 + df9
    dg1 = max(az8, dg0)
    dg2 = am9 + dg1
    dg3 = max(i1, ah8)
    dg4 = max(bg9, dg3)
    dg5 = am8 + df9
    dg6 = max(dg1, dg5)
    dg7 = dg4 + dg6
    dg8 = max(dg2, dg7)
    dg9 = df8 + dg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dh2, dh4, dh6, dh8, dh9.
    dh0 = dg2 + dg4
    dh1 = ae3 + dg8
    dh2 = max(dh0, dh1)
    dh3 = ah0 + df7
    dh4 = max(ah3, dh3)
    dh5 = dh2 + dh4
    dh6 = max(dg9, dh5)
    dh7 = i1 + cy0
    dh8 = max(cy2, dh7)
    dh9 = max(b2, cf2)

    # Sums of side lengths: s1+s3+s7+s9, s0+s2+s4+s5+s6, s0+s2+s4+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: di0, di1, di2, di3, di4, di5, di6, di7, di8, di9.
    di0 = max(e5, i4)
    di1 = s9 + br7
    di2 = di0 + di1
    di3 = max(y2, di2)
    di4 = o0 + di3
    di5 = dh9 + di4
    di6 = dh8 + di5
    di7 = cy0 + di5
    di8 = s0 + bf0
    di9 = s8 + di8

    # Sums of side lengths: s1+s2+s3+s4+s6+s8, s2+s3+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dj1, dj2, dj6, dj8, dj9.
    dj0 = di2 + di9
    dj1 = x6 + at6
    dj2 = max(w2, dj1)
    dj3 = di3 + dj2
    dj4 = max(dj0, dj3)
    dj5 = dh9 + dj4
    dj6 = max(di4, dj5)
    dj7 = dh8 + dj6
    dj8 = max(di7, dj7)
    dj9 = s6 + z3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dk5, dk8, dk9.
    dk0 = dj8 + dj9
    dk1 = max(di6, dk0)
    dk2 = dh6 + dk1
    dk3 = df8 + dh2
    dk4 = dj8 + dk3
    dk5 = max(dk2, dk4)
    dk6 = am8 + dk5
    dk7 = dk1 + dk3
    dk8 = max(dk6, dk7)
    dk9 = max(l0, an0)

    # Sums of side lengths: s2+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dl3, dl4, dl7, dl9.
    dl0 = max(ct8, cw7)
    dl1 = dk9 + dl0
    dl2 = max(cw8, dl1)
    dl3 = s6 + aa6
    dl4 = max(z9, dl3)
    dl5 = dl2 + dl4
    dl6 = dl0 + dl4
    dl7 = max(dl2, dl6)
    dl8 = aw3 + dl7
    dl9 = max(dl5, dl8)

    # Sums of side lengths: s3+s5+s6+s8, s0+s3+s5+s6+s8+s9, s0+s1+s3+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dm1, dm2, dm3, dm4, dm5, dm6, dm7, dm9.
    dm0 = ao5 + dj6
    dm1 = max(di5, dm0)
    dm2 = max(ak9, cy5)
    dm3 = max(d9, at6)
    dm4 = e9 + dm3
    dm5 = s3 + v4
    dm6 = e3 + dm5
    dm7 = s3 + ar4
    dm8 = max(ah9, dm7)
    dm9 = max(dm6, dm8)

    # Sums of side lengths: s0+s2+s3+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dn3, dn4, dn5, dn8, dn9.
    dn0 = dm3 + dm9
    dn1 = max(f0, dn0)
    dn2 = max(dm4, dn1)
    dn3 = v1 + dn2
    dn4 = dm2 + dn3
    dn5 = i9 + m3
    dn6 = max(ba4, dn5)
    dn7 = max(v6, dn6)
    dn8 = dn1 + dn7
    dn9 = max(ak8, bo5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: do1, do3, do4, do5, do6, do7, do8, do9.
    do0 = dn8 + dn9
    do1 = max(dn3, do0)
    do2 = j9 + do1
    do3 = max(dn4, do2)
    do4 = dm1 + do3
    do5 = dl9 + do4
    do6 = dk8 + do5
    do7 = max(r8, br7)
    do8 = dk5 + do5
    do9 = dj6 + do3

    # Sums of side lengths: s1+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dp4, dp6, dp8, dp9.
    dp0 = dm1 + do1
    dp1 = max(do9, dp0)
    dp2 = dl9 + dp1
    dp3 = dl7 + do4
    dp4 = max(dp2, dp3)
    dp5 = dk8 + dp4
    dp6 = max(do8, dp5)
    dp7 = do7 + dp6
    dp8 = max(do6, dp7)
    dp9 = l1 + bj9

    # Sums of side lengths: s0+s1+s2+s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dq0, dq2, dq3, dq5, dq6, dq7, dq8, dq9.
    dq0 = max(aw9, bo5)
    dq1 = max(dp9, dq0)
    dq2 = ag0 + al4
    dq3 = max(m4, dq2)
    dq4 = v4 + dq3
    dq5 = bk0 + dq4
    dq6 = dq1 + dq5
    dq7 = dp8 + dq6
    dq8 = df6 + dq7
    dq9 = df0 + df4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dr1, dr9.
    dr0 = ap9 + df6
    dr1 = max(dq9, dr0)
    dr2 = dp6 + dq6
    dr3 = max(y3, dq3)
    dr4 = dq0 + dr3
    dr5 = max(dq5, dr4)
    dr6 = dp8 + dr5
    dr7 = max(dr2, dr6)
    dr8 = dr1 + dr7
    dr9 = max(dq8, dr8)

    # Sums of side lengths: s2+s4+s5+s9, s2+s4+s5+s7, s1+s3+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dt3, dt4, dt5, dt6, dt7, dt8, dt9.
    dt0 = af9 + dr9
    dt1 = s6 + dt0
    dt2 = dq7 + dr1
    dt3 = max(dt1, dt2)
    dt4 = s9 + al2
    dt5 = max(br8, dt4)
    dt6 = a0 + e6
    dt7 = c1 + f9
    dt8 = max(dt6, dt7)
    dt9 = dt5 + dt8

    # Sums of side lengths: s0+s7+s9, s0+s1+s3+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: du0, du4, du5, du8, du9.
    du0 = o0 + dt9
    du1 = max(at6, cy5)
    du2 = max(dt5, dt8)
    du3 = az8 + du2
    du4 = s7 + e3
    du5 = k9 + du4
    du6 = max(bn8, du5)
    du7 = dt9 + du6
    du8 = max(du3, du7)
    du9 = du1 + du8

    # Sums of side lengths: s0+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dv1, dv2, dv4, dv5, dv7, dv9.
    dv0 = s7 + du9
    dv1 = max(du0, dv0)
    dv2 = s5 + a9
    dv3 = max(a2, dv2)
    dv4 = c3 + dv3
    dv5 = max(ah9, dv4)
    dv6 = bv0 + dv5
    dv7 = max(bo3, dv6)
    dv8 = max(am8, co7)
    dv9 = bp6 + dv8

    # Sums of side lengths: s0+s2+s4+s6+s7+s8, s0+s2+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dw0, dw1, dw3, dw4, dw5, dw6, dw7, dw8, dw9.
    dw0 = max(bq2, dv9)
    dw1 = r8 + x6
    dw2 = max(bo1, dw1)
    dw3 = bv7 + dw2
    dw4 = ce2 + dw3
    dw5 = max(e4, ae2)
    dw6 = dw4 + dw5
    dw7 = s2 + e3
    dw8 = dw6 + dw7
    dw9 = bo1 + ce2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dx4, dx6, dx7, dx8, dx9.
    dx0 = max(dw3, dw9)
    dx1 = dw5 + dx0
    dx2 = max(dw4, dx1)
    dx3 = dw7 + dx2
    dx4 = max(dw6, dx3)
    dx5 = aw3 + dx4
    dx6 = max(dw8, dx5)
    dx7 = dw0 + dx6
    dx8 = dv7 + dx7
    dx9 = dv5 + dx7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dy2, dy6, dy9.
    dy0 = bp6 + dx6
    dy1 = dw0 + dx4
    dy2 = max(dy0, dy1)
    dy3 = dv7 + dy2
    dy4 = max(dx9, dy3)
    dy5 = z4 + dy4
    dy6 = max(dx8, dy5)
    dy7 = ak3 + dy6
    dy8 = al1 + dy4
    dy9 = max(dy7, dy8)

    # Sums of side lengths: s1+s3+s4+s5+s7+s8, s1+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dz2, dz3, dz5, dz9.
    dz0 = r8 + dy9
    dz1 = al1 + dy6
    dz2 = max(dz0, dz1)
    dz3 = s1 + w3
    dz4 = max(u9, dz3)
    dz5 = ba7 + dz4
    dz6 = s3 + bj9
    dz7 = max(e8, dz6)
    dz8 = dz4 + dz7
    dz9 = max(bo3, dz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ea4, ea7, ea9.
    ea0 = max(dz5, dz9)
    ea1 = s2 + dv5
    ea2 = max(bo0, ea1)
    ea3 = aw3 + ea2
    ea4 = max(o0, ea3)
    ea5 = ea0 + ea4
    ea6 = max(u7, ba7)
    ea7 = dz9 + ea6
    ea8 = ea2 + ea7
    ea9 = max(ea5, ea8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eb5, eb8, eb9.
    eb0 = dz2 + ea9
    eb1 = ea4 + ea7
    eb2 = br8 + ea9
    eb3 = max(eb1, eb2)
    eb4 = dy9 + eb3
    eb5 = max(eb0, eb4)
    eb6 = bg9 + eb5
    eb7 = dz2 + eb3
    eb8 = max(eb6, eb7)
    eb9 = dv1 + eb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ec1, ec5, ec9.
    ec0 = dt3 + eb9
    ec1 = cr0 + ec0
    ec2 = bw2 + cq9
    ec3 = bw5 + cq7
    ec4 = max(ec2, ec3)
    ec5 = ec0 + ec4
    ec6 = du8 + eb8
    ec7 = dv1 + eb5
    ec8 = max(ec6, ec7)
    ec9 = dt3 + ec8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ed4, ed6, ed7, ed8, ed9.
    ed0 = dr9 + eb9
    ed1 = max(ec9, ed0)
    ed2 = cr0 + ed1
    ed3 = max(ec5, ed2)
    ed4 = bf0 + ed3
    ed5 = max(ec1, ed4)
    ed6 = bf0 + ed5
    ed7 = be9 + ed6
    ed8 = be5 + be7
    ed9 = p6 + be9

    # Sums of side lengths: s2+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ee2, ee5, ee6, ee7, ee9.
    ee0 = max(ed8, ed9)
    ee1 = ed4 + ee0
    ee2 = max(ed7, ee1)
    ee3 = a2 + ee2
    ee4 = ed6 + ee0
    ee5 = max(ee3, ee4)
    ee6 = s7 + l2
    ee7 = max(e4, l0)
    ee8 = e8 + dp4
    ee9 = max(do5, ee8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ef0, ef1, ef3, ef4, ef7, ef8, ef9.
    ef0 = ee7 + ee9
    ef1 = max(af0, ao5)
    ef2 = ee9 + ef1
    ef3 = max(ag5, ef1)
    ef4 = dp4 + ee7
    ef5 = ef3 + ef4
    ef6 = max(ef2, ef5)
    ef7 = max(ef0, ef6)
    ef8 = max(z3, bn7)
    ef9 = o0 + ef8

    # Sums of side lengths: s0+s2+s3+s6+s7, s1+s2+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eg0, eg1, eg2, eg3, eg7, eg9.
    eg0 = m3 + r8
    eg1 = l1 + bb0
    eg2 = max(bh1, eg1)
    eg3 = max(bg7, eg2)
    eg4 = max(eg0, eg3)
    eg5 = max(di9, eg4)
    eg6 = ef8 + eg5
    eg7 = max(v1, eg6)
    eg8 = z9 + eg7
    eg9 = max(ef9, eg8)

    # Sums of side lengths: s0+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eh0, eh1, eh2, eh4, eh5, eh6, eh7, eh9.
    eh0 = d2 + ak8
    eh1 = max(d9, bk2)
    eh2 = max(eh0, eh1)
    eh3 = max(e7, bn7)
    eh4 = max(bo5, ee6)
    eh5 = eh3 + eh4
    eh6 = o0 + eh5
    eh7 = eh2 + eh6
    eh8 = max(eh3, eh4)
    eh9 = v1 + eh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ei0, ei1, ei2, ei3, ei8, ei9.
    ei0 = max(bh1, di9)
    ei1 = max(ax5, bh1)
    ei2 = max(ba4, ei1)
    ei3 = max(eg0, ei2)
    ei4 = max(ei0, ei3)
    ei5 = eh5 + ei4
    ei6 = max(eh9, ei5)
    ei7 = eh2 + ei6
    ei8 = max(eh6, ei7)
    ei9 = j9 + ei8

    # Sums of side lengths: s2+s3+s4+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ej4, ej6, ej7, ej8, ej9.
    ej0 = max(eh7, ei9)
    ej1 = eg9 + ej0
    ej2 = eg9 + ei8
    ej3 = eg7 + ej0
    ej4 = max(ej2, ej3)
    ej5 = ag0 + ej4
    ej6 = max(ej1, ej5)
    ej7 = max(cn2, ee6)
    ej8 = b9 + ej7
    ej9 = u8 + da4

    # Sums of side lengths: s0+s1+s3+s4+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ek2, ek7, ek9.
    ek0 = max(ej8, ej9)
    ek1 = o0 + ek0
    ek2 = k5 + m1
    ek3 = max(bf3, cr1)
    ek4 = max(ek2, ek3)
    ek5 = ek0 + ek4
    ek6 = o0 + ej7
    ek7 = max(ek5, ek6)
    ek8 = eh1 + ek7
    ek9 = max(ek1, ek8)

    # Sums of side lengths: s2+s4+s5+s8, s0+s1+s2+s3+s4+s5+s7+s8+s9, s0+s2+s4+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: el1, el2, el3, el4, el5, el7, el9.
    el0 = max(ag5, dt7)
    el1 = max(ao5, el0)
    el2 = s8 + al2
    el3 = du5 + el2
    el4 = s0 + dt6
    el5 = max(dz3, el4)
    el6 = e8 + el5
    el7 = max(el3, el6)
    el8 = bu2 + ej7
    el9 = max(ej9, el8)

    # Sums of side lengths: s0+s1+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: em0, em1, em2, em3, em4, em5, em6, em7, em9.
    em0 = el7 + el9
    em1 = el1 + em0
    em2 = ek9 + em1
    em3 = max(an0, cg9)
    em4 = o0 + em3
    em5 = a5 + bj9
    em6 = max(bh1, di8)
    em7 = max(em5, em6)
    em8 = max(bn9, em7)
    em9 = em3 + em8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: en0, en2, en3, en4, en5, en6, en7, en8, en9.
    en0 = max(o0, em9)
    en1 = l0 + en0
    en2 = max(em4, en1)
    en3 = em2 + en2
    en4 = ej6 + en3
    en5 = ef7 + en4
    en6 = ej4 + en3
    en7 = em2 + en0
    en8 = ek7 + em1
    en9 = ej7 + el7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eo3, eo7, eo9.
    eo0 = el5 + el9
    eo1 = max(en9, eo0)
    eo2 = el1 + eo1
    eo3 = max(em0, eo2)
    eo4 = ek9 + eo3
    eo5 = max(en8, eo4)
    eo6 = en2 + eo5
    eo7 = max(en7, eo6)
    eo8 = ej6 + eo7
    eo9 = max(en6, eo8)

    # Sums of side lengths: s1+s4+s5+s9, s2+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ep1, ep3, ep5, ep6, ep7, ep8, ep9.
    ep0 = ef0 + ef3
    ep1 = k4 + v8
    ep2 = ef7 + ep1
    ep3 = max(ep0, ep2)
    ep4 = eo9 + ep3
    ep5 = max(en5, ep4)
    ep6 = e6 + ao6
    ep7 = max(bo5, ep6)
    ep8 = v0 + ep7
    ep9 = max(b1, v4)

    # Sums of side lengths: s0+s3+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eq0, eq2, eq3, eq6, eq7, eq9.
    eq0 = v1 + ep9
    eq1 = max(ep8, eq0)
    eq2 = r2 + ak8
    eq3 = max(f6, eq2)
    eq4 = max(ba4, eq3)
    eq5 = max(ei0, eq4)
    eq6 = max(b1, u8)
    eq7 = ep7 + eq6
    eq8 = eq5 + eq7
    eq9 = max(eq1, eq8)

    # Sums of side lengths: s0+s1+s3+s4+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: er0, er2, er4, er5, er7, er9.
    er0 = at6 + eh0
    er1 = eq9 + er0
    er2 = max(z9, at6)
    er3 = j9 + eq9
    er4 = o0 + eq7
    er5 = max(er3, er4)
    er6 = er2 + er5
    er7 = max(er1, er6)
    er8 = bu5 + dp4
    er9 = max(do5, er8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: et1, et7, et9.
    et0 = ee7 + er9
    et1 = er7 + et0
    et2 = er2 + et0
    et3 = eq9 + et2
    et4 = max(ef4, er9)
    et5 = er7 + et4
    et6 = max(et3, et5)
    et7 = max(ao5, bk2)
    et8 = et6 + et7
    et9 = max(et1, et8)

    # Sums of side lengths: s0+s1+s3+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eu0, eu1, eu3, eu8, eu9.
    eu0 = ct4 + er4
    eu1 = s8 + dm7
    eu2 = eq7 + eu1
    eu3 = max(eq9, eu2)
    eu4 = ct4 + eu3
    eu5 = ct4 + eg2
    eu6 = max(v1, eu5)
    eu7 = eq7 + eu6
    eu8 = max(eu4, eu7)
    eu9 = z9 + eu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ev3, ev8, ev9.
    ev0 = max(eu0, eu9)
    ev1 = max(y1, ao3)
    ev2 = er5 + ev1
    ev3 = ev0 + ev2
    ev4 = ao3 + eq9
    ev5 = max(er5, ev4)
    ev6 = ev0 + ev5
    ev7 = eu8 + ev2
    ev8 = max(ev6, ev7)
    ev9 = b9 + ev8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ew0, ew1, ew2, ew5, ew7, ew8, ew9.
    ew0 = max(ev3, ev9)
    ew1 = max(e4, ao5)
    ew2 = max(cu5, cy5)
    ew3 = o0 + ew2
    ew4 = ei2 + ew2
    ew5 = max(o0, ew4)
    ew6 = j9 + ew5
    ew7 = max(ew3, ew6)
    ew8 = bp1 + ew5
    ew9 = max(ew7, ew8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ex2, ex7, ex8, ex9.
    ex0 = ew1 + ew9
    ex1 = ef1 + ew5
    ex2 = max(ew7, ex1)
    ex3 = max(ew8, ex2)
    ex4 = max(ag0, an0)
    ex5 = max(z9, ex4)
    ex6 = ex3 + ex5
    ex7 = max(ex0, ex6)
    ex8 = ad5 + ex7
    ex9 = ex0 + ex5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ey0, ey1, ey2, ey8, ey9.
    ey0 = max(ex8, ex9)
    ey1 = ew0 + ey0
    ey2 = et9 + ey1
    ey3 = ew0 + ex7
    ey4 = ev8 + ey0
    ey5 = max(ey3, ey4)
    ey6 = d9 + et9
    ey7 = et1 + et7
    ey8 = max(ey6, ey7)
    ey9 = ey5 + ey8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ez7, ez8, ez9.
    ez0 = max(ey2, ey9)
    ez1 = ep6 + ez0
    ez2 = ey1 + ey8
    ez3 = max(ez1, ez2)
    ez4 = ep5 + ez3
    ez5 = en4 + ep3
    ez6 = ez0 + ez5
    ez7 = max(ez4, ez6)
    ez8 = ee6 + ez7
    ez9 = ez3 + ez5

    # Sums of side lengths: s1+s2+s3+s4+s6+s9, s2+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fa0, fa1, fa5, fa7, fa9.
    fa0 = max(ez8, ez9)
    fa1 = v8 + ae3
    fa2 = an4 + fa1
    fa3 = max(v6, w0)
    fa4 = max(eq3, fa3)
    fa5 = an1 + fa4
    fa6 = ab3 + fa5
    fa7 = max(fa2, fa6)
    fa8 = e6 + k4
    fa9 = max(ao7, fa8)

    # Sums of side lengths: s2+s4+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fb0, fb1, fb3, fb5, fb7, fb9.
    fb0 = d8 + g8
    fb1 = max(dm5, fb0)
    fb2 = max(z7, bl8)
    fb3 = fb1 + fb2
    fb4 = fa9 + fb3
    fb5 = max(fb1, fb2)
    fb6 = fa9 + fa9
    fb7 = max(ej9, fb6)
    fb8 = fb5 + fb7
    fb9 = max(fb4, fb8)

    # Sums of side lengths: s2+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fc2, fc5, fc6, fc7, fc8, fc9.
    fc0 = y1 + fb9
    fc1 = fb3 + fb7
    fc2 = max(fc0, fc1)
    fc3 = a6 + fc2
    fc4 = y1 + fc1
    fc5 = max(fc3, fc4)
    fc6 = d8 + v3
    fc7 = max(r2, fc6)
    fc8 = max(y6, ek2)
    fc9 = s1 + fc8

    # Sums of side lengths: s1+s2+s3+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fd0, fd1, fd3, fd4, fd5, fd6, fd7, fd8, fd9.
    fd0 = max(bh1, fc9)
    fd1 = f0 + fd0
    fd2 = fc7 + fd1
    fd3 = fc5 + fd2
    fd4 = max(ab2, cu1)
    fd5 = fd3 + fd4
    fd6 = fc2 + fd2
    fd7 = bx4 + fc8
    fd8 = max(bc6, br0)
    fd9 = v3 + am2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fe9.
    fe0 = max(eg0, fd9)
    fe1 = max(fd8, fe0)
    fe2 = fd0 + fe1
    fe3 = max(fd7, fe2)
    fe4 = fc7 + fe3
    fe5 = max(fd1, fe4)
    fe6 = fc5 + fe5
    fe7 = max(fd6, fe6)
    fe8 = fd4 + fe7
    fe9 = max(fd3, fe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ff3, ff7, ff9.
    ff0 = z9 + fe9
    ff1 = max(fd5, ff0)
    ff2 = do3 + ff1
    ff3 = fa7 + ff2
    ff4 = do1 + ff1
    ff5 = do3 + fe9
    ff6 = max(ff4, ff5)
    ff7 = fa7 + ff6
    ff8 = max(o0, fa5)
    ff9 = ff2 + ff8

    # Sums of side lengths: s0+s1+s3+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fg0, fg2, fg3, fg5, fg6, fg9.
    fg0 = max(ff7, ff9)
    fg1 = c2 + fg0
    fg2 = max(ff3, fg1)
    fg3 = ak8 + br7
    fg4 = ep9 + fg3
    fg5 = ct5 + fg4
    fg6 = s6 + el5
    fg7 = max(fg3, fg6)
    fg8 = ep9 + fg7
    fg9 = max(v0, fg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fh4, fh5, fh6, fh7, fh9.
    fh0 = ct4 + fg9
    fh1 = max(eq0, fh0)
    fh2 = max(fg5, fh1)
    fh3 = ao6 + fh2
    fh4 = max(bh0, bu2)
    fh5 = fh3 + fh4
    fh6 = max(cu5, dc6)
    fh7 = max(a6, fh6)
    fh8 = s0 + fh1
    fh9 = max(fh3, fh8)

    # Sums of side lengths: s1+s3+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fi1, fi2, fi3, fi4, fi5, fi6, fi7, fi8, fi9.
    fi0 = fh7 + fh9
    fi1 = max(fh5, fi0)
    fi2 = fg2 + fi1
    fi3 = max(a2, co2)
    fi4 = max(dt6, fi3)
    fi5 = max(an0, ax4)
    fi6 = max(m5, fi5)
    fi7 = o0 + fi6
    fi8 = a1 + bp1
    fi9 = fi6 + fi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fj1, fj4, fj5, fj7, fj8, fj9.
    fj0 = max(y4, bh0)
    fj1 = cn2 + fj0
    fj2 = max(w2, fj1)
    fj3 = fi6 + fj2
    fj4 = max(o0, fj3)
    fj5 = max(fi9, fj4)
    fj6 = bh0 + fj5
    fj7 = max(fi7, fj6)
    fj8 = fi4 + fj7
    fj9 = w1 + fi4

    # Sums of side lengths: s2+s4+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fk0, fk2, fk5, fk6, fk7, fk8, fk9.
    fk0 = max(ej9, fj9)
    fk1 = fj5 + fk0
    fk2 = max(fj8, fk1)
    fk3 = bu2 + fk2
    fk4 = fj7 + fk0
    fk5 = max(fk3, fk4)
    fk6 = s6 + cu1
    fk7 = max(l0, fk6)
    fk8 = fk5 + fk7
    fk9 = max(ar5, ek2)

    # Sums of side lengths: s2+s5+s6+s9, s3+s4+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fl1, fl2, fl4, fl6, fl7, fl8, fl9.
    fl0 = m2 + fk9
    fl1 = max(bo3, fl0)
    fl2 = d8 + l1
    fl3 = f9 + g8
    fl4 = max(fl2, fl3)
    fl5 = fl4 + fl4
    fl6 = max(ej9, fl5)
    fl7 = fl1 + fl6
    fl8 = f0 + fl7
    fl9 = fh6 + fl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fm2, fm9.
    fm0 = fl1 + fl4
    fm1 = fk9 + fl6
    fm2 = max(fm0, fm1)
    fm3 = f0 + fm2
    fm4 = max(dn5, fd8)
    fm5 = max(k1, fm4)
    fm6 = fl7 + fm5
    fm7 = max(fm3, fm6)
    fm8 = fh6 + fm7
    fm9 = max(fl8, fm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fn1, fn2, fn3, fn5, fn9.
    fn0 = bk2 + fm9
    fn1 = max(fl9, fn0)
    fn2 = ef1 + ew7
    fn3 = fn1 + fn2
    fn4 = fk8 + fn3
    fn5 = fi2 + fn4
    fn6 = fg2 + fh9
    fn7 = fg0 + fi1
    fn8 = max(fn6, fn7)
    fn9 = fn4 + fn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fo9.
    fo0 = ex2 + fn1
    fo1 = fm9 + fn2
    fo2 = max(fo0, fo1)
    fo3 = fk8 + fo2
    fo4 = fk2 + fk7
    fo5 = max(fk5, fo4)
    fo6 = fn3 + fo5
    fo7 = max(fo3, fo6)
    fo8 = fi2 + fo7
    fo9 = max(fn9, fo8)

    # Sums of side lengths: s0+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fp5, fp7, fp8, fp9.
    fp0 = c8 + fo9
    fp1 = max(fn5, fp0)
    fp2 = fa0 + fp1
    fp3 = fa0 + fo9
    fp4 = ez7 + fp1
    fp5 = max(fp3, fp4)
    fp6 = at6 + fp5
    fp7 = max(fp2, fp6)
    fp8 = max(ab1, aw9)
    fp9 = s5 + ax4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fq4, fq9.
    fq0 = max(br7, fp9)
    fq1 = ez7 + fq0
    fq2 = max(fa0, fq1)
    fq3 = fp8 + fq2
    fq4 = fp7 + fq3
    fq5 = ab1 + ez7
    fq6 = max(fq2, fq5)
    fq7 = fp7 + fq6
    fq8 = fp5 + fq3
    fq9 = max(fq7, fq8)

    # Sums of side lengths: s0+s1+s3+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fr1, fr2, fr3, fr4, fr6, fr8, fr9.
    fr0 = bn7 + fq9
    fr1 = max(fq4, fr0)
    fr2 = max(a6, e8)
    fr3 = cg9 + fr2
    fr4 = f1 + fr3
    fr5 = r2 + ar4
    fr6 = max(bk2, bn7)
    fr7 = fr2 + fr6
    fr8 = max(fr5, fr7)
    fr9 = l0 + fr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ft6, ft9.
    ft0 = max(fr4, fr9)
    ft1 = max(a5, ee6)
    ft2 = max(z3, ft1)
    ft3 = ag0 + ft2
    ft4 = ac4 + ft1
    ft5 = max(ft3, ft4)
    ft6 = ft0 + ft5
    ft7 = ft0 + ft2
    ft8 = fr8 + ft5
    ft9 = max(ft7, ft8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fu0, fu3, fu5, fu6, fu7, fu8, fu9.
    fu0 = max(c2, z9)
    fu1 = ft9 + fu0
    fu2 = max(ft6, fu1)
    fu3 = bo5 + fu2
    fu4 = max(at7, bt4)
    fu5 = max(i2, fu4)
    fu6 = o0 + fu5
    fu7 = fi5 + fu6
    fu8 = ef1 + fu7
    fu9 = i4 + bl1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fv1, fv2, fv9.
    fv0 = cg2 + fu9
    fv1 = max(v6, bb2)
    fv2 = max(eg0, fv1)
    fv3 = max(y6, fv2)
    fv4 = fu5 + fv3
    fv5 = max(fv0, fv4)
    fv6 = fi5 + fv5
    fv7 = max(fu6, fv6)
    fv8 = ef1 + fv7
    fv9 = max(fu7, fv8)

    # Sums of side lengths: s0+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fw1, fw2, fw3, fw4, fw5, fw6, fw7, fw8, fw9.
    fw0 = z4 + fv9
    fw1 = max(fu8, fw0)
    fw2 = max(af0, dl4)
    fw3 = max(e4, dl3)
    fw4 = e5 + ak8
    fw5 = max(x2, fw4)
    fw6 = max(bo5, dv2)
    fw7 = by5 + fw6
    fw8 = bk2 + fw7
    fw9 = fw5 + fw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fx3, fx7, fx9.
    fx0 = fw3 + fw9
    fx1 = max(bn9, ei3)
    fx2 = fw6 + fx1
    fx3 = max(v1, fx2)
    fx4 = fw5 + fx3
    fx5 = max(fw8, fx4)
    fx6 = fw3 + fx5
    fx7 = max(fw9, fx6)
    fx8 = j9 + fx7
    fx9 = max(fx0, fx8)

    # Sums of side lengths: s0+s2+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fy6, fy8, fy9.
    fy0 = fw2 + fx9
    fy1 = fw1 + fy0
    fy2 = fv9 + fy0
    fy3 = dl4 + fx7
    fy4 = max(fx9, fy3)
    fy5 = fw1 + fy4
    fy6 = max(fy2, fy5)
    fy7 = bp1 + fy6
    fy8 = max(fy1, fy7)
    fy9 = d8 + am8

    # Sums of side lengths: s2+s3+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fz0, fz2, fz6, fz8, fz9.
    fz0 = max(s0, e6)
    fz1 = at6 + fz0
    fz2 = max(fy9, fz1)
    fz3 = eq6 + fz2
    fz4 = af9 + eq6
    fz5 = l1 + x2
    fz6 = max(fz4, fz5)
    fz7 = fz0 + fz6
    fz8 = max(fz3, fz7)
    fz9 = max(ep6, fi5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ga3, ga4, ga8, ga9.
    ga0 = max(ao5, fz9)
    ga1 = bl2 + ga0
    ga2 = max(n9, ga1)
    ga3 = el9 + ga2
    ga4 = fz8 + ga3
    ga5 = ej7 + ga2
    ga6 = bl2 + el9
    ga7 = max(ga5, ga6)
    ga8 = fz2 + fz6
    ga9 = ga7 + ga8

    # Sums of side lengths: s0+s2+s3+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gb1, gb2, gb3, gb4, gb8, gb9.
    gb0 = s8 + ga9
    gb1 = max(ga4, gb0)
    gb2 = az8 + fw6
    gb3 = a3 + ap9
    gb4 = max(bn9, gb3)
    gb5 = max(eg2, gb4)
    gb6 = max(bg6, gb5)
    gb7 = fw6 + gb6
    gb8 = max(v1, gb7)
    gb9 = ee6 + gb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gc0, gc3, gc7, gc9.
    gc0 = max(gb2, gb9)
    gc1 = max(a6, bf8)
    gc2 = az8 + gc1
    gc3 = max(br7, dv2)
    gc4 = max(em6, gb4)
    gc5 = max(bg7, gc4)
    gc6 = gc1 + gc5
    gc7 = max(v1, gc6)
    gc8 = gc3 + gc7
    gc9 = max(gc2, gc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gd0, gd5, gd7, gd8, gd9.
    gd0 = gc0 + gc9
    gd1 = gb1 + gd0
    gd2 = gc0 + gc7
    gd3 = gb8 + gc9
    gd4 = max(gd2, gd3)
    gd5 = ga3 + ga8
    gd6 = gd4 + gd5
    gd7 = max(gd1, gd6)
    gd8 = max(l0, dv2)
    gd9 = o0 + gd8

    # Sums of side lengths: s0+s2+s3+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ge0, ge6, ge7, ge8, ge9.
    ge0 = max(bh1, em5)
    ge1 = max(bf2, ge0)
    ge2 = max(gb4, ge1)
    ge3 = gd8 + ge2
    ge4 = max(v1, ge3)
    ge5 = fz9 + ge4
    ge6 = max(gd9, ge5)
    ge7 = fz9 + gd8
    ge8 = f9 + al4
    ge9 = max(f1, bf0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gf1, gf3, gf6, gf8, gf9.
    gf0 = m1 + ge9
    gf1 = max(ge8, gf0)
    gf2 = ge7 + gf1
    gf3 = max(ge6, gf2)
    gf4 = a6 + gf3
    gf5 = gd7 + gf4
    gf6 = gd0 + gd5
    gf7 = ge6 + gf6
    gf8 = max(gf5, gf7)
    gf9 = max(g9, co2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gg0, gg6, gg9.
    gg0 = max(ap9, gf9)
    gg1 = max(cg2, fd4)
    gg2 = fi7 + gg1
    gg3 = fj4 + gg1
    gg4 = max(fi7, gg3)
    gg5 = fb1 + gg4
    gg6 = max(gg2, gg5)
    gg7 = bh0 + gg6
    gg8 = fb1 + gg2
    gg9 = max(gg7, gg8)

    # Sums of side lengths: s2+s3+s4+s5+s6+s8+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gh3, gh4, gh6, gh9.
    gh0 = gg0 + gg9
    gh1 = w1 + gg0
    gh2 = q3 + x6
    gh3 = max(gh1, gh2)
    gh4 = max(ej9, gh3)
    gh5 = gg6 + gh4
    gh6 = max(gh0, gh5)
    gh7 = bu2 + gh6
    gh8 = gg9 + gh4
    gh9 = max(gh7, gh8)

    # Sums of side lengths: s2+s5+s7+s8+s9, s0+s1+s2+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gi0, gi3, gi5, gi7, gi8, gi9.
    gi0 = s7 + fc6
    gi1 = ey0 + gi0
    gi2 = ex7 + gi0
    gi3 = max(ey0, gi2)
    gi4 = fi5 + gi3
    gi5 = max(gi1, gi4)
    gi6 = b9 + i1
    gi7 = max(fj1, gi6)
    gi8 = max(bh1, gi7)
    gi9 = o0 + gi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gj0, gj1, gj2, gj4, gj9.
    gj0 = gi5 + gi9
    gj1 = max(em3, gi0)
    gj2 = gi3 + gi9
    gj3 = bh1 + gi7
    gj4 = max(w5, bb2)
    gj5 = max(bo0, gj4)
    gj6 = max(gb3, gj5)
    gj7 = max(eg1, gj6)
    gj8 = gi8 + gj7
    gj9 = max(gj3, gj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gk7, gk9.
    gk0 = gi5 + gj9
    gk1 = max(gj2, gk0)
    gk2 = gj1 + gk1
    gk3 = max(gj0, gk2)
    gk4 = gh9 + gk3
    gk5 = gj0 + gj1
    gk6 = bl8 + gk3
    gk7 = max(gk5, gk6)
    gk8 = gh6 + gk7
    gk9 = max(gk4, gk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gl2, gl3, gl4, gl6, gl8, gl9.
    gl0 = c2 + gk9
    gl1 = gh9 + gk7
    gl2 = max(gl0, gl1)
    gl3 = max(at8, gb3)
    gl4 = max(w2, bh1)
    gl5 = max(eq2, gl4)
    gl6 = max(gl3, gl5)
    gl7 = b9 + gl6
    gl8 = max(o0, gl7)
    gl9 = d9 + gf1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gm7, gm9.
    gm0 = max(o0, gl9)
    gm1 = gl8 + gm0
    gm2 = dk9 + gm1
    gm3 = gf1 + gl8
    gm4 = gl6 + gm0
    gm5 = max(gm3, gm4)
    gm6 = dk9 + gm5
    gm7 = max(gm1, gm6)
    gm8 = ep6 + gm7
    gm9 = max(gm2, gm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gn6, gn7, gn8, gn9.
    gn0 = max(at6, aw3)
    gn1 = o0 + gn0
    gn2 = em7 + gn0
    gn3 = max(v1, gn2)
    gn4 = l0 + gn3
    gn5 = max(gn1, gn4)
    gn6 = em1 + gn5
    gn7 = gm9 + gn6
    gn8 = eo3 + gn5
    gn9 = em1 + gn3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: go3, go5, go7, go8, go9.
    go0 = max(gn8, gn9)
    go1 = gm9 + go0
    go2 = gm7 + gn6
    go3 = max(go1, go2)
    go4 = ee6 + go3
    go5 = max(gn7, go4)
    go6 = y5 + fe9
    go7 = max(fd5, go6)
    go8 = max(er0, gh4)
    go9 = fh6 + fj7

    # Sums of side lengths: s0+s2+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gp0, gp1, gp7, gp8, gp9.
    gp0 = go8 + go9
    gp1 = go7 + gp0
    gp2 = max(ap9, fi3)
    gp3 = go9 + gp2
    gp4 = fh6 + fj5
    gp5 = max(fj7, gp4)
    gp6 = go8 + gp5
    gp7 = max(gp3, gp6)
    gp8 = s2 + a9
    gp9 = go7 + gp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gq3, gq6, gq7, gq8, gq9.
    gq0 = y5 + fd5
    gq1 = max(gp9, gq0)
    gq2 = gp7 + gq1
    gq3 = max(gp1, gq2)
    gq4 = bu2 + gq3
    gq5 = gp0 + gq1
    gq6 = max(gq4, gq5)
    gq7 = o0 + ey0
    gq8 = o0 + ex7
    gq9 = max(dj2, eg2)

    # Sums of side lengths: s1+s2+s3+s4+s6, s0+s1+s3+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gr2, gr4, gr5, gr7, gr9.
    gr0 = max(gb3, gq9)
    gr1 = ey0 + gr0
    gr2 = max(gq8, gr1)
    gr3 = cg5 + gr2
    gr4 = max(gq7, gr3)
    gr5 = c1 + cn2
    gr6 = max(ei1, gr5)
    gr7 = max(fg3, gr6)
    gr8 = aw3 + br7
    gr9 = max(gr7, gr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gt3, gt9.
    gt0 = am9 + gr9
    gt1 = max(o0, gt0)
    gt2 = gr4 + gt1
    gt3 = gq6 + gt2
    gt4 = gr2 + gt1
    gt5 = gr4 + gr9
    gt6 = max(gt4, gt5)
    gt7 = gq6 + gt6
    gt8 = gq3 + gt2
    gt9 = max(gt7, gt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gu5, gu7, gu8, gu9.
    gu0 = c8 + gt9
    gu1 = max(gt3, gu0)
    gu2 = go5 + gu1
    gu3 = go5 + gt9
    gu4 = go3 + gu1
    gu5 = max(gu3, gu4)
    gu6 = bk2 + gu5
    gu7 = max(gu2, gu6)
    gu8 = gl2 + gu7
    gu9 = gf8 + gu8

    # Sums of side lengths: s0+s3+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gv3, gv7, gv9.
    gv0 = gk9 + gu7
    gv1 = gl2 + gu5
    gv2 = max(gv0, gv1)
    gv3 = a5 + c3
    gv4 = gf6 + gv3
    gv5 = gf3 + gv4
    gv6 = ee6 + gf8
    gv7 = max(gv5, gv6)
    gv8 = gv2 + gv7
    gv9 = max(gu9, gv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gw4, gw5, gw7, gw8, gw9.
    gw0 = w1 + gh4
    gw1 = cw1 + gh3
    gw2 = max(gw0, gw1)
    gw3 = fl7 + gw2
    gw4 = cu6 + gw3
    gw5 = fi5 + gw4
    gw6 = max(c5, cj3)
    gw7 = gw3 + gw6
    gw8 = fl7 + gh3
    gw9 = fm2 + gw2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gx6, gx7, gx8, gx9.
    gx0 = max(gw8, gw9)
    gx1 = cu6 + gx0
    gx2 = max(gw7, gx1)
    gx3 = fi5 + gx2
    gx4 = max(gw4, gx3)
    gx5 = cg2 + gx4
    gx6 = max(gw5, gx5)
    gx7 = gv9 + gx6
    gx8 = gu8 + gv7
    gx9 = gx4 + gx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gy4, gy5, gy8, gy9.
    gy0 = max(gx7, gx9)
    gy1 = a6 + gy0
    gy2 = gx6 + gx8
    gy3 = max(gy1, gy2)
    gy4 = fy8 + gy3
    gy5 = fu3 + gy4
    gy6 = fy6 + gy3
    gy7 = fy8 + gy0
    gy8 = max(gy6, gy7)
    gy9 = u9 + fu3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gz2, gz4, gz6, gz8, gz9.
    gz0 = dn9 + ft6
    gz1 = fu0 + gz0
    gz2 = max(gy9, gz1)
    gz3 = gy8 + gz2
    gz4 = max(gy5, gz3)
    gz5 = max(el4, gb3)
    gz6 = max(fv1, gz5)
    gz7 = am9 + gz6
    gz8 = max(o0, gz7)
    gz9 = max(ag0, aw9)

    # Sums of side lengths: s0+s1+s2+s5+s6+s7+s8+s9, s0+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ha0, ha2, ha4, ha5, ha6, ha8, ha9.
    ha0 = gz8 + gz9
    ha1 = max(at9, bn8)
    ha2 = max(gb3, ha1)
    ha3 = bt4 + ha2
    ha4 = max(o0, ha3)
    ha5 = e0 + u9
    ha6 = e3 + v3
    ha7 = max(y5, ha6)
    ha8 = max(ah8, ha7)
    ha9 = z9 + ha8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hb0, hb2, hb6, hb9.
    hb0 = max(ha5, ha9)
    hb1 = ha4 + hb0
    hb2 = ha0 + hb1
    hb3 = ha2 + hb0
    hb4 = ha4 + ha8
    hb5 = max(hb3, hb4)
    hb6 = ha0 + hb5
    hb7 = gz6 + gz9
    hb8 = max(gz8, hb7)
    hb9 = hb1 + hb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hc0, hc2, hc5, hc8, hc9.
    hc0 = max(hb6, hb9)
    hc1 = br8 + hc0
    hc2 = max(hb2, hc1)
    hc3 = max(y1, ag0)
    hc4 = max(bw6, hc3)
    hc5 = ax4 + hc4
    hc6 = max(ag5, ao3)
    hc7 = max(ep1, hc6)
    hc8 = max(ax4, hc4)
    hc9 = hc7 + hc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hd1, hd6, hd8, hd9.
    hd0 = max(hc5, hc9)
    hd1 = hc2 + hd0
    hd2 = gz4 + hd1
    hd3 = hc2 + hc8
    hd4 = hc0 + hd0
    hd5 = max(hd3, hd4)
    hd6 = gy4 + gz2
    hd7 = hd5 + hd6
    hd8 = max(hd2, hd7)
    hd9 = at6 + hd8

    # Sums of side lengths: s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: he5, he6, he8, he9.
    he0 = hd1 + hd6
    he1 = max(hd9, he0)
    he2 = fr1 + he1
    he3 = fr1 + hd8
    he4 = fq9 + he1
    he5 = max(he3, he4)
    he6 = c3 + k4
    he7 = he5 + he6
    he8 = max(he2, he7)
    he9 = max(e4, cg9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hf1, hf2, hf3, hf4, hf5, hf6, hf7, hf9.
    hf0 = eo7 + he9
    hf1 = max(en3, hf0)
    hf2 = max(z3, ax4)
    hf3 = max(al2, br7)
    hf4 = cb8 + hf3
    hf5 = hf2 + hf4
    hf6 = max(ca5, du4)
    hf7 = s9 + hf6
    hf8 = eg1 + hf7
    hf9 = hf5 + hf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hg7, hg9.
    hg0 = eg3 + hf6
    hg1 = max(f0, hg0)
    hg2 = hf5 + hg1
    hg3 = cb6 + hf3
    hg4 = max(cb8, hg3)
    hg5 = hf2 + hg4
    hg6 = max(hf4, hg5)
    hg7 = v1 + hf6
    hg8 = hg6 + hg7
    hg9 = max(hg2, hg8)

    # Sums of side lengths: s0+s1+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hh0, hh1, hh3, hh6, hh7, hh9.
    hh0 = max(hf9, hg9)
    hh1 = max(ci0, gi0)
    hh2 = eh4 + hh1
    hh3 = az8 + hh2
    hh4 = ak8 + eh4
    hh5 = hf6 + hh4
    hh6 = cj4 + hh5
    hh7 = s8 + ar5
    hh8 = max(ei0, hh7)
    hh9 = eh4 + hh8

    # Sums of side lengths: s4+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hi2, hi4, hi5, hi6, hi7, hi9.
    hi0 = max(v1, hh9)
    hi1 = hh1 + hi0
    hi2 = max(hh6, hi1)
    hi3 = am8 + hi2
    hi4 = max(hh3, hi3)
    hi5 = d2 + k4
    hi6 = max(a6, hi5)
    hi7 = max(by4, hi6)
    hi8 = hi4 + hi7
    hi9 = hh0 + hi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hj6, hj7, hj9.
    hj0 = a5 + hh0
    hj1 = hi2 + hj0
    hj2 = hg9 + hi4
    hj3 = max(hj1, hj2)
    hj4 = bw6 + hj3
    hj5 = max(hi9, hj4)
    hj6 = co2 + hj5
    hj7 = hf1 + hj6
    hj8 = r9 + hj3
    hj9 = max(hj5, hj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hk0, hk3, hk5, hk6, hk7, hk9.
    hk0 = max(e8, ad5)
    hk1 = hf1 + hk0
    hk2 = en3 + he9
    hk3 = max(hk1, hk2)
    hk4 = hj9 + hk3
    hk5 = max(hj7, hk4)
    hk6 = max(e4, el2)
    hk7 = max(ha6, hk6)
    hk8 = max(em5, gb3)
    hk9 = ct6 + hk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hl2, hl6, hl8, hl9.
    hl0 = max(ct8, hk9)
    hl1 = ae3 + hl0
    hl2 = max(cw8, hl1)
    hl3 = hk7 + hl2
    hl4 = ha6 + hk6
    hl5 = cg9 + hk7
    hl6 = max(hl4, hl5)
    hl7 = hl0 + hl6
    hl8 = max(hl3, hl7)
    hl9 = max(l2, ak8)

    # Sums of side lengths: s0+s1+s2+s3+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hm7, hm8, hm9.
    hm0 = o0 + hl9
    hm1 = hl8 + hm0
    hm2 = am2 + bc7
    hm3 = em6 + hl9
    hm4 = max(hm2, hm3)
    hm5 = hl2 + hl6
    hm6 = hm4 + hm5
    hm7 = max(hm1, hm6)
    hm8 = l0 + hm7
    hm9 = hm0 + hm5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hn0, hn1, hn2, hn3, hn4, hn5, hn7, hn8, hn9.
    hn0 = max(hm8, hm9)
    hn1 = max(a5, ag5)
    hn2 = max(bf8, br7)
    hn3 = hn1 + hn2
    hn4 = max(bg6, bt7)
    hn5 = max(gr5, hn4)
    hn6 = hn3 + hn5
    hn7 = o0 + hn6
    hn8 = max(dw1, gl4)
    hn9 = hn6 + hn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ho6, ho8, ho9.
    ho0 = hn3 + hn4
    ho1 = max(hn1, hn2)
    ho2 = am8 + hn5
    ho3 = ho1 + ho2
    ho4 = max(ho0, ho3)
    ho5 = dj1 + ho4
    ho6 = max(hn9, ho5)
    ho7 = dj9 + ho6
    ho8 = max(hn7, ho7)
    ho9 = max(bw6, fr2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hp1, hp3, hp6, hp7, hp9.
    hp0 = ac4 + ho9
    hp1 = max(fr3, hp0)
    hp2 = bj6 + ho9
    hp3 = max(hp1, hp2)
    hp4 = max(am8, at6)
    hp5 = hl9 + hp4
    hp6 = cf2 + hp5
    hp7 = hp3 + hp6
    hp8 = bj9 + hp4
    hp9 = max(hp5, hp8)

    # Sums of side lengths: s2+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hq3, hq5, hq6, hq7, hq8, hq9.
    hq0 = max(fv2, hp9)
    hq1 = f1 + hp3
    hq2 = bj6 + hp1
    hq3 = max(hq1, hq2)
    hq4 = hq0 + hq3
    hq5 = max(hp7, hq4)
    hq6 = max(ac4, ep1)
    hq7 = s4 + hq6
    hq8 = z9 + hq7
    hq9 = d8 + u8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hr0, hr2, hr7, hr8, hr9.
    hr0 = hq8 + hq9
    hr1 = hq5 + hr0
    hr2 = max(ak5, hq8)
    hr3 = dv4 + hq6
    hr4 = max(hr2, hr3)
    hr5 = hp6 + hq3
    hr6 = hr4 + hr5
    hr7 = max(hr1, hr6)
    hr8 = bk2 + hr7
    hr9 = hr0 + hr5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ht2, ht8, ht9.
    ht0 = max(hr8, hr9)
    ht1 = ho8 + ht0
    ht2 = hn0 + ht1
    ht3 = hm7 + ht1
    ht4 = ho8 + hr7
    ht5 = ho6 + ht0
    ht6 = max(ht4, ht5)
    ht7 = hn0 + ht6
    ht8 = max(ht3, ht7)
    ht9 = ag5 + ht8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hu0, hu3, hu4, hu5, hu6, hu8, hu9.
    hu0 = max(ht2, ht9)
    hu1 = max(ca0, db4)
    hu2 = ae3 + dh4
    hu3 = max(df8, hu2)
    hu4 = hu1 + hu3
    hu5 = max(bv0, by1)
    hu6 = hu4 + hu5
    hu7 = d9 + hu5
    hu8 = max(v0, hu7)
    hu9 = ca0 + dh4

    # Sums of side lengths: s0+s2+s3+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hv2, hv5, hv6, hv7, hv8, hv9.
    hv0 = max(hu3, hu9)
    hv1 = hu8 + hv0
    hv2 = max(hu6, hv1)
    hv3 = el2 + hv2
    hv4 = hu4 + hu8
    hv5 = max(hv3, hv4)
    hv6 = max(am9, cy5)
    hv7 = hv5 + hv6
    hv8 = ab3 + dw7
    hv9 = max(bk2, gi0)

    # Sums of side lengths: s0+s4+s7+s9, s1+s2+s4+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hw0, hw1, hw3, hw4, hw5, hw6, hw7, hw8, hw9.
    hw0 = e3 + g8
    hw1 = max(ae3, hw0)
    hw2 = hv9 + hw1
    hw3 = max(hv8, hw2)
    hw4 = max(ae3, bn7)
    hw5 = max(z4, hw4)
    hw6 = hw3 + hw5
    hw7 = x6 + ck0
    hw8 = max(di9, hw7)
    hw9 = dj9 + hw8

    # Sums of side lengths: s0+s0+s3+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hx0, hx1, hx3, hx6, hx8, hx9.
    hx0 = max(o0, hw9)
    hx1 = fi1 + hx0
    hx2 = bm0 + hx1
    hx3 = fr6 + hx2
    hx4 = fi1 + hw8
    hx5 = fh9 + hx0
    hx6 = max(hx4, hx5)
    hx7 = a9 + n7
    hx8 = bm0 + hx7
    hx9 = bm2 + fr6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hy2, hy5, hy6, hy7, hy9.
    hy0 = max(hx8, hx9)
    hy1 = hx6 + hy0
    hy2 = max(hx3, hy1)
    hy3 = dt4 + hy2
    hy4 = hx1 + hy0
    hy5 = max(hy3, hy4)
    hy6 = hw6 + hy5
    hy7 = hv7 + hy6
    hy8 = max(gi0, hw1)
    hy9 = hw5 + hy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hz8, hz9.
    hz0 = max(hw3, hy9)
    hz1 = hy5 + hz0
    hz2 = hw6 + hy2
    hz3 = max(hz1, hz2)
    hz4 = hv7 + hz3
    hz5 = hv2 + hv6
    hz6 = max(hv5, hz5)
    hz7 = hy6 + hz6
    hz8 = max(hz4, hz7)
    hz9 = bw6 + hz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ia1, ia6, ia8, ia9.
    ia0 = max(hy7, hz9)
    ia1 = hu0 + ia0
    ia2 = hk5 + ia1
    ia3 = ht8 + ia0
    ia4 = hu0 + hz8
    ia5 = max(ia3, ia4)
    ia6 = hj6 + hk3
    ia7 = ia5 + ia6
    ia8 = max(ia2, ia7)
    ia9 = max(m3, v8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ib1, ib3, ib5, ib8, ib9.
    ib0 = bf0 + ia9
    ib1 = max(bb2, ib0)
    ib2 = max(dj1, ib1)
    ib3 = ia9 + ib2
    ib4 = ae3 + cg4
    ib5 = max(ae3, cg4)
    ib6 = max(ac4, by0)
    ib7 = ib5 + ib6
    ib8 = max(ib4, ib7)
    ib9 = max(a1, u8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ic0, ic1, ic2, ic4, ic6, ic7, ic9.
    ic0 = o0 + ib9
    ic1 = max(b5, eq2)
    ic2 = max(ei0, ic1)
    ic3 = ib9 + ic2
    ic4 = max(v0, ic3)
    ic5 = b9 + ic4
    ic6 = max(ic0, ic5)
    ic7 = ib8 + ic6
    ic8 = hu5 + ic7
    ic9 = ib3 + ic8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: id6, id8, id9.
    id0 = ib5 + ic6
    id1 = ib8 + ic4
    id2 = max(id0, id1)
    id3 = dj1 + hu5
    id4 = ib1 + id3
    id5 = hu8 + ib3
    id6 = max(id4, id5)
    id7 = id2 + id6
    id8 = max(ic9, id7)
    id9 = z9 + id8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ie1, ie3, ie4, ie5, ie7, ie8, ie9.
    ie0 = ic7 + id6
    ie1 = max(id9, ie0)
    ie2 = bl9 + dj9
    ie3 = max(bl7, ie2)
    ie4 = en2 + ie3
    ie5 = ie1 + ie4
    ie6 = cb1 + cg5
    ie7 = max(cd0, hh7)
    ie8 = max(ie6, ie7)
    ie9 = l0 + ie8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: if1, if3, if7, if9.
    if0 = fk6 + ie7
    if1 = max(ie9, if0)
    if2 = v1 + ic4
    if3 = max(d9, am9)
    if4 = ic4 + if3
    if5 = max(ic0, if4)
    if6 = max(dn5, eq2)
    if7 = max(b4, if6)
    if8 = if5 + if7
    if9 = max(if2, if8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ig1, ig8, ig9.
    ig0 = if1 + if9
    ig1 = ie5 + ig0
    ig2 = id8 + ie4
    ig3 = bl9 + en2
    ig4 = en0 + ie3
    ig5 = max(ig3, ig4)
    ig6 = ie1 + ig5
    ig7 = max(ig2, ig6)
    ig8 = ig0 + ig7
    ig9 = if1 + if7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ih4, ih6, ih7, ih8, ih9.
    ih0 = ic4 + ig9
    ih1 = ie8 + if9
    ih2 = max(ih0, ih1)
    ih3 = ie5 + ih2
    ih4 = max(ig8, ih3)
    ih5 = dt6 + ih4
    ih6 = max(ig1, ih5)
    ih7 = max(ag5, hq9)
    ih8 = bj3 + by0
    ih9 = bf0 + bi9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ii5, ii6, ii7, ii8, ii9.
    ii0 = ad5 + ih9
    ii1 = max(cg9, dt4)
    ii2 = bj3 + ii1
    ii3 = max(ii0, ii2)
    ii4 = max(ih8, ii3)
    ii5 = co1 + ii4
    ii6 = ih7 + ii5
    ii7 = l0 + ii3
    ii8 = max(g1, g9)
    ii9 = ii4 + ii8

    # Sums of side lengths: s0+s3+s4+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ij2, ij4, ij6, ij7, ij8, ij9.
    ij0 = max(ii7, ii9)
    ij1 = ih7 + ij0
    ij2 = max(ii5, ij1)
    ij3 = cy5 + ij2
    ij4 = max(ii6, ij3)
    ij5 = bj6 + hu5
    ij6 = max(hu8, ij5)
    ij7 = r3 + t5
    ij8 = hw4 + ij7
    ij9 = ad2 + hw4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ik0, ik3, ik4, ik5, ik8, ik9.
    ik0 = max(ij7, ij9)
    ik1 = cg9 + ik0
    ik2 = max(ij8, ik1)
    ik3 = max(z9, dt4)
    ik4 = ik2 + ik3
    ik5 = ij6 + ik4
    ik6 = ik0 + ik3
    ik7 = max(ik2, ik6)
    ik8 = bj6 + hu8
    ik9 = ik7 + ik8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: il0, il3, il5, il6, il9.
    il0 = max(ik5, ik9)
    il1 = ag5 + il0
    il2 = ik4 + ik8
    il3 = max(il1, il2)
    il4 = o0 + bk8
    il5 = hu8 + il4
    il6 = hu5 + il4
    il7 = max(ad7, bh1)
    il8 = bk8 + il7
    il9 = max(o0, il8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: im1, im3, im6, im8, im9.
    im0 = hu8 + il9
    im1 = max(il6, im0)
    im2 = hk6 + im1
    im3 = max(il5, im2)
    im4 = max(hq9, ik3)
    im5 = ha6 + im4
    im6 = max(ha6, im4)
    im7 = b9 + im6
    im8 = max(im5, im7)
    im9 = im3 + im8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: in1, in2, in9.
    in0 = il3 + im9
    in1 = ij4 + in0
    in2 = ij2 + in0
    in3 = il0 + im9
    in4 = im1 + im8
    in5 = im3 + im6
    in6 = max(in4, in5)
    in7 = il3 + in6
    in8 = max(in3, in7)
    in9 = ij4 + in8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: io3, io4, io7, io8, io9.
    io0 = max(in2, in9)
    io1 = ap9 + io0
    io2 = max(in1, io1)
    io3 = ih6 + io2
    io4 = ia8 + io3
    io5 = ia1 + ia6
    io6 = ca5 + ia8
    io7 = max(io5, io6)
    io8 = ih4 + io2
    io9 = ih6 + io0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ip2, ip5, ip7, ip8, ip9.
    ip0 = max(io8, io9)
    ip1 = io7 + ip0
    ip2 = max(io4, ip1)
    ip3 = ee6 + ip2
    ip4 = io3 + io7
    ip5 = max(ip3, ip4)
    ip6 = max(fr6, hi5)
    ip7 = fh4 + ip6
    ip8 = max(fh4, ip6)
    ip9 = max(f1, bg0)

    # Sums of side lengths: s0+s1+s3+s4+s6, s0+s1+s3+s4+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iq1, iq2, iq5, iq6, iq7, iq8, iq9.
    iq0 = ip8 + ip9
    iq1 = max(ip7, iq0)
    iq2 = a9 + bg9
    iq3 = c3 + iq2
    iq4 = di0 + hw8
    iq5 = max(iq3, iq4)
    iq6 = o0 + iq5
    iq7 = z9 + hw8
    iq8 = bw6 + iq7
    iq9 = max(v2, bh1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ir3, ir5, ir6, ir9.
    ir0 = max(n8, dj1)
    ir1 = max(iq9, ir0)
    ir2 = iq5 + ir1
    ir3 = max(iq8, ir2)
    ir4 = dj9 + ir3
    ir5 = max(iq6, ir4)
    ir6 = iq1 + ir5
    ir7 = m2 + iq1
    ir8 = ip7 + ip9
    ir9 = max(ir7, ir8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: it1, it2, it3, it4, it7, it9.
    it0 = ir3 + ir9
    it1 = max(ir6, it0)
    it2 = max(a1, v4)
    it3 = o0 + it2
    it4 = k9 + bp8
    it5 = max(dj1, it4)
    it6 = it2 + it5
    it7 = max(v0, it6)
    it8 = l0 + it7
    it9 = max(it3, it8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iu7, iu8, iu9.
    iu0 = max(fg6, ic2)
    iu1 = it2 + iu0
    iu2 = max(v0, iu1)
    iu3 = it9 + iu2
    iu4 = a6 + iu2
    iu5 = max(it3, iu4)
    iu6 = it7 + iu5
    iu7 = max(iu3, iu6)
    iu8 = el2 + iu7
    iu9 = it9 + iu5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iv0, iv2, iv4, iv5, iv9.
    iv0 = max(iu8, iu9)
    iv1 = it1 + iv0
    iv2 = ir5 + ir9
    iv3 = iu7 + iv2
    iv4 = max(iv1, iv3)
    iv5 = z9 + hx0
    iv6 = dg8 + iv5
    iv7 = max(hx0, iq7)
    iv8 = dh2 + iv7
    iv9 = max(iv6, iv8)

    # Sums of side lengths: s1+s4+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iw2, iw3, iw4, iw5, iw6, iw7, iw9.
    iw0 = aa6 + iv9
    iw1 = dh2 + iv5
    iw2 = max(iw0, iw1)
    iw3 = ha8 + iw2
    iw4 = v3 + bp0
    iw5 = max(a6, iw4)
    iw6 = bo3 + iw5
    iw7 = k4 + ag5
    iw8 = max(bg7, iw7)
    iw9 = max(y6, iw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ix3, ix6, ix7, ix8, ix9.
    ix0 = iw5 + iw9
    ix1 = max(bo3, ix0)
    ix2 = v9 + ix1
    ix3 = max(iw6, ix2)
    ix4 = max(eu1, fk9)
    ix5 = bg1 + ix4
    ix6 = max(bo3, ix5)
    ix7 = ix3 + ix6
    ix8 = bg1 + bo3
    ix9 = ix1 + ix8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iy1, iy2, iy3, iy4, iy5, iy6, iy7, iy8, iy9.
    iy0 = max(ix7, ix9)
    iy1 = max(bk2, cv4)
    iy2 = max(g0, ax4)
    iy3 = iy1 + iy2
    iy4 = max(x7, bu2)
    iy5 = max(cg2, iw4)
    iy6 = gp8 + iy5
    iy7 = iy4 + iy6
    iy8 = iy3 + iy7
    iy9 = iy0 + iy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iz2, iz4, iz7, iz9.
    iz0 = max(gp8, iy5)
    iz1 = iy4 + iz0
    iz2 = max(iy6, iz1)
    iz3 = iy3 + iz2
    iz4 = max(iy1, iy2)
    iz5 = iy7 + iz4
    iz6 = max(iz3, iz5)
    iz7 = ix3 + ix8
    iz8 = iz6 + iz7
    iz9 = max(iy9, iz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ja6, ja9.
    ja0 = iw3 + iz9
    ja1 = iy8 + iz7
    ja2 = ha8 + ja1
    ja3 = hb0 + iz9
    ja4 = max(ja2, ja3)
    ja5 = iv9 + ja4
    ja6 = max(ja0, ja5)
    ja7 = p6 + ja6
    ja8 = iw2 + ja4
    ja9 = max(ja7, ja8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jb0, jb2, jb3, jb6, jb8, jb9.
    jb0 = max(aa6, iy5)
    jb1 = max(bx3, iw7)
    jb2 = m2 + iz2
    jb3 = max(iy7, jb2)
    jb4 = jb1 + jb3
    jb5 = hi5 + jb1
    jb6 = max(bo3, jb5)
    jb7 = iz2 + jb6
    jb8 = max(jb4, jb7)
    jb9 = ax4 + jb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jc0, jc7, jc8, jc9.
    jc0 = jb3 + jb6
    jc1 = max(jb9, jc0)
    jc2 = jb0 + jc1
    jc3 = aa6 + iy5
    jc4 = w1 + jb0
    jc5 = max(jc3, jc4)
    jc6 = jb8 + jc5
    jc7 = max(jc2, jc6)
    jc8 = bu2 + jc7
    jc9 = jc1 + jc5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jd0, jd1, jd6, jd7, jd8, jd9.
    jd0 = max(jc8, jc9)
    jd1 = ja9 + jd0
    jd2 = fb3 + fl4
    jd3 = fb5 + fl6
    jd4 = max(jd2, jd3)
    jd5 = max(an5, ee6)
    jd6 = hb0 + jd5
    jd7 = fd4 + jd6
    jd8 = jd4 + jd7
    jd9 = ha8 + jd5

    # Sums of side lengths: s0+s2+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: je5, je8, je9.
    je0 = max(hb0, jd9)
    je1 = fd4 + je0
    je2 = max(jd6, je1)
    je3 = fb3 + fl6
    je4 = je2 + je3
    je5 = max(jd8, je4)
    je6 = ax4 + je5
    je7 = jd7 + je3
    je8 = max(je6, je7)
    je9 = s0 + r9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jf4, jf7, jf8, jf9.
    jf0 = max(bg8, je9)
    jf1 = w1 + jf0
    jf2 = max(y3, jf1)
    jf3 = c5 + jf0
    jf4 = max(jf2, jf3)
    jf5 = dw7 + jf4
    jf6 = f5 + jf2
    jf7 = max(jf5, jf6)
    jf8 = max(e7, cg1)
    jf9 = y4 + jf8

    # Sums of side lengths: s2+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jg0, jg4, jg5, jg6, jg7, jg8, jg9.
    jg0 = max(v6, jf9)
    jg1 = e6 + q7
    jg2 = max(x0, jg1)
    jg3 = fb7 + jg2
    jg4 = jg0 + jg3
    jg5 = fh6 + jg4
    jg6 = ej9 + jg5
    jg7 = max(y4, af9)
    jg8 = jg3 + jg7
    jg9 = fa9 + jg2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jh8, jh9.
    jh0 = max(fb7, jg9)
    jh1 = jg0 + jh0
    jh2 = max(jg8, jh1)
    jh3 = fh6 + jh2
    jh4 = max(jg4, jh3)
    jh5 = ej9 + jh4
    jh6 = max(f5, al2)
    jh7 = jg5 + jh6
    jh8 = max(jh5, jh7)
    jh9 = f5 + jh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ji2, ji8, ji9.
    ji0 = max(jg6, jh9)
    ji1 = jf7 + ji0
    ji2 = je8 + ji1
    ji3 = jf4 + ji0
    ji4 = jf7 + jh8
    ji5 = max(ji3, ji4)
    ji6 = je8 + ji5
    ji7 = je5 + ji1
    ji8 = max(ji6, ji7)
    ji9 = am2 + ji8

    # Sums of side lengths: s1+s2+s3+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jj0, jj2, jj3, jj4, jj5, jj8, jj9.
    jj0 = max(ji2, ji9)
    jj1 = max(c8, h2)
    jj2 = v7 + jj1
    jj3 = o0 + jj2
    jj4 = c9 + jj1
    jj5 = v0 + jj4
    jj6 = max(ax5, di8)
    jj7 = max(it4, jj6)
    jj8 = b1 + m9
    jj9 = max(jj7, jj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jk2, jk3, jk4, jk6, jk9.
    jk0 = jj2 + jj9
    jk1 = max(jj5, jk0)
    jk2 = v7 + br7
    jk3 = di9 + jk2
    jk4 = max(jk1, jk3)
    jk5 = l0 + jk4
    jk6 = max(jj3, jk5)
    jk7 = max(ax5, dj1)
    jk8 = it2 + jk7
    jk9 = max(ak4, jk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jl0, jl1, jl3, jl4, jl5, jl7, jl9.
    jl0 = max(z4, ax4)
    jl1 = max(ag0, jl0)
    jl2 = jk9 + jl1
    jl3 = max(it3, jl2)
    jl4 = jk6 + jl3
    jl5 = max(dn5, gr5)
    jl6 = bk2 + jl5
    jl7 = max(m6, jl6)
    jl8 = c2 + ad9
    jl9 = max(o0, jl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jm1, jm2, jm3, jm4, jm5, jm7, jm8, jm9.
    jm0 = jl7 + jl9
    jm1 = max(an0, ca5)
    jm2 = m6 + jm1
    jm3 = s5 + jm2
    jm4 = jm0 + jm3
    jm5 = max(bb2, bh1)
    jm6 = jm1 + jm5
    jm7 = max(o0, jm6)
    jm8 = jm0 + jm7
    jm9 = ad9 + jl7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jn5, jn8, jn9.
    jn0 = jl5 + jl9
    jn1 = max(jm9, jn0)
    jn2 = jm3 + jn1
    jn3 = max(jm8, jn2)
    jn4 = cy5 + jn3
    jn5 = max(jm4, jn4)
    jn6 = a6 + jn5
    jn7 = cy5 + jm4
    jn8 = max(jn6, jn7)
    jn9 = jl4 + jn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jo5, jo7, jo8, jo9.
    jo0 = jl4 + jn5
    jo1 = jk6 + jk9
    jo2 = jk4 + jl3
    jo3 = max(jo1, jo2)
    jo4 = jn8 + jo3
    jo5 = max(jo0, jo4)
    jo6 = el2 + jo5
    jo7 = max(jn9, jo6)
    jo8 = jj0 + jo7
    jo9 = max(a3, m3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jp1, jp7, jp9.
    jp0 = jl0 + jo9
    jp1 = max(bt6, jp0)
    jp2 = hi6 + jb8
    jp3 = max(jc0, jp2)
    jp4 = jp1 + jp3
    jp5 = bu2 + jp3
    jp6 = hi6 + jc0
    jp7 = max(jp5, jp6)
    jp8 = jo9 + jp7
    jp9 = max(jp4, jp8)

    # Sums of side lengths: s0+s1+s2+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jq2, jq4, jq8, jq9.
    jq0 = an0 + dg8
    jq1 = cb3 + jq0
    jq2 = max(bg8, cb3)
    jq3 = dh2 + jq2
    jq4 = max(jq1, jq3)
    jq5 = y4 + dt4
    jq6 = a6 + jg7
    jq7 = max(jq5, jq6)
    jq8 = jq4 + jq7
    jq9 = dg8 + jq7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jr4, jr6, jr8, jr9.
    jr0 = jq2 + jq9
    jr1 = jg7 + jq4
    jr2 = max(jr0, jr1)
    jr3 = ag5 + jr2
    jr4 = max(jq8, jr3)
    jr5 = jp9 + jr4
    jr6 = jp1 + jp7
    jr7 = jr2 + jr6
    jr8 = max(jr5, jr7)
    jr9 = c2 + jr8

    # Sums of side lengths: s0+s1+s2+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jt1, jt2, jt4, jt7, jt8, jt9.
    jt0 = jr4 + jr6
    jt1 = max(jr9, jt0)
    jt2 = max(d9, am1)
    jt3 = jn8 + jt2
    jt4 = c8 + h3
    jt5 = jn5 + jt4
    jt6 = max(jt3, jt5)
    jt7 = s6 + jt6
    jt8 = max(bk2, by0)
    jt9 = jt7 + jt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ju0, ju4, ju6, ju7, ju8, ju9.
    ju0 = max(ci0, cy5)
    ju1 = max(q8, ju0)
    ju2 = jn5 + jt8
    ju3 = ju1 + ju2
    ju4 = max(jt7, ju3)
    ju5 = dt4 + ju4
    ju6 = max(jt9, ju5)
    ju7 = jt1 + ju6
    ju8 = jo8 + ju7
    ju9 = jd1 + ju8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jv1, jv4, jv7, jv9.
    jv0 = ae3 + jt2
    jv1 = max(jt4, jv0)
    jv2 = max(br7, cg5)
    jv3 = o0 + jv2
    jv4 = max(n8, at8)
    jv5 = max(ei1, jv4)
    jv6 = jv2 + jv5
    jv7 = max(v1, jv6)
    jv8 = dj9 + jv7
    jv9 = max(jv3, jv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jw0, jw1, jw2, jw6, jw9.
    jw0 = jv1 + jv9
    jw1 = ju9 + jw0
    jw2 = fi4 + jw1
    jw3 = jt2 + jv9
    jw4 = jv1 + jv7
    jw5 = max(jw3, jw4)
    jw6 = ju9 + jw5
    jw7 = jj0 + jo5
    jw8 = ji8 + jo7
    jw9 = max(jw7, jw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jx6, jx9.
    jx0 = ju7 + jw9
    jx1 = jt1 + ju4
    jx2 = jr8 + ju6
    jx3 = max(jx1, jx2)
    jx4 = jo8 + jx3
    jx5 = max(jx0, jx4)
    jx6 = jd1 + jx5
    jx7 = ja6 + jd0
    jx8 = ja9 + jc7
    jx9 = max(jx7, jx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jy3, jy5, jy6, jy7, jy9.
    jy0 = ju8 + jx9
    jy1 = max(jx6, jy0)
    jy2 = jw0 + jy1
    jy3 = max(jw6, jy2)
    jy4 = fk0 + jy3
    jy5 = max(jw2, jy4)
    jy6 = iv4 + jy5
    jy7 = iv0 + iv2
    jy8 = jy3 + jy7
    jy9 = fi4 + jy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jz0, jz1, jz2, jz4, jz6, jz8, jz9.
    jz0 = max(jy6, jy9)
    jz1 = max(cu5, fr6)
    jz2 = max(e0, ab3)
    jz3 = ar4 + iy3
    jz4 = max(m2, z9)
    jz5 = ar4 + iz4
    jz6 = max(iy3, jz5)
    jz7 = jz4 + jz6
    jz8 = max(jz3, jz7)
    jz9 = hx0 + jz8

    # Sums of side lengths: s2+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ka0, ka3, ka4, ka5, ka7, ka8, ka9.
    ka0 = max(a6, jf8)
    ka1 = max(c8, z7)
    ka2 = z9 + ka1
    ka3 = d8 + e5
    ka4 = max(g9, ka3)
    ka5 = max(a5, ka1)
    ka6 = ka4 + ka5
    ka7 = max(ka2, ka6)
    ka8 = max(b8, al2)
    ka9 = ae3 + ka8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kb2, kb3, kb4, kb9.
    kb0 = max(bc8, ka9)
    kb1 = ka7 + kb0
    kb2 = ka0 + kb1
    kb3 = jz9 + kb2
    kb4 = jz2 + kb3
    kb5 = ka5 + kb0
    kb6 = ka7 + ka8
    kb7 = max(kb5, kb6)
    kb8 = ka0 + kb7
    kb9 = max(kb1, kb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kc7, kc9.
    kc0 = jz9 + kb9
    kc1 = hw8 + jz8
    kc2 = hx0 + jz6
    kc3 = max(kc1, kc2)
    kc4 = kb2 + kc3
    kc5 = max(kc0, kc4)
    kc6 = jz2 + kc5
    kc7 = max(kb3, kc6)
    kc8 = p6 + kc7
    kc9 = max(kb4, kc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kd0, kd2, kd3, kd5, kd6, kd8, kd9.
    kd0 = max(dt4, gi0)
    kd1 = max(bk2, kd0)
    kd2 = max(z4, kd1)
    kd3 = hv6 + kd2
    kd4 = z9 + hi7
    kd5 = c1 + kd4
    kd6 = m1 + hi6
    kd7 = m5 + kd6
    kd8 = max(kd5, kd7)
    kd9 = y4 + kd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ke4, ke6, ke7, ke8, ke9.
    ke0 = v0 + hi6
    ke1 = max(kd9, ke0)
    ke2 = cu1 + ke1
    ke3 = x6 + kd8
    ke4 = max(ke1, ke3)
    ke5 = ca0 + ke4
    ke6 = max(ke2, ke5)
    ke7 = max(m2, gp8)
    ke8 = max(l0, ha6)
    ke9 = ke7 + ke8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kf1, kf2, kf4, kf9.
    kf0 = ke6 + ke9
    kf1 = kd3 + kf0
    kf2 = max(c2, cv4)
    kf3 = max(hv6, kd2)
    kf4 = kf0 + kf3
    kf5 = ke4 + ke9
    kf6 = max(ke7, ke8)
    kf7 = ke6 + kf6
    kf8 = max(kf5, kf7)
    kf9 = kd3 + kf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kg0, kg2, kg4, kg5, kg7, kg8, kg9.
    kg0 = max(kf4, kf9)
    kg1 = kf2 + kg0
    kg2 = max(kf1, kg1)
    kg3 = max(d4, dw7)
    kg4 = max(f1, kg3)
    kg5 = max(a6, fb0)
    kg6 = ew2 + kg5
    kg7 = max(cg3, kg6)
    kg8 = o0 + kg7
    kg9 = bh1 + kg7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kh0, kh1, kh5, kh7, kh8, kh9.
    kh0 = o0 + kg5
    kh1 = max(kg9, kh0)
    kh2 = max(gr5, ic1)
    kh3 = max(hh7, kh2)
    kh4 = kg7 + kh3
    kh5 = max(kh1, kh4)
    kh6 = am9 + kh5
    kh7 = max(kg8, kh6)
    kh8 = jv1 + kh7
    kh9 = kg4 + kh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ki0, ki1, ki2, ki3, ki4, ki9.
    ki0 = kg2 + kh9
    ki1 = kc9 + ki0
    ki2 = jz1 + ki1
    ki3 = jz0 + ki2
    ki4 = kg0 + kh9
    ki5 = jt2 + kh7
    ki6 = jv1 + kh5
    ki7 = max(ki5, ki6)
    ki8 = kg4 + ki7
    ki9 = max(kh8, ki8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kj7, kj9.
    kj0 = kg2 + ki9
    kj1 = max(ki4, kj0)
    kj2 = kc9 + kj1
    kj3 = kc7 + ki0
    kj4 = max(kj2, kj3)
    kj5 = jz1 + kj4
    kj6 = max(ki1, kj5)
    kj7 = jy5 + jy7
    kj8 = kj6 + kj7
    kj9 = max(ki3, kj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kk3, kk5, kk7, kk8, kk9.
    kk0 = ip5 + kj9
    kk1 = c8 + kj9
    kk2 = ki2 + kj7
    kk3 = max(kk1, kk2)
    kk4 = ip2 + kk3
    kk5 = max(kk0, kk4)
    kk6 = max(y6, hw7)
    kk7 = max(gb3, kk6)
    kk8 = o0 + kk7
    kk9 = gb3 + kk6

    # Sums of side lengths: s0+s3+s4+s5+s6, s0+s2+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kl1, kl4, kl6, kl7, kl8, kl9.
    kl0 = f1 + ao6
    kl1 = max(bn9, iq9)
    kl2 = max(kl0, kl1)
    kl3 = kk7 + kl2
    kl4 = max(kk9, kl3)
    kl5 = q6 + kl4
    kl6 = max(kk8, kl5)
    kl7 = jv4 + kl6
    kl8 = s4 + fy9
    kl9 = max(jv4, kl8)

    # Sums of side lengths: s0+s3+s6+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: km0, km2, km4, km5, km6, km7, km8, km9.
    km0 = bo6 + kl9
    km1 = kl4 + km0
    km2 = max(kl7, km1)
    km3 = k0 + q7
    km4 = max(bk4, km3)
    km5 = o0 + km4
    km6 = max(dt7, kd0)
    km7 = km5 + km6
    km8 = a5 + bk4
    km9 = ad1 + km8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kn0, kn7, kn9.
    kn0 = max(cb3, jm5)
    kn1 = max(dw1, gj4)
    kn2 = max(kn0, kn1)
    kn3 = max(iq9, kn2)
    kn4 = km4 + kn3
    kn5 = max(km9, kn4)
    kn6 = km6 + kn5
    kn7 = max(km5, kn6)
    kn8 = c2 + kn7
    kn9 = max(km7, kn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ko7, ko8, ko9.
    ko0 = ak4 + jj4
    ko1 = max(jk3, ko0)
    ko2 = cc3 + ko1
    ko3 = max(hn8, jj8)
    ko4 = cc3 + ko3
    ko5 = max(cd5, ko4)
    ko6 = jj2 + ko5
    ko7 = max(ko2, ko6)
    ko8 = ag0 + ko7
    ko9 = cc3 + jj3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kp1, kp6, kp8, kp9.
    kp0 = max(ko8, ko9)
    kp1 = kn9 + kp0
    kp2 = km2 + kp1
    kp3 = kn9 + ko7
    kp4 = kn7 + kp0
    kp5 = max(kp3, kp4)
    kp6 = kl6 + km0
    kp7 = kp5 + kp6
    kp8 = max(kp2, kp7)
    kp9 = s1 + iy7

    # Sums of side lengths: s2+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kq0, kq7, kq8, kq9.
    kq0 = hi6 + kp9
    kq1 = fc8 + kq0
    kq2 = bh0 + kd6
    kq3 = max(kd5, kq2)
    kq4 = kp9 + kq3
    kq5 = ei1 + jb2
    kq6 = hi6 + kq5
    kq7 = max(kq4, kq6)
    kq8 = max(kq1, kq7)
    kq9 = s9 + bl8

    # Sums of side lengths: s0+s1+s2+s3+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kr2, kr4, kr7, kr8, kr9.
    kr0 = max(ah7, kq9)
    kr1 = kq8 + kr0
    kr2 = bo3 + kq0
    kr3 = s2 + kr2
    kr4 = max(kr1, kr3)
    kr5 = he6 + kr4
    kr6 = kr0 + kr2
    kr7 = max(kr5, kr6)
    kr8 = max(f1, v9)
    kr9 = k5 + p6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kt7, kt8, kt9.
    kt0 = kr8 + kr9
    kt1 = max(bg9, bn7)
    kt2 = max(p6, kt1)
    kt3 = kr8 + kt2
    kt4 = max(kr9, kt3)
    kt5 = p6 + kt4
    kt6 = max(kt0, kt5)
    kt7 = kr7 + kt6
    kt8 = kr4 + kt6
    kt9 = kr7 + kt4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ku0, ku2, ku6, ku8, ku9.
    ku0 = max(kt8, kt9)
    ku1 = fu0 + ku0
    ku2 = max(kt7, ku1)
    ku3 = fk9 + kq0
    ku4 = max(kq7, ku3)
    ku5 = ip9 + ku4
    ku6 = max(kr2, ku5)
    ku7 = max(q2, bu2)
    ku8 = max(x2, cg9)
    ku9 = ku7 + ku8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kv7, kv8, kv9.
    kv0 = ku6 + ku9
    kv1 = max(dw7, ku8)
    kv2 = ip9 + kr2
    kv3 = bk2 + ku6
    kv4 = max(kv2, kv3)
    kv5 = kv1 + kv4
    kv6 = max(kv0, kv5)
    kv7 = ku2 + kv6
    kv8 = ku9 + kv4
    kv9 = cw1 + kv6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kw0, kw2, kw4, kw6, kw7, kw8, kw9.
    kw0 = max(kv8, kv9)
    kw1 = ku0 + kw0
    kw2 = max(kv7, kw1)
    kw3 = af1 + by0
    kw4 = max(ae5, kw3)
    kw5 = max(ae6, kw4)
    kw6 = by0 + kw5
    kw7 = max(c2, ad5)
    kw8 = max(p6, kw7)
    kw9 = ax2 + kw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kx2, kx3, kx6, kx7, kx9.
    kx0 = ax6 + kw7
    kx1 = p6 + kx0
    kx2 = max(kw9, kx1)
    kx3 = max(eg0, gr5)
    kx4 = dj9 + kx3
    kx5 = max(m6, kx4)
    kx6 = kx2 + kx5
    kx7 = kw6 + kx6
    kx8 = ax6 + kx5
    kx9 = kw8 + kx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ky4, ky6, ky8, ky9.
    ky0 = kx2 + kx3
    ky1 = max(kx9, ky0)
    ky2 = kw6 + ky1
    ky3 = kw4 + kx6
    ky4 = max(ky2, ky3)
    ky5 = z4 + ky4
    ky6 = max(kx7, ky5)
    ky7 = max(ax5, fa1)
    ky8 = max(gb3, ky7)
    ky9 = max(a6, cg9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kz2, kz5, kz6, kz7, kz8, kz9.
    kz0 = max(by0, ky9)
    kz1 = ia9 + kz0
    kz2 = max(ky8, kz1)
    kz3 = ac4 + kz2
    kz4 = ky8 + kz0
    kz5 = max(kz3, kz4)
    kz6 = max(bk2, fl2)
    kz7 = kz5 + kz6
    kz8 = fu0 + kz7
    kz9 = ky6 + kz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: la6, la8, la9.
    la0 = ky4 + kz8
    la1 = kz2 + kz6
    la2 = max(kz5, la1)
    la3 = fu0 + la2
    la4 = max(kz7, la3)
    la5 = ky6 + la4
    la6 = max(la0, la5)
    la7 = fc6 + la6
    la8 = max(kz9, la7)
    la9 = kw2 + la8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lb4, lb7, lb9.
    lb0 = dw7 + kw2
    lb1 = ku2 + kw0
    lb2 = max(lb0, lb1)
    lb3 = la6 + lb2
    lb4 = max(la9, lb3)
    lb5 = bn7 + lb4
    lb6 = la8 + lb2
    lb7 = max(lb5, lb6)
    lb8 = he6 + jy3
    lb9 = max(jw1, lb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lc0, lc4, lc6, lc7, lc9.
    lc0 = lb7 + lb9
    lc1 = max(a6, ag0)
    lc2 = jy3 + lb7
    lc3 = lb4 + lb9
    lc4 = max(lc2, lc3)
    lc5 = lc1 + lc4
    lc6 = max(lc0, lc5)
    lc7 = max(l7, cj3)
    lc8 = bu2 + lc7
    lc9 = max(cu6, lc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ld4, ld5, ld9.
    ld0 = max(v9, cp3)
    ld1 = max(bf0, ld0)
    ld2 = max(ad1, ld1)
    ld3 = p6 + ld2
    ld4 = lc9 + ld3
    ld5 = lc6 + ld4
    ld6 = lc7 + ld3
    ld7 = lc9 + ld1
    ld8 = max(ld6, ld7)
    ld9 = lc6 + ld8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: le1, le3, le4, le7, le8, le9.
    le0 = lc4 + ld4
    le1 = max(ld9, le0)
    le2 = z9 + le1
    le3 = max(ld5, le2)
    le4 = max(ep6, gf9)
    le5 = gl2 + le4
    le6 = ej9 + gk9
    le7 = max(le5, le6)
    le8 = max(bg0, bu2)
    le9 = max(cg2, le8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lf5, lf7, lf9.
    lf0 = bg0 + le9
    lf1 = le7 + lf0
    lf2 = le4 + lf0
    lf3 = gk9 + lf2
    lf4 = le7 + le8
    lf5 = max(lf3, lf4)
    lf6 = bu2 + lf5
    lf7 = max(lf1, lf6)
    lf8 = p6 + ix6
    lf9 = max(ix8, lf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lg6, lg7, lg8, lg9.
    lg0 = lf7 + lf9
    lg1 = ix6 + lf7
    lg2 = lf5 + lf9
    lg3 = max(lg1, lg2)
    lg4 = jz4 + lg3
    lg5 = max(lg0, lg4)
    lg6 = le3 + lg5
    lg7 = kp8 + lg6
    lg8 = le1 + lg5
    lg9 = le3 + lg3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lh3, lh5, lh6, lh9.
    lh0 = max(lg8, lg9)
    lh1 = kp1 + kp6
    lh2 = z4 + kp8
    lh3 = max(lh1, lh2)
    lh4 = lh0 + lh3
    lh5 = max(lg7, lh4)
    lh6 = s1 + hr0
    lh7 = max(eq2, jm5)
    lh8 = max(k1, lh7)
    lh9 = max(bn9, lh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: li1, li3, li5, li6, li9.
    li0 = hq6 + lh9
    li1 = max(o0, li0)
    li2 = i2 + li1
    li3 = max(lh6, li2)
    li4 = max(bf4, eg0)
    li5 = el3 + li4
    li6 = bf4 + dn5
    li7 = max(el5, fd9)
    li8 = li4 + li7
    li9 = max(li6, li8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lj2, lj7, lj9.
    lj0 = fw4 + li9
    lj1 = max(li5, lj0)
    lj2 = li3 + lj1
    lj3 = lh5 + lj2
    lj4 = li3 + li9
    lj5 = li1 + lj1
    lj6 = max(lj4, lj5)
    lj7 = lg6 + lh3
    lj8 = lj6 + lj7
    lj9 = max(lj3, lj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lk1, lk2, lk3, lk4, lk6, lk7, lk9.
    lk0 = max(bg7, bt8)
    lk1 = max(jj8, lk0)
    lk2 = max(v2, lk1)
    lk3 = max(gl3, kl8)
    lk4 = max(bw6, dt4)
    lk5 = bn9 + lk4
    lk6 = lk3 + lk5
    lk7 = gl3 + kl8
    lk8 = max(ge8, iq2)
    lk9 = max(dw1, lk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ll4, ll5, ll7, ll9.
    ll0 = lk3 + lk9
    ll1 = max(lk7, ll0)
    ll2 = lk4 + ll1
    ll3 = o0 + lk3
    ll4 = max(ll2, ll3)
    ll5 = max(lk6, ll4)
    ll6 = o0 + ll5
    ll7 = lk2 + ll6
    ll8 = v2 + lk1
    ll9 = ll5 + ll8

    # Sums of side lengths: s0+s1+s2+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lm4, lm6, lm7, lm8, lm9.
    lm0 = bn9 + ll4
    lm1 = kn0 + ll5
    lm2 = max(lm0, lm1)
    lm3 = lk2 + lm2
    lm4 = max(ll9, lm3)
    lm5 = by0 + lm4
    lm6 = max(ll7, lm5)
    lm7 = c5 + dw7
    lm8 = max(c6, cg2)
    lm9 = co2 + lm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ln0, ln1, ln3, ln7, ln8, ln9.
    ln0 = max(lm7, lm9)
    ln1 = max(d9, bf0)
    ln2 = max(ad5, ln1)
    ln3 = max(cg9, dc1)
    ln4 = ln2 + ln3
    ln5 = ch5 + ln2
    ln6 = ad5 + ln1
    ln7 = max(ln5, ln6)
    ln8 = max(ln4, ln7)
    ln9 = e8 + ln8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lo3, lo9.
    lo0 = ln3 + ln7
    lo1 = max(ln9, lo0)
    lo2 = ln0 + lo1
    lo3 = lm6 + lo2
    lo4 = ln0 + ln8
    lo5 = lm8 + lo1
    lo6 = max(lo4, lo5)
    lo7 = lm6 + lo6
    lo8 = lm4 + lo2
    lo9 = max(lo7, lo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lp1, lp2, lp4, lp7, lp9.
    lp0 = z4 + lo9
    lp1 = max(lo3, lp0)
    lp2 = max(bj3, ih9)
    lp3 = bf4 + hk0
    lp4 = max(az8, lp3)
    lp5 = max(d9, bp1)
    lp6 = bf9 + lp5
    lp7 = max(bf9, lp5)
    lp8 = hw0 + lp7
    lp9 = max(lp6, lp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lq2, lq9.
    lq0 = max(y6, hn4)
    lq1 = o0 + lq0
    lq2 = lp9 + lq1
    lq3 = lp7 + lq1
    lq4 = by0 + hn4
    lq5 = ak8 + lq4
    lq6 = bh2 + lq0
    lq7 = max(lq5, lq6)
    lq8 = lp9 + lq7
    lq9 = max(lq3, lq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lr3, lr9.
    lr0 = ag5 + lq9
    lr1 = max(lq2, lr0)
    lr2 = lp4 + lr1
    lr3 = lp2 + lr2
    lr4 = bf4 + lr1
    lr5 = lp4 + lq9
    lr6 = max(lr4, lr5)
    lr7 = lp2 + lr6
    lr8 = bi9 + lr2
    lr9 = max(lr7, lr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lt1, lt2, lt6, lt9.
    lt0 = fw4 + lr9
    lt1 = max(lr3, lt0)
    lt2 = max(b9, bp1)
    lt3 = cf2 + lt2
    lt4 = max(cf2, lt2)
    lt5 = ln1 + lt4
    lt6 = max(lt3, lt5)
    lt7 = ch5 + lt6
    lt8 = ln1 + lt3
    lt9 = max(lt7, lt8)

    # Sums of side lengths: s0+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lu1, lu5, lu9.
    lu0 = hp1 + lt9
    lu1 = ak5 + lu0
    lu2 = ho9 + lt9
    lu3 = hp1 + lt6
    lu4 = max(lu2, lu3)
    lu5 = ak5 + lu4
    lu6 = s3 + i1
    lu7 = max(o8, lu6)
    lu8 = max(dv4, lu7)
    lu9 = lu0 + lu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lv0, lv2, lv4, lv5, lv9.
    lv0 = max(lu5, lu9)
    lv1 = i2 + lv0
    lv2 = max(lu1, lv1)
    lv3 = e8 + kl1
    lv4 = max(o0, lv3)
    lv5 = el9 + lv4
    lv6 = v3 + fz0
    lv7 = max(gc3, lv6)
    lv8 = eg0 + hq7
    lv9 = lv7 + lv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lw6, lw8, lw9.
    lw0 = fz0 + gc3
    lw1 = hr2 + lw0
    lw2 = max(lv9, lw1)
    lw3 = by0 + lw2
    lw4 = hr0 + lw0
    lw5 = max(lw3, lw4)
    lw6 = e8 + lw5
    lw7 = e8 + lw2
    lw8 = max(lw5, lw7)
    lw9 = ky9 + lw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lx0, lx4, lx5, lx6, lx7, lx8, lx9.
    lx0 = max(lw6, lw9)
    lx1 = lv5 + lx0
    lx2 = lv2 + lx1
    lx3 = lt1 + lx2
    lx4 = lp1 + lx3
    lx5 = lo9 + lx3
    lx6 = lr9 + lx2
    lx7 = lv0 + lx1
    lx8 = ej7 + lv4
    lx9 = el9 + kl1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ly9.
    ly0 = max(lx8, lx9)
    ly1 = lx0 + ly0
    ly2 = lv5 + lw8
    ly3 = max(ly1, ly2)
    ly4 = lv2 + ly3
    ly5 = max(lx7, ly4)
    ly6 = lt1 + ly5
    ly7 = max(lx6, ly6)
    ly8 = lp1 + ly7
    ly9 = max(lx5, ly8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lz7, lz8, lz9.
    lz0 = ee6 + ly9
    lz1 = max(lx4, lz0)
    lz2 = lj9 + lz1
    lz3 = c8 + lj9
    lz4 = lj2 + lj7
    lz5 = max(lz3, lz4)
    lz6 = ly9 + lz5
    lz7 = max(lz2, lz6)
    lz8 = i1 + lz7
    lz9 = lz1 + lz5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ma0, ma1, ma2, ma3, ma4, ma5, ma7, ma9.
    ma0 = max(lz8, lz9)
    ma1 = max(z4, hk6)
    ma2 = max(r2, v9)
    ma3 = f3 + i4
    ma4 = max(an0, aw9)
    ma5 = ak5 + ma4
    ma6 = bq0 + ma4
    ma7 = max(ak5, ma6)
    ma8 = q6 + ma7
    ma9 = max(ma5, ma8)

    # Sums of side lengths: s0+s2+s3+s5+s6+s7+s7+s8+s8+s9, s0+s3+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mb4, mb6, mb7, mb8, mb9.
    mb0 = ma3 + ma9
    mb1 = g0 + ct2
    mb2 = max(h4, cc9)
    mb3 = f3 + mb2
    mb4 = max(mb1, mb3)
    mb5 = ma7 + mb4
    mb6 = max(mb0, mb5)
    mb7 = max(b9, r2)
    mb8 = s9 + gv3
    mb9 = mb7 + mb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mc5, mc6, mc7, mc8, mc9.
    mc0 = bq6 + mb7
    mc1 = max(gv3, mc0)
    mc2 = ap9 + mc1
    mc3 = max(mb9, mc2)
    mc4 = ao5 + bq6
    mc5 = max(mb8, mc4)
    mc6 = mc3 + mc5
    mc7 = mb6 + mc6
    mc8 = bq6 + mc3
    mc9 = mc1 + mc5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: md3, md6, md7, md8, md9.
    md0 = max(mc8, mc9)
    md1 = ma9 + mb4
    md2 = md0 + md1
    md3 = max(mc7, md2)
    md4 = x0 + md3
    md5 = mc6 + md1
    md6 = max(md4, md5)
    md7 = max(e0, cg1)
    md8 = am3 + bo3
    md9 = md7 + md8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: me7, me8, me9.
    me0 = bj9 + it2
    me1 = max(ar4, me0)
    me2 = am3 + me1
    me3 = max(bo3, me2)
    me4 = md7 + me3
    me5 = max(md8, me4)
    me6 = d5 + me5
    me7 = max(md9, me6)
    me8 = md6 + me7
    me9 = md6 + me5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mf2, mf4, mf5, mf8, mf9.
    mf0 = md3 + me7
    mf1 = max(me9, mf0)
    mf2 = max(g1, fw4)
    mf3 = mf1 + mf2
    mf4 = max(me8, mf3)
    mf5 = max(fu9, ie7)
    mf6 = q6 + mf5
    mf7 = an6 + ie7
    mf8 = max(mf6, mf7)
    mf9 = am4 + mf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mg1, mg3, mg7, mg8, mg9.
    mg0 = s2 + bp8
    mg1 = max(bo8, mg0)
    mg2 = j9 + mg1
    mg3 = max(ak5, mg2)
    mg4 = max(z7, ak8)
    mg5 = c8 + mg4
    mg6 = max(n8, mg5)
    mg7 = mb8 + mg6
    mg8 = gv3 + mg4
    mg9 = bq6 + mg6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mh0, mh4, mh8, mh9.
    mh0 = max(mg8, mg9)
    mh1 = dj9 + mh0
    mh2 = max(mg7, mh1)
    mh3 = mg3 + mh2
    mh4 = mf9 + mh3
    mh5 = am4 + mf5
    mh6 = am5 + mf8
    mh7 = max(mh5, mh6)
    mh8 = mh3 + mh7
    mh9 = max(j9, dj9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mi3, mi5, mi7, mi9.
    mi0 = mh9 + mh0
    mi1 = mi0 + mg1
    mi2 = mf9 + mi1
    mi3 = max(mh8, mi2)
    mi4 = ka4 + mi3
    mi5 = max(mh4, mi4)
    mi6 = max(e4, ap9)
    mi7 = am4 + mi6
    mi8 = am5 + mi6
    mi9 = max(am4, mi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mj4, mj7, mj8, mj9.
    mj0 = fc6 + mi9
    mj1 = max(mi7, mj0)
    mj2 = max(am2, jf8)
    mj3 = mi9 + mj2
    mj4 = max(mj1, mj3)
    mj5 = h2 + mj4
    mj6 = mj1 + mj2
    mj7 = max(mj5, mj6)
    mj8 = mi5 + mj7
    mj9 = mf4 + mj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mk5, mk8, mk9.
    mk0 = mi3 + mj7
    mk1 = mi5 + mj4
    mk2 = max(mk0, mk1)
    mk3 = me8 + mf2
    mk4 = mk2 + mk3
    mk5 = max(mj9, mk4)
    mk6 = ma2 + mk5
    mk7 = mj8 + mk3
    mk8 = max(mk6, mk7)
    mk9 = ma1 + mk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ml3, ml5, ml7, ml9.
    ml0 = z4 + hk6
    ml1 = max(d9, u9)
    ml2 = ma1 + ml1
    ml3 = max(ml0, ml2)
    ml4 = mk5 + ml3
    ml5 = max(mk9, ml4)
    ml6 = c8 + lc4
    ml7 = max(lc0, ml6)
    ml8 = max(ah8, ax4)
    ml9 = max(ac4, ml8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mm3, mm5, mm6, mm7, mm8, mm9.
    mm0 = max(n7, bt4)
    mm1 = af0 + mm0
    mm2 = bp8 + mm0
    mm3 = max(ak4, mm2)
    mm4 = max(mm1, mm3)
    mm5 = el2 + mm4
    mm6 = max(b9, bw6)
    mm7 = max(el2, mm6)
    mm8 = mm5 + mm7
    mm9 = el2 + mm6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mn6, mn8, mn9.
    mn0 = x2 + mm7
    mn1 = max(mm9, mn0)
    mn2 = mm3 + mn1
    mn3 = max(mm8, mn2)
    mn4 = j9 + mn3
    mn5 = mm5 + mn1
    mn6 = max(mn4, mn5)
    mn7 = max(z4, bw6)
    mn8 = max(aj9, mn7)
    mn9 = mn3 + mn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mo0, mo3, mo4, mo5, mo7, mo8, mo9.
    mo0 = max(mn6, mn9)
    mo1 = bn7 + mo0
    mo2 = mn6 + mn8
    mo3 = max(mo1, mo2)
    mo4 = max(cn2, di1)
    mo5 = max(ag5, mo4)
    mo6 = ae3 + mo5
    mo7 = max(co1, mo6)
    mo8 = max(aa6, du4)
    mo9 = d5 + mo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mp0, mp2, mp3, mp8, mp9.
    mp0 = e3 + mo9
    mp1 = s2 + mp0
    mp2 = ju0 + mp1
    mp3 = bm0 + mp2
    mp4 = max(ka3, mo8)
    mp5 = a6 + mp4
    mp6 = max(mo9, mp5)
    mp7 = ju0 + mp6
    mp8 = max(mp1, mp7)
    mp9 = bl7 + mp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mq5, mq7, mq8, mq9.
    mq0 = max(mp3, mp9)
    mq1 = mo7 + mq0
    mq2 = bm0 + mo7
    mq3 = mp8 + mq2
    mq4 = mo5 + mq0
    mq5 = max(mq3, mq4)
    mq6 = l0 + mq5
    mq7 = max(mq1, mq6)
    mq8 = mo3 + mq7
    mq9 = max(bk2, mm6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mr1, mr4, mr6, mr8, mr9.
    mr0 = cz4 + mq9
    mr1 = max(cy8, mr0)
    mr2 = dt4 + mr1
    mr3 = cy8 + mq9
    mr4 = max(mr2, mr3)
    mr5 = max(f2, ah8)
    mr6 = by6 + mr5
    mr7 = eh1 + mr5
    mr8 = max(v0, mr7)
    mr9 = max(al3, bw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mt5, mt7, mt8, mt9.
    mt0 = mr8 + mr9
    mt1 = max(mr6, mt0)
    mt2 = mr4 + mt1
    mt3 = by6 + mr8
    mt4 = el2 + mt1
    mt5 = max(mt3, mt4)
    mt6 = mr1 + mt5
    mt7 = max(mt2, mt6)
    mt8 = max(cx8, ha6)
    mt9 = bp0 + dc1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mu1, mu3, mu6, mu8, mu9.
    mu0 = max(dm6, mt9)
    mu1 = mt8 + mu0
    mu2 = mt7 + mu1
    mu3 = max(t5, ca5)
    mu4 = iw4 + mu3
    mu5 = max(mu0, mu4)
    mu6 = mr4 + mt5
    mu7 = mu5 + mu6
    mu8 = max(mu2, mu7)
    mu9 = a6 + mu8

    # Sums of side lengths: s1+s2+s3+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mv1, mv4, mv5, mv8, mv9.
    mv0 = mu1 + mu6
    mv1 = max(mu9, mv0)
    mv2 = bn7 + mm7
    mv3 = max(mm9, mv2)
    mv4 = s9 + ba4
    mv5 = mv3 + mv4
    mv6 = mm7 + mv4
    mv7 = ia9 + mv3
    mv8 = max(mv6, mv7)
    mv9 = x2 + mv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mw7, mw8, mw9.
    mw0 = max(mv5, mv9)
    mw1 = mp2 + mw0
    mw2 = mp2 + mv8
    mw3 = mp8 + mw0
    mw4 = max(mw2, mw3)
    mw5 = ax4 + mw4
    mw6 = max(mw1, mw5)
    mw7 = mv1 + mw6
    mw8 = mu8 + mw6
    mw9 = mv1 + mw4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mx0, mx2, mx5, mx8, mx9.
    mx0 = max(mw8, mw9)
    mx1 = z9 + mx0
    mx2 = max(mw7, mx1)
    mx3 = max(bp1, ck1)
    mx4 = max(e4, mx3)
    mx5 = jv9 + mx4
    mx6 = e4 + mx3
    mx7 = jl1 + mx4
    mx8 = max(mx6, mx7)
    mx9 = jv7 + mx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: my0, my1, my2, my3, my5, my6, my8, my9.
    my0 = max(mx5, mx9)
    my1 = max(h3, kq9)
    my2 = max(hq6, my1)
    my3 = max(a6, ca7)
    my4 = j9 + my3
    my5 = max(j9, my3)
    my6 = a0 + fz0
    my7 = my5 + my6
    my8 = max(my4, my7)
    my9 = am9 + my8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mz3, mz7, mz9.
    mz0 = am9 + my5
    mz1 = max(my8, mz0)
    mz2 = ac4 + mz1
    mz3 = max(my9, mz2)
    mz4 = my2 + mz3
    mz5 = hq6 + my1
    mz6 = my2 + my3
    mz7 = max(mz5, mz6)
    mz8 = mz1 + mz7
    mz9 = max(mz4, mz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: na2, na4, na6, na7, na8, na9.
    na0 = ck0 + mz9
    na1 = mz3 + mz7
    na2 = max(na0, na1)
    na3 = max(at6, bl8)
    na4 = bj7 + na3
    na5 = af1 + my6
    na6 = max(ae6, na5)
    na7 = hv8 + na6
    na8 = na4 + na7
    na9 = eg0 + na3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nb3, nb6, nb8, nb9.
    nb0 = max(km8, na9)
    nb1 = na6 + nb0
    nb2 = af1 + hv8
    nb3 = max(ab3, dv2)
    nb4 = max(mh9, nb3)
    nb5 = na6 + nb4
    nb6 = max(nb2, nb5)
    nb7 = na4 + nb6
    nb8 = max(nb1, nb7)
    nb9 = ca7 + nb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nc0, nc1, nc4, nc6, nc8, nc9.
    nc0 = max(na8, nb9)
    nc1 = ag6 + ck0
    nc2 = max(ap9, cb0)
    nc3 = max(bn7, nc2)
    nc4 = max(ag6, ck0)
    nc5 = nc3 + nc4
    nc6 = max(nc1, nc5)
    nc7 = bf0 + nb6
    nc8 = max(na7, nc7)
    nc9 = nc6 + nc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nd6, nd8, nd9.
    nd0 = nc0 + nc9
    nd1 = nb8 + nc9
    nd2 = nc4 + nc8
    nd3 = nb6 + nc6
    nd4 = max(nd2, nd3)
    nd5 = nc0 + nd4
    nd6 = max(nd1, nd5)
    nd7 = z4 + nd6
    nd8 = max(nd0, nd7)
    nd9 = na2 + nd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ne3, ne5, ne6, ne7, ne8, ne9.
    ne0 = max(ax4, co7)
    ne1 = mz9 + nd8
    ne2 = na2 + nd6
    ne3 = max(ne1, ne2)
    ne4 = ne0 + ne3
    ne5 = max(nd9, ne4)
    ne6 = hy5 + ne5
    ne7 = my0 + ne6
    ne8 = hy2 + ne5
    ne9 = hy5 + ne3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nf3, nf6, nf7, nf8, nf9.
    nf0 = max(ne8, ne9)
    nf1 = jv9 + mx8
    nf2 = nf0 + nf1
    nf3 = max(ne7, nf2)
    nf4 = x2 + nf3
    nf5 = ne6 + nf1
    nf6 = max(nf4, nf5)
    nf7 = mx2 + nf6
    nf8 = mq8 + nf7
    nf9 = mo0 + mq7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ng7, ng9.
    ng0 = mo3 + mq5
    ng1 = max(nf9, ng0)
    ng2 = nf7 + ng1
    ng3 = mx2 + nf3
    ng4 = mx0 + nf6
    ng5 = max(ng3, ng4)
    ng6 = mq8 + ng5
    ng7 = max(ng2, ng6)
    ng8 = cg5 + ng7
    ng9 = max(nf8, ng8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nh0, nh3, nh6, nh8, nh9.
    nh0 = max(d9, k5)
    nh1 = max(fw7, fx3)
    nh2 = bn7 + dy2
    nh3 = max(dx7, nh2)
    nh4 = nh1 + nh3
    nh5 = dy2 + fw8
    nh6 = max(nh4, nh5)
    nh7 = cu5 + ik0
    nh8 = max(ij8, nh7)
    nh9 = hv8 + nh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ni6, ni9.
    ni0 = nh6 + nh9
    ni1 = hv8 + ik0
    ni2 = nb3 + nh8
    ni3 = max(ni1, ni2)
    ni4 = dt4 + nh6
    ni5 = fw8 + nh3
    ni6 = max(ni4, ni5)
    ni7 = ni3 + ni6
    ni8 = max(ni0, ni7)
    ni9 = nh0 + ni8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nj1, nj4, nj5, nj7, nj8, nj9.
    nj0 = nh9 + ni6
    nj1 = max(ni9, nj0)
    nj2 = jl0 + nj1
    nj3 = nh0 + nj0
    nj4 = max(nj2, nj3)
    nj5 = max(fw4, kq9)
    nj6 = max(ch5, kq9)
    nj7 = max(ew2, nj6)
    nj8 = i2 + nj7
    nj9 = ew2 + nj6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nk0, nk1, nk4, nk5, nk6, nk9.
    nk0 = max(nj8, nj9)
    nk1 = max(u9, nh0)
    nk2 = max(dl3, mh9)
    nk3 = max(am9, nk2)
    nk4 = kg8 + nk3
    nk5 = nk1 + nk4
    nk6 = kh1 + nk3
    nk7 = bo0 + nk3
    nk8 = hh7 + nk2
    nk9 = max(nk7, nk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nl6, nl7, nl8, nl9.
    nl0 = kg7 + nk9
    nl1 = max(nk6, nl0)
    nl2 = nk1 + nl1
    nl3 = max(nk4, nl2)
    nl4 = bk2 + nl3
    nl5 = max(nk5, nl4)
    nl6 = nk0 + nl5
    nl7 = nj5 + nl6
    nl8 = nj7 + nl5
    nl9 = nk0 + nl3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nm5, nm6, nm7, nm8, nm9.
    nm0 = max(nl8, nl9)
    nm1 = nj5 + nm0
    nm2 = max(nl6, nm1)
    nm3 = bl8 + nm2
    nm4 = max(nl7, nm3)
    nm5 = nj4 + nm4
    nm6 = ng9 + nm5
    nm7 = ml9 + nm6
    nm8 = nj4 + nm2
    nm9 = nj1 + nm4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nn5, nn7, nn9.
    nn0 = max(nm8, nm9)
    nn1 = ng9 + nn0
    nn2 = ng7 + nm5
    nn3 = max(nn1, nn2)
    nn4 = ml9 + nn3
    nn5 = max(nm6, nn4)
    nn6 = cp3 + nn5
    nn7 = max(nm7, nn6)
    nn8 = v7 + af9
    nn9 = max(az8, nn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: no0, no3, no5, no6, no9.
    no0 = max(jk2, nn9)
    no1 = jt2 + no0
    no2 = l0 + nn9
    no3 = max(no1, no2)
    no4 = k5 + no0
    no5 = max(no3, no4)
    no6 = max(c5, bk2)
    no7 = max(bw8, da6)
    no8 = ge9 + no7
    no9 = max(by6, no8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: np5, np6, np9.
    np0 = max(al3, gv3)
    np1 = my3 + np0
    np2 = max(ak4, np1)
    np3 = nh0 + np2
    np4 = max(eq0, np3)
    np5 = f0 + np4
    np6 = no9 + np5
    np7 = f0 + np2
    np8 = ai0 + np4
    np9 = max(np7, np8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nq5, nq7, nq8, nq9.
    nq0 = by6 + ge9
    nq1 = ac4 + no9
    nq2 = max(nq0, nq1)
    nq3 = np9 + nq2
    nq4 = max(np6, nq3)
    nq5 = max(d9, by0)
    nq6 = nq4 + nq5
    nq7 = np5 + nq2
    nq8 = max(nq6, nq7)
    nq9 = dt6 + nq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nr0, nr4, nr8, nr9.
    nr0 = max(cj3, eh0)
    nr1 = max(f1, ck0)
    nr2 = max(dt7, hw0)
    nr3 = mv4 + nr2
    nr4 = nr1 + nr3
    nr5 = ia9 + nr2
    nr6 = max(mv4, nr5)
    nr7 = nr1 + nr6
    nr8 = max(nr3, nr7)
    nr9 = ac4 + nr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nt6, nt8, nt9.
    nt0 = max(nr4, nr9)
    nt1 = nr0 + nt0
    nt2 = nh0 + nr0
    nt3 = max(ak4, nt2)
    nt4 = nr8 + nt3
    nt5 = max(nt1, nt4)
    nt6 = el3 + nt5
    nt7 = max(cn4, dz3)
    nt8 = nt0 + nt3
    nt9 = nt7 + nt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nu0, nu4, nu6, nu7, nu9.
    nu0 = max(nt6, nt9)
    nu1 = nq9 + nu0
    nu2 = el3 + nt8
    nu3 = cb0 + nu0
    nu4 = max(nu2, nu3)
    nu5 = nq8 + nu4
    nu6 = max(nu1, nu5)
    nu7 = no6 + nu6
    nu8 = nq5 + nq7
    nu9 = max(nq9, nu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nv1, nv4, nv6, nv8, nv9.
    nv0 = nu4 + nu9
    nv1 = max(nu7, nv0)
    nv2 = hv2 + nv1
    nv3 = ap9 + hv2
    nv4 = max(hv5, nv3)
    nv5 = nu6 + nv4
    nv6 = max(nv2, nv5)
    nv7 = ae3 + nu0
    nv8 = max(nu4, nv7)
    nv9 = o0 + nv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nw3, nw5, nw7, nw8, nw9.
    nw0 = o0 + nu0
    nw1 = em6 + nv8
    nw2 = max(nw0, nw1)
    nw3 = max(h3, ck0)
    nw4 = nw2 + nw3
    nw5 = max(nv9, nw4)
    nw6 = max(ck0, hw0)
    nw7 = jm2 + nw6
    nw8 = mt8 + nw7
    nw9 = jm7 + nw6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nx5, nx8, nx9.
    nx0 = max(jm3, nw9)
    nx1 = mu3 + nx0
    nx2 = max(nw7, nx1)
    nx3 = max(ag0, di1)
    nx4 = nx2 + nx3
    nx5 = max(nw8, nx4)
    nx6 = dj9 + nx5
    nx7 = nw8 + nx3
    nx8 = max(nx6, nx7)
    nx9 = nw5 + nx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ny4, ny7, ny8, ny9.
    ny0 = l0 + nw5
    ny1 = nv9 + nw3
    ny2 = max(ny0, ny1)
    ny3 = nx5 + ny2
    ny4 = max(nx9, ny3)
    ny5 = cb0 + ny4
    ny6 = nx8 + ny2
    ny7 = max(ny5, ny6)
    ny8 = ne5 + ny7
    ny9 = nv6 + ny8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nz5, nz8, nz9.
    nz0 = ne5 + ny4
    nz1 = ne3 + ny7
    nz2 = max(nz0, nz1)
    nz3 = nv1 + nv4
    nz4 = nz2 + nz3
    nz5 = max(ny9, nz4)
    nz6 = ep6 + nz5
    nz7 = ny8 + nz3
    nz8 = max(nz6, nz7)
    nz9 = no5 + nz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oa7, oa9.
    oa0 = nn7 + nz9
    oa1 = max(ca5, ee6)
    oa2 = no5 + nz5
    oa3 = no0 + nz8
    oa4 = max(oa2, oa3)
    oa5 = nn7 + oa4
    oa6 = nn5 + nz9
    oa7 = max(oa5, oa6)
    oa8 = oa1 + oa7
    oa9 = max(oa0, oa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ob5, ob7, ob9.
    ob0 = ml7 + oa9
    ob1 = ml7 + oa7
    ob2 = lc4 + oa9
    ob3 = max(ob1, ob2)
    ob4 = i1 + ob3
    ob5 = max(ob0, ob4)
    ob6 = ml5 + ob5
    ob7 = mk8 + ml3
    ob8 = ob3 + ob7
    ob9 = max(ob6, ob8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oc6, oc8, oc9.
    oc0 = eq7 + jm3
    oc1 = kw7 + oc0
    oc2 = eq7 + jm7
    oc3 = eu3 + jm1
    oc4 = max(oc2, oc3)
    oc5 = kw7 + oc4
    oc6 = max(oc0, oc5)
    oc7 = b9 + oc6
    oc8 = max(oc1, oc7)
    oc9 = af1 + mr9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: od7, od9.
    od0 = dj9 + oc9
    od1 = af1 + by6
    od2 = ae6 + mr9
    od3 = ca7 + oc9
    od4 = max(od2, od3)
    od5 = max(od1, od4)
    od6 = max(od0, od5)
    od7 = oc8 + od6
    od8 = max(ca5, dj9)
    od9 = od5 + od8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oe1, oe4, oe7, oe8, oe9.
    oe0 = oc6 + od9
    oe1 = max(od7, oe0)
    oe2 = z9 + oe1
    oe3 = oc8 + od9
    oe4 = max(oe2, oe3)
    oe5 = f0 + nc4
    oe6 = ai0 + nc1
    oe7 = max(oe5, oe6)
    oe8 = max(bb0, bo8)
    oe9 = oe7 + oe8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: of4, of5, of8, of9.
    of0 = d9 + oe8
    of1 = max(dq2, of0)
    of2 = nc4 + of1
    of3 = ai0 + of2
    of4 = max(oe9, of3)
    of5 = ak5 + of4
    of6 = e4 + of4
    of7 = oe7 + of1
    of8 = max(of6, of7)
    of9 = max(a7, al3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: og2, og5, og6, og7, og9.
    og0 = max(bo8, of9)
    og1 = of8 + og0
    og2 = max(of5, og1)
    og3 = j9 + og2
    og4 = ak5 + of8
    og5 = max(og3, og4)
    og6 = oe4 + og5
    og7 = max(h2, di1)
    og8 = lm7 + og7
    og9 = dw5 + og8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oh0, oh1, oh5, oh7, oh8, oh9.
    oh0 = max(e4, ag3)
    oh1 = lm7 + oh0
    oh2 = c6 + dw5
    oh3 = max(lm7, oh2)
    oh4 = og7 + oh3
    oh5 = max(oh1, oh4)
    oh6 = dj9 + oh5
    oh7 = max(og9, oh6)
    oh8 = if1 + oh7
    oh9 = og6 + oh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oi8, oi9.
    oi0 = if1 + oh5
    oi1 = ie8 + oh7
    oi2 = max(oi0, oi1)
    oi3 = og6 + oi2
    oi4 = oe4 + og2
    oi5 = oe1 + og5
    oi6 = max(oi4, oi5)
    oi7 = oh8 + oi6
    oi8 = max(oi3, oi7)
    oi9 = dt6 + oi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oj0, oj5, oj8, oj9.
    oj0 = max(oh9, oi9)
    oj1 = c6 + oh0
    oj2 = max(lm7, oj1)
    oj3 = max(ao5, jt2)
    oj4 = oj2 + oj3
    oj5 = max(oh1, oj4)
    oj6 = el2 + oj5
    oj7 = oh1 + oj3
    oj8 = max(oj6, oj7)
    oj9 = max(am1, by8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ok2, ok4, ok6, ok8, ok9.
    ok0 = max(if3, oj9)
    ok1 = oj8 + ok0
    ok2 = if3 + oj9
    ok3 = oj5 + ok2
    ok4 = max(ok1, ok3)
    ok5 = b9 + ei1
    ok6 = max(o0, ok5)
    ok7 = max(ik3, nw3)
    ok8 = ok6 + ok7
    ok9 = cb0 + ok7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ol1, ol3, ol5, ol8, ol9.
    ol0 = ik3 + nw3
    ol1 = max(ok9, ol0)
    ol2 = ei1 + ol1
    ol3 = max(ok8, ol2)
    ol4 = max(ca7, dt4)
    ol5 = co1 + ol4
    ol6 = max(ii8, mo4)
    ol7 = ol4 + ol6
    ol8 = max(co1, ol7)
    ol9 = cy5 + ol8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: om4, om7, om8, om9.
    om0 = max(ol5, ol9)
    om1 = ol3 + om0
    om2 = ok6 + ol1
    om3 = ol8 + om2
    om4 = max(om1, om3)
    om5 = h2 + om4
    om6 = om0 + om2
    om7 = max(om5, om6)
    om8 = ok4 + om7
    om9 = oj8 + ok2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: on1, on4, on6, on8, on9.
    on0 = om4 + om9
    on1 = max(om8, on0)
    on2 = ap9 + on1
    on3 = om7 + om9
    on4 = max(on2, on3)
    on5 = max(z3, dv2)
    on6 = hf3 + on5
    on7 = hf7 + je9
    on8 = on6 + on7
    on9 = max(hf3, on5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oo9.
    oo0 = hg7 + on9
    oo1 = max(am8, cb0)
    oo2 = max(z9, oo1)
    oo3 = bj7 + oo2
    oo4 = fb0 + oo3
    oo5 = max(ei1, je9)
    oo6 = hf6 + oo5
    oo7 = max(oo4, oo6)
    oo8 = on6 + oo7
    oo9 = max(oo0, oo8)

    # Sums of side lengths: s0+s3+s4+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: op1, op6, op8, op9.
    op0 = max(on8, oo9)
    op1 = k8 + op0
    op2 = bl2 + op1
    op3 = max(fi8, je9)
    op4 = oo9 + op3
    op5 = s0 + an6
    op6 = max(bl2, op5)
    op7 = op4 + op6
    op8 = max(op2, op7)
    op9 = on4 + op8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oq3, oq5, oq8, oq9.
    oq0 = p6 + op6
    oq1 = op1 + oq0
    oq2 = z9 + op8
    oq3 = max(oq1, oq2)
    oq4 = on1 + oq3
    oq5 = max(op9, oq4)
    oq6 = max(at9, dm7)
    oq7 = kg7 + oq6
    oq8 = max(kh0, oq7)
    oq9 = bu5 + oq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: or0, or3, or4, or6, or8, or9.
    or0 = max(kg8, oq9)
    or1 = bq6 + jm3
    or2 = jm7 + mc5
    or3 = max(or1, or2)
    or4 = max(e4, ck0)
    or5 = max(cx8, or4)
    or6 = o0 + or5
    or7 = gr7 + or5
    or8 = max(o0, or7)
    or9 = am9 + or8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ot0, ot5, ot8, ot9.
    ot0 = max(or6, or9)
    ot1 = ma5 + or4
    ot2 = f3 + ma4
    ot3 = max(ak5, ot2)
    ot4 = or4 + ot3
    ot5 = max(ma5, ot4)
    ot6 = s8 + hf3
    ot7 = ot5 + ot6
    ot8 = max(ot1, ot7)
    ot9 = ot0 + ot8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ou0, ou1, ou2, ou9.
    ou0 = or3 + ot9
    ou1 = or0 + ou0
    ou2 = oq5 + ou1
    ou3 = jm7 + ot9
    ou4 = bq6 + ou3
    ou5 = or8 + ot8
    ou6 = ot0 + ot5
    ou7 = max(ou5, ou6)
    ou8 = or3 + ou7
    ou9 = max(ou4, ou8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ov5, ov8, ov9.
    ov0 = or0 + ou9
    ov1 = oq8 + ou0
    ov2 = max(ov0, ov1)
    ov3 = on4 + oq3
    ov4 = ov2 + ov3
    ov5 = max(ou2, ov4)
    ov6 = ep6 + ov5
    ov7 = ou1 + ov3
    ov8 = max(ov6, ov7)
    ov9 = oj0 + ov8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ow6, ow9.
    ow0 = ob9 + ov9
    ow1 = oj0 + ov5
    ow2 = oi8 + ov8
    ow3 = max(ow1, ow2)
    ow4 = ob5 + ob7
    ow5 = ow3 + ow4
    ow6 = max(ow0, ow5)
    ow7 = bg9 + ow6
    ow8 = ov9 + ow4
    ow9 = max(ow7, ow8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ox0, ox7, ox9.
    ox0 = ma0 + ow9
    ox1 = kk5 + ox0
    ox2 = lz7 + ow9
    ox3 = ma0 + ow6
    ox4 = max(ox2, ox3)
    ox5 = ip5 + kk3
    ox6 = ax4 + kk5
    ox7 = max(ox5, ox6)
    ox8 = ox4 + ox7
    ox9 = max(ox1, ox8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oy0, oy4, oy5, oy6, oy9.
    oy0 = max(r9, cg9)
    oy1 = bp1 + of4
    oy2 = max(of8, oy1)
    oy3 = max(e4, gi0)
    oy4 = oy2 + oy3
    oy5 = da8 + oy4
    oy6 = max(ae3, ep1)
    oy7 = of4 + oy3
    oy8 = max(oy2, oy7)
    oy9 = da8 + oy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oz2, oz5, oz7, oz8, oz9.
    oz0 = max(oy4, oy9)
    oz1 = oy6 + oz0
    oz2 = max(oy5, oz1)
    oz3 = am9 + oz2
    oz4 = oy5 + oy6
    oz5 = max(oz3, oz4)
    oz6 = max(bg9, ii8)
    oz7 = v0 + oz6
    oz8 = max(at7, bn7)
    oz9 = h2 + oz6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pa0, pa2, pa4, pa7, pa9.
    pa0 = max(co1, oz9)
    pa1 = oz8 + pa0
    pa2 = max(oz7, pa1)
    pa3 = max(ap9, ha6)
    pa4 = max(da8, pa3)
    pa5 = bp1 + pa4
    pa6 = da8 + pa3
    pa7 = max(pa5, pa6)
    pa8 = max(bb2, bt7)
    pa9 = max(ar6, pa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pb0, pb2, pb4, pb6, pb8, pb9.
    pb0 = max(dj1, pa9)
    pb1 = max(b2, i9)
    pb2 = pb0 + pb1
    pb3 = ge8 + pb2
    pb4 = pa7 + pb3
    pb5 = o0 + pa4
    pb6 = pb2 + pb5
    pb7 = dj1 + pa9
    pb8 = pb1 + pb7
    pb9 = max(v6, cd3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pc6, pc8, pc9.
    pc0 = max(cb3, pb9)
    pc1 = pb2 + pc0
    pc2 = max(pb8, pc1)
    pc3 = v1 + pb0
    pc4 = max(pc2, pc3)
    pc5 = pa7 + pc4
    pc6 = max(pb6, pc5)
    pc7 = max(pb4, pc6)
    pc8 = o0 + pc7
    pc9 = max(c3, q7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pd0, pd1, pd5, pd9.
    pd0 = pc8 + pc9
    pd1 = pa2 + pd0
    pd2 = max(cr1, ge8)
    pd3 = pc9 + pd2
    pd4 = max(cu6, pd3)
    pd5 = pd4 + pc6
    pd6 = v0 + pa0
    pd7 = max(bo7, bu1)
    pd8 = pa2 + pd7
    pd9 = max(pd6, pd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pe1, pe4, pe5, pe8, pe9.
    pe0 = pd5 + pd9
    pe1 = max(pd1, pe0)
    pe2 = z4 + pe1
    pe3 = pd0 + pd9
    pe4 = max(pe2, pe3)
    pe5 = oz5 + pe4
    pe6 = max(ah7, at9)
    pe7 = hq6 + pe6
    pe8 = max(o0, pe7)
    pe9 = by1 + pe8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pf0, pf4, pf6, pf7, pf9.
    pf0 = max(lh6, pe9)
    pf1 = max(cy5, lt2)
    pf2 = ch5 + pf1
    pf3 = cy5 + lt2
    pf4 = max(pf2, pf3)
    pf5 = o0 + mo8
    pf6 = pf4 + pf5
    pf7 = pf1 + pf5
    pf8 = ge0 + mo8
    pf9 = max(mp0, pf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pg5, pg8, pg9.
    pg0 = max(m6, pf9)
    pg1 = pf4 + pg0
    pg2 = max(pf7, pg1)
    pg3 = max(x2, ep1)
    pg4 = pg2 + pg3
    pg5 = max(pf6, pg4)
    pg6 = z9 + pg5
    pg7 = pf6 + pg3
    pg8 = max(pg6, pg7)
    pg9 = pf0 + pg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ph0, ph9.
    ph0 = pe5 + pg9
    ph1 = pe8 + pg8
    ph2 = pf0 + pg5
    ph3 = max(ph1, ph2)
    ph4 = pe5 + ph3
    ph5 = oz5 + pe1
    ph6 = oz2 + pe4
    ph7 = max(ph5, ph6)
    ph8 = pg9 + ph7
    ph9 = max(ph4, ph8)

    # Sums of side lengths: s0+s1+s2+s2+s3+s3+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pi1, pi4, pi5, pi8, pi9.
    pi0 = bw6 + ph9
    pi1 = max(ph0, pi0)
    pi2 = b4 + bf4
    pi3 = eg0 + fd9
    pi4 = max(pi2, pi3)
    pi5 = max(li6, pi4)
    pi6 = max(e8, bk0)
    pi7 = max(c8, bf0)
    pi8 = pi6 + pi7
    pi9 = max(pi6, pi7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pj1, pj5, pj7, pj9.
    pj0 = bi2 + pi9
    pj1 = max(pi8, pj0)
    pj2 = pi5 + pj1
    pj3 = h3 + pi4
    pj4 = b9 + pi5
    pj5 = max(pj3, pj4)
    pj6 = pi9 + pj5
    pj7 = max(pj2, pj6)
    pj8 = v7 + hq9
    pj9 = max(o0, pj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pk7, pk9.
    pk0 = hp1 + pj9
    pk1 = no3 + pk0
    pk2 = v7 + hp1
    pk3 = ho9 + pj9
    pk4 = max(pk2, pk3)
    pk5 = no3 + pk4
    pk6 = no0 + pk0
    pk7 = max(pk5, pk6)
    pk8 = ag5 + pk7
    pk9 = max(pk1, pk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pl5, pl8, pl9.
    pl0 = pj7 + pk9
    pl1 = h2 + pj7
    pl2 = pj1 + pj5
    pl3 = max(pl1, pl2)
    pl4 = pk7 + pl3
    pl5 = max(pl0, pl4)
    pl6 = u9 + pl5
    pl7 = pk9 + pl3
    pl8 = max(pl6, pl7)
    pl9 = pi1 + pl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pm0, pm7, pm9.
    pm0 = oy0 + pl9
    pm1 = ox9 + pm0
    pm2 = pi1 + pl5
    pm3 = ph9 + pl8
    pm4 = max(pm2, pm3)
    pm5 = oy0 + pm4
    pm6 = max(pl9, pm5)
    pm7 = ox0 + ox7
    pm8 = pm6 + pm7
    pm9 = max(pm1, pm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pn5, pn8, pn9.
    pn0 = he8 + pm9
    pn1 = b2 + pm9
    pn2 = pm0 + pm7
    pn3 = max(pn1, pn2)
    pn4 = he5 + pn3
    pn5 = max(pn0, pn4)
    pn6 = dv2 + pn5
    pn7 = he8 + pn3
    pn8 = max(pn6, pn7)
    pn9 = ee5 + pn8

    # Sums of side lengths: s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # The first convex output is po7 and the second is po5.
    # Used in later blocks: po5, po7.
    po0 = c3 + q7
    po1 = max(ct4, po0)
    po2 = max(jg7, po1)
    po3 = ee5 + pn5
    po4 = ee2 + pn8
    po5 = max(po3, po4)
    po6 = po2 + po5
    po7 = max(pn9, po6)

    # output: L = A - B, the only subtraction
    L = po7 - po5
    return L
