# L11-DC-001: computes L_11
# Model: DC. Gates: 26691 (+: 15599, -: 1, max: 11091, min: 0). Depth: 81
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L11(s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10):
    # Sums of side lengths: s0+s1, s1+s9, s7+s10, s1+s7+s9+s10, s6+s7, s0+s6+s7, s1+s6, s1+s2+s6, s1+s3.
    # Take maxima of the preceding terms.
    # Used in later blocks: a0, a1, a2, a3, a4, a5, a6, a7, a8, a9.
    a0 = s0 + s1
    a1 = s1 + s9
    a2 = s7 + s10
    a3 = a1 + a2
    a4 = max(a0, a3)
    a5 = s6 + s7
    a6 = s0 + a5
    a7 = s1 + s6
    a8 = s2 + a7
    a9 = s1 + s3

    # Sums of side lengths: s1+s3+s4, s1+s7, s1+s2+s7, s5+s7, s0+s5+s7.
    # Take maxima of the preceding terms.
    # Used in later blocks: b0, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s4 + a9
    b1 = max(a8, b0)
    b2 = max(a6, b1)
    b3 = s1 + s7
    b4 = s2 + b3
    b5 = s5 + s7
    b6 = s0 + b5
    b7 = max(b0, b6)
    b8 = max(b4, b7)
    b9 = max(b2, b8)

    # Sums of side lengths: s2+s4, s1+s2+s4, s0+s5, s0+s5+s6, s3+s8, s4+s5, s3+s4+s5+s8, s1+s2+s9, s1+s2+s8+s9.
    # Take maxima of the preceding terms.
    # Used in later blocks: c0, c1, c2, c3, c4, c5, c6, c7, c8, c9.
    c0 = s2 + s4
    c1 = s1 + c0
    c2 = s0 + s5
    c3 = s6 + c2
    c4 = s3 + s8
    c5 = s4 + s5
    c6 = c4 + c5
    c7 = max(c3, c6)
    c8 = s2 + a1
    c9 = s8 + c8

    # Sums of side lengths: s4+s6+s7, s3+s4+s6+s7+s8, s0+s4, s0+s4+s10, s3+s10, s2+s5, s2+s3+s5+s10.
    # Take maxima of the preceding terms.
    # Used in later blocks: d0, d1, d3, d4, d5, d6, d7, d8, d9.
    d0 = s4 + a5
    d1 = c4 + d0
    d2 = max(c9, d1)
    d3 = s0 + s4
    d4 = s10 + d3
    d5 = s3 + s10
    d6 = s2 + s5
    d7 = d5 + d6
    d8 = max(d4, d7)
    d9 = max(d2, d8)

    # Sums of side lengths: s2+s4+s5, s2+s4+s5+s6, s2+s9, s0+s2+s9, s0+s3+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: e1, e2, e3, e4, e5, e6, e7, e8, e9.
    e0 = max(c7, d9)
    e1 = max(c1, e0)
    e2 = b9 + e1
    e3 = b2 + b8
    e4 = s5 + c0
    e5 = s6 + e4
    e6 = s2 + s9
    e7 = s0 + e6
    e8 = s0 + c4
    e9 = max(e7, e8)

    # Sums of side lengths: s2+s8, s5+s9, s2+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: f3, f6, f7, f8, f9.
    f0 = max(e5, e9)
    f1 = b9 + f0
    f2 = max(e3, f1)
    f3 = max(e2, f2)
    f4 = a4 + f3
    f5 = e1 + f2
    f6 = max(f4, f5)
    f7 = s2 + s8
    f8 = s5 + s9
    f9 = f7 + f8

    # Sums of side lengths: s3+s4+s5+s10, s0+s9, s0+s7+s9, s0+s7+s9+s10, s1+s2+s7+s10, s9+s10, s4+s8, s4+s8+s9+s10.
    # Take maxima of the preceding terms.
    # Used in later blocks: g0, g1, g2, g3, g4, g5, g6, g7, g8, g9.
    g0 = c5 + d5
    g1 = max(f9, g0)
    g2 = s0 + s9
    g3 = s7 + g2
    g4 = s10 + g3
    g5 = max(d7, g4)
    g6 = s10 + b4
    g7 = s9 + s10
    g8 = s4 + s8
    g9 = g7 + g8

    # Sums of side lengths: s4+s5+s8+s9+s10, s2+s3+s4, s2+s3+s4+s9, s2+s3+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: h0, h2, h5, h6, h7, h8, h9.
    h0 = s5 + g9
    h1 = max(g6, h0)
    h2 = max(g5, h1)
    h3 = g1 + h2
    h4 = g5 + h1
    h5 = max(h3, h4)
    h6 = s3 + c0
    h7 = s9 + h6
    h8 = c4 + d6
    h9 = max(h7, h8)

    # Sums of side lengths: s0+s2, s6+s8, s5+s6+s8, s1+s5+s6+s8, s0+s1+s2+s5+s6+s8, s3+s9, s4+s10, s3+s4+s9+s10.
    # Combine sums used by the two convex outputs.
    # Used in later blocks: i0, i1, i2, i3, i4, i5, i6, i7, i8, i9.
    i0 = a6 + h9
    i1 = e7 + i0
    i2 = s0 + s2
    i3 = s6 + s8
    i4 = s5 + i3
    i5 = s1 + i4
    i6 = i2 + i5
    i7 = s3 + s9
    i8 = s4 + s10
    i9 = i7 + i8

    # Sums of side lengths: s3+s4+s7+s9+s10, s0+s1+s2+s3+s4+s5+s6+s7+s8+s9+s10, s1+s4+s7+s10, s1+s4+s6+s7+s10, s1+s2+s4+s5+s6+s7+s8+s9+s10, s0+s2+s8, s5+s10, s1+s5+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: j0, j1, j2, j3, j4, j5, j6, j7, j8, j9.
    j0 = s7 + i9
    j1 = i6 + j0
    j2 = max(i1, j1)
    j3 = b3 + i8
    j4 = s6 + j3
    j5 = f9 + j4
    j6 = j2 + j5
    j7 = s8 + i2
    j8 = s5 + s10
    j9 = a1 + j8

    # Sums of side lengths: s6+s9, s2+s5+s6+s9, s1+s8, s1+s4+s8+s10, s1+s4+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: k0, k2, k3, k4, k5, k6, k7, k8, k9.
    k0 = max(j7, j9)
    k1 = j6 + k0
    k2 = h5 + k1
    k3 = h2 + k1
    k4 = s6 + s9
    k5 = d6 + k4
    k6 = i0 + k5
    k7 = s1 + s8
    k8 = i8 + k7
    k9 = s7 + k8

    # Sums of side lengths: s1+s2+s5, s1+s4+s6, s1+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: l1, l2, l3, l9.
    l0 = k6 + k9
    l1 = s1 + d6
    l2 = s4 + a7
    l3 = s7 + l2
    l4 = max(l1, l3)
    l5 = j2 + l4
    l6 = max(l0, l5)
    l7 = k0 + l6
    l8 = max(j6, l7)
    l9 = h5 + l8

    # Sums of side lengths: s3+s5+s8+s9, s3+s5+s8+s9+s10, s7+s8, s6+s7+s8+s9, s3+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: m0, m1, m2, m4, m5, m6, m7, m8, m9.
    m0 = max(k3, l9)
    m1 = c4 + f8
    m2 = s10 + m1
    m3 = m0 + m2
    m4 = max(k2, m3)
    m5 = s7 + s8
    m6 = k4 + m5
    m7 = d5 + m6
    m8 = m4 + m7
    m9 = max(g1, g4)

    # Sums of side lengths: s3+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: n0, n5, n6, n7, n9.
    n0 = m8 + m9
    n1 = m0 + m7
    n2 = max(m4, n1)
    n3 = m9 + n2
    n4 = max(m8, n3)
    n5 = s3 + m6
    n6 = max(g0, g6)
    n7 = max(n5, n6)
    n8 = n4 + n7
    n9 = max(n0, n8)

    # Sums of side lengths: s1+s5+s7+s10, s1+s3+s7+s10, s4+s5+s6+s8, s4+s5+s6+s8+s9, s1+s3+s4+s5+s6+s7+s8+s9+s10, s3+s7, s3+s5+s6+s7+s8, s3+s6, s3+s6+s7+s10, s3+s4+s6+s7+s10.
    # Used in later blocks: o0, o1, o2, o3, o4, o5, o6, o7, o8, o9.
    o0 = b3 + j8
    o1 = a2 + a9
    o2 = c5 + i3
    o3 = s9 + o2
    o4 = o1 + o3
    o5 = s3 + s7
    o6 = i4 + o5
    o7 = s3 + s6
    o8 = a2 + o7
    o9 = s4 + o8

    # Sums of side lengths: s4+s9, s2+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: p0, p2, p3, p4, p5, p6, p7, p9.
    p0 = max(o6, o9)
    p1 = f9 + p0
    p2 = max(o4, p1)
    p3 = s4 + s9
    p4 = d6 + p3
    p5 = max(a3, p4)
    p6 = p2 + p5
    p7 = o0 + p6
    p8 = p0 + p5
    p9 = max(p2, p8)

    # Sums of side lengths: s2+s7, s2+s6+s7+s8, s2+s6+s7+s8+s9, s1+s6+s7+s9, s2+s10, s2+s4+s5+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: q1, q2, q3, q4, q6, q7, q8, q9.
    q0 = o0 + p9
    q1 = max(p6, q0)
    q2 = s2 + s7
    q3 = i3 + q2
    q4 = s9 + q3
    q5 = q1 + q4
    q6 = max(p7, q5)
    q7 = a1 + a5
    q8 = s2 + s10
    q9 = c5 + q8

    # Sums of side lengths: s1+s7+s8+s10, s1+s6+s7+s8+s10, s3+s4+s5+s9+s10, s0+s1+s10, s3+s5+s7+s8, s0+s1+s3+s5+s7+s8+s10, s0+s3+s7.
    # Take maxima of the preceding terms.
    # Used in later blocks: r0, r1, r2, r3, r4, r5, r6, r7, r8, r9.
    r0 = max(e8, q9)
    r1 = max(q7, r0)
    r2 = a2 + k7
    r3 = s6 + r2
    r4 = s9 + g0
    r5 = max(r3, r4)
    r6 = s10 + a0
    r7 = b5 + c4
    r8 = r6 + r7
    r9 = s0 + o5

    # Sums of side lengths: s0+s3+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: t0, t2, t4, t6, t8, t9.
    t0 = max(o0, r9)
    t1 = j9 + t0
    t2 = max(r8, t1)
    t3 = r5 + t2
    t4 = max(a3, q9)
    t5 = r5 + t4
    t6 = max(o4, t5)
    t7 = t0 + t6
    t8 = max(t3, t7)
    t9 = s0 + i7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: u3, u4, u5, u7, u9.
    u0 = t8 + t9
    u1 = t2 + t6
    u2 = max(u0, u1)
    u3 = m2 + u2
    u4 = r1 + u3
    u5 = q6 + u4
    u6 = m2 + t8
    u7 = max(u2, u6)
    u8 = r1 + u7
    u9 = max(u3, u8)

    # Sums of side lengths: s0+s3+s10, s2+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: v0, v5, v6, v9.
    v0 = s0 + d5
    v1 = q6 + v0
    v2 = p7 + q4
    v3 = max(v1, v2)
    v4 = u9 + v3
    v5 = max(u5, v4)
    v6 = s2 + d0
    v7 = v5 + v6
    v8 = u4 + v3
    v9 = max(v7, v8)

    # Sums of side lengths: s2+s6+s7+s10, s2+s6+s7+s8+s10, s2+s3+s4+s10, s3+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: w0, w1, w2, w3, w5, w6, w7, w8, w9.
    w0 = a5 + q8
    w1 = s8 + w0
    w2 = c0 + d5
    w3 = max(a3, w2)
    w4 = max(w1, w3)
    w5 = max(g0, q4)
    w6 = w4 + w5
    w7 = w1 + w3
    w8 = c5 + i7
    w9 = w4 + w8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: x1, x3, x5, x6, x9.
    x0 = max(w7, w9)
    x1 = max(w6, x0)
    x2 = w1 + x1
    x3 = w5 + x0
    x4 = max(x2, x3)
    x5 = v9 + x4
    x6 = n9 + x5
    x7 = v5 + x4
    x8 = v9 + x1
    x9 = max(x7, x8)

    # Sums of side lengths: s1+s2+s7+s9, s3+s6+s7+s8+s10, s1+s2+s10, s1+s2+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: y0, y2, y3, y4, y5, y6, y7, y8, y9.
    y0 = n0 + n7
    y1 = x9 + y0
    y2 = max(x6, y1)
    y3 = s9 + b4
    y4 = s8 + o8
    y5 = s1 + q8
    y6 = s9 + y5
    y7 = max(w8, y6)
    y8 = max(y4, y7)
    y9 = max(y3, y8)

    # Sums of side lengths: s2+s3+s8+s9, s6+s10, s4+s5+s6+s10, s4+s5+s6+s7+s10, s2+s3+s4+s5+s6+s7+s8+s9+s10, s1+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: z0, z1, z2, z3, z4, z5, z7, z8, z9.
    z0 = f7 + i7
    z1 = s6 + s10
    z2 = c5 + z1
    z3 = s7 + z2
    z4 = z0 + z3
    z5 = max(q9, y4)
    z6 = z5 + z5
    z7 = max(z4, z6)
    z8 = a2 + a7
    z9 = max(w8, z8)

    # Sums of side lengths: s1+s5+s6+s10, s1+s4+s5, s1+s4+s5+s10, s1+s4+s5+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aa0, aa1, aa2, aa3, aa4, aa5, aa6, aa7, aa8, aa9.
    aa0 = max(j7, z9)
    aa1 = a7 + j8
    aa2 = max(f9, aa1)
    aa3 = n5 + aa2
    aa4 = aa0 + aa3
    aa5 = p6 + aa4
    aa6 = s1 + c5
    aa7 = s10 + aa6
    aa8 = m6 + aa7
    aa9 = max(q3, w8)

    # Sums of side lengths: s4+s5+s9+s10, s5+s6+s7+s9, s1+s5+s8+s10, s3+s4+s5+s7, s1+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ab0, ab1, ab2, ab4, ab5, ab6, ab7, ab8, ab9.
    ab0 = f8 + i8
    ab1 = a5 + f8
    ab2 = max(ab0, ab1)
    ab3 = aa9 + ab2
    ab4 = max(aa8, ab3)
    ab5 = aa5 + ab4
    ab6 = j8 + k7
    ab7 = max(e7, ab6)
    ab8 = c5 + o5
    ab9 = a7 + g7

    # Sums of side lengths: s0+s7+s8, s0+s6+s7+s8, s0+s1+s2+s6+s7+s8+s10, s0+s2+s10, s1+s3+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ac0, ac1, ac2, ac3, ac5, ac6, ac8, ac9.
    ac0 = max(ab8, ab9)
    ac1 = s0 + m5
    ac2 = s6 + ac1
    ac3 = y5 + ac2
    ac4 = max(g0, q7)
    ac5 = s10 + i2
    ac6 = max(z8, ac5)
    ac7 = ac4 + ac6
    ac8 = max(ac3, ac7)
    ac9 = s5 + a9

    # Sums of side lengths: s1+s3+s5+s6, s4+s7+s8+s9, s1+s3+s4+s5+s6+s7+s8+s9, s0+s1+s2+s3+s4+s5+s6+s7+s8+s9, s0+s1+s2+s6+s7+s9, s0+s3+s5, s0+s2+s3+s5, s0+s2+s3+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ad0, ad1, ad2, ad3, ad4, ad5, ad6, ad7, ad8, ad9.
    ad0 = s6 + ac9
    ad1 = m5 + p3
    ad2 = ad0 + ad1
    ad3 = i2 + ad2
    ad4 = i2 + q7
    ad5 = s3 + c2
    ad6 = s2 + ad5
    ad7 = a5 + ad6
    ad8 = max(ad4, ad7)
    ad9 = z8 + ad8

    # Sums of side lengths: s0+s1+s9, s1+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ae1, ae2, ae3, ae4, ae5, ae6, ae9.
    ae0 = max(ad3, ad9)
    ae1 = ac8 + ae0
    ae2 = ac0 + ae1
    ae3 = s1 + g2
    ae4 = ae2 + ae3
    ae5 = k7 + z1
    ae6 = max(e7, ae5)
    ae7 = ac6 + ae0
    ae8 = ac8 + ad8
    ae9 = max(ae7, ae8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: af3, af5, af6, af7, af9.
    af0 = ab8 + ae9
    af1 = max(ae1, af0)
    af2 = ae3 + af1
    af3 = max(ae2, af2)
    af4 = ae6 + af3
    af5 = max(ae4, af4)
    af6 = ab7 + af5
    af7 = ab5 + af6
    af8 = ab7 + af3
    af9 = max(af5, af8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ag0, ag9.
    ag0 = ab5 + af9
    ag1 = aa5 + ab2
    ag2 = p9 + aa4
    ag3 = max(n5, aa2)
    ag4 = aa0 + ag3
    ag5 = max(aa3, ag4)
    ag6 = p6 + ag5
    ag7 = max(ag2, ag6)
    ag8 = ab4 + ag7
    ag9 = max(ag1, ag8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ah4, ah5, ah6, ah9.
    ah0 = af6 + ag9
    ah1 = max(ag0, ah0)
    ah2 = ac5 + ah1
    ah3 = max(af7, ah2)
    ah4 = z7 + ah3
    ah5 = y9 + ah4
    ah6 = y2 + ah5
    ah7 = z5 + ah3
    ah8 = z7 + ah1
    ah9 = max(ah7, ah8)

    # Sums of side lengths: s0+s4+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ai4, ai5, ai8, ai9.
    ai0 = y9 + ah9
    ai1 = max(ah4, ai0)
    ai2 = x5 + y0
    ai3 = ai1 + ai2
    ai4 = max(ah6, ai3)
    ai5 = s0 + g8
    ai6 = ai4 + ai5
    ai7 = ah5 + ai2
    ai8 = max(ai6, ai7)
    ai9 = p0 + ac5

    # Sums of side lengths: s0+s2+s3+s5+s6+s7+s8, s0+s5+s9, s0+s5+s6+s9, s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aj0, aj1, aj2, aj3, aj4, aj5, aj6, aj7, aj8, aj9.
    aj0 = max(p2, ai9)
    aj1 = af6 + aj0
    aj2 = a6 + h8
    aj3 = s9 + c2
    aj4 = s6 + aj3
    aj5 = b5 + i3
    aj6 = max(aj4, aj5)
    aj7 = h6 + aj6
    aj8 = max(aj2, aj7)
    aj9 = max(r2, ac5)

    # Sums of side lengths: s2+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ak1, ak4, ak5, ak8, ak9.
    ak0 = aj8 + aj9
    ak1 = max(v0, v6)
    ak2 = aj8 + ak1
    ak3 = max(j1, ak2)
    ak4 = max(ak0, ak3)
    ak5 = c5 + f7
    ak6 = ak4 + ak5
    ak7 = aj9 + ak3
    ak8 = max(ak6, ak7)
    ak9 = max(o0, ac5)

    # Sums of side lengths: s4+s5+s8+s10, s3+s4+s5+s8+s10, s2+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: al0, al1, al2, al3, al4, al5, al6, al9.
    al0 = max(v6, ak9)
    al1 = ak8 + al0
    al2 = g8 + j8
    al3 = s3 + al2
    al4 = max(o6, al3)
    al5 = k4 + q2
    al6 = max(c6, al5)
    al7 = max(ac5, al6)
    al8 = al4 + al7
    al9 = max(o4, al8)

    # Sums of side lengths: s0+s7+s8+s10, s3+s5+s6+s8, s0+s3+s5+s6+s7+s8+s9+s10, s0+s5+s8, s1+s2+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: am0, am1, am2, am3, am4, am5, am6, am7, am8, am9.
    am0 = al1 + al9
    am1 = aj1 + am0
    am2 = s10 + ac1
    am3 = max(f9, am2)
    am4 = s3 + i4
    am5 = g4 + am4
    am6 = s8 + c2
    am7 = max(a6, am6)
    am8 = s8 + b4
    am9 = am7 + am8

    # Sums of side lengths: s2+s7+s9+s10, s2+s6+s7+s9+s10, s3+s6+s7+s9, s3+s6+s7+s9+s10, s1+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: an0, an1, an2, an3, an4, an5, an6, an7, an8, an9.
    an0 = max(am5, am9)
    an1 = am3 + an0
    an2 = a2 + e6
    an3 = s6 + an2
    an4 = an1 + an3
    an5 = a5 + i7
    an6 = s10 + an5
    an7 = max(ak5, an6)
    an8 = s8 + j9
    an9 = max(l3, an8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ao1, ao2, ao3, ao4, ao9.
    ao0 = m2 + an9
    ao1 = max(j5, ao0)
    ao2 = an7 + ao1
    ao3 = an4 + ao2
    ao4 = am1 + ao3
    ao5 = al1 + al4
    ao6 = ak4 + al0
    ao7 = max(ak8, ao6)
    ao8 = al9 + ao7
    ao9 = max(ao5, ao8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ap6, ap8, ap9.
    ap0 = aj1 + ao9
    ap1 = p0 + af6
    ap2 = af9 + aj0
    ap3 = max(ap1, ap2)
    ap4 = am0 + ap3
    ap5 = max(ap0, ap4)
    ap6 = ao3 + ap5
    ap7 = an7 + an9
    ap8 = max(ao1, ap7)
    ap9 = an4 + ap8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aq7, aq9.
    aq0 = am3 + am7
    aq1 = max(an0, aq0)
    aq2 = an3 + aq1
    aq3 = max(an1, aq2)
    aq4 = ao2 + aq3
    aq5 = max(ap9, aq4)
    aq6 = am1 + aq5
    aq7 = max(ap6, aq6)
    aq8 = c6 + aq7
    aq9 = max(ao4, aq8)

    # Sums of side lengths: s0+s3+s4+s5+s6+s8+s10, s1+s4+s5+s6, s2+s7+s8+s10, s1+s2+s4+s5+s6+s7+s8+s10, s3+s6+s8+s10, s3+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ar0, ar1, ar2, ar3, ar4, ar6, ar7, ar8, ar9.
    ar0 = e8 + z2
    ar1 = s6 + aa6
    ar2 = a2 + f7
    ar3 = ar1 + ar2
    ar4 = max(ar0, ar3)
    ar5 = v0 + ar4
    ar6 = max(j1, ar5)
    ar7 = d5 + i3
    ar8 = s9 + ar7
    ar9 = ar4 + ar8

    # Sums of side lengths: s2+s6+s8+s9, s2+s4+s6+s10, s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: at0, at3, at6, at7, at8, at9.
    at0 = max(ar6, ar9)
    at1 = am8 + at0
    at2 = ar6 + ar8
    at3 = e6 + i3
    at4 = max(g6, at3)
    at5 = at0 + at4
    at6 = max(at2, at5)
    at7 = max(at1, at6)
    at8 = c0 + z1
    at9 = f8 + m5

    # Sums of side lengths: s3+s5+s7+s8+s9, s2+s4+s6+s9, s3+s7+s9+s10, s3+s5+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: au0, au1, au2, au3, au4, au5, au7, au8, au9.
    au0 = s3 + at9
    au1 = max(at8, au0)
    au2 = c0 + k4
    au3 = g7 + o5
    au4 = s5 + au3
    au5 = max(au2, au4)
    au6 = au5 + au5
    au7 = max(z4, au6)
    au8 = au1 + au7
    au9 = at0 + au8

    # Sums of side lengths: s2+s4+s7+s8, s0+s2+s3+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: av1, av3, av6, av7, av8, av9.
    av0 = au1 + au5
    av1 = max(au7, av0)
    av2 = at6 + av1
    av3 = max(au9, av2)
    av4 = ai5 + av3
    av5 = at6 + au8
    av6 = max(av4, av5)
    av7 = at7 + av6
    av8 = c0 + m5
    av9 = t9 + av8

    # Sums of side lengths: s1+s2+s4+s5+s6+s8+s9+s10, s2+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aw1, aw3, aw4, aw5, aw6, aw7, aw8, aw9.
    aw0 = max(r8, av9)
    aw1 = max(j9, ai5)
    aw2 = aw0 + aw1
    aw3 = max(j1, aw2)
    aw4 = k5 + k8
    aw5 = aw3 + aw4
    aw6 = max(ac5, at3)
    aw7 = aw0 + aw4
    aw8 = s2 + i4
    aw9 = max(q9, aw8)

    # Sums of side lengths: s2+s3+s4+s7, s4+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ax1, ax3, ax4, ax5, ax6, ax7, ax8, ax9.
    ax0 = aw3 + aw9
    ax1 = max(aw7, ax0)
    ax2 = aw6 + ax1
    ax3 = max(aw5, ax2)
    ax4 = ae6 + ax3
    ax5 = s7 + h6
    ax6 = s10 + ad1
    ax7 = max(e9, m6)
    ax8 = max(ax6, ax7)
    ax9 = max(ax5, ax8)

    # Sums of side lengths: s2+s4+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ay0, ay2, ay6, ay7, ay8, ay9.
    ay0 = c0 + i3
    ay1 = max(ar8, ay0)
    ay2 = max(ab6, ac5)
    ay3 = max(av8, ay2)
    ay4 = ay1 + ay3
    ay5 = ay1 + ay1
    ay6 = max(z4, ay5)
    ay7 = max(ay4, ay6)
    ay8 = ay0 + ay7
    ay9 = ay3 + ay6

    # Sums of side lengths: s2+s6+s8+s10, s2+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: az0, az1, az2, az3, az4, az5, az6, az9.
    az0 = max(ay8, ay9)
    az1 = ax9 + az0
    az2 = ax4 + az1
    az3 = i3 + q8
    az4 = s9 + az3
    az5 = az2 + az4
    az6 = av7 + az5
    az7 = at7 + av3
    az8 = at0 + av6
    az9 = max(az7, az8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ba0, ba9.
    ba0 = az5 + az9
    ba1 = ax1 + az1
    ba2 = ax9 + ay7
    ba3 = max(az0, ba2)
    ba4 = ax3 + ba3
    ba5 = max(ba1, ba4)
    ba6 = az4 + ba5
    ba7 = ae6 + ba6
    ba8 = max(az2, ba7)
    ba9 = av7 + ba8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bb4, bb9.
    bb0 = max(ba0, ba9)
    bb1 = ab8 + bb0
    bb2 = max(az6, bb1)
    bb3 = aq9 + bb2
    bb4 = d1 + bb3
    bb5 = aq9 + bb0
    bb6 = aq7 + bb2
    bb7 = max(bb5, bb6)
    bb8 = d1 + bb7
    bb9 = max(bb3, bb8)

    # Sums of side lengths: s0+s4+s9, s4+s6+s8+s9, s3+s4+s6+s8+s9, s4+s6+s7+s9, s3+s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bc0, bc2, bc3, bc4, bc5, bc6, bc7, bc8, bc9.
    bc0 = s4 + g2
    bc1 = bb9 + bc0
    bc2 = max(bb4, bc1)
    bc3 = g8 + k4
    bc4 = s3 + bc3
    bc5 = max(g4, bc4)
    bc6 = max(ab8, bc5)
    bc7 = a5 + p3
    bc8 = c4 + bc7
    bc9 = max(d4, bc8)

    # Sums of side lengths: s1+s2+s5+s6, s1+s2+s3+s4+s5+s6+s7+s9+s10, s1+s2+s6+s9, s1+s2+s6+s9+s10, s1+s2+s5+s9, s1+s2+s6+s7, s3+s4+s6+s9, s3+s4+s6+s9+s10.
    # Take maxima of the preceding terms.
    # Used in later blocks: bd0, bd1, bd2, bd3, bd4, bd5, bd6, bd7, bd8, bd9.
    bd0 = s6 + l1
    bd1 = j0 + bd0
    bd2 = s6 + c8
    bd3 = s10 + bd2
    bd4 = s9 + l1
    bd5 = s6 + b4
    bd6 = max(bd4, bd5)
    bd7 = max(bd3, bd6)
    bd8 = o7 + p3
    bd9 = s10 + bd8

    # Sums of side lengths: s0+s7+s8+s9, s2+s3+s7+s9, s2+s3+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: be1, be2, be4, be5, be7, be8, be9.
    be0 = bd7 + bd9
    be1 = max(bd1, be0)
    be2 = d4 + be1
    be3 = d4 + bd7
    be4 = max(be1, be3)
    be5 = g2 + m5
    be6 = be4 + be5
    be7 = max(be2, be6)
    be8 = i7 + q2
    be9 = s6 + be8

    # Sums of side lengths: s3+s4+s6+s7+s9, s0+s8+s9, s0+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bf1, bf3, bf5, bf6, bf7, bf8, bf9.
    bf0 = be7 + be9
    bf1 = d0 + i7
    bf2 = be4 + bf1
    bf3 = max(be7, bf2)
    bf4 = h8 + bf3
    bf5 = max(bf0, bf4)
    bf6 = d1 + bf5
    bf7 = s8 + g2
    bf8 = s10 + bf7
    bf9 = max(w8, bf8)

    # Sums of side lengths: s2+s3+s6+s7+s8, s1+s4+s5+s8, s0+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bg0, bg2, bg4, bg5, bg6, bg7, bg8, bg9.
    bg0 = s3 + q3
    bg1 = bf3 + bg0
    bg2 = max(bf5, bg1)
    bg3 = bf9 + bg2
    bg4 = max(bf6, bg3)
    bg5 = c5 + k7
    bg6 = s0 + z1
    bg7 = max(w2, bg6)
    bg8 = max(be5, bg7)
    bg9 = max(bg5, bg8)

    # Sums of side lengths: s1+s2+s3, s3+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bh0, bh1, bh2, bh3, bh5, bh6, bh7, bh8, bh9.
    bh0 = max(l3, bg9)
    bh1 = bg4 + bh0
    bh2 = bc9 + bh1
    bh3 = bc6 + bh2
    bh4 = bc2 + bh3
    bh5 = ai8 + bh4
    bh6 = s2 + a9
    bh7 = s3 + d0
    bh8 = max(bh6, bh7)
    bh9 = ai4 + bh4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bi9.
    bi0 = bb9 + bh3
    bi1 = bg2 + bh0
    bi2 = max(bg4, bi1)
    bi3 = bc9 + bi2
    bi4 = max(bh1, bi3)
    bi5 = bc6 + bi4
    bi6 = max(bh2, bi5)
    bi7 = bc2 + bi6
    bi8 = max(bi0, bi7)
    bi9 = ai8 + bi8

    # Sums of side lengths: s0+s3+s6, s1+s2+s3+s7, s4+s6+s9+s10, s1+s2+s3+s4+s6+s7+s9+s10, s3+s4+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bj0, bj2, bj3, bj4, bj5, bj6, bj7, bj8, bj9.
    bj0 = max(bh9, bi9)
    bj1 = bh8 + bj0
    bj2 = max(bh5, bj1)
    bj3 = s0 + o7
    bj4 = max(bh6, bj3)
    bj5 = a9 + q2
    bj6 = p3 + z1
    bj7 = bj5 + bj6
    bj8 = max(w2, y3)
    bj9 = i8 + o5

    # Sums of side lengths: s1+s6+s8+s9, s0+s2+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bk0, bk5, bk8, bk9.
    bk0 = k4 + k7
    bk1 = max(bj9, bk0)
    bk2 = bj8 + bk1
    bk3 = max(bj7, bk2)
    bk4 = at8 + bk3
    bk5 = s2 + c2
    bk6 = bk3 + bk5
    bk7 = bj7 + bk1
    bk8 = max(bk6, bk7)
    bk9 = max(bk4, bk8)

    # Sums of side lengths: s0+s5+s10, s0+s2+s3+s4+s5+s9+s10, s1+s5+s7+s8, s0+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bl0, bl1, bl2, bl3, bl4, bl6, bl7, bl8, bl9.
    bl0 = max(e7, bc3)
    bl1 = max(ar2, bl0)
    bl2 = s0 + j8
    bl3 = h7 + bl2
    bl4 = max(i0, bl3)
    bl5 = ad5 + bl4
    bl6 = max(j1, bl5)
    bl7 = b5 + k7
    bl8 = bl6 + bl7
    bl9 = s4 + c2

    # Sums of side lengths: s2+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bm2, bm5, bm7, bm8, bm9.
    bm0 = max(ae5, bl9)
    bm1 = j1 + bm0
    bm2 = max(aj2, av9)
    bm3 = bm0 + bm2
    bm4 = max(j1, bm3)
    bm5 = b5 + f7
    bm6 = bm4 + bm5
    bm7 = max(bm1, bm6)
    bm8 = bl8 + bm7
    bm9 = bl8 + bm4

    # Sums of side lengths: s2+s4+s9+s10, s1+s3+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bn1, bn3, bn4, bn7, bn8, bn9.
    bn0 = bl4 + bl7
    bn1 = max(bl6, bn0)
    bn2 = bm7 + bn1
    bn3 = max(bm9, bn2)
    bn4 = p3 + q8
    bn5 = max(q3, bn4)
    bn6 = bn3 + bn5
    bn7 = max(bm8, bn6)
    bn8 = bl1 + bn7
    bn9 = s9 + a9

    # Sums of side lengths: s1+s3+s4+s9, s1+s3+s4+s9+s10, s1+s2+s3+s4+s5+s7+s8+s9+s10, s2+s4+s7+s9, s3+s5+s9+s10, s1+s3+s5+s9+s10, s2+s3+s4+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bo0, bo1, bo2, bo3, bo4, bo5, bo6, bo7, bo9.
    bo0 = s4 + bn9
    bo1 = s10 + bo0
    bo2 = bm5 + bo1
    bo3 = p3 + q2
    bo4 = d5 + f8
    bo5 = s1 + bo4
    bo6 = s3 + bo3
    bo7 = max(bo5, bo6)
    bo8 = bo3 + bo7
    bo9 = max(bo2, bo8)

    # Sums of side lengths: s3+s4+s5+s7+s10, s3+s6+s8+s9, s0+s2+s3+s6+s8+s9, s0+s2+s3+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bp0, bp4, bp6, bp7, bp8, bp9.
    bp0 = s10 + ab8
    bp1 = max(au0, bp0)
    bp2 = bo9 + bp1
    bp3 = ad5 + bp1
    bp4 = max(z4, bp3)
    bp5 = bo7 + bp4
    bp6 = max(bp2, bp5)
    bp7 = c4 + k4
    bp8 = i2 + bp7
    bp9 = s5 + bp8

    # Sums of side lengths: s0+s2+s3+s4+s6+s7+s10, s1+s3+s8, s1+s2+s3+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bq0, bq1, bq2, bq3, bq5, bq7, bq8, bq9.
    bq0 = max(av9, bp9)
    bq1 = a6 + w2
    bq2 = s8 + a9
    bq3 = an3 + bq2
    bq4 = max(bq1, bq3)
    bq5 = max(bq0, bq4)
    bq6 = f9 + bq5
    bq7 = max(j1, bq6)
    bq8 = max(ad5, bk0)
    bq9 = q9 + bq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: br0, br1, br3, br8, br9.
    br0 = bq7 + bq9
    br1 = bp6 + br0
    br2 = bq5 + bq9
    br3 = max(q9, bq8)
    br4 = bq7 + br3
    br5 = max(br2, br4)
    br6 = j9 + bp6
    br7 = bo9 + bp4
    br8 = max(br6, br7)
    br9 = br5 + br8

    # Sums of side lengths: s2+s4+s7+s10, s2+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bt1, bt3, bt5, bt6, bt9.
    bt0 = max(br1, br9)
    bt1 = bn8 + bt0
    bt2 = bl0 + bn3
    bt3 = max(bn7, bt2)
    bt4 = br0 + br8
    bt5 = i8 + q2
    bt6 = e6 + m5
    bt7 = max(bt5, bt6)
    bt8 = bt0 + bt7
    bt9 = max(bt4, bt8)

    # Sums of side lengths: s0+s2+s3+s5+s6, s0+s2+s3+s5+s6+s7+s10, s0+s2+s3+s4+s6+s8+s9, s2+s4+s8+s9, s2+s5+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bu1, bu2, bu3, bu4, bu5, bu6, bu7, bu8, bu9.
    bu0 = bt3 + bt9
    bu1 = max(bt1, bu0)
    bu2 = d6 + bj3
    bu3 = a2 + bu2
    bu4 = i2 + bc4
    bu5 = max(bq3, bu4)
    bu6 = max(bu3, bu5)
    bu7 = e6 + g8
    bu8 = a2 + d6
    bu9 = max(bu7, bu8)

    # Sums of side lengths: s2+s3+s6+s8, s2+s3+s6+s8+s10, s0+s2+s3+s4+s6+s8+s10, s0+s2+s3+s5+s6+s7+s9, s2+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bv1, bv2, bv3, bv4, bv5, bv6, bv8, bv9.
    bv0 = bu6 + bu9
    bv1 = max(j1, bv0)
    bv2 = f7 + o7
    bv3 = s10 + bv2
    bv4 = d3 + bv3
    bv5 = c3 + be8
    bv6 = max(av9, bv5)
    bv7 = max(bq3, bv6)
    bv8 = max(bv4, bv7)
    bv9 = b5 + e6

    # Sums of side lengths: s1+s4+s5+s8+s10, s1+s5+s6+s7+s10, s1+s2+s5+s9+s10, s1+s2+s4+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bw1, bw2, bw3, bw4, bw6, bw7, bw8, bw9.
    bw0 = bv8 + bv9
    bw1 = max(j1, bw0)
    bw2 = s8 + aa7
    bw3 = s7 + aa1
    bw4 = max(bw2, bw3)
    bw5 = j9 + bw4
    bw6 = max(j5, bw5)
    bw7 = g7 + l1
    bw8 = d0 + bw7
    bw9 = max(q9, aa1)

    # Sums of side lengths: s2+s4+s8+s10, s4+s5+s8+s9, s3+s4+s5+s8+s9, s4+s6+s7+s8, s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bx0, bx3, bx4, bx5, bx6, bx7, bx8, bx9.
    bx0 = f7 + i8
    bx1 = max(ae5, bx0)
    bx2 = bw9 + bx1
    bx3 = max(bw8, bx2)
    bx4 = f8 + g8
    bx5 = s3 + bx4
    bx6 = s8 + d0
    bx7 = s5 + bx6
    bx8 = max(bx5, bx7)
    bx9 = bx3 + bx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: by3, by5, by6, by7, by8, by9.
    by0 = bu7 + bx8
    by1 = max(o4, by0)
    by2 = bw9 + by1
    by3 = max(bx9, by2)
    by4 = a8 + by3
    by5 = bx3 + by1
    by6 = max(by4, by5)
    by7 = bw6 + by6
    by8 = max(w0, ad5)
    by9 = bw6 + by3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bz5, bz6, bz9.
    bz0 = bw4 + by6
    bz1 = max(by9, bz0)
    bz2 = by8 + bz1
    bz3 = max(by7, bz2)
    bz4 = bw1 + bz3
    bz5 = bv1 + bz4
    bz6 = bu6 + bz4
    bz7 = bw1 + bz1
    bz8 = bv8 + bz3
    bz9 = max(bz7, bz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ca7, ca8, ca9.
    ca0 = bv1 + bz9
    ca1 = max(bz6, ca0)
    ca2 = bx0 + ca1
    ca3 = max(bz5, ca2)
    ca4 = bu1 + ca3
    ca5 = bn8 + bt9
    ca6 = ca1 + ca5
    ca7 = max(ca4, ca6)
    ca8 = ab9 + ca7
    ca9 = ca3 + ca5

    # Sums of side lengths: s1+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cb0, cb3, cb6, cb8, cb9.
    cb0 = max(ca8, ca9)
    cb1 = bk9 + cb0
    cb2 = at8 + bk8
    cb3 = a1 + m5
    cb4 = max(ad5, cb3)
    cb5 = bk9 + cb4
    cb6 = max(cb2, cb5)
    cb7 = ca7 + cb6
    cb8 = max(cb1, cb7)
    cb9 = bj4 + cb8

    # Sums of side lengths: s2+s5+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cc1, cc2, cc3, cc4, cc6, cc8, cc9.
    cc0 = cb0 + cb6
    cc1 = max(cb9, cc0)
    cc2 = bj2 + cc1
    cc3 = max(j9, q3)
    cc4 = d6 + z1
    cc5 = max(bt6, cc4)
    cc6 = max(z2, aj5)
    cc7 = cc5 + cc6
    cc8 = max(aa8, cc7)
    cc9 = cc3 + cc8

    # Sums of side lengths: s2+s5+s9+s10, s1+s6+s7+s8, s1+s8+s9+s10, s2+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cd0, cd1, cd2, cd3, cd4, cd5, cd6, cd7, cd9.
    cd0 = f8 + q8
    cd1 = b3 + i3
    cd2 = max(cd0, cd1)
    cd3 = max(k5, r2)
    cd4 = max(a3, aw8)
    cd5 = g7 + k7
    cd6 = a5 + d6
    cd7 = max(cd5, cd6)
    cd8 = max(ae5, cd7)
    cd9 = cd4 + cd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ce2, ce4, ce7, ce9.
    ce0 = max(ae5, bv9)
    ce1 = cd7 + ce0
    ce2 = max(cd9, ce1)
    ce3 = cd3 + ce2
    ce4 = cd4 + ce1
    ce5 = max(ce3, ce4)
    ce6 = cd2 + ce5
    ce7 = cd3 + ce4
    ce8 = max(ce6, ce7)
    ce9 = cc9 + ce8

    # Sums of side lengths: s1+s4+s5+s7+s10, s1+s4+s6+s9+s10, s2+s4+s6+s8+s9, s2+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cf2, cf4, cf5, cf6, cf7, cf8, cf9.
    cf0 = cc3 + cc6
    cf1 = max(cc8, cf0)
    cf2 = cd2 + ce7
    cf3 = cf1 + cf2
    cf4 = max(ce9, cf3)
    cf5 = a2 + aa6
    cf6 = s1 + bj6
    cf7 = s8 + au2
    cf8 = s5 + q3
    cf9 = max(cf7, cf8)

    # Sums of side lengths: s2+s4+s5+s7+s10, s2+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cg2, cg3, cg4, cg5, cg6, cg7, cg8, cg9.
    cg0 = max(cf6, cf9)
    cg1 = max(cf5, cg0)
    cg2 = j5 + cg1
    cg3 = max(ab9, bt6)
    cg4 = max(bu8, cg3)
    cg5 = cf5 + cg0
    cg6 = a2 + e4
    cg7 = s2 + ad1
    cg8 = max(cg6, cg7)
    cg9 = cg1 + cg8

    # Sums of side lengths: s2+s5+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ch0, ch2, ch3, ch4, ch7, ch8, ch9.
    ch0 = max(cg5, cg9)
    ch1 = cg4 + ch0
    ch2 = max(cg2, ch1)
    ch3 = max(al4, bf1)
    ch4 = f7 + j8
    ch5 = max(al5, ch4)
    ch6 = ch3 + ch5
    ch7 = max(o4, ch6)
    ch8 = max(p0, bx5)
    ch9 = max(f9, w0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ci2, ci3, ci4, ci5, ci6, ci9.
    ci0 = ch8 + ch9
    ci1 = max(o4, ci0)
    ci2 = ch7 + ci1
    ci3 = ch2 + ci2
    ci4 = cf4 + ci3
    ci5 = cc9 + cf2
    ci6 = ch0 + ci2
    ci7 = ch7 + ch8
    ci8 = ch3 + ci1
    ci9 = max(ci7, ci8)

    # Sums of side lengths: s0+s3+s4, s0+s1+s4+s5+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cj3, cj4, cj7, cj8, cj9.
    cj0 = ch2 + ci9
    cj1 = max(ci6, cj0)
    cj2 = ci5 + cj1
    cj3 = max(ci4, cj2)
    cj4 = s3 + d3
    cj5 = cj3 + cj4
    cj6 = ci3 + ci5
    cj7 = max(cj5, cj6)
    cj8 = r2 + bl9
    cj9 = max(b6, ai5)

    # Sums of side lengths: s3+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ck1, ck2, ck4, ck7, ck8, ck9.
    ck0 = k5 + cj9
    ck1 = max(cj8, ck0)
    ck2 = max(a3, e7)
    ck3 = cj9 + ck2
    ck4 = max(ck1, ck3)
    ck5 = bx0 + ck4
    ck6 = ck1 + ck2
    ck7 = max(ck5, ck6)
    ck8 = g7 + o7
    ck9 = max(bl9, ck8)

    # Sums of side lengths: s0+s2+s3+s4+s8, s0+s2+s3+s4+s7+s8, s1+s2+s4+s5, s1+s2+s3+s4+s5+s6, s2+s4+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cl0, cl1, cl2, cl3, cl4, cl6, cl7, cl8, cl9.
    cl0 = f7 + cj4
    cl1 = s7 + cl0
    cl2 = s2 + aa6
    cl3 = o7 + cl2
    cl4 = max(cl1, cl3)
    cl5 = ck9 + cl4
    cl6 = max(ad3, cl5)
    cl7 = max(l1, at3)
    cl8 = s8 + e5
    cl9 = max(bw2, cl8)

    # Sums of side lengths: s2+s7+s8+s9+s10, s1+s2+s4+s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cm1, cm2, cm3, cm4, cm5, cm6, cm9.
    cm0 = cl7 + cl9
    cm1 = max(j5, cm0)
    cm2 = cl6 + cm1
    cm3 = max(k8, ak5)
    cm4 = k5 + cm3
    cm5 = s10 + bt6
    cm6 = aa6 + cm5
    cm7 = max(a8, f9)
    cm8 = cm3 + cm7
    cm9 = max(cm6, cm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cn3, cn4, cn5, cn6, cn9.
    cn0 = max(cm4, cm9)
    cn1 = ad5 + cn0
    cn2 = k5 + cm9
    cn3 = max(cn1, cn2)
    cn4 = cm2 + cn3
    cn5 = max(ac5, cd5)
    cn6 = cm2 + cn0
    cn7 = cl4 + cm1
    cn8 = cl6 + cl9
    cn9 = max(cn7, cn8)

    # Sums of side lengths: s2+s5+s7+s9+s10, s0+s2+s4+s5+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: co1, co3, co4, co5, co6, co7, co9.
    co0 = cn3 + cn9
    co1 = max(cn6, co0)
    co2 = cn5 + co1
    co3 = max(cn4, co2)
    co4 = s5 + an2
    co5 = d3 + co4
    co6 = max(i9, j7)
    co7 = max(b6, ab0)
    co8 = co6 + co7
    co9 = max(co5, co8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cp0, cp7, cp9.
    cp0 = max(aw8, bn4)
    cp1 = co9 + cp0
    cp2 = ab7 + cp1
    cp3 = max(e8, r2)
    cp4 = co7 + cp0
    cp5 = max(co9, cp4)
    cp6 = ab7 + cp5
    cp7 = max(cp1, cp6)
    cp8 = cp3 + cp7
    cp9 = max(cp2, cp8)

    # Sums of side lengths: s2+s3+s5+s7+s8, s0+s2+s3+s5+s7+s8, s4+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cq0, cq1, cq2, cq3, cq4, cq5, cq6, cq7, cq8, cq9.
    cq0 = max(a3, j7)
    cq1 = max(r6, cq0)
    cq2 = ab9 + cq1
    cq3 = s2 + r7
    cq4 = s0 + cq3
    cq5 = cq2 + cq4
    cq6 = ar7 + cq1
    cq7 = r6 + cq0
    cq8 = i3 + i8
    cq9 = cq1 + cq8

    # Sums of side lengths: s1+s2+s8, s0+s1+s2+s5+s8+s9, s1+s3+s5+s7, s0+s1+s3+s5+s7, s0+s1+s3+s5+s7+s9, s5+s6+s8+s10, s1+s3+s5+s6+s8+s9+s10.
    # Take maxima of the preceding terms.
    # Used in later blocks: cr0, cr1, cr2, cr3, cr4, cr5, cr6, cr7, cr8, cr9.
    cr0 = max(cq7, cq9)
    cr1 = max(cq6, cr0)
    cr2 = s2 + k7
    cr3 = aj3 + cr2
    cr4 = a9 + b5
    cr5 = s0 + cr4
    cr6 = s9 + cr5
    cr7 = s10 + i4
    cr8 = bn9 + cr7
    cr9 = max(cr6, cr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ct4, ct6, ct8, ct9.
    ct0 = max(cr3, cr9)
    ct1 = cr1 + ct0
    ct2 = max(cq5, ct1)
    ct3 = cq2 + ct0
    ct4 = max(ct2, ct3)
    ct5 = cp9 + ct4
    ct6 = ab9 + ct2
    ct7 = cp7 + ct6
    ct8 = max(ct5, ct7)
    ct9 = j7 + ct8

    # Sums of side lengths: s0+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cu1, cu2, cu3, cu4, cu5, cu6, cu8, cu9.
    cu0 = cp9 + ct6
    cu1 = max(ct9, cu0)
    cu2 = co3 + cu1
    cu3 = ck7 + cu2
    cu4 = max(bu3, bv4)
    cu5 = max(bq0, cu4)
    cu6 = max(bu7, cc4)
    cu7 = cu5 + cu6
    cu8 = max(j1, cu7)
    cu9 = a5 + c2

    # Sums of side lengths: s2+s8+s9+s10, s0+s2+s5+s6+s7+s8+s9+s10, s0+s5+s7+s8, s5+s6+s9+s10, s5+s6+s8+s9+s10, s0+s1+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cv0, cv1, cv2, cv3, cv4, cv5, cv7, cv8, cv9.
    cv0 = f7 + g7
    cv1 = cu9 + cv0
    cv2 = s7 + am6
    cv3 = f8 + z1
    cv4 = s8 + cv3
    cv5 = max(cv2, cv4)
    cv6 = ck8 + cv5
    cv7 = max(cv1, cv6)
    cv8 = s8 + a0
    cv9 = max(cv3, cv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cw1, cw2, cw3, cw5, cw6, cw7, cw8, cw9.
    cw0 = cv5 + cv9
    cw1 = max(cv1, cw0)
    cw2 = max(cv7, cw1)
    cw3 = cu8 + cw2
    cw4 = cf9 + cp0
    cw5 = max(j5, cw4)
    cw6 = max(ae3, az3)
    cw7 = ae6 + cw6
    cw8 = cw5 + cw7
    cw9 = cw3 + cw8

    # Sums of side lengths: s0+s4+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cx0, cx1, cx2, cx6, cx7, cx8, cx9.
    cx0 = cu3 + cw9
    cx1 = s6 + d3
    cx2 = max(at9, cx1)
    cx3 = cu5 + cw2
    cx4 = cu8 + cv5
    cx5 = max(cx3, cx4)
    cx6 = cw8 + cx5
    cx7 = cf9 + cw7
    cx8 = max(ae6, cw6)
    cx9 = cw5 + cx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cy3, cy9.
    cy0 = max(cx7, cx9)
    cy1 = cw3 + cy0
    cy2 = max(cx6, cy1)
    cy3 = cu3 + cy2
    cy4 = ck4 + cu2
    cy5 = co1 + cu1
    cy6 = co3 + ct8
    cy7 = max(cy5, cy6)
    cy8 = ck7 + cy7
    cy9 = max(cy4, cy8)

    # Sums of side lengths: s0+s9+s10, s0+s2+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cz1, cz3, cz4, cz5, cz6, cz7, cz8, cz9.
    cz0 = cw9 + cy9
    cz1 = max(cy3, cz0)
    cz2 = cx2 + cz1
    cz3 = max(cx0, cz2)
    cz4 = cj7 + cz3
    cz5 = max(f9, at8)
    cz6 = s10 + g2
    cz7 = cd6 + cz6
    cz8 = cu6 + cz7
    cz9 = cz5 + cz8

    # Sums of side lengths: s5+s6+s7+s10, s0+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: da0, da1, da2, da3, da7, da9.
    da0 = max(a3, bx0)
    da1 = a5 + j8
    da2 = s0 + a2
    da3 = max(da1, da2)
    da4 = cu6 + da3
    da5 = max(cz7, da4)
    da6 = cz5 + da5
    da7 = max(cz8, da6)
    da8 = da0 + da7
    da9 = max(cz9, da8)

    # Sums of side lengths: s1+s7+s8+s9+s10, s0+s1+s2+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: db0, db1, db2, db3, db5, db8, db9.
    db0 = max(ae3, ch4)
    db1 = s8 + a3
    db2 = i2 + db1
    db3 = max(ae3, an2)
    db4 = an2 + db3
    db5 = max(db2, db4)
    db6 = da1 + db3
    db7 = max(db5, db6)
    db8 = a3 + db7
    db9 = r6 + db7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dc2, dc6, dc7, dc8, dc9.
    dc0 = da1 + db5
    dc1 = max(db9, dc0)
    dc2 = max(db8, dc1)
    dc3 = ch4 + dc2
    dc4 = j7 + dc2
    dc5 = a3 + dc1
    dc6 = max(dc4, dc5)
    dc7 = max(dc3, dc6)
    dc8 = max(ac2, cv4)
    dc9 = cv9 + dc8

    # Sums of side lengths: s0+s2+s4+s6+s7, s0+s1+s2+s4+s6+s7, s0+s2+s3+s4+s5+s7+s8, s3+s4+s8+s9+s10, s0+s3+s4+s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dd0, dd1, dd2, dd3, dd4, dd5, dd6, dd7, dd8, dd9.
    dd0 = max(cv1, dc9)
    dd1 = dc7 + dd0
    dd2 = ab9 + cr0
    dd3 = a6 + c0
    dd4 = s1 + dd3
    dd5 = s4 + cq4
    dd6 = max(dd4, dd5)
    dd7 = s3 + g9
    dd8 = b6 + dd7
    dd9 = max(dd6, dd8)

    # Sums of side lengths: s0+s2+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: de2, de7, de9.
    de0 = ac3 + dd9
    de1 = am2 + dd6
    de2 = s6 + i2
    de3 = max(w0, de2)
    de4 = dd9 + de3
    de5 = max(de1, de4)
    de6 = e7 + de5
    de7 = max(de0, de6)
    de8 = cb3 + de5
    de9 = max(de7, de8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: df2, df4, df6, df7, df8, df9.
    df0 = dd2 + de9
    df1 = max(cq2, cr0)
    df2 = cb3 + de7
    df3 = bj6 + de9
    df4 = max(df2, df3)
    df5 = df1 + df4
    df6 = max(df0, df5)
    df7 = dd1 + df6
    df8 = dc2 + dd0
    df9 = dc7 + dc8

    # Sums of side lengths: s3+s5+s8+s10, s0+s2+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dg1, dg3, dg4, dg5, dg7, dg8, dg9.
    dg0 = max(df8, df9)
    dg1 = c4 + j8
    dg2 = df6 + dg1
    dg3 = dd2 + df4
    dg4 = s0 + q2
    dg5 = max(bj6, dg4)
    dg6 = df6 + dg5
    dg7 = max(dg3, dg6)
    dg8 = max(dg2, dg7)
    dg9 = dg0 + dg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dh3, dh4, dh5, dh6, dh7, dh8, dh9.
    dh0 = max(df7, dg9)
    dh1 = bo4 + dh0
    dh2 = dd1 + dg8
    dh3 = max(dh1, dh2)
    dh4 = db0 + dh3
    dh5 = cp9 + dh4
    dh6 = da9 + dh5
    dh7 = k0 + dh6
    dh8 = max(m6, bl9)
    dh9 = db0 + dh0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: di0, di8, di9.
    di0 = max(dh3, dh9)
    di1 = cp9 + di0
    di2 = cp7 + dh4
    di3 = max(di1, di2)
    di4 = da9 + di3
    di5 = da7 + dh5
    di6 = max(di4, di5)
    di7 = k0 + di6
    di8 = max(dh6, di7)
    di9 = dh8 + di8

    # Sums of side lengths: s6+s7+s8+s9+s10, s1+s6+s7+s8+s9+s10, s0+s1+s5+s6+s7+s8+s9+s10, s0+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dj0, dj1, dj2, dj3, dj4, dj5, dj7, dj8, dj9.
    dj0 = max(dh7, di9)
    dj1 = s10 + m6
    dj2 = s1 + dj1
    dj3 = c2 + dj2
    dj4 = max(bf7, da2)
    dj5 = s6 + dj4
    dj6 = cz5 + dj5
    dj7 = max(dj3, dj6)
    dj8 = cw2 + dj7
    dj9 = s0 + k4

    # Sums of side lengths: s0+s5+s6+s9+s10, s1+s3+s7, s0+s1+s3+s5+s6+s7+s9+s10, s0+s1+s2+s3+s5+s6+s7+s8+s9+s10, s0+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dk0, dk1, dk2, dk3, dk4, dk5, dk6, dk8, dk9.
    dk0 = j8 + dj9
    dk1 = s3 + b3
    dk2 = dk0 + dk1
    dk3 = f7 + dk2
    dk4 = b5 + g2
    dk5 = max(aj5, dk4)
    dk6 = a9 + dk5
    dk7 = ck2 + dk6
    dk8 = max(dk3, dk7)
    dk9 = ct6 + cv5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dl3, dl6, dl7, dl8, dl9.
    dl0 = r2 + cv5
    dl1 = max(cv7, dl0)
    dl2 = ct4 + dl1
    dl3 = max(dk9, dl2)
    dl4 = j7 + dl3
    dl5 = ct6 + dl1
    dl6 = max(dl4, dl5)
    dl7 = dk8 + dl6
    dl8 = dj8 + dl7
    dl9 = max(ab8, at3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dm0, dm7, dm9.
    dm0 = max(t4, dl9)
    dm1 = cv5 + dj7
    dm2 = cw2 + dj5
    dm3 = max(dm1, dm2)
    dm4 = dl7 + dm3
    dm5 = dk8 + dl3
    dm6 = dk6 + dl6
    dm7 = max(dm5, dm6)
    dm8 = dj8 + dm7
    dm9 = max(dm4, dm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dn1, dn4, dn5, dn6, dn7, dn8, dn9.
    dn0 = dm0 + dm9
    dn1 = max(dl8, dn0)
    dn2 = ad1 + dn1
    dn3 = dl8 + dm0
    dn4 = max(dn2, dn3)
    dn5 = dj0 + dn4
    dn6 = cz4 + dn5
    dn7 = max(r9, bh6)
    dn8 = cj3 + cz3
    dn9 = cj7 + cz1

    # Sums of side lengths: s0+s2+s4+s5+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: do6, do8, do9.
    do0 = max(dn8, dn9)
    do1 = dn5 + do0
    do2 = dj0 + dn1
    do3 = di8 + dn4
    do4 = max(do2, do3)
    do5 = cz4 + do4
    do6 = max(do1, do5)
    do7 = dn7 + do6
    do8 = max(dn6, do7)
    do9 = al2 + dg4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dp3, dp7, dp9.
    dp0 = max(b6, j7)
    dp1 = max(al2, dp0)
    dp2 = al2 + dp1
    dp3 = max(do9, dp2)
    dp4 = co7 + dp3
    dp5 = max(ab0, cv8)
    dp6 = co7 + dp5
    dp7 = max(co5, dp6)
    dp8 = dp1 + dp7
    dp9 = max(dp4, dp8)

    # Sums of side lengths: s0+s5+s9+s10, s0+s6+s7+s8+s9, s1+s3+s5+s10, s0+s1+s3+s5+s6+s7+s8+s9+s10, s0+s6+s8+s9, s1+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dq2, dq3, dq4, dq5, dq6, dq7, dq8, dq9.
    dq0 = r6 + dp9
    dq1 = dp3 + dp7
    dq2 = max(dq0, dq1)
    dq3 = s9 + bl2
    dq4 = k4 + ac1
    dq5 = a9 + j8
    dq6 = dq4 + dq5
    dq7 = g2 + i3
    dq8 = s9 + ae5
    dq9 = max(dq7, dq8)

    # Sums of side lengths: s1+s4+s7+s9, s1+s4+s7+s9+s10, s0+s5+s7+s10, s2+s4+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dr0, dr1, dr3, dr4, dr5, dr6, dr7, dr8, dr9.
    dr0 = b3 + p3
    dr1 = s10 + dr0
    dr2 = dq9 + dr1
    dr3 = max(dq6, dr2)
    dr4 = dq3 + dr3
    dr5 = s10 + b6
    dr6 = s10 + au2
    dr7 = max(dr5, dr6)
    dr8 = max(dq7, dr5)
    dr9 = max(bv2, dr8)

    # Sums of side lengths: s0+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dt1, dt2, dt3, dt4, dt5, dt7, dt9.
    dt0 = max(v0, aa1)
    dt1 = s8 + g4
    dt2 = dt0 + dt1
    dt3 = dr9 + dt2
    dt4 = dr7 + dt3
    dt5 = max(dt0, dt1)
    dt6 = dr9 + dt5
    dt7 = max(dt2, dt6)
    dt8 = dr7 + dt7
    dt9 = max(dt3, dt8)

    # Sums of side lengths: s1+s6+s7+s9+s10, s0+s6+s7+s9, s0+s5+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: du1, du2, du3, du4, du5, du6, du7, du8, du9.
    du0 = be5 + dt9
    du1 = max(dt4, du0)
    du2 = dr4 + du1
    du3 = dq2 + du2
    du4 = dp9 + du2
    du5 = dr4 + dt9
    du6 = s6 + a3
    du7 = s6 + g3
    du8 = max(du6, du7)
    du9 = s8 + bl2

    # Sums of side lengths: s0+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dv0, dv2, dv4, dv6, dv8, dv9.
    dv0 = s9 + du9
    dv1 = du8 + dv0
    dv2 = max(dr3, dv1)
    dv3 = du1 + dv2
    dv4 = max(du5, dv3)
    dv5 = dq2 + dv4
    dv6 = max(du4, dv5)
    dv7 = j7 + dv6
    dv8 = max(du3, dv7)
    dv9 = max(ae3, bx0)

    # Sums of side lengths: s2+s3+s7+s10, s1+s5+s6+s7, s0+s1+s4+s5+s6+s7+s9, s4+s5+s6+s7, s1+s3+s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dw0, dw1, dw2, dw3, dw4, dw5, dw6, dw7, dw8, dw9.
    dw0 = d5 + q2
    dw1 = max(cd5, dw0)
    dw2 = dv9 + dw1
    dw3 = dv8 + dw2
    dw4 = a7 + b5
    dw5 = bc0 + dw4
    dw6 = a5 + c5
    dw7 = bq2 + dw6
    dw8 = max(dw5, dw7)
    dw9 = max(bv5, dw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dx1, dx2, dx3, dx4, dx5, dx9.
    dx0 = a3 + dw9
    dx1 = max(j1, dx0)
    dx2 = dw3 + dx1
    dx3 = dj1 + dx2
    dx4 = k0 + dx3
    dx5 = dw3 + dw9
    dx6 = max(ae3, dw1)
    dx7 = dv8 + dx6
    dx8 = dv6 + dw2
    dx9 = max(dx7, dx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dy3, dy7, dy8, dy9.
    dy0 = dx1 + dx9
    dy1 = max(dx5, dy0)
    dy2 = dj1 + dy1
    dy3 = max(dx2, dy2)
    dy4 = k0 + dy3
    dy5 = max(dx3, dy4)
    dy6 = ab6 + dy5
    dy7 = max(dx4, dy6)
    dy8 = dh4 + dy7
    dy9 = ab6 + dx4

    # Sums of side lengths: s5+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dz1, dz2, dz4, dz5, dz7, dz9.
    dz0 = di0 + dy9
    dz1 = max(dy8, dz0)
    dz2 = max(ab9, dw0)
    dz3 = dj3 + dz2
    dz4 = s8 + da1
    dz5 = max(aj4, dz4)
    dz6 = dz2 + dz5
    dz7 = max(dj3, dz6)
    dz8 = ar2 + dz7
    dz9 = max(dz3, dz8)

    # Sums of side lengths: s4+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ea3, ea4, ea5, ea6, ea7, ea8, ea9.
    ea0 = ab9 + dw8
    ea1 = max(j1, ea0)
    ea2 = dz9 + ea1
    ea3 = dc6 + ea2
    ea4 = s9 + cq8
    ea5 = ea3 + ea4
    ea6 = db3 + ea5
    ea7 = dc2 + ea2
    ea8 = dz7 + ea1
    ea9 = dw8 + dz9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eb2, eb4, eb6, eb7, eb9.
    eb0 = max(ea8, ea9)
    eb1 = dc6 + eb0
    eb2 = max(ea7, eb1)
    eb3 = ea4 + eb2
    eb4 = max(ea3, eb3)
    eb5 = db5 + eb4
    eb6 = max(ea6, eb5)
    eb7 = cq0 + eb6
    eb8 = cq0 + db3
    eb9 = eb4 + eb8

    # Sums of side lengths: s4+s6+s7+s10, s0+s4+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ec0, ec2, ec3, ec4, ec5, ec6, ec8, ec9.
    ec0 = max(eb6, eb9)
    ec1 = cx1 + ec0
    ec2 = max(eb7, ec1)
    ec3 = s10 + d0
    ec4 = max(r6, ec3)
    ec5 = s10 + bc0
    ec6 = max(ec4, ec5)
    ec7 = j7 + ec6
    ec8 = ec4 + ec5
    ec9 = max(ec7, ec8)

    # Sums of side lengths: s0+s2+s9+s10, s0+s1+s2+s3+s5+s9+s10, s4+s5+s7+s8+s9, s0+s1+s4+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ed0, ed1, ed3, ed4, ed6, ed8, ed9.
    ed0 = ec2 + ec9
    ed1 = s2 + cz6
    ed2 = ac9 + ed1
    ed3 = s5 + ad1
    ed4 = a0 + ed3
    ed5 = max(dw7, ed4)
    ed6 = max(ed2, ed5)
    ed7 = cd5 + ed6
    ed8 = max(j1, ed7)
    ed9 = max(w0, ae3)

    # Sums of side lengths: s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ee0, ee1, ee2, ee3, ee5, ee8, ee9.
    ee0 = z8 + ed9
    ee1 = ed8 + ee0
    ee2 = ed0 + ee1
    ee3 = f8 + i3
    ee4 = ed6 + ee0
    ee5 = max(z8, ed9)
    ee6 = ed8 + ee5
    ee7 = max(ee4, ee6)
    ee8 = ed0 + ee7
    ee9 = ec2 + ec6

    # Sums of side lengths: s3+s7+s8+s9, s0+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ef3, ef5, ef6, ef7, ef8, ef9.
    ef0 = ec0 + ec9
    ef1 = max(ee9, ef0)
    ef2 = ee1 + ef1
    ef3 = max(ee8, ef2)
    ef4 = ee3 + ef3
    ef5 = max(ee2, ef4)
    ef6 = i7 + m5
    ef7 = max(cd5, ec3)
    ef8 = max(ad1, ef7)
    ef9 = s5 + bf7

    # Sums of side lengths: s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eg0, eg1, eg3, eg6, eg9.
    eg0 = s10 + ab1
    eg1 = max(ef9, eg0)
    eg2 = ef8 + eg1
    eg3 = max(cv1, eg2)
    eg4 = df6 + eg3
    eg5 = dg7 + eg1
    eg6 = max(eg4, eg5)
    eg7 = ef6 + eg6
    eg8 = dg7 + eg3
    eg9 = max(eg7, eg8)

    # Sums of side lengths: s0+s1+s7, s0+s4+s6+s8, s0+s1+s4+s6+s7+s8, s0+s1+s4+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eh0, eh1, eh4, eh5, eh6, eh8, eh9.
    eh0 = max(at9, bj3)
    eh1 = s7 + a0
    eh2 = max(ec3, eh1)
    eh3 = ec3 + eh2
    eh4 = s8 + cx1
    eh5 = b3 + eh4
    eh6 = s10 + eh5
    eh7 = dg5 + eh2
    eh8 = max(eh6, eh7)
    eh9 = max(eh3, eh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ei0, ei4, ei8, ei9.
    ei0 = ct6 + cw2
    ei1 = eh9 + ei0
    ei2 = r6 + eh9
    ei3 = ec3 + eh8
    ei4 = max(ei2, ei3)
    ei5 = ct4 + cw2
    ei6 = max(dk9, ei5)
    ei7 = ei4 + ei6
    ei8 = max(ei1, ei7)
    ei9 = j7 + ei8

    # Sums of side lengths: s0+s2+s4+s6, s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ej1, ej2, ej3, ej4, ej5, ej6, ej7, ej8, ej9.
    ej0 = ei0 + ei4
    ej1 = max(ei9, ej0)
    ej2 = s4 + de2
    ej3 = dw1 + dx1
    ej4 = ej2 + ej3
    ej5 = cw7 + ej4
    ej6 = s10 + at9
    ej7 = ej4 + ej6
    ej8 = cx8 + ej7
    ej9 = dw1 + dw9

    # Sums of side lengths: s0+s2+s4+s5+s6+s7+s8+s9+s10, s0+s2+s5+s6, s2+s4+s5+s7, s2+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ek0, ek1, ek3, ek4, ek5, ek6, ek8, ek9.
    ek0 = max(dx1, ej9)
    ek1 = av8 + dk0
    ek2 = ek0 + ek1
    ek3 = s2 + c3
    ek4 = b5 + c0
    ek5 = s9 + ek4
    ek6 = max(ek3, ek5)
    ek7 = ej3 + ek6
    ek8 = max(ek2, ek7)
    ek9 = cw7 + ek8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: el0, el3, el5, el8, el9.
    el0 = max(ej8, ek9)
    el1 = max(ej5, el0)
    el2 = ej1 + el1
    el3 = cw7 + ej7
    el4 = ei8 + el3
    el5 = max(el2, el4)
    el6 = eh0 + el5
    el7 = ej1 + el3
    el8 = max(el6, el7)
    el9 = eg9 + el8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: em6, em8, em9.
    em0 = ef5 + el9
    em1 = ef3 + el9
    em2 = eg9 + el5
    em3 = eg6 + el8
    em4 = max(em2, em3)
    em5 = ef5 + em4
    em6 = max(em1, em5)
    em7 = r9 + em6
    em8 = max(em0, em7)
    em9 = dz1 + em8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: en5, en8, en9.
    en0 = max(m6, ad5)
    en1 = dz1 + en0
    en2 = dh4 + dy9
    en3 = max(en1, en2)
    en4 = em6 + en3
    en5 = max(em9, en4)
    en6 = e7 + en5
    en7 = em8 + en3
    en8 = max(en6, en7)
    en9 = max(r2, ad5)

    # Sums of side lengths: s0+s4+s7, s0+s2+s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eo2, eo4, eo5, eo6, eo8, eo9.
    eo0 = ce2 + en9
    eo1 = max(ce4, eo0)
    eo2 = j1 + eo1
    eo3 = j1 + ce2
    eo4 = s7 + d3
    eo5 = aw8 + eo4
    eo6 = max(av9, eo5)
    eo7 = eo1 + eo6
    eo8 = max(eo3, eo7)
    eo9 = bm5 + eo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ep3, ep8, ep9.
    ep0 = max(eo2, eo9)
    ep1 = max(bl3, eo6)
    ep2 = ep0 + ep1
    ep3 = max(q3, bl9)
    ep4 = ep1 + ep3
    ep5 = max(j1, ep4)
    ep6 = eo8 + ep5
    ep7 = max(ep2, ep6)
    ep8 = bl7 + ep7
    ep9 = ep0 + ep5

    # Sums of side lengths: s2+s3+s8+s10, s3+s4+s7+s9, s3+s4+s7+s8+s9, s4+s5+s6+s7+s9.
    # Take maxima of the preceding terms.
    # Used in later blocks: eq0, eq1, eq2, eq3, eq4, eq5, eq6, eq7, eq8, eq9.
    eq0 = max(ep8, ep9)
    eq1 = c4 + q8
    eq2 = max(cd5, eq1)
    eq3 = max(aa9, al6)
    eq4 = o5 + p3
    eq5 = s8 + eq4
    eq6 = s9 + dw6
    eq7 = max(eq5, eq6)
    eq8 = max(al3, eq7)
    eq9 = max(al5, bl9)

    # Sums of side lengths: s2+s3+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: er1, er4, er5, er7, er8, er9.
    er0 = eq8 + eq9
    er1 = max(o4, er0)
    er2 = eq3 + er1
    er3 = d7 + eq3
    er4 = aa9 + al6
    er5 = max(er3, er4)
    er6 = eq8 + er5
    er7 = max(er2, er6)
    er8 = max(bo1, bo6)
    er9 = o7 + q8

    # Sums of side lengths: s1+s4+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: et0, et1, et3, et5, et6, et8, et9.
    et0 = max(j9, er9)
    et1 = max(bv9, et0)
    et2 = er8 + et1
    et3 = max(bo2, et2)
    et4 = bj7 + cm3
    et5 = s10 + l2
    et6 = max(dr0, et5)
    et7 = cm9 + et6
    et8 = max(et4, et7)
    et9 = max(a3, z0)

    # Sums of side lengths: s3+s4+s8+s10, s3+s4+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: eu2, eu5, eu6, eu7, eu8, eu9.
    eu0 = et6 + et9
    eu1 = cm3 + eu0
    eu2 = max(et8, eu1)
    eu3 = cc4 + eu2
    eu4 = et8 + et9
    eu5 = max(eu3, eu4)
    eu6 = c4 + i8
    eu7 = s6 + eu6
    eu8 = max(o3, z3)
    eu9 = max(eu7, eu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ev4, ev5, ev8, ev9.
    ev0 = eu5 + eu9
    ev1 = ab9 + eu9
    ev2 = max(z4, ev1)
    ev3 = eu2 + ev2
    ev4 = max(ev0, ev3)
    ev5 = max(f9, bu8)
    ev6 = ev4 + ev5
    ev7 = eu5 + ev2
    ev8 = max(ev6, ev7)
    ev9 = ek0 + ev8

    # Sums of side lengths: s1+s3+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ew3, ew6, ew7, ew8, ew9.
    ew0 = k5 + ek0
    ew1 = max(ej3, ew0)
    ew2 = ev4 + ew1
    ew3 = max(ev9, ew2)
    ew4 = ad5 + ew3
    ew5 = ev8 + ew1
    ew6 = max(ew4, ew5)
    ew7 = i7 + k7
    ew8 = max(w0, ew7)
    ew9 = max(ai5, ar2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ex1, ex3, ex5, ex7, ex8, ex9.
    ex0 = ew8 + ew9
    ex1 = max(do9, ex0)
    ex2 = bu5 + ex1
    ex3 = max(z0, z8)
    ex4 = bu5 + ex3
    ex5 = max(j1, ex4)
    ex6 = ew9 + ex5
    ex7 = max(ex2, ex6)
    ex8 = max(eq7, eu7)
    ex9 = bv9 + ex8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ey4, ey7, ey8, ey9.
    ey0 = max(o4, ex9)
    ey1 = ex7 + ey0
    ey2 = ex1 + ex5
    ey3 = ex8 + ey2
    ey4 = max(ey1, ey3)
    ey5 = cx1 + ey4
    ey6 = ey0 + ey2
    ey7 = max(ey5, ey6)
    ey8 = ew6 + ey7
    ey9 = et3 + ey8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ez7, ez9.
    ez0 = er7 + ey9
    ez1 = er8 + ey8
    ez2 = ew6 + ey4
    ez3 = ew3 + ey7
    ez4 = max(ez2, ez3)
    ez5 = et3 + ez4
    ez6 = max(ez1, ez5)
    ez7 = er1 + er5
    ez8 = ez6 + ez7
    ez9 = max(ez0, ez8)

    # Sums of side lengths: s2+s3+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fa2, fa3, fa5, fa6, fa8, fa9.
    fa0 = eq2 + ez9
    fa1 = ey9 + ez7
    fa2 = max(fa0, fa1)
    fa3 = eq0 + fa2
    fa4 = bl7 + ep9
    fa5 = d5 + e6
    fa6 = max(cx1, fa5)
    fa7 = eq0 + fa6
    fa8 = max(fa4, fa7)
    fa9 = ez9 + fa8

    # Sums of side lengths: s0+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fb0, fb6, fb7, fb8, fb9.
    fb0 = max(fa3, fa9)
    fb1 = max(bl9, bt6)
    fb2 = max(g0, ed3)
    fb3 = fb1 + fb2
    fb4 = max(fb1, fb2)
    fb5 = aa9 + fb4
    fb6 = max(fb3, fb5)
    fb7 = g2 + z1
    fb8 = fb6 + fb7
    fb9 = aa9 + fb3

    # Sums of side lengths: s1+s3+s9+s10, s1+s5+s6+s9, s1+s4+s5+s9, s1+s4+s5+s6+s9, s1+s2+s3+s4+s5+s6+s8+s9+s10, s1+s3+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fc0, fc1, fc2, fc3, fc5, fc6, fc7, fc8, fc9.
    fc0 = max(fb8, fb9)
    fc1 = s10 + bn9
    fc2 = a7 + f8
    fc3 = max(fc1, fc2)
    fc4 = cf5 + fc3
    fc5 = s9 + aa6
    fc6 = s6 + fc5
    fc7 = eq1 + fc6
    fc8 = max(fc4, fc7)
    fc9 = s6 + bn9

    # Sums of side lengths: s1+s2+s3+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fd0, fd6, fd8, fd9.
    fd0 = bu8 + fc9
    fd1 = fc8 + fd0
    fd2 = max(bd1, fc8)
    fd3 = fc3 + fd2
    fd4 = k5 + fd3
    fd5 = max(fd1, fd4)
    fd6 = ep3 + fd5
    fd7 = ep3 + fd3
    fd8 = max(fd5, fd7)
    fd9 = max(ab6, fa5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fe1, fe3, fe4, fe6, fe7, fe8, fe9.
    fe0 = fd8 + fd9
    fe1 = max(fd6, fe0)
    fe2 = aw8 + fc3
    fe3 = max(fd0, fe2)
    fe4 = max(al3, eu8)
    fe5 = bl9 + fe4
    fe6 = max(z4, fe5)
    fe7 = fe3 + fe6
    fe8 = max(at3, eq1)
    fe9 = max(j9, w0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ff3, ff5, ff7, ff8, ff9.
    ff0 = max(fe8, fe9)
    ff1 = fe3 + fe4
    ff2 = fc3 + fe6
    ff3 = max(ff1, ff2)
    ff4 = ff0 + ff3
    ff5 = max(fe7, ff4)
    ff6 = eq3 + eq9
    ff7 = max(er4, ff6)
    ff8 = bf8 + ff7
    ff9 = eq9 + er4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fg2, fg8, fg9.
    fg0 = max(ff8, ff9)
    fg1 = ff5 + fg0
    fg2 = fe1 + fg1
    fg3 = ff5 + ff7
    fg4 = ff3 + fg0
    fg5 = max(fg3, fg4)
    fg6 = fe1 + fg5
    fg7 = fd8 + fg1
    fg8 = max(fg6, fg7)
    fg9 = bj3 + fg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fh1, fh6, fh8, fh9.
    fh0 = max(fg2, fg9)
    fh1 = fc0 + fh0
    fh2 = fb0 + fh1
    fh3 = fb6 + fh0
    fh4 = fc0 + fg8
    fh5 = max(fh3, fh4)
    fh6 = fa2 + fa8
    fh7 = fh5 + fh6
    fh8 = max(fh2, fh7)
    fh9 = r9 + fh8

    # Sums of side lengths: s1+s2+s5+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fi1, fi3, fi4, fi5, fi6, fi7, fi8, fi9.
    fi0 = fh1 + fh6
    fi1 = max(fh9, fi0)
    fi2 = max(c9, j0)
    fi3 = max(cu9, fi2)
    fi4 = fi1 + fi3
    fi5 = max(y6, eq5)
    fi6 = max(cu9, fi5)
    fi7 = fi4 + fi6
    fi8 = en8 + fi7
    fi9 = s5 + y5

    # Sums of side lengths: s2+s3+s6+s9, s2+s3+s4+s6, s1+s2+s3+s4+s6+s7, s1+s2+s3+s4+s6+s7+s8, s2+s4+s5+s7+s8, s1+s2+s4+s5+s7+s8, s1+s2+s4+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fj0, fj1, fj2, fj3, fj4, fj5, fj6, fj7, fj8, fj9.
    fj0 = max(bd9, fi9)
    fj1 = j1 + fj0
    fj2 = e6 + o7
    fj3 = c0 + o7
    fj4 = b3 + fj3
    fj5 = s8 + fj4
    fj6 = s8 + ek4
    fj7 = s1 + fj6
    fj8 = k4 + fj7
    fj9 = max(fj5, fj8)

    # Sums of side lengths: s0+s4+s5+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fk1, fk3, fk4, fk5, fk6, fk7, fk8, fk9.
    fk0 = fj0 + fj9
    fk1 = max(j1, fk0)
    fk2 = fj2 + fk1
    fk3 = max(fj1, fk2)
    fk4 = max(e5, y5)
    fk5 = du6 + fk4
    fk6 = d3 + j8
    fk7 = max(z0, fk6)
    fk8 = max(du6, fk4)
    fk9 = fk7 + fk8

    # Sums of side lengths: s0+s6+s8, s0+s6+s8+s10, s0+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fl0, fl1, fl2, fl3, fl4, fl6, fl7, fl8, fl9.
    fl0 = max(fk5, fk9)
    fl1 = s0 + i3
    fl2 = s10 + fl1
    fl3 = max(ak5, fl2)
    fl4 = g7 + fl1
    fl5 = fl3 + fl4
    fl6 = max(ek1, fl5)
    fl7 = fl0 + fl6
    fl8 = j1 + fl7
    fl9 = max(a8, v0)

    # Sums of side lengths: s0+s1+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fm0, fm1, fm2, fm3, fm5, fm9.
    fm0 = fl8 + fl9
    fm1 = max(bc4, bp0)
    fm2 = max(y6, fm1)
    fm3 = a7 + r9
    fm4 = max(ed4, fm3)
    fm5 = fl7 + fm4
    fm6 = fk8 + fl6
    fm7 = fl0 + fl3
    fm8 = max(fm6, fm7)
    fm9 = j1 + fm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fn0, fn2, fn4, fn7, fn8, fn9.
    fn0 = max(fm5, fm9)
    fn1 = fl9 + fn0
    fn2 = max(fl8, fn1)
    fn3 = fm2 + fn2
    fn4 = max(fm0, fn3)
    fn5 = bx5 + fn4
    fn6 = fm0 + fm2
    fn7 = max(fn5, fn6)
    fn8 = j1 + fn7
    fn9 = fk3 + fn8

    # Sums of side lengths: s0+s1+s2+s6+s7, s3+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fo1, fo7, fo8, fo9.
    fo0 = j1 + fn4
    fo1 = s0 + bd5
    fo2 = max(ar3, fo1)
    fo3 = fn7 + fo2
    fo4 = max(fo0, fo3)
    fo5 = fk3 + fo4
    fo6 = fk1 + fn8
    fo7 = max(fo5, fo6)
    fo8 = s7 + w8
    fo9 = max(eq1, fo8)

    # Sums of side lengths: s1+s2+s3+s4+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fp1, fp4, fp5, fp7, fp8, fp9.
    fp0 = fo7 + fo9
    fp1 = max(fn9, fp0)
    fp2 = ac2 + fp1
    fp3 = fn9 + fo9
    fp4 = max(fp2, fp3)
    fp5 = t0 + aw4
    fp6 = ar4 + ef9
    fp7 = max(fp5, fp6)
    fp8 = max(ab6, du7)
    fp9 = b0 + al5

    # Sums of side lengths: s0+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fq0, fq3, fq4, fq5, fq6, fq7, fq9.
    fq0 = max(fj8, fp9)
    fq1 = fp8 + fq0
    fq2 = max(j1, fq1)
    fq3 = s10 + a6
    fq4 = max(ef9, fq3)
    fq5 = fq2 + fq4
    fq6 = j1 + fq5
    fq7 = fp7 + fq6
    fq8 = fq0 + fq4
    fq9 = max(fq2, fq8)

    # Sums of side lengths: s0+s4+s5+s8, s0+s1+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fr1, fr2, fr3, fr5, fr6, fr7, fr9.
    fr0 = j1 + fq9
    fr1 = s8 + bl9
    fr2 = b3 + fr1
    fr3 = max(ad2, fr2)
    fr4 = fq5 + fr3
    fr5 = max(fr0, fr4)
    fr6 = ef9 + fp5
    fr7 = max(g6, du9)
    fr8 = max(bd9, fr7)
    fr9 = fp7 + fr8

    # Sums of side lengths: s0+s3+s4+s5+s8, s0+s3+s4+s5+s6+s8, s0+s1+s2+s6+s8+s9, s0+s3+s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ft0, ft2, ft3, ft4, ft5, ft6, ft7, ft8, ft9.
    ft0 = max(fr6, fr9)
    ft1 = fr5 + ft0
    ft2 = max(fq7, ft1)
    ft3 = s3 + fr1
    ft4 = s6 + ft3
    ft5 = c8 + fl1
    ft6 = r9 + bc3
    ft7 = max(ft5, ft6)
    ft8 = max(ft4, ft7)
    ft9 = eu7 + ft8

    # Sums of side lengths: s3+s4+s6+s8, s0+s3+s4+s5+s6+s8+s9, s0+s1+s2+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fu0, fu2, fu4, fu5, fu6, fu7, fu8, fu9.
    fu0 = max(j1, ft9)
    fu1 = ft2 + fu0
    fu2 = fq6 + ft0
    fu3 = ft8 + fu2
    fu4 = max(fu1, fu3)
    fu5 = g8 + o7
    fu6 = aj3 + fu5
    fu7 = max(ar0, eh6)
    fu8 = max(fu6, fu7)
    fu9 = a8 + ac1

    # Sums of side lengths: s1+s2+s3+s4+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fv2, fv5, fv6, fv7, fv8, fv9.
    fv0 = fu8 + fu9
    fv1 = fu6 + fu7
    fv2 = bh6 + bx4
    fv3 = fu8 + fv2
    fv4 = max(fv1, fv3)
    fv5 = max(fv0, fv4)
    fv6 = j1 + fv5
    fv7 = fu4 + fv6
    fv8 = fu9 + fv4
    fv9 = max(cl3, fj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fw1, fw2, fw4, fw5, fw6, fw7, fw9.
    fw0 = fv5 + fv9
    fw1 = max(fv8, fw0)
    fw2 = fu0 + fu2
    fw3 = fw1 + fw2
    fw4 = max(fv7, fw3)
    fw5 = max(r4, am2)
    fw6 = j1 + fw5
    fw7 = max(fj8, ft4)
    fw8 = fw5 + fw7
    fw9 = max(j1, fw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fx1, fx6, fx8, fx9.
    fx0 = bc4 + fw9
    fx1 = max(fw6, fx0)
    fx2 = max(o9, du9)
    fx3 = j1 + fx2
    fx4 = max(fu9, fw7)
    fx5 = fx2 + fx4
    fx6 = max(j1, fx5)
    fx7 = ai5 + fx6
    fx8 = max(fx3, fx7)
    fx9 = fx1 + fx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fy5, fy7, fy8, fy9.
    fy0 = fm1 + fx9
    fy1 = fw9 + fx8
    fy2 = fx1 + fx6
    fy3 = max(fy1, fy2)
    fy4 = fm1 + fy3
    fy5 = max(fx9, fy4)
    fy6 = y3 + fy5
    fy7 = max(fy0, fy6)
    fy8 = max(y6, al3)
    fy9 = max(bf8, fy8)

    # Sums of side lengths: s2+s3+s7+s8, s4+s7+s9+s10, s4+s5+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: fz1, fz3, fz4, fz5, fz6, fz7, fz8, fz9.
    fz0 = fo8 + fy9
    fz1 = bf8 + fy8
    fz2 = bf1 + fy9
    fz3 = max(fz1, fz2)
    fz4 = max(fz0, fz3)
    fz5 = fy7 + fz4
    fz6 = f7 + o5
    fz7 = a2 + p3
    fz8 = s5 + fz7
    fz9 = max(fz6, fz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ga0, ga2, ga3, ga4, ga6, ga8, ga9.
    ga0 = ay2 + az4
    ga1 = fz9 + ga0
    ga2 = max(ay2, az4)
    ga3 = max(bv2, fz8)
    ga4 = fz8 + ga3
    ga5 = ga2 + ga4
    ga6 = max(ga1, ga5)
    ga7 = t9 + ga6
    ga8 = ga0 + ga4
    ga9 = max(ga7, ga8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gb0, gb1, gb5, gb7, gb8, gb9.
    gb0 = fz5 + ga9
    gb1 = fw4 + gb0
    gb2 = fz5 + ga6
    gb3 = fy5 + fz4
    gb4 = fy7 + fy9
    gb5 = max(gb3, gb4)
    gb6 = ga9 + gb5
    gb7 = max(gb2, gb6)
    gb8 = fv6 + fw2
    gb9 = be5 + fw4

    # Sums of side lengths: s3+s4+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gc6, gc8, gc9.
    gc0 = max(gb8, gb9)
    gc1 = gb7 + gc0
    gc2 = max(gb1, gc1)
    gc3 = fp4 + gc2
    gc4 = gb0 + gc0
    gc5 = bv2 + gc2
    gc6 = max(gc4, gc5)
    gc7 = fp1 + gc6
    gc8 = max(gc3, gc7)
    gc9 = o5 + bj6

    # Sums of side lengths: s1+s2+s3+s5+s6+s7+s8+s10, s3+s4+s7+s8, s3+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gd0, gd1, gd2, gd4, gd5, gd6, gd7, gd8, gd9.
    gd0 = max(ef9, gc9)
    gd1 = h8 + z8
    gd2 = max(fu9, gd1)
    gd3 = cr2 + gd2
    gd4 = max(ad3, gd3)
    gd5 = bf8 + gd4
    gd6 = g8 + o5
    gd7 = s5 + gd6
    gd8 = max(fj2, gd7)
    gd9 = bf7 + gd2

    # Sums of side lengths: s3+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ge0, ge2, ge5, ge6, ge8, ge9.
    ge0 = max(gd4, gd9)
    ge1 = gd8 + ge0
    ge2 = max(gd5, ge1)
    ge3 = max(b4, w8)
    ge4 = max(er9, gd7)
    ge5 = ge3 + ge4
    ge6 = j1 + ge5
    ge7 = max(g6, ge4)
    ge8 = ad3 + ge7
    ge9 = s6 + ab8

    # Sums of side lengths: s0+s3+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gf0, gf1, gf3, gf4, gf6, gf7, gf8, gf9.
    gf0 = s0 + ge9
    gf1 = max(fj8, gf0)
    gf2 = ge5 + gf1
    gf3 = max(ge8, gf2)
    gf4 = max(d7, bf8)
    gf5 = gf3 + gf4
    gf6 = max(ge6, gf5)
    gf7 = max(c9, w8)
    gf8 = gf6 + gf7
    gf9 = ge6 + gf4

    # Sums of side lengths: s2+s3+s5+s9, s3+s4+s7+s8+s9+s10, s4+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gg0, gg1, gg3, gg4, gg5, gg6, gg8, gg9.
    gg0 = max(gf8, gf9)
    gg1 = d6 + i7
    gg2 = ge0 + gg1
    gg3 = max(gd5, gg2)
    gg4 = s7 + dd7
    gg5 = max(aj4, gg4)
    gg6 = f8 + bx6
    gg7 = max(dq4, gg6)
    gg8 = max(c2, gg7)
    gg9 = max(bl2, gg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gh0, gh1, gh2, gh3, gh4, gh5, gh6, gh7, gh8, gh9.
    gh0 = bc8 + gg9
    gh1 = max(v0, ef9)
    gh2 = gh0 + gh1
    gh3 = max(fl4, gd7)
    gh4 = t9 + gh3
    gh5 = gh2 + gh4
    gh6 = gg5 + gh5
    gh7 = gg3 + gh6
    gh8 = gg0 + gh7
    gh9 = ge2 + gh8

    # Sums of side lengths: s2+s4+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gi0, gi2, gi4, gi5, gi6, gi7, gi9.
    gi0 = s5 + dj4
    gi1 = max(fa5, gi0)
    gi2 = s4 + cm5
    gi3 = max(aj4, gi2)
    gi4 = gi1 + gi3
    gi5 = dv0 + gi4
    gi6 = gh9 + gi5
    gi7 = gd0 + gi6
    gi8 = max(fa5, gi3)
    gi9 = dv0 + gi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gj0, gj1, gj2, gj9.
    gj0 = max(gi4, gi9)
    gj1 = gh9 + gj0
    gj2 = ge0 + gh8
    gj3 = max(t9, gh3)
    gj4 = gh2 + gj3
    gj5 = gg8 + gh1
    gj6 = max(gh0, gj5)
    gj7 = gh4 + gj6
    gj8 = max(gj4, gj7)
    gj9 = gg5 + gj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gk9.
    gk0 = max(gh5, gj9)
    gk1 = gg3 + gk0
    gk2 = ge0 + gh6
    gk3 = max(gk1, gk2)
    gk4 = gg0 + gk3
    gk5 = gf6 + gh7
    gk6 = max(gk4, gk5)
    gk7 = ge2 + gk6
    gk8 = max(gj2, gk7)
    gk9 = gi5 + gk8

    # Sums of side lengths: s0+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gl2, gl4, gl5, gl6, gl7, gl8, gl9.
    gl0 = max(gj1, gk9)
    gl1 = gd0 + gl0
    gl2 = max(gi6, gl1)
    gl3 = d1 + gl2
    gl4 = max(gi7, gl3)
    gl5 = max(o9, y6)
    gl6 = j1 + gl5
    gl7 = s5 + fl1
    gl8 = max(eq5, gl7)
    gl9 = max(ed4, fu6)

    # Sums of side lengths: s0+s1+s6, s0+s1+s2+s5+s6, s0+s2+s3+s4+s5+s8+s9+s10, s0+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gm0, gm1, gm2, gm5, gm7, gm8, gm9.
    gm0 = s6 + a0
    gm1 = d6 + gm0
    gm2 = max(fj8, gm1)
    gm3 = max(gl9, gm2)
    gm4 = gl5 + gm3
    gm5 = max(j1, gm4)
    gm6 = gl8 + gm5
    gm7 = max(gl6, gm6)
    gm8 = c6 + ed1
    gm9 = d3 + f8

    # Sums of side lengths: s1+s2+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gn0, gn3, gn4, gn6, gn9.
    gn0 = max(h6, gm9)
    gn1 = bf1 + gn0
    gn2 = max(gm8, gn1)
    gn3 = s6 + y5
    gn4 = max(bc4, gn3)
    gn5 = gn0 + gn4
    gn6 = max(gn2, gn5)
    gn7 = cv2 + gn6
    gn8 = gn2 + gn4
    gn9 = max(gn7, gn8)

    # Sums of side lengths: s1+s2+s7+s8+s10, s2+s4+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: go0, go1, go2, go3, go4, go6, go7, go8, go9.
    go0 = gm7 + gn9
    go1 = gl4 + go0
    go2 = s1 + ar2
    go3 = max(bd9, go2)
    go4 = max(eh6, fj5)
    go5 = eu7 + go4
    go6 = max(j1, go5)
    go7 = j1 + go6
    go8 = go3 + go7
    go9 = s2 + cq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gp0, gp1, gp2, gp3, gp8, gp9.
    gp0 = go4 + go9
    gp1 = cr6 + gp0
    gp2 = max(eh5, fv9)
    gp3 = max(ad4, gp2)
    gp4 = max(fr2, gp3)
    gp5 = go6 + gp4
    gp6 = max(gp1, gp5)
    gp7 = go3 + gp6
    gp8 = max(go7, gp7)
    gp9 = be5 + gp8

    # Sums of side lengths: s1+s2+s4+s7, s1+s2+s3+s4+s6+s7+s8+s9+s10, s1+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gq0, gq1, gq2, gq6, gq7, gq8, gq9.
    gq0 = max(go8, gp9)
    gq1 = s7 + c1
    gq2 = ar8 + gq1
    gq3 = c6 + go4
    gq4 = bh7 + go4
    gq5 = max(ad3, gq4)
    gq6 = max(gq3, gq5)
    gq7 = gq2 + gq6
    gq8 = al3 + gq5
    gq9 = b3 + g8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gr2, gr5, gr6, gr7, gr9.
    gr0 = max(bd8, gq9)
    gr1 = gq8 + gr0
    gr2 = max(gq7, gr1)
    gr3 = bc0 + gr2
    gr4 = gq2 + gq8
    gr5 = max(gr3, gr4)
    gr6 = gq0 + gr5
    gr7 = max(b4, bj9)
    gr8 = dj9 + gr7
    gr9 = max(fj5, gr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gt1, gt2, gt3, gt5, gt9.
    gt0 = bc5 + gr9
    gt1 = max(j1, gt0)
    gt2 = max(v0, bc0)
    gt3 = ec5 + gt2
    gt4 = gt1 + gt3
    gt5 = gr6 + gt4
    gt6 = gq0 + gr2
    gt7 = gp8 + gr5
    gt8 = max(gt6, gt7)
    gt9 = gt4 + gt8

    # Sums of side lengths: s3+s5+s7+s9, s0+s3+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gu1, gu5, gu7, gu8, gu9.
    gu0 = gr9 + gt3
    gu1 = max(ec5, gt2)
    gu2 = gt1 + gu1
    gu3 = max(gu0, gu2)
    gu4 = gr6 + gu3
    gu5 = max(gt9, gu4)
    gu6 = fj2 + gu5
    gu7 = max(gt5, gu6)
    gu8 = b5 + i7
    gu9 = fl1 + gu8

    # Sums of side lengths: s1+s2+s4+s10, s0+s3+s8+s9, s0+s1+s3+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gv0, gv2, gv3, gv4, gv5, gv6, gv7, gv8, gv9.
    gv0 = max(fj5, ft5)
    gv1 = o9 + gv0
    gv2 = max(j1, gv1)
    gv3 = max(d7, am2)
    gv4 = gv2 + gv3
    gv5 = gu9 + gv4
    gv6 = s4 + y5
    gv7 = gv5 + gv6
    gv8 = s3 + bf7
    gv9 = a7 + gv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gw0, gw1, gw4, gw6, gw7, gw9.
    gw0 = gv3 + gv9
    gw1 = cg6 + gw0
    gw2 = gv0 + gw1
    gw3 = fw7 + gv3
    gw4 = max(j1, gw3)
    gw5 = gv2 + gw4
    gw6 = max(gw2, gw5)
    gw7 = max(gv5, gw6)
    gw8 = bc4 + gw7
    gw9 = max(gv7, gw8)

    # Sums of side lengths: s1+s2+s7+s8+s9, s3+s4+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gx0, gx2, gx3, gx4, gx5, gx7, gx8, gx9.
    gx0 = c8 + m5
    gx1 = bd7 + gx0
    gx2 = max(be1, gx1)
    gx3 = gw9 + gx2
    gx4 = max(d8, bf1)
    gx5 = max(d4, er9)
    gx6 = n6 + gx5
    gx7 = max(bo2, gx6)
    gx8 = k4 + eu6
    gx9 = gx7 + gx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gy0, gy2, gy3, gy4, gy8, gy9.
    gy0 = gx4 + gx9
    gy1 = gx3 + gy0
    gy2 = gu7 + gy1
    gy3 = gu5 + gy1
    gy4 = n6 + gx8
    gy5 = max(gx7, gy4)
    gy6 = gx4 + gy5
    gy7 = max(gx9, gy6)
    gy8 = gx3 + gy7
    gy9 = gw7 + gx2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: gz1, gz5, gz7, gz9.
    gz0 = bd7 + gw9
    gz1 = max(gy9, gz0)
    gz2 = gy0 + gz1
    gz3 = max(gy8, gz2)
    gz4 = gu7 + gz3
    gz5 = max(gy3, gz4)
    gz6 = ab8 + gz5
    gz7 = max(gy2, gz6)
    gz8 = max(r4, go2)
    gz9 = max(fl1, gz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ha3, ha4, ha6, ha7, ha9.
    ha0 = j1 + gz9
    ha1 = max(cr3, gp3)
    ha2 = gz9 + ha1
    ha3 = max(j1, ha2)
    ha4 = max(be5, gg1)
    ha5 = ha3 + ha4
    ha6 = max(ha0, ha5)
    ha7 = max(ad4, gf1)
    ha8 = gv4 + ha7
    ha9 = max(gw6, ha8)

    # Sums of side lengths: s2+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hb1, hb2, hb3, hb4, hb5, hb7, hb8, hb9.
    hb0 = bf1 + ha9
    hb1 = max(gv7, hb0)
    hb2 = ha6 + hb1
    hb3 = o7 + q2
    hb4 = max(h8, ea4)
    hb5 = max(hb3, hb4)
    hb6 = t9 + hb5
    hb7 = max(z4, hb6)
    hb8 = g5 + j1
    hb9 = max(cr3, fo1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hc2, hc6, hc7, hc8, hc9.
    hc0 = max(fw7, hb9)
    hc1 = g5 + hc0
    hc2 = max(j1, hc1)
    hc3 = bx5 + hc2
    hc4 = max(hb8, hc3)
    hc5 = gx2 + hc4
    hc6 = hb7 + hc5
    hc7 = hb2 + hc6
    hc8 = hb5 + hc5
    hc9 = bd7 + hc4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hd9.
    hd0 = gx2 + hc2
    hd1 = max(hc9, hd0)
    hd2 = hb7 + hd1
    hd3 = max(hc8, hd2)
    hd4 = hb2 + hd3
    hd5 = ha3 + hb1
    hd6 = ha6 + ha9
    hd7 = max(hd5, hd6)
    hd8 = hc6 + hd7
    hd9 = max(hd4, hd8)

    # Sums of side lengths: s1+s2+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: he5, he7, he8, he9.
    he0 = c6 + hd9
    he1 = max(hc7, he0)
    he2 = gz7 + he1
    he3 = gz5 + he1
    he4 = gz7 + hd9
    he5 = max(he3, he4)
    he6 = am8 + he5
    he7 = max(he2, he6)
    he8 = j5 + aj9
    he9 = d6 + k7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hf5, hf8, hf9.
    hf0 = max(l3, he9)
    hf1 = aj9 + hf0
    hf2 = max(j5, hf1)
    hf3 = t9 + hf2
    hf4 = max(he8, hf3)
    hf5 = fz3 + hf4
    hf6 = fy9 + hf4
    hf7 = fz3 + hf2
    hf8 = max(hf6, hf7)
    hf9 = max(h8, o9)

    # Sums of side lengths: s0+s4+s5+s6, s0+s1+s4+s5+s6+s9, s2+s3+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hg1, hg3, hg4, hg5, hg6, hg7, hg8, hg9.
    hg0 = max(y3, bx5)
    hg1 = max(hf9, hg0)
    hg2 = hf8 + hg1
    hg3 = max(hf5, hg2)
    hg4 = s4 + c3
    hg5 = a1 + hg4
    hg6 = hf9 + hg5
    hg7 = s7 + eq1
    hg8 = hg6 + hg7
    hg9 = max(y3, ab8)

    # Sums of side lengths: s1+s2+s3+s4+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hh1, hh2, hh4, hh6, hh8, hh9.
    hh0 = hg8 + hg9
    hh1 = bd8 + cr2
    hh2 = max(fj8, hh1)
    hh3 = hf9 + hh2
    hh4 = max(j1, hh3)
    hh5 = hg9 + hh4
    hh6 = max(hg8, hh5)
    hh7 = bd9 + hh6
    hh8 = max(hh0, hh7)
    hh9 = fw1 + hh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hi4, hi6, hi8, hi9.
    hi0 = fv6 + hh6
    hi1 = max(hh9, hi0)
    hi2 = be5 + hi1
    hi3 = fv6 + hh8
    hi4 = max(hi2, hi3)
    hi5 = hg3 + hi4
    hi6 = hf5 + hg1
    hi7 = hi1 + hi6
    hi8 = max(hi5, hi7)
    hi9 = h8 + hi8

    # Sums of side lengths: s4+s7+s8+s10, s4+s6+s7+s8+s10, s0+s1+s2+s5+s7, s1+s4+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hj1, hj2, hj3, hj6, hj7, hj8, hj9.
    hj0 = hi4 + hi6
    hj1 = max(hi9, hj0)
    hj2 = i8 + m5
    hj3 = s6 + hj2
    hj4 = max(w8, hj3)
    hj5 = fu7 + hj4
    hj6 = max(j1, hj5)
    hj7 = b3 + bk5
    hj8 = gy4 + hj7
    hj9 = a1 + g8

    # Sums of side lengths: s0+s1+s4+s6+s7+s8+s9, s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hk0, hk1, hk3, hk4, hk7, hk8, hk9.
    hk0 = a6 + hj9
    hk1 = max(ad2, hk0)
    hk2 = n6 + hk1
    hk3 = max(j1, hk2)
    hk4 = s8 + bc7
    hk5 = hk3 + hk4
    hk6 = max(hj8, hk5)
    hk7 = hj6 + hk6
    hk8 = m0 + hk7
    hk9 = fu7 + hk6

    # Sums of side lengths: s1+s3+s5+s9, s3+s4+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hl3, hl4, hl5, hl8, hl9.
    hl0 = hj6 + hk3
    hl1 = max(hk9, hl0)
    hl2 = k2 + hl1
    hl3 = max(hk8, hl2)
    hl4 = a9 + f8
    hl5 = s5 + fu5
    hl6 = max(hl4, hl5)
    hl7 = gg1 + hl6
    hl8 = max(o4, hl7)
    hl9 = aa2 + hl6

    # Sums of side lengths: s1+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hm0, hm1, hm3, hm4, hm7, hm8, hm9.
    hm0 = max(hl8, hl9)
    hm1 = f8 + k7
    hm2 = hm0 + hm1
    hm3 = aa2 + hl8
    hm4 = max(hm2, hm3)
    hm5 = ac5 + hm4
    hm6 = hm1 + hm3
    hm7 = max(hm5, hm6)
    hm8 = hl3 + hm7
    hm9 = k2 + hk7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hn1, hn2, hn4, hn5, hn7, hn9.
    hn0 = hm4 + hm9
    hn1 = max(hm8, hn0)
    hn2 = max(j9, ac5)
    hn3 = cl9 + hn2
    hn4 = max(fc7, hn3)
    hn5 = max(ed4, fv2)
    hn6 = g4 + hn5
    hn7 = max(j1, hn6)
    hn8 = ac5 + cg8
    hn9 = max(j5, hn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ho0, ho5, ho7, ho9.
    ho0 = hn7 + hn9
    ho1 = hn4 + ho0
    ho2 = cl9 + ho0
    ho3 = hn5 + hn9
    ho4 = cg8 + hn7
    ho5 = max(ho3, ho4)
    ho6 = hn4 + ho5
    ho7 = max(ho2, ho6)
    ho8 = at3 + ho7
    ho9 = max(ho1, ho8)

    # Sums of side lengths: s4+s5+s7+s8, s4+s5+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hp0, hp1, hp2, hp3, hp4, hp5, hp6, hp7, hp8, hp9.
    hp0 = c5 + m5
    hp1 = s10 + hp0
    hp2 = max(fj2, hp1)
    hp3 = max(t9, er9)
    hp4 = max(ed3, hp3)
    hp5 = hp2 + hp4
    hp6 = ho9 + hp5
    hp7 = max(hp2, hp4)
    hp8 = ho9 + hp7
    hp9 = ho7 + hp5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hq5, hq7, hq9.
    hq0 = max(hp8, hp9)
    hq1 = az4 + hq0
    hq2 = max(hp6, hq1)
    hq3 = ab8 + hq2
    hq4 = az4 + hp6
    hq5 = max(hq3, hq4)
    hq6 = hn1 + hq5
    hq7 = hm7 + hm9
    hq8 = hq2 + hq7
    hq9 = max(hq6, hq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hr4, hr5, hr6, hr7, hr8, hr9.
    hr0 = e8 + hq9
    hr1 = hq5 + hq7
    hr2 = max(hr0, hr1)
    hr3 = hj1 + hr2
    hr4 = he7 + hr3
    hr5 = go1 + hr4
    hr6 = gc8 + hr5
    hr7 = he5 + hr3
    hr8 = hi8 + hr2
    hr9 = hj1 + hq9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ht3, ht9.
    ht0 = max(hr8, hr9)
    ht1 = he7 + ht0
    ht2 = max(hr7, ht1)
    ht3 = go1 + ht2
    ht4 = gl2 + go0
    ht5 = gm7 + gn6
    ht6 = gm5 + gn9
    ht7 = max(ht5, ht6)
    ht8 = gl4 + ht7
    ht9 = max(ht4, ht8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hu6, hu9.
    hu0 = hr4 + ht9
    hu1 = max(ht3, hu0)
    hu2 = ab8 + gc8
    hu3 = fp4 + gc6
    hu4 = max(hu2, hu3)
    hu5 = hu1 + hu4
    hu6 = max(hr6, hu5)
    hu7 = bh7 + hu6
    hu8 = hr5 + hu4
    hu9 = max(hu7, hu8)

    # Sums of side lengths: s1+s4+s5+s6+s10, s0+s6+s7+s9+s10, s0+s0+s3+s6+s7+s9+s10+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hv0, hv1, hv2, hv4, hv5, hv6, hv7, hv8, hv9.
    hv0 = max(bf9, bg0)
    hv1 = j8 + l2
    hv2 = max(ad7, gd1)
    hv3 = d7 + hv2
    hv4 = max(j1, hv3)
    hv5 = k4 + da2
    hv6 = max(v0, hv5)
    hv7 = hv4 + hv6
    hv8 = v0 + hv5
    hv9 = max(an3, ew7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hw0, hw2, hw7, hw8, hw9.
    hw0 = max(aa7, hv9)
    hw1 = hv6 + hw0
    hw2 = max(hv8, hw1)
    hw3 = hv2 + hw2
    hw4 = max(hv7, hw3)
    hw5 = hv1 + hw4
    hw6 = hv4 + hw2
    hw7 = max(hw5, hw6)
    hw8 = aj3 + hw7
    hw9 = hv1 + hw6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hx1, hx3, hx6, hx7, hx8, hx9.
    hx0 = max(hw8, hw9)
    hx1 = max(o1, dq3)
    hx2 = hw7 + hx1
    hx3 = max(hx0, hx2)
    hx4 = ew7 + hx3
    hx5 = hx0 + hx1
    hx6 = max(hx4, hx5)
    hx7 = max(dq3, gg1)
    hx8 = max(d4, gg1)
    hx9 = max(hx7, hx8)

    # Sums of side lengths: s1+s3+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hy0, hy2, hy4, hy7, hy9.
    hy0 = s10 + bq2
    hy1 = hx9 + hy0
    hy2 = hx7 + hx8
    hy3 = max(hy1, hy2)
    hy4 = hx6 + hy3
    hy5 = hx6 + hx9
    hy6 = hx3 + hy3
    hy7 = max(hy5, hy6)
    hy8 = d7 + hy7
    hy9 = max(hy4, hy8)

    # Sums of side lengths: s2+s4+s5+s8+s9, s2+s4+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: hz0, hz1, hz2, hz3, hz5, hz6, hz7, hz8, hz9.
    hz0 = s4 + f9
    hz1 = s4 + q3
    hz2 = max(hz0, hz1)
    hz3 = max(bd6, hz2)
    hz4 = gg1 + hz3
    hz5 = max(j5, hz4)
    hz6 = max(a3, w8)
    hz7 = fu9 + hz6
    hz8 = max(e8, hz6)
    hz9 = hz7 + hz8

    # Sums of side lengths: s0+s3+s4+s5, s0+s2+s3+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ia0, ia1, ia6, ia7, ia8, ia9.
    ia0 = s3 + bl9
    ia1 = f7 + ia0
    ia2 = max(ad4, ia1)
    ia3 = hz8 + ia2
    ia4 = max(hz7, ia3)
    ia5 = d7 + ia4
    ia6 = max(hz9, ia5)
    ia7 = fd0 + ia6
    ia8 = q7 + ia5
    ia9 = max(ac9, hb3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ib4, ib7, ib8, ib9.
    ib0 = ia6 + ia9
    ib1 = max(ia8, ib0)
    ib2 = t9 + ib1
    ib3 = max(ia7, ib2)
    ib4 = max(cb3, gg1)
    ib5 = max(c6, ib4)
    ib6 = ib1 + ib5
    ib7 = max(ib3, ib6)
    ib8 = hz5 + ib7
    ib9 = ib3 + ib5

    # Sums of side lengths: s0+s1+s4+s6+s7+s9+s10, s2+s3+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ic2, ic3, ic4, ic5, ic7, ic8, ic9.
    ic0 = hz3 + ib9
    ic1 = max(ib8, ic0)
    ic2 = g3 + et5
    ic3 = max(a3, eo4)
    ic4 = d6 + o5
    ic5 = max(cd5, ic4)
    ic6 = ic3 + ic5
    ic7 = max(ic2, ic6)
    ic8 = c9 + ic7
    ic9 = ic1 + ic8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: id5, id8, id9.
    id0 = c9 + ic3
    id1 = max(ic7, id0)
    id2 = hz5 + ib9
    id3 = id1 + id2
    id4 = max(ic9, id3)
    id5 = hy9 + id4
    id6 = v0 + id4
    id7 = ic8 + id2
    id8 = max(id6, id7)
    id9 = hy7 + id8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ie0, ie3, ie5, ie6, ie9.
    ie0 = max(id5, id9)
    ie1 = ai5 + ie0
    ie2 = hy9 + id8
    ie3 = max(ie1, ie2)
    ie4 = ea4 + hb5
    ie5 = max(z4, ie4)
    ie6 = ci2 + ie5
    ie7 = ci9 + ie5
    ie8 = ci2 + hb5
    ie9 = max(ie7, ie8)

    # Sums of side lengths: s0+s4+s7+s8, s0+s1+s3+s4+s7+s8, s0+s1+s3+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: if2, if5, if6, if7, if8, if9.
    if0 = max(ae5, ic4)
    if1 = ie9 + if0
    if2 = max(ie6, if1)
    if3 = v0 + if2
    if4 = ie6 + if0
    if5 = max(if3, if4)
    if6 = s8 + eo4
    if7 = a9 + if6
    if8 = s9 + if7
    if9 = max(r2, v0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ig0, ig2, ig3, ig4, ig7, ig9.
    ig0 = max(cj4, gq9)
    ig1 = if9 + ig0
    ig2 = max(if8, ig1)
    ig3 = fc1 + ig2
    ig4 = if5 + ig3
    ig5 = if2 + ig3
    ig6 = bo0 + if9
    ig7 = max(ig2, ig6)
    ig8 = if5 + ig7
    ig9 = max(ig5, ig8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ih1, ih2, ih3, ih4, ih6, ih7, ih8, ih9.
    ih0 = h8 + ig9
    ih1 = max(ig4, ih0)
    ih2 = max(c6, an3)
    ih3 = h0 + ih2
    ih4 = max(h0, ih2)
    ih5 = ak9 + ih4
    ih6 = max(ih3, ih5)
    ih7 = ih1 + ih6
    ih8 = t9 + ih6
    ih9 = ak9 + ih3

    # Sums of side lengths: s3+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ii0, ii2, ii4, ii6, ii8, ii9.
    ii0 = max(ih8, ih9)
    ii1 = ig9 + ii0
    ii2 = max(ih7, ii1)
    ii3 = max(c9, bf1)
    ii4 = s6 + gu8
    ii5 = ha7 + ii4
    ii6 = max(j1, ii5)
    ii7 = fw5 + ha7
    ii8 = max(ii6, ii7)
    ii9 = ii3 + ii8

    # Sums of side lengths: s0+s1+s8+s9, s0+s1+s4+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ij0, ij1, ij2, ij3, ij6, ij7, ij9.
    ij0 = max(fw6, ii9)
    ij1 = s1 + bf7
    ij2 = c5 + ij1
    ij3 = max(gf0, ij2)
    ij4 = max(ft6, ij3)
    ij5 = max(cr3, ij4)
    ij6 = j1 + ij5
    ij7 = cr3 + ij4
    ij8 = max(fu9, fv9)
    ij9 = ij5 + ij8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ik3, ik4, ik7, ik8, ik9.
    ik0 = max(ij7, ij9)
    ik1 = be5 + ik0
    ik2 = max(ij6, ik1)
    ik3 = ij0 + ik2
    ik4 = ii2 + ik3
    ik5 = ii8 + ik2
    ik6 = ij0 + ik0
    ik7 = max(ik5, ik6)
    ik8 = bc0 + ii2
    ik9 = ih1 + ii0

    # Sums of side lengths: s1+s4+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: il0, il2, il3, il4, il5, il6, il8, il9.
    il0 = max(ik8, ik9)
    il1 = ik7 + il0
    il2 = max(ik4, il1)
    il3 = max(bx5, gl5)
    il4 = max(fm2, ic4)
    il5 = s4 + cd5
    il6 = max(g6, il5)
    il7 = bc5 + il6
    il8 = max(bo2, il7)
    il9 = il4 + il8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: im0, im6, im8, im9.
    im0 = il3 + il9
    im1 = il2 + im0
    im2 = il4 + il6
    im3 = max(il8, im2)
    im4 = il3 + im3
    im5 = max(il9, im4)
    im6 = ik3 + il0
    im7 = im5 + im6
    im8 = max(im1, im7)
    im9 = c6 + im8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: in2, in5, in6, in7, in9.
    in0 = im0 + im6
    in1 = max(im9, in0)
    in2 = max(d1, r4)
    in3 = max(c9, in2)
    in4 = in1 + in3
    in5 = ie3 + in4
    in6 = hv0 + in5
    in7 = ie0 + in4
    in8 = im8 + in3
    in9 = max(in1, in8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: io6, io7, io8, io9.
    io0 = ie3 + in9
    io1 = max(in7, io0)
    io2 = hv0 + io1
    io3 = max(in5, io2)
    io4 = hb3 + io3
    io5 = max(in6, io4)
    io6 = hu9 + io5
    io7 = fi8 + io6
    io8 = hu9 + io3
    io9 = hu6 + io5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ip1, ip9.
    ip0 = max(io8, io9)
    ip1 = fi8 + ip0
    ip2 = fh8 + fi3
    ip3 = max(fi1, ip2)
    ip4 = fi6 + ip3
    ip5 = max(fi4, ip4)
    ip6 = en8 + ip5
    ip7 = en5 + fi7
    ip8 = max(ip6, ip7)
    ip9 = io6 + ip8

    # Sums of side lengths: s0+s3+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iq0, iq2, iq3, iq4, iq5, iq6, iq7, iq8, iq9.
    iq0 = max(ip1, ip9)
    iq1 = c1 + iq0
    iq2 = max(io7, iq1)
    iq3 = max(be5, cc4)
    iq4 = max(ad5, ec5)
    iq5 = max(r7, cv8)
    iq6 = s3 + cz6
    iq7 = iq5 + iq6
    iq8 = am2 + iq7
    iq9 = w3 + iq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ir1, ir3, ir7, ir9.
    ir0 = iq4 + iq9
    ir1 = max(gv8, iq5)
    ir2 = am2 + ir1
    ir3 = max(iq7, ir2)
    ir4 = w3 + ir3
    ir5 = max(iq8, ir4)
    ir6 = iq4 + ir5
    ir7 = max(iq9, ir6)
    ir8 = k5 + ir7
    ir9 = max(ir0, ir8)

    # Sums of side lengths: s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: it1, it2, it3, it4, it9.
    it0 = iq3 + ir9
    it1 = s8 + ab1
    it2 = max(ac5, it1)
    it3 = it0 + it2
    it4 = max(g4, aw8)
    it5 = iq3 + ir7
    it6 = max(ir9, it5)
    it7 = it2 + it6
    it8 = max(it0, it7)
    it9 = it4 + it8

    # Sums of side lengths: s1+s3+s7+s8+s10, s0+s1+s3+s4+s7+s8+s9+s10, s0+s0+s1+s2+s3+s3+s4+s5+s6+s7+s7+s8+s8+s9+s10, s0+s2+s3+s4+s5+s7, s0+s2+s5+s6+s7+s8+s9, s1+s2+s3+s4+s5+s6+s8.
    # Take maxima of the preceding terms.
    # Used in later blocks: iu0, iu1, iu2, iu3, iu4, iu5, iu6, iu7, iu8, iu9.
    iu0 = max(it3, it9)
    iu1 = s3 + r2
    iu2 = bc0 + iu1
    iu3 = aj2 + iu2
    iu4 = q2 + ia0
    iu5 = c3 + bt6
    iu6 = max(iu4, iu5)
    iu7 = aa6 + bv2
    iu8 = max(iu4, iu7)
    iu9 = max(iu6, iu8)

    # Sums of side lengths: s0+s2+s3+s4+s5+s7+s8+s9, s2+s3+s4+s8, s0+s3+s7+s8, s1+s4+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iv0, iv2, iv3, iv4, iv5, iv7, iv8, iv9.
    iv0 = gg1 + if6
    iv1 = iu9 + iv0
    iv2 = max(iu3, iv1)
    iv3 = c0 + c4
    iv4 = max(ek4, iv3)
    iv5 = s7 + e8
    iv6 = max(iv4, iv5)
    iv7 = iu9 + iv6
    iv8 = s8 + l2
    iv9 = iv7 + iv8

    # Sums of side lengths: s1+s4+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iw0, iw1, iw2, iw3, iw4, iw5, iw7, iw8, iw9.
    iw0 = max(iv2, iv9)
    iw1 = max(p4, t9)
    iw2 = s9 + l2
    iw3 = max(v0, iw2)
    iw4 = max(iw1, iw3)
    iw5 = iw0 + iw4
    iw6 = cv2 + iw4
    iw7 = iw1 + iw3
    iw8 = max(iw6, iw7)
    iw9 = iv7 + iw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ix0, ix3, ix5, ix7, ix8, ix9.
    ix0 = max(iw5, iw9)
    ix1 = q9 + ix0
    ix2 = iw0 + iw8
    ix3 = max(ix1, ix2)
    ix4 = max(dr5, ew7)
    ix5 = max(be5, bo0)
    ix6 = iw2 + ix5
    ix7 = max(iu2, ix6)
    ix8 = ix4 + ix7
    ix9 = ix4 + ix5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iy3, iy4, iy7, iy8, iy9.
    iy0 = max(ix7, ix9)
    iy1 = ak5 + iy0
    iy2 = max(ix8, iy1)
    iy3 = ix3 + iy2
    iy4 = iu0 + iy3
    iy5 = ix0 + iy2
    iy6 = ix3 + iy0
    iy7 = max(iy5, iy6)
    iy8 = bl9 + iu0
    iy9 = it3 + it4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: iz0, iz2, iz3, iz4, iz5, iz6, iz8, iz9.
    iz0 = max(iy8, iy9)
    iz1 = iy7 + iz0
    iz2 = max(iy4, iz1)
    iz3 = max(i5, z0)
    iz4 = max(er9, iz3)
    iz5 = max(l1, at8)
    iz6 = max(o1, et6)
    iz7 = iz5 + iz6
    iz8 = max(bj7, iz7)
    iz9 = bl3 + iz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ja2, ja4, ja5, ja7, ja8, ja9.
    ja0 = bl3 + iz6
    ja1 = gt2 + iz8
    ja2 = max(ja0, ja1)
    ja3 = eq1 + ja2
    ja4 = max(iz9, ja3)
    ja5 = max(bo3, eq1)
    ja6 = max(ae5, av8)
    ja7 = max(ja5, ja6)
    ja8 = z4 + ja7
    ja9 = ja5 + ja6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jb2, jb6, jb9.
    jb0 = eu8 + ja9
    jb1 = max(ja8, jb0)
    jb2 = max(l1, ab9)
    jb3 = jb1 + jb2
    jb4 = z4 + ja9
    jb5 = max(jb3, jb4)
    jb6 = ja4 + jb5
    jb7 = ja4 + jb1
    jb8 = ja2 + jb5
    jb9 = max(jb7, jb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jc0, jc2, jc3, jc4, jc5, jc6, jc8, jc9.
    jc0 = max(bt5, bu7)
    jc1 = jb9 + jc0
    jc2 = max(jb6, jc1)
    jc3 = max(j9, dw0)
    jc4 = max(z0, bl9)
    jc5 = max(jc3, jc4)
    jc6 = max(bl7, jc5)
    jc7 = jb9 + jc6
    jc8 = max(jc2, jc7)
    jc9 = max(q9, z0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jd1, jd3, jd4, jd5, jd6, jd7, jd8, jd9.
    jd0 = max(r2, ay0)
    jd1 = max(a3, ax6)
    jd2 = jd0 + jd1
    jd3 = max(cm6, jd2)
    jd4 = jc9 + jd3
    jd5 = max(z0, iz5)
    jd6 = jd4 + jd5
    jd7 = max(o1, ew7)
    jd8 = max(bm5, jd7)
    jd9 = jd6 + jd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: je7, je9.
    je0 = jc8 + jd9
    je1 = jc9 + jd1
    je2 = max(jd3, je1)
    je3 = jd5 + je2
    je4 = max(jd4, je3)
    je5 = jd8 + je4
    je6 = max(jd6, je5)
    je7 = jc2 + jc6
    je8 = je6 + je7
    je9 = max(je0, je8)

    # Sums of side lengths: s1+s3+s6, s1+s3+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jf2, jf3, jf5, jf6, jf7, jf8, jf9.
    jf0 = a8 + je9
    jf1 = jd9 + je7
    jf2 = max(jf0, jf1)
    jf3 = max(e5, ab9)
    jf4 = ja7 + jf3
    jf5 = max(ja9, jf4)
    jf6 = jf2 + jf5
    jf7 = s1 + o7
    jf8 = s10 + jf7
    jf9 = max(ew7, jf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jg0, jg1, jg2, jg3, jg9.
    jg0 = max(aw8, jf9)
    jg1 = jf6 + jg0
    jg2 = iz4 + jg1
    jg3 = max(a3, fa5)
    jg4 = ja7 + jf2
    jg5 = je9 + jf5
    jg6 = max(jg4, jg5)
    jg7 = jg0 + jg6
    jg8 = max(jf6, jg7)
    jg9 = iz4 + jg8

    # Sums of side lengths: s0+s2+s3+s5+s6+s9, s0+s2+s3+s5+s6+s9+s10, s0+s2+s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jh0, jh2, jh3, jh4, jh5, jh6, jh8, jh9.
    jh0 = max(jg1, jg9)
    jh1 = jg3 + jh0
    jh2 = max(jg2, jh1)
    jh3 = k4 + ad6
    jh4 = s10 + jh3
    jh5 = max(bl2, dj9)
    jh6 = max(q9, au2)
    jh7 = jh5 + jh6
    jh8 = max(jh4, jh7)
    jh9 = at3 + eo4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ji1, ji3, ji4, ji5, ji6, ji7, ji8, ji9.
    ji0 = max(a8, dq3)
    ji1 = max(a6, i2)
    ji2 = ji0 + ji1
    ji3 = max(jh9, ji2)
    ji4 = jh8 + ji3
    ji5 = max(ak5, dr5)
    ji6 = av9 + ji5
    ji7 = max(l1, bf8)
    ji8 = max(bn4, ji7)
    ji9 = max(e8, h6)

    # Sums of side lengths: s0+s2+s4+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jj1, jj3, jj4, jj6, jj8, jj9.
    jj0 = ji5 + ji9
    jj1 = max(dd5, jj0)
    jj2 = ji8 + jj1
    jj3 = max(ji6, jj2)
    jj4 = max(bo3, dw0)
    jj5 = ja2 + jj4
    jj6 = max(iz9, jj5)
    jj7 = bf8 + ji1
    jj8 = c3 + bo3
    jj9 = max(jj7, jj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jk5, jk8, jk9.
    jk0 = be8 + jj9
    jk1 = be8 + ji1
    jk2 = max(jj9, jk1)
    jk3 = q9 + jk2
    jk4 = max(jk0, jk3)
    jk5 = jj6 + jk4
    jk6 = ja2 + jk4
    jk7 = jj6 + jk2
    jk8 = max(jk6, jk7)
    jk9 = max(g4, q9)

    # Sums of side lengths: s1+s2+s3+s8, s1+s2+s3+s4+s5+s8, s1+s2+s3+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jl2, jl5, jl6, jl7, jl8, jl9.
    jl0 = max(o3, jk9)
    jl1 = jk8 + jl0
    jl2 = max(jk5, jl1)
    jl3 = a8 + jl2
    jl4 = jk5 + jl0
    jl5 = max(jl3, jl4)
    jl6 = jj3 + jl5
    jl7 = s8 + bh6
    jl8 = c5 + jl7
    jl9 = s7 + jl8

    # Sums of side lengths: s0+s1+s2+s3+s5+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jm0, jm3, jm4, jm5, jm6, jm7, jm8, jm9.
    jm0 = max(ed4, jl9)
    jm1 = p4 + jm0
    jm2 = c8 + jm0
    jm3 = max(j1, jm2)
    jm4 = max(jm1, jm3)
    jm5 = max(q9, fb7)
    jm6 = max(ed3, jm5)
    jm7 = i2 + dq5
    jm8 = max(r8, jm7)
    jm9 = max(at8, dq3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jn2, jn3, jn4, jn5, jn7, jn8, jn9.
    jn0 = jm8 + jm9
    jn1 = max(j1, jn0)
    jn2 = jm6 + jn1
    jn3 = jm4 + jn2
    jn4 = jl6 + jn3
    jn5 = ji4 + jn4
    jn6 = jm6 + jm8
    jn7 = max(jn1, jn6)
    jn8 = jm4 + jn7
    jn9 = jm0 + jn2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jo7, jo8, jo9.
    jo0 = max(jn8, jn9)
    jo1 = jl6 + jo0
    jo2 = jj1 + jl5
    jo3 = jj3 + jl2
    jo4 = max(jo2, jo3)
    jo5 = jn3 + jo4
    jo6 = max(jo1, jo5)
    jo7 = ji4 + jo6
    jo8 = jh8 + ji1
    jo9 = jh5 + ji3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jp5, jp8, jp9.
    jp0 = max(jo8, jo9)
    jp1 = jn4 + jp0
    jp2 = max(jo7, jp1)
    jp3 = cd5 + jp2
    jp4 = max(jn5, jp3)
    jp5 = jh2 + jp4
    jp6 = jh2 + jp2
    jp7 = jh0 + jp4
    jp8 = max(jp6, jp7)
    jp9 = cj4 + jp8

    # Sums of side lengths: s0+s2+s3+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jq0, jq1, jq2, jq3, jq5, jq7, jq8, jq9.
    jq0 = max(jp5, jp9)
    jq1 = max(ad2, cl3)
    jq2 = aj3 + fz6
    jq3 = max(jq1, jq2)
    jq4 = be5 + jq3
    jq5 = max(j1, jq4)
    jq6 = ak5 + jq3
    jq7 = max(jq5, jq6)
    jq8 = co3 + jq7
    jq9 = jq0 + jq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jr7, jr9.
    jr0 = iz2 + jq9
    jr1 = co1 + jq7
    jr2 = co3 + jq3
    jr3 = max(jr1, jr2)
    jr4 = jq0 + jr3
    jr5 = jp8 + jq8
    jr6 = max(jr4, jr5)
    jr7 = iy3 + iz0
    jr8 = jr6 + jr7
    jr9 = max(jr0, jr8)

    # Sums of side lengths: s0+s2+s3+s4+s5+s6+s7+s10, s2+s4+s5+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jt0, jt1, jt2, jt3, jt5, jt6, jt8, jt9.
    jt0 = bj9 + ek3
    jt1 = s2 + z2
    jt2 = max(hg4, jt1)
    jt3 = fb7 + jt2
    jt4 = max(jt0, jt3)
    jt5 = ak9 + jt4
    jt6 = be8 + jt5
    jt7 = ak9 + jt2
    jt8 = max(jt4, jt7)
    jt9 = be8 + jt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ju4, ju7, ju8, ju9.
    ju0 = max(jt5, jt9)
    ju1 = b6 + ju0
    ju2 = max(jt6, ju1)
    ju3 = et1 + ju0
    ju4 = max(ju2, ju3)
    ju5 = j7 + ju4
    ju6 = et1 + ju2
    ju7 = max(ju5, ju6)
    ju8 = max(ck2, du7)
    ju9 = ju7 + ju8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jv3, jv4, jv6, jv8, jv9.
    jv0 = fq3 + ju8
    jv1 = ck2 + du7
    jv2 = ch4 + ju8
    jv3 = max(jv1, jv2)
    jv4 = max(jv0, jv3)
    jv5 = ju4 + jv4
    jv6 = max(ju9, jv5)
    jv7 = j7 + eh9
    jv8 = max(ei4, jv7)
    jv9 = dw3 + jv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jw1, jw2, jw4, jw9.
    jw0 = ej6 + jv9
    jw1 = ej7 + jw0
    jw2 = jv6 + jw1
    jw3 = max(ej4, ek8)
    jw4 = jw0 + jw3
    jw5 = dw3 + eh9
    jw6 = dx9 + jv8
    jw7 = max(jw5, jw6)
    jw8 = ej7 + jw7
    jw9 = ej6 + jw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jx2, jx4, jx6, jx9.
    jx0 = max(jw4, jw9)
    jx1 = ju7 + jv4
    jx2 = max(ab9, ac5)
    jx3 = jv6 + jx2
    jx4 = max(jx1, jx3)
    jx5 = jx0 + jx4
    jx6 = max(jw2, jx5)
    jx7 = at9 + jx6
    jx8 = jw1 + jx4
    jx9 = max(jx7, jx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jy6, jy9.
    jy0 = du9 + dx3
    jy1 = du9 + dy3
    jy2 = max(dx3, jy1)
    jy3 = max(am2, bn4)
    jy4 = jy2 + jy3
    jy5 = max(jy0, jy4)
    jy6 = jx9 + jy5
    jy7 = jy0 + jy3
    jy8 = l1 + jy5
    jy9 = max(jy7, jy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: jz3, jz4, jz5, jz6, jz7, jz9.
    jz0 = jx6 + jy9
    jz1 = max(jy6, jz0)
    jz2 = bk5 + dy7
    jz3 = max(dy9, jz2)
    jz4 = jz1 + jz3
    jz5 = max(r6, fz7)
    jz6 = max(v0, y5)
    jz7 = max(e8, cr2)
    jz8 = r6 + jz7
    jz9 = max(jm7, jz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ka1, ka3, ka4, ka6, ka8, ka9.
    ka0 = hj2 + jz6
    ka1 = max(jm7, ka0)
    ka2 = max(jz9, ka1)
    ka3 = jz6 + ka2
    ka4 = max(j7, ab1)
    ka5 = jz6 + ka4
    ka6 = max(ka1, ka5)
    ka7 = da1 + jz7
    ka8 = max(jm7, ka7)
    ka9 = ka6 + ka8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kb4, kb8, kb9.
    kb0 = ka3 + ka9
    kb1 = max(dg4, ee3)
    kb2 = ka3 + kb1
    kb3 = jz9 + ka1
    kb4 = max(kb2, kb3)
    kb5 = max(ka6, ka8)
    kb6 = jz6 + kb5
    kb7 = kb4 + kb6
    kb8 = max(kb0, kb7)
    kb9 = jz5 + kb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kc2, kc3, kc6, kc8, kc9.
    kc0 = ka9 + kb4
    kc1 = max(kb9, kc0)
    kc2 = jz3 + kc1
    kc3 = jz4 + kc2
    kc4 = jz3 + kb8
    kc5 = dy7 + kc1
    kc6 = max(kc4, kc5)
    kc7 = jx9 + jz3
    kc8 = jy9 + kc7
    kc9 = cj4 + jz4

    # Sums of side lengths: s3+s5+s6+s7, s3+s5+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kd0, kd2, kd3, kd4, kd5, kd7, kd8, kd9.
    kd0 = max(kc8, kc9)
    kd1 = kc6 + kd0
    kd2 = max(kc3, kd1)
    kd3 = b5 + o7
    kd4 = s10 + kd3
    kd5 = max(bt6, kd4)
    kd6 = max(bu7, kd5)
    kd7 = kd4 + kd6
    kd8 = hn2 + kd7
    kd9 = max(cd6, dd7)

    # Sums of side lengths: s0+s2+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ke3, ke6, ke7, ke8, ke9.
    ke0 = hn2 + kd5
    ke1 = max(kd7, ke0)
    ke2 = kd9 + ke1
    ke3 = max(kd8, ke2)
    ke4 = eo4 + ke3
    ke5 = kd8 + kd9
    ke6 = max(ke4, ke5)
    ke7 = fb7 + ke6
    ke8 = s2 + bf7
    ke9 = max(cv4, du7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kf2, kf5, kf6, kf8, kf9.
    kf0 = max(ke8, ke9)
    kf1 = cr7 + kf0
    kf2 = max(cv1, kf1)
    kf3 = dc8 + kf2
    kf4 = dd0 + kf0
    kf5 = max(kf3, kf4)
    kf6 = ke7 + kf5
    kf7 = fb7 + ke3
    kf8 = max(ke6, kf7)
    kf9 = r6 + kf5

    # Sums of side lengths: s0+s2+s3+s4+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kg0, kg1, kg3, kg4, kg5, kg6, kg8, kg9.
    kg0 = dd0 + kf2
    kg1 = max(kf9, kg0)
    kg2 = kf8 + kg1
    kg3 = max(kf6, kg2)
    kg4 = de2 + eq4
    kg5 = max(dw7, hk0)
    kg6 = max(kg4, kg5)
    kg7 = a3 + kg6
    kg8 = max(j1, kg7)
    kg9 = db0 + kg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kh0, kh1, kh3, kh6, kh9.
    kh0 = ej7 + kg9
    kh1 = kg3 + kh0
    kh2 = db0 + kg6
    kh3 = max(kg8, kh2)
    kh4 = ej7 + kh3
    kh5 = ek8 + kg9
    kh6 = max(kh4, kh5)
    kh7 = j7 + kg3
    kh8 = ke7 + kg1
    kh9 = max(kh7, kh8)

    # Sums of side lengths: s0+s1+s2+s3+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ki1, ki4, ki5, ki6, ki7, ki9.
    ki0 = kh6 + kh9
    ki1 = max(kh1, ki0)
    ki2 = ad5 + ki1
    ki3 = kh0 + kh9
    ki4 = max(ki2, ki3)
    ki5 = a9 + kf2
    ki6 = cv5 + ki5
    ki7 = e7 + bq2
    ki8 = max(cr9, ki7)
    ki9 = cw1 + ki8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kj5, kj8, kj9.
    kj0 = max(ki6, ki9)
    kj1 = ab9 + kj0
    kj2 = r6 + kj0
    kj3 = cw1 + ki5
    kj4 = max(kj2, kj3)
    kj5 = max(kj1, kj4)
    kj6 = j7 + kj5
    kj7 = ab9 + kj4
    kj8 = max(kj6, kj7)
    kj9 = el0 + kj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kk7, kk8, kk9.
    kk0 = el3 + kj5
    kk1 = max(kj9, kk0)
    kk2 = ki4 + kk1
    kk3 = l1 + kk1
    kk4 = el3 + kj8
    kk5 = max(kk3, kk4)
    kk6 = ki1 + kk5
    kk7 = max(kk2, kk6)
    kk8 = ad1 + kk7
    kk9 = ki4 + kk5

    # Sums of side lengths: s1+s2+s3+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kl0, kl1, kl2, kl3, kl5, kl6, kl7, kl9.
    kl0 = max(kk8, kk9)
    kl1 = max(at9, de2)
    kl2 = m6 + bh6
    kl3 = max(ft6, kl2)
    kl4 = ej6 + kl3
    kl5 = max(ad3, kl4)
    kl6 = max(q7, ab6)
    kl7 = kl5 + kl6
    kl8 = max(z8, bk0)
    kl9 = dj5 + kl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: km0, km3, km4, km5, km6, km8, km9.
    km0 = max(dj3, kl9)
    km1 = max(r6, cq8)
    km2 = jz6 + km1
    km3 = max(ka1, km2)
    km4 = km0 + km3
    km5 = max(dg4, dw6)
    km6 = be8 + km5
    km7 = max(j7, o2)
    km8 = max(z0, km7)
    km9 = max(be8, km5)

    # Sums of side lengths: s2+s3+s4+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kn1, kn2, kn3, kn5, kn6, kn7, kn8, kn9.
    kn0 = km8 + km9
    kn1 = max(km6, kn0)
    kn2 = bx6 + gg1
    kn3 = max(am4, bu7)
    kn4 = kn3 + kn3
    kn5 = max(kn2, kn4)
    kn6 = kn1 + kn5
    kn7 = j1 + kn6
    kn8 = km9 + kn5
    kn9 = kn1 + kn3

    # Sums of side lengths: s2+s3+s4+s5+s6+s7+s8, s1+s2+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ko2, ko3, ko5, ko7, ko8, ko9.
    ko0 = max(kn8, kn9)
    ko1 = j1 + ko0
    ko2 = c5 + bg0
    ko3 = max(bl3, ko2)
    ko4 = kn6 + ko3
    ko5 = max(ko1, ko4)
    ko6 = j9 + ko5
    ko7 = max(kn7, ko6)
    ko8 = f8 + cr2
    ko9 = max(fj6, ko8)

    # Sums of side lengths: s0+s1+s2+s3+s7+s8, s0+s1+s2+s3+s4+s5+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kp1, kp4, kp5, kp6, kp8, kp9.
    kp0 = ck9 + ko9
    kp1 = max(j5, kp0)
    kp2 = cv8 + kp1
    kp3 = j5 + ck9
    kp4 = max(kp2, kp3)
    kp5 = ac1 + bh6
    kp6 = max(iu4, kp5)
    kp7 = ae3 + kp6
    kp8 = al3 + fo1
    kp9 = max(kp7, kp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kq0, kq1, kq2, kq3, kq4, kq5, kq6, kq7, kq9.
    kq0 = max(p4, cd5)
    kq1 = max(dg4, kq0)
    kq2 = kp9 + kq1
    kq3 = kp4 + kq2
    kq4 = ko7 + kq3
    kq5 = km4 + kq4
    kq6 = kl7 + kq5
    kq7 = ct4 + kq6
    kq8 = kl3 + kl6
    kq9 = max(kl5, kq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kr0, kr4, kr5, kr6, kr9.
    kr0 = kq5 + kq9
    kr1 = jz6 + km0
    kr2 = dj5 + km3
    kr3 = max(kr1, kr2)
    kr4 = kq4 + kr3
    kr5 = ko5 + kq3
    kr6 = kp1 + kq2
    kr7 = kp6 + kq1
    kr8 = max(kp9, kr7)
    kr9 = kp4 + kr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kt8, kt9.
    kt0 = max(kr6, kr9)
    kt1 = ko7 + kt0
    kt2 = max(kr5, kt1)
    kt3 = km4 + kt2
    kt4 = max(kr4, kt3)
    kt5 = kl7 + kt4
    kt6 = max(kr0, kt5)
    kt7 = bl9 + ct4
    kt8 = max(ct6, kt7)
    kt9 = kt6 + kt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ku0, ku1, ku3, ku4, ku6, ku7, ku9.
    ku0 = max(kq7, kt9)
    ku1 = max(cl2, ej2)
    ku2 = eh1 + ku1
    ku3 = max(ac9, de2)
    ku4 = cl2 + ku3
    ku5 = max(ku2, ku4)
    ku6 = jb2 + ku5
    ku7 = jz9 + ku6
    ku8 = jb2 + ku1
    ku9 = max(ku5, ku8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kv4, kv6, kv8, kv9.
    kv0 = jz9 + ku9
    kv1 = jz6 + ku6
    kv2 = max(kv0, kv1)
    kv3 = bj6 + kv2
    kv4 = max(ku7, kv3)
    kv5 = ku0 + kv4
    kv6 = kq6 + kt8
    kv7 = kv2 + kv6
    kv8 = max(kv5, kv7)
    kv9 = kl1 + kv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kw2, kw3, kw6, kw9.
    kw0 = kv4 + kv6
    kw1 = max(kv9, kw0)
    kw2 = kl0 + kw1
    kw3 = kd2 + kw2
    kw4 = kl0 + kv8
    kw5 = kk7 + kw1
    kw6 = max(kw4, kw5)
    kw7 = kc2 + kd0
    kw8 = m6 + kd2
    kw9 = max(kw7, kw8)

    # Sums of side lengths: s0+s1+s3+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kx1, kx4, kx5, kx6, kx8, kx9.
    kx0 = kw6 + kw9
    kx1 = max(kw3, kx0)
    kx2 = a8 + kx1
    kx3 = kw2 + kw9
    kx4 = max(kx2, kx3)
    kx5 = max(a3, ak5)
    kx6 = ef6 + gm0
    kx7 = max(bq3, kx6)
    kx8 = max(dw7, kx7)
    kx9 = bx4 + kx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ky0, ky2, ky3, ky6, ky8, ky9.
    ky0 = max(j1, kx9)
    ky1 = max(ad5, bc3)
    ky2 = max(ad5, da1)
    ky3 = ky1 + ky2
    ky4 = max(e7, bl9)
    ky5 = cd5 + iv4
    ky6 = max(kn2, ky5)
    ky7 = eg0 + iv4
    ky8 = max(ky6, ky7)
    ky9 = ky4 + ky8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: kz1, kz2, kz3, kz4, kz5, kz9.
    kz0 = eg0 + ky6
    kz1 = max(ky9, kz0)
    kz2 = ky3 + kz1
    kz3 = ky0 + kz2
    kz4 = cj4 + kz3
    kz5 = max(ee3, ky2)
    kz6 = kz1 + kz5
    kz7 = ky3 + ky8
    kz8 = max(kz6, kz7)
    kz9 = ky0 + kz8

    # Sums of side lengths: s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: la3, la5, la6, la7, la8, la9.
    la0 = kx8 + kz2
    la1 = max(kz9, la0)
    la2 = cj4 + la1
    la3 = max(kz3, la2)
    la4 = g4 + la3
    la5 = max(kz4, la4)
    la6 = h0 + la5
    la7 = max(r7, au2)
    la8 = max(j9, la7)
    la9 = b5 + p3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lb2, lb3, lb4, lb5, lb6, lb7, lb9.
    lb0 = max(bf8, la9)
    lb1 = max(q9, lb0)
    lb2 = max(dq3, hp0)
    lb3 = lb1 + lb2
    lb4 = la8 + lb3
    lb5 = max(p4, ab9)
    lb6 = lb4 + lb5
    lb7 = a3 + kl3
    lb8 = ee3 + kl3
    lb9 = max(ad3, lb8)

    # Sums of side lengths: s1+s2+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lc0, lc1, lc2, lc3, lc4, lc5, lc6, lc8, lc9.
    lc0 = max(lb7, lb9)
    lc1 = max(bl9, cv4)
    lc2 = lc0 + lc1
    lc3 = lb6 + lc2
    lc4 = max(ad5, ec4)
    lc5 = k4 + cr2
    lc6 = max(hz0, lc5)
    lc7 = ae3 + lc6
    lc8 = max(j5, lc7)
    lc9 = max(o8, r6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ld0, ld1, ld2, ld3, ld4, ld8, ld9.
    ld0 = max(bl9, lc9)
    ld1 = lc8 + ld0
    ld2 = lc4 + ld1
    ld3 = lc3 + ld2
    ld4 = max(q9, lb2)
    ld5 = la8 + ld4
    ld6 = max(lb3, ld5)
    ld7 = lb5 + ld6
    ld8 = max(lb4, ld7)
    ld9 = lc2 + ld8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: le0, le1, le4, le9.
    le0 = kl3 + lc1
    le1 = max(lc0, le0)
    le2 = lb6 + le1
    le3 = max(ld9, le2)
    le4 = ld2 + le3
    le5 = lc6 + ld0
    le6 = max(lc8, le5)
    le7 = lc4 + le6
    le8 = max(ld1, le7)
    le9 = lc3 + le8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lf1, lf3, lf6, lf7, lf8, lf9.
    lf0 = max(le4, le9)
    lf1 = max(a3, cv8)
    lf2 = lf0 + lf1
    lf3 = max(ld3, lf2)
    lf4 = dg4 + lf3
    lf5 = ld3 + lf1
    lf6 = max(lf4, lf5)
    lf7 = max(bl9, cq8)
    lf8 = max(ae3, al2)
    lf9 = lf7 + lf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lg2, lg3, lg4, lg7, lg9.
    lg0 = lf7 + lf7
    lg1 = max(ar0, lg0)
    lg2 = max(lf9, lg1)
    lg3 = bx4 + ky3
    lg4 = lg2 + lg3
    lg5 = ab1 + lg2
    lg6 = lf8 + lg1
    lg7 = max(lg5, lg6)
    lg8 = bx4 + kz5
    lg9 = max(ky3, lg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lh3, lh4, lh5, lh8, lh9.
    lh0 = lg7 + lg9
    lh1 = max(lg4, lh0)
    lh2 = p4 + ig7
    lh3 = max(ig3, lh2)
    lh4 = kz1 + lh3
    lh5 = lh1 + lh4
    lh6 = r6 + lh1
    lh7 = lg3 + lg7
    lh8 = max(lh6, lh7)
    lh9 = ky8 + lh3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: li6, li7, li8, li9.
    li0 = ig7 + kz1
    li1 = max(lh9, li0)
    li2 = lh8 + li1
    li3 = max(lh5, li2)
    li4 = da1 + li3
    li5 = lh4 + lh8
    li6 = max(li4, li5)
    li7 = lf6 + li6
    li8 = la6 + li7
    li9 = lf6 + li3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lj6, lj8, lj9.
    lj0 = lf3 + li6
    lj1 = max(li9, lj0)
    lj2 = la6 + lj1
    lj3 = h0 + la3
    lj4 = max(la5, lj3)
    lj5 = li7 + lj4
    lj6 = max(lj2, lj5)
    lj7 = ee3 + lj6
    lj8 = max(li8, lj7)
    lj9 = max(q9, cb3)

    # Sums of side lengths: s0+s4+s6+s7, s1+s2+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lk1, lk4, lk5, lk6, lk7, lk9.
    lk0 = lj6 + lj9
    lk1 = max(lj8, lk0)
    lk2 = j7 + lk1
    lk3 = lj8 + lj9
    lk4 = max(lk2, lk3)
    lk5 = kx5 + lk4
    lk6 = s4 + a6
    lk7 = d6 + l2
    lk8 = max(lk6, lk7)
    lk9 = i7 + lk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ll0, ll5, ll8, ll9.
    ll0 = max(dw7, lk9)
    ll1 = max(if8, ll0)
    ll2 = aj5 + ll1
    ll3 = bp7 + ll1
    ll4 = max(j1, ll3)
    ll5 = max(ll2, ll4)
    ll6 = cd5 + ll5
    ll7 = aj5 + ll4
    ll8 = max(ll6, ll7)
    ll9 = lg9 + ll8

    # Sums of side lengths: s0+s1+s2+s3+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lm0, lm3, lm5, lm6, lm7, lm8, lm9.
    lm0 = max(ae3, bc3)
    lm1 = max(cc4, lm0)
    lm2 = lg9 + lm1
    lm3 = max(lg3, lm2)
    lm4 = ll5 + lm3
    lm5 = max(ll9, lm4)
    lm6 = j1 + ed8
    lm7 = j1 + ed6
    lm8 = s2 + cr5
    lm9 = s9 + cl4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ln0, ln1, ln3, ln5, ln6, ln7, ln8, ln9.
    ln0 = max(ko2, lm9)
    ln1 = max(lm8, ln0)
    ln2 = ed8 + ln1
    ln3 = max(lm7, ln2)
    ln4 = bc3 + ln3
    ln5 = max(lm6, ln4)
    ln6 = max(r6, bj6)
    ln7 = max(r9, ln6)
    ln8 = max(aj5, ln7)
    ln9 = ln3 + ln8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lo0, lo3, lo4, lo5, lo7, lo9.
    lo0 = max(ln5, ln9)
    lo1 = ad5 + lo0
    lo2 = ln5 + ln8
    lo3 = max(lo1, lo2)
    lo4 = max(aj5, ck8)
    lo5 = max(r6, lo4)
    lo6 = max(bx4, cd5)
    lo7 = max(kg5, lm9)
    lo8 = lo6 + lo7
    lo9 = max(j1, lo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lp1, lp2, lp3, lp9.
    lp0 = lo5 + lo9
    lp1 = lo3 + lp0
    lp2 = dz4 + lp1
    lp3 = lm5 + lp2
    lp4 = lo0 + lp0
    lp5 = lo5 + lo7
    lp6 = max(lo9, lp5)
    lp7 = lo3 + lp6
    lp8 = max(lp4, lp7)
    lp9 = dz4 + lp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lq3, lq6, lq7, lq8, lq9.
    lq0 = max(lp1, lp9)
    lq1 = ll8 + lm3
    lq2 = lq0 + lq1
    lq3 = max(lp3, lq2)
    lq4 = bl9 + lq3
    lq5 = lp2 + lq1
    lq6 = max(lq4, lq5)
    lq7 = max(ae3, at8)
    lq8 = max(cd5, er9)
    lq9 = lq7 + lq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lr0, lr8, lr9.
    lr0 = j1 + lq9
    lr1 = max(cj4, ee3)
    lr2 = max(lq7, lq8)
    lr3 = j1 + lr2
    lr4 = max(c1, f9)
    lr5 = r9 + lr4
    lr6 = max(ll0, lr5)
    lr7 = lq9 + lr6
    lr8 = max(lr3, lr7)
    lr9 = lr1 + lr8

    # Sums of side lengths: s1+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lt0, lt1, lt2, lt5, lt9.
    lt0 = max(lr0, lr9)
    lt1 = s7 + jf7
    lt2 = max(bg5, lt1)
    lt3 = c8 + lt2
    lt4 = max(o4, lt3)
    lt5 = iu2 + lt4
    lt6 = iu2 + lt2
    lt7 = max(j3, hy0)
    lt8 = lt4 + lt7
    lt9 = max(lt6, lt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lu1, lu2, lu3, lu4, lu6, lu7, lu8, lu9.
    lu0 = ak5 + lt9
    lu1 = max(lt5, lu0)
    lu2 = lt0 + lu1
    lu3 = lq6 + lu2
    lu4 = iv8 + lu3
    lu5 = lk5 + lu4
    lu6 = kx4 + lu5
    lu7 = kx1 + lu5
    lu8 = lr8 + lu1
    lu9 = lt0 + lt9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lv6, lv9.
    lv0 = max(lu8, lu9)
    lv1 = lq6 + lv0
    lv2 = lq3 + lu2
    lv3 = max(lv1, lv2)
    lv4 = iv8 + lv3
    lv5 = max(lu3, lv4)
    lv6 = lk5 + lv5
    lv7 = kx5 + lk1
    lv8 = max(lk4, lv7)
    lv9 = lu4 + lv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lw4, lw6, lw8, lw9.
    lw0 = max(lv6, lv9)
    lw1 = kx4 + lw0
    lw2 = max(lu7, lw1)
    lw3 = e7 + lw2
    lw4 = max(lu6, lw3)
    lw5 = jr9 + lw4
    lw6 = jq9 + jr7
    lw7 = lw2 + lw6
    lw8 = max(lw5, lw7)
    lw9 = b4 + lw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lx1, lx2, lx5, lx7, lx8, lx9.
    lx0 = lw4 + lw6
    lx1 = max(lw9, lx0)
    lx2 = max(an8, hz1)
    lx3 = max(r3, hv5)
    lx4 = er9 + lx3
    lx5 = max(er9, lx3)
    lx6 = ek4 + lx5
    lx7 = max(lx4, lx6)
    lx8 = max(d7, v6)
    lx9 = lx7 + lx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ly0, ly2, ly5, ly8, ly9.
    ly0 = max(a3, er9)
    ly1 = lx5 + lx8
    ly2 = max(lx7, ly1)
    ly3 = ly0 + ly2
    ly4 = max(lx9, ly3)
    ly5 = kz1 + ly4
    ly6 = ky8 + ly4
    ly7 = kz1 + ly2
    ly8 = max(ly6, ly7)
    ly9 = max(dw0, jf3)

    # Sums of side lengths: s1+s2+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: lz1, lz4, lz5, lz6, lz7, lz8, lz9.
    lz0 = ly8 + ly9
    lz1 = max(ly5, lz0)
    lz2 = cj4 + lz1
    lz3 = ly5 + ly9
    lz4 = max(lz2, lz3)
    lz5 = max(bf8, bl9)
    lz6 = lz4 + lz5
    lz7 = max(j7, al0)
    lz8 = lz6 + lz7
    lz9 = s8 + a8

    # Sums of side lengths: s2+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ma0, ma1, ma4, ma5, ma7, ma8, ma9.
    ma0 = d0 + d6
    ma1 = max(lz9, ma0)
    ma2 = max(e7, ek4)
    ma3 = ma1 + ma2
    ma4 = max(j5, ma3)
    ma5 = max(e7, eg0)
    ma6 = ma5 + ma5
    ma7 = max(cv1, ma6)
    ma8 = it2 + ma7
    ma9 = max(e7, v6)

    # Sums of side lengths: s4+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mb0, mb1, mb3, mb5, mb9.
    mb0 = s7 + bj6
    mb1 = max(ma9, mb0)
    mb2 = ma8 + mb1
    mb3 = a3 + mb2
    mb4 = it2 + ma5
    mb5 = max(ma7, mb4)
    mb6 = mb1 + mb5
    mb7 = max(ma8, mb6)
    mb8 = a3 + mb7
    mb9 = max(mb2, mb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mc0, mc6, mc8, mc9.
    mc0 = max(cd5, ma9)
    mc1 = mb9 + mc0
    mc2 = max(mb3, mc1)
    mc3 = ma4 + mc2
    mc4 = ad5 + mc2
    mc5 = mb3 + mc0
    mc6 = max(mc4, mc5)
    mc7 = ma1 + mc6
    mc8 = max(mc3, mc7)
    mc9 = ac5 + mc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: md2, md9.
    md0 = ma4 + mc6
    md1 = max(mc9, md0)
    md2 = lz8 + md1
    md3 = lz8 + mc8
    md4 = lz1 + lz5
    md5 = max(lz4, md4)
    md6 = lz7 + md5
    md7 = max(lz6, md6)
    md8 = md1 + md7
    md9 = max(md3, md8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: me1, me2, me3, me4, me6, me7, me9.
    me0 = cr2 + md9
    me1 = max(md2, me0)
    me2 = max(c8, bg5)
    me3 = max(dq5, me2)
    me4 = max(iu5, iu7)
    me5 = c8 + me4
    me6 = max(j1, me5)
    me7 = max(y5, gv8)
    me8 = me4 + me7
    me9 = max(me6, me8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mf2, mf3, mf4, mf5, mf6, mf7, mf8, mf9.
    mf0 = bg5 + me9
    mf1 = iv8 + me9
    mf2 = me6 + me7
    mf3 = max(mf1, mf2)
    mf4 = max(mf0, mf3)
    mf5 = max(z0, fc5)
    mf6 = max(aa7, fc9)
    mf7 = max(mf5, mf6)
    mf8 = jf8 + mf7
    mf9 = mf5 + mf6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mg0, mg7, mg9.
    mg0 = max(mf8, mf9)
    mg1 = mf4 + mg0
    mg2 = me3 + mg1
    mg3 = mf4 + mf7
    mg4 = me9 + mg0
    mg5 = max(mg3, mg4)
    mg6 = me3 + mg5
    mg7 = max(mg1, mg6)
    mg8 = ig0 + mg7
    mg9 = max(mg2, mg8)

    # Sums of side lengths: s0+s4+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mh6, mh8, mh9.
    mh0 = me1 + mg9
    mh1 = lx2 + mh0
    mh2 = me1 + mg7
    mh3 = md9 + mg9
    mh4 = max(mh2, mh3)
    mh5 = lx2 + mh4
    mh6 = max(mh0, mh5)
    mh7 = cd6 + mh6
    mh8 = max(mh1, mh7)
    mh9 = s4 + da2

    # Sums of side lengths: s0+s1+s3+s5+s8+s9, s0+s2+s3+s4+s6, s0+s2+s3+s6+s7, s0+s2+s3+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mi0, mi1, mi2, mi3, mi4, mi5, mi6, mi7, mi9.
    mi0 = max(jf8, mh9)
    mi1 = j1 + mi0
    mi2 = a9 + ef9
    mi3 = s3 + ej2
    mi4 = q2 + bj3
    mi5 = s8 + mi4
    mi6 = max(hk1, mi5)
    mi7 = max(mi3, mi6)
    mi8 = max(mi2, mi7)
    mi9 = mi0 + mi8

    # Sums of side lengths: s1+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mj1, mj3, mj4, mj6, mj7, mj8, mj9.
    mj0 = max(j1, mi9)
    mj1 = max(aa7, fa5)
    mj2 = mj0 + mj1
    mj3 = max(mi1, mj2)
    mj4 = s7 + hm1
    mj5 = max(aa1, mj4)
    mj6 = max(iq6, mj5)
    mj7 = max(i5, cg7)
    mj8 = max(er9, mj7)
    mj9 = max(cj4, jc3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mk0, mk2, mk4, mk7, mk9.
    mk0 = max(ac5, mj9)
    mk1 = du2 + mk0
    mk2 = ac5 + mj9
    mk3 = dv4 + mk2
    mk4 = max(mk1, mk3)
    mk5 = fj2 + mk4
    mk6 = du2 + mk2
    mk7 = max(mk5, mk6)
    mk8 = gg1 + mk4
    mk9 = max(mk7, mk8)

    # Sums of side lengths: s2+s3+s7+s8+s9, s1+s4+s7+s8+s9, s1+s3+s7+s9, s2+s4+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ml0, ml1, ml2, ml3, ml4, ml5, ml7, ml8, ml9.
    ml0 = max(q9, cj4)
    ml1 = max(o1, ml0)
    ml2 = s8 + be8
    ml3 = s8 + dr0
    ml4 = max(ml2, ml3)
    ml5 = s7 + bn9
    ml6 = ml4 + ml5
    ml7 = max(bo2, ml6)
    ml8 = s9 + bx0
    ml9 = max(o1, ml8)

    # Sums of side lengths: s2+s4+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mm0, mm1, mm2, mm4, mm7, mm9.
    mm0 = s8 + bt5
    mm1 = max(fj2, mm0)
    mm2 = ml9 + mm1
    mm3 = ml7 + mm2
    mm4 = max(o1, mm1)
    mm5 = ml7 + mm4
    mm6 = ml4 + mm2
    mm7 = max(mm5, mm6)
    mm8 = fc2 + mm7
    mm9 = max(mm3, mm8)

    # Sums of side lengths: s1+s5+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mn0, mn1, mn2, mn3, mn4, mn6, mn9.
    mn0 = max(o1, fc5)
    mn1 = s5 + a3
    mn2 = mn0 + mn1
    mn3 = mm9 + mn2
    mn4 = ml1 + mn3
    mn5 = mm7 + mn2
    mn6 = max(mn0, mn1)
    mn7 = mm9 + mn6
    mn8 = max(mn5, mn7)
    mn9 = ml1 + mn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mo2, mo5, mo6, mo7, mo8, mo9.
    mo0 = max(mn3, mn9)
    mo1 = g5 + mo0
    mo2 = max(mn4, mo1)
    mo3 = i5 + mo2
    mo4 = g5 + mn4
    mo5 = max(mo3, mo4)
    mo6 = max(db1, ix5)
    mo7 = max(jf8, ml8)
    mo8 = j1 + mo7
    mo9 = mo6 + mo8

    # Sums of side lengths: s0+s1+s5, s0+s1+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mp1, mp2, mp3, mp4, mp5, mp7, mp9.
    mp0 = d7 + mo6
    mp1 = max(iu2, mp0)
    mp2 = s5 + a0
    mp3 = d0 + mp2
    mp4 = max(ad2, mp3)
    mp5 = max(cl1, mp4)
    mp6 = mo7 + mp5
    mp7 = max(j1, mp6)
    mp8 = mp1 + mp7
    mp9 = max(mo9, mp8)

    # Sums of side lengths: s1+s5+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mq0, mq1, mq4, mq7, mq8, mq9.
    mq0 = s8 + o0
    mq1 = mg0 + mq0
    mq2 = mp9 + mq1
    mq3 = mf7 + mq0
    mq4 = max(mg0, mq3)
    mq5 = mo8 + mp1
    mq6 = mq4 + mq5
    mq7 = max(mq2, mq6)
    mq8 = fc2 + mq7
    mq9 = mq1 + mq5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mr2, mr8, mr9.
    mr0 = max(mq8, mq9)
    mr1 = mo5 + mr0
    mr2 = mk9 + mr1
    mr3 = mo5 + mq7
    mr4 = mo2 + mr0
    mr5 = max(mr3, mr4)
    mr6 = mk9 + mr5
    mr7 = mk4 + mr1
    mr8 = max(mr6, mr7)
    mr9 = z0 + mr8

    # Sums of side lengths: s0+s4+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mt0, mt1, mt2, mt3, mt4, mt5, mt6, mt9.
    mt0 = max(mr2, mr9)
    mt1 = mj8 + mt0
    mt2 = g7 + eo4
    mt3 = max(aa7, er9)
    mt4 = mt2 + mt3
    mt5 = j1 + mt4
    mt6 = max(mt2, mt3)
    mt7 = j1 + mt6
    mt8 = hk1 + mt4
    mt9 = max(mt7, mt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mu1, mu2, mu3, mu9.
    mu0 = fc9 + mt9
    mu1 = max(mt5, mu0)
    mu2 = mt1 + mu1
    mu3 = mj6 + mu2
    mu4 = mt1 + mt9
    mu5 = mj8 + mr8
    mu6 = max(mt0, mu5)
    mu7 = mu1 + mu6
    mu8 = max(mu4, mu7)
    mu9 = mj6 + mu8

    # Sums of side lengths: s0+s2+s3+s4+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mv0, mv2, mv3, mv4, mv5, mv9.
    mv0 = max(mu2, mu9)
    mv1 = ad5 + mv0
    mv2 = max(mu3, mv1)
    mv3 = max(go9, mn1)
    mv4 = g2 + fj3
    mv5 = max(hk1, mp3)
    mv6 = max(mv4, mv5)
    mv7 = mi0 + mv6
    mv8 = max(j1, mv7)
    mv9 = mv3 + mv8

    # Sums of side lengths: s0+s4+s7+s9, s2+s4+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mw0, mw1, mw2, mw3, mw5, mw7, mw8, mw9.
    mw0 = max(mi1, mv9)
    mw1 = s4 + g3
    mw2 = max(cv2, mj4)
    mw3 = s9 + bt5
    mw4 = mw2 + mw3
    mw5 = max(co4, fc9)
    mw6 = mw2 + mw5
    mw7 = max(dq6, mw6)
    mw8 = max(mw4, mw7)
    mw9 = mt9 + mw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mx4, mx5, mx8, mx9.
    mx0 = mu1 + mw2
    mx1 = max(mw9, mx0)
    mx2 = mw1 + mx1
    mx3 = mu1 + mw8
    mx4 = max(mx2, mx3)
    mx5 = mw0 + mx4
    mx6 = mi1 + mv3
    mx7 = fc5 + mw0
    mx8 = max(mx6, mx7)
    mx9 = mx1 + mx8

    # Sums of side lengths: s1+s4+s5+s8+s9+s10, s1+s3+s4+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: my0, my1, my2, my3, my4, my5, my6, my7, my8, my9.
    my0 = max(mx5, mx9)
    my1 = a1 + al2
    my2 = max(s8, g7)
    my3 = mn1 + my2
    my4 = max(my1, my3)
    my5 = a9 + i8
    my6 = jt5 + my5
    my7 = max(o1, bg5)
    my8 = my6 + my7
    my9 = jt8 + my5

    # Sums of side lengths: s1+s4+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: mz0, mz2, mz4, mz5, mz6, mz7, mz8, mz9.
    mz0 = max(jt5, my9)
    mz1 = my7 + mz0
    mz2 = max(my6, mz1)
    mz3 = gg1 + mz2
    mz4 = max(my8, mz3)
    mz5 = my4 + mz4
    mz6 = a1 + i8
    mz7 = max(gg1, mz6)
    mz8 = mz5 + mz7
    mz9 = my0 + mz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: na5, na7, na8, na9.
    na0 = mx4 + mx8
    na1 = my4 + mz2
    na2 = my2 + mz4
    na3 = max(na1, na2)
    na4 = mz7 + na3
    na5 = max(mz5, na4)
    na6 = na0 + na5
    na7 = max(mz9, na6)
    na8 = z0 + na7
    na9 = mz8 + na0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nb1, nb2, nb8, nb9.
    nb0 = max(na8, na9)
    nb1 = mv2 + nb0
    nb2 = mj3 + nb1
    nb3 = mv2 + na7
    nb4 = mv0 + nb0
    nb5 = max(nb3, nb4)
    nb6 = mj3 + mj4
    nb7 = mi1 + mj1
    nb8 = max(nb6, nb7)
    nb9 = nb5 + nb8

    # Sums of side lengths: s0+s4+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nc1, nc2, nc3, nc8, nc9.
    nc0 = max(nb2, nb9)
    nc1 = s8 + bc0
    nc2 = max(cf7, nc1)
    nc3 = max(mn1, nc1)
    nc4 = max(nc2, nc3)
    nc5 = nc0 + nc4
    nc6 = nb1 + nb8
    nc7 = max(nc5, nc6)
    nc8 = e7 + nc7
    nc9 = nc4 + nc6

    # Sums of side lengths: s2+s4+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nd1, nd5, nd8, nd9.
    nd0 = max(nc8, nc9)
    nd1 = s6 + bo3
    nd2 = max(mq0, nd1)
    nd3 = nd0 + nd2
    nd4 = e7 + nc9
    nd5 = max(nd3, nd4)
    nd6 = bl7 + nd5
    nd7 = nd2 + nd4
    nd8 = max(nd6, nd7)
    nd9 = max(g4, i5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ne0, ne3, ne4, ne7, ne9.
    ne0 = max(iz4, nd9)
    ne1 = max(aa1, fa6)
    ne2 = r7 + ne1
    ne3 = ac5 + ne2
    ne4 = er9 + ne3
    ne5 = max(d7, ne1)
    ne6 = ne5 + ac1
    ne7 = max(ne2, ne6)
    ne8 = er9 + ne7
    ne9 = max(ne3, ne8)

    # Sums of side lengths: s1+s6+s7+s8+s9, s0+s2+s3+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nf0, nf2, nf4, nf5, nf7, nf8, nf9.
    nf0 = s6 + cb3
    nf1 = ne9 + nf0
    nf2 = max(ne4, nf1)
    nf3 = h6 + aj3
    nf4 = max(ad2, nf3)
    nf5 = max(cl1, nf4)
    nf6 = fc2 + nf5
    nf7 = max(j1, nf6)
    nf8 = du8 + iw2
    nf9 = max(e8, cx1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ng2, ng3, ng5, ng8, ng9.
    ng0 = du8 + nf9
    ng1 = du8 + et5
    ng2 = max(dk2, ng1)
    ng3 = max(ng0, ng2)
    ng4 = max(nf8, ng3)
    ng5 = iu2 + ng4
    ng6 = du8 + iu2
    ng7 = mo6 + ng4
    ng8 = max(ng6, ng7)
    ng9 = max(er9, fc2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nh1, nh2, nh5, nh7, nh8, nh9.
    nh0 = ng8 + ng9
    nh1 = max(ng5, nh0)
    nh2 = nf7 + nh1
    nh3 = du6 + mk2
    nh4 = du6 + mk0
    nh5 = max(mk2, nh4)
    nh6 = ad5 + nh5
    nh7 = max(nh3, nh6)
    nh8 = max(bl9, dw0)
    nh9 = max(mz6, nh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ni5, ni7, ni8, ni9.
    ni0 = bn1 + nh9
    ni1 = max(bl8, ni0)
    ni2 = nh7 + ni1
    ni3 = bn1 + nh7
    ni4 = nh5 + ni1
    ni5 = max(ni3, ni4)
    ni6 = e5 + ni5
    ni7 = max(ni2, ni6)
    ni8 = mk7 + ni7
    ni9 = nh2 + ni8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nj8, nj9.
    nj0 = mk7 + ni5
    nj1 = mk4 + ni7
    nj2 = max(nj0, nj1)
    nj3 = nh2 + nj2
    nj4 = nf7 + ng8
    nj5 = nf5 + nh1
    nj6 = max(nj4, nj5)
    nj7 = ni8 + nj6
    nj8 = max(nj3, nj7)
    nj9 = z0 + nj8

    # Sums of side lengths: s1+s3+s4+s5+s6+s7+s8+s10, s0+s2+s3+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nk1, nk2, nk6, nk7, nk9.
    nk0 = max(ni9, nj9)
    nk1 = nf2 + nk0
    nk2 = j1 + nk1
    nk3 = nf2 + nj8
    nk4 = ne9 + nk0
    nk5 = max(nk3, nk4)
    nk6 = j1 + nk5
    nk7 = hp1 + jf7
    nk8 = c0 + ad5
    nk9 = max(nk7, nk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nl1, nl3, nl4, nl5, nl7, nl8, nl9.
    nl0 = nk1 + nk9
    nl1 = max(nk6, nl0)
    nl2 = cd1 + nl1
    nl3 = max(nk2, nl2)
    nl4 = max(at8, dw0)
    nl5 = max(o1, et5)
    nl6 = nl4 + nl5
    nl7 = max(bj7, nl6)
    nl8 = mm4 + nl7
    nl9 = mm2 + nl4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nm0, nm3, nm6, nm8, nm9.
    nm0 = max(nl8, nl9)
    nm1 = bj3 + nm0
    nm2 = mm2 + nl7
    nm3 = max(nm1, nm2)
    nm4 = du6 + nm3
    nm5 = du6 + nm0
    nm6 = max(nm3, nm5)
    nm7 = iz3 + nm6
    nm8 = max(nm4, nm7)
    nm9 = mf3 + nm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nn1, nn9.
    nn0 = nl3 + nm9
    nn1 = ne0 + nn0
    nn2 = nl1 + nm9
    nn3 = mf3 + nm6
    nn4 = me9 + nm8
    nn5 = max(nn3, nn4)
    nn6 = nl3 + nn5
    nn7 = max(nn2, nn6)
    nn8 = ne0 + nn7
    nn9 = max(nn0, nn8)

    # Sums of side lengths: s0+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: no1, no2, no3, no4, no5, no6, no8, no9.
    no0 = ek4 + nn9
    no1 = max(nn1, no0)
    no2 = max(z0, aj4)
    no3 = f8 + ac1
    no4 = no2 + no3
    no5 = c8 + no4
    no6 = max(no2, no3)
    no7 = c8 + no6
    no8 = max(no4, no7)
    no9 = cv2 + no8

    # Sums of side lengths: s0+s3+s7+s8+s9, s0+s2+s3+s5+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: np0, np3, np5, np7, np8, np9.
    np0 = max(no5, no9)
    np1 = max(h6, bl9)
    np2 = max(t9, np1)
    np3 = max(z0, ac2)
    np4 = np2 + np3
    np5 = max(aj7, np4)
    np6 = dq4 + np2
    np7 = max(np5, np6)
    np8 = m5 + t9
    np9 = cc4 + np8

    # Sums of side lengths: s2+s3+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nq0, nq6, nq8, nq9.
    nq0 = s5 + hb3
    nq1 = max(dq4, nq0)
    nq2 = i5 + nq1
    nq3 = max(np9, nq2)
    nq4 = ac2 + nq3
    nq5 = ac2 + nq1
    nq6 = max(nq3, nq5)
    nq7 = c8 + nq6
    nq8 = max(nq4, nq7)
    nq9 = fj2 + jm3

    # Sums of side lengths: s2+s3+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nr0, nr1, nr4, nr5, nr6, nr7, nr8, nr9.
    nr0 = s5 + h6
    nr1 = max(ef9, nr0)
    nr2 = max(c8, ad5)
    nr3 = nr1 + nr2
    nr4 = max(gm8, nr3)
    nr5 = nq9 + nr4
    nr6 = nf0 + nr5
    nr7 = max(e5, cd1)
    nr8 = nq9 + nr1
    nr9 = max(fj5, hk0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nt1, nt5, nt7, nt8, nt9.
    nt0 = gg1 + nr9
    nt1 = max(jm3, nt0)
    nt2 = nr4 + nt1
    nt3 = max(nr8, nt2)
    nt4 = nf0 + nt3
    nt5 = max(nr5, nt4)
    nt6 = nr7 + nt5
    nt7 = max(nr6, nt6)
    nt8 = nq8 + nt7
    nt9 = np7 + nt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nu7, nu8, nu9.
    nu0 = nq6 + nt7
    nu1 = nq8 + nt5
    nu2 = max(nu0, nu1)
    nu3 = dq4 + np5
    nu4 = nu2 + nu3
    nu5 = max(nt9, nu4)
    nu6 = mj7 + nu5
    nu7 = nt8 + nu3
    nu8 = max(nu6, nu7)
    nu9 = ek4 + nu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nv5, nv6, nv8, nv9.
    nv0 = mj7 + nu7
    nv1 = max(nu9, nv0)
    nv2 = np0 + nv1
    nv3 = no8 + nv1
    nv4 = np0 + nu8
    nv5 = max(nv3, nv4)
    nv6 = max(y5, cj4)
    nv7 = nv5 + nv6
    nv8 = max(nv2, nv7)
    nv9 = no1 + nv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nw6, nw8, nw9.
    nw0 = nd8 + nv9
    nw1 = nd5 + nv9
    nw2 = nn9 + nv8
    nw3 = no1 + nv5
    nw4 = max(nw2, nw3)
    nw5 = nd8 + nw4
    nw6 = max(nw1, nw5)
    nw7 = v6 + nw6
    nw8 = max(nw0, nw7)
    nw9 = mh8 + nw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nx6, nx8, nx9.
    nx0 = lx1 + nw9
    nx1 = mh6 + nw8
    nx2 = mh8 + nw6
    nx3 = max(nx1, nx2)
    nx4 = lx1 + nx3
    nx5 = lw8 + nw9
    nx6 = max(nx4, nx5)
    nx7 = bj3 + nx6
    nx8 = max(nx0, nx7)
    nx9 = max(l3, fz6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ny0, ny1, ny2, ny3, ny4, ny5, ny6, ny7, ny8, ny9.
    ny0 = max(cx1, nx9)
    ny1 = max(bw3, ec5)
    ny2 = max(cf5, fa5)
    ny3 = v0 + ny2
    ny4 = np9 + ny3
    ny5 = ny1 + ny4
    ny6 = max(dq4, gl7)
    ny7 = ny3 + ny6
    ny8 = max(v0, ny2)
    ny9 = np9 + ny8

    # Sums of side lengths: s1+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: nz3, nz5, nz6, nz8, nz9.
    nz0 = max(ny7, ny9)
    nz1 = ny1 + nz0
    nz2 = max(ny4, nz1)
    nz3 = s5 + bk0
    nz4 = nz2 + nz3
    nz5 = max(ny5, nz4)
    nz6 = max(dq8, gg1)
    nz7 = nz2 + nz6
    nz8 = max(nz5, nz7)
    nz9 = max(y6, dr5)

    # Sums of side lengths: s1+s5+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oa0, oa2, oa4, oa5, oa6, oa8, oa9.
    oa0 = max(jf8, nz9)
    oa1 = ef9 + oa0
    oa2 = jf8 + nz9
    oa3 = max(oa1, oa2)
    oa4 = a1 + cr7
    oa5 = oa3 + oa4
    oa6 = nz8 + oa5
    oa7 = oa0 + oa4
    oa8 = max(oa3, oa7)
    oa9 = nz5 + nz6

    # Sums of side lengths: s3+s6+s7+s8, s0+s2+s3+s6+s7+s8+s9, s0+s2+s4+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ob1, ob2, ob3, ob4, ob5, ob6, ob8, ob9.
    ob0 = oa8 + oa9
    ob1 = max(oa6, ob0)
    ob2 = max(ef9, mw3)
    ob3 = m5 + o7
    ob4 = e7 + ob3
    ob5 = d6 + nc1
    ob6 = max(ob4, ob5)
    ob7 = c9 + ob6
    ob8 = max(j1, ob7)
    ob9 = ad3 + ob8

    # Sums of side lengths: s0+s1+s3+s5+s6, s2+s3+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oc1, oc4, oc5, oc8, oc9.
    oc0 = ad3 + ob6
    oc1 = o7 + mp2
    oc2 = max(cl0, oc1)
    oc3 = ob8 + oc2
    oc4 = max(oc0, oc3)
    oc5 = s8 + fa5
    oc6 = max(bw3, oc5)
    oc7 = oc4 + oc6
    oc8 = max(ob9, oc7)
    oc9 = go4 + oc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: od0, od2, od7, od8, od9.
    od0 = max(fp9, ic2)
    od1 = bg5 + od0
    od2 = max(j1, gp0)
    od3 = max(od1, od2)
    od4 = oc4 + od3
    od5 = max(oc9, od4)
    od6 = ob2 + od5
    od7 = oc8 + od3
    od8 = max(od6, od7)
    od9 = lt1 + od8

    # Sums of side lengths: s1+s4+s5+s7, s1+s2+s3+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oe1, oe3, oe6, oe8, oe9.
    oe0 = ob2 + od7
    oe1 = max(od9, oe0)
    oe2 = ob1 + oe1
    oe3 = s7 + aa6
    oe4 = ob1 + oe3
    oe5 = oa5 + oa9
    oe6 = max(oe4, oe5)
    oe7 = od8 + oe6
    oe8 = max(oe2, oe7)
    oe9 = c4 + bd5

    # Sums of side lengths: s0+s3+s4+s5+s6+s7+s8, s1+s2+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: of0, of1, of2, of3, of6, of7, of9.
    of0 = c3 + gd6
    of1 = d0 + l1
    of2 = max(of0, of1)
    of3 = max(oe9, of2)
    of4 = fk6 + of3
    of5 = max(ad3, of4)
    of6 = max(y6, fq3)
    of7 = of5 + of6
    of8 = of3 + of6
    of9 = max(of5, of8)

    # Sums of side lengths: s2+s5+s6+s7+s10, s0+s1+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: og0, og2, og3, og4, og5, og6, og7, og8, og9.
    og0 = max(y5, dq7)
    og1 = of9 + og0
    og2 = max(of7, og1)
    og3 = s7 + cc4
    og4 = max(d7, mz6)
    og5 = max(og3, og4)
    og6 = ab1 + cv8
    og7 = max(w2, cd5)
    og8 = og6 + og7
    og9 = og5 + og8

    # Sums of side lengths: s1+s2+s3+s4+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oh1, oh3, oh5, oh6, oh8, oh9.
    oh0 = jf8 + og9
    oh1 = max(of0, og6)
    oh2 = og5 + oh1
    oh3 = max(og8, oh2)
    oh4 = jf8 + oh3
    oh5 = max(og9, oh4)
    oh6 = max(c8, t9)
    oh7 = oh5 + oh6
    oh8 = max(oh0, oh7)
    oh9 = e4 + dk1

    # Sums of side lengths: s1+s4+s5+s6+s7, s1+s2+s4+s5+s6+s7+s8, s1+s4+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oi0, oi1, oi2, oi4, oi5, oi6, oi7, oi8, oi9.
    oi0 = s5 + l3
    oi1 = f7 + oi0
    oi2 = max(oh9, oi1)
    oi3 = c8 + oi2
    oi4 = max(j1, oi3)
    oi5 = oh8 + oi4
    oi6 = og2 + oi5
    oi7 = s4 + ae5
    oi8 = max(fa5, oi7)
    oi9 = max(ad2, jj8)

    # Sums of side lengths: s0+s2+s3+s5+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oj0, oj1, oj3, oj5, oj7, oj9.
    oj0 = max(of0, oi9)
    oj1 = ac5 + am4
    oj2 = max(oi9, oj1)
    oj3 = dr0 + oj2
    oj4 = oj0 + oj3
    oj5 = max(c8, cf8)
    oj6 = oj0 + oj5
    oj7 = max(j1, oj6)
    oj8 = oi9 + oj7
    oj9 = max(oj4, oj8)

    # Sums of side lengths: s0+s4+s6+s9, s0+s2+s3+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ok0, ok1, ok2, ok4, ok5, ok8, ok9.
    ok0 = s6 + bc0
    ok1 = e6 + iv5
    ok2 = max(jj8, ok1)
    ok3 = ok0 + ok2
    ok4 = max(j1, ok3)
    ok5 = oj9 + ok4
    ok6 = t9 + oj9
    ok7 = oj3 + oj7
    ok8 = max(ok6, ok7)
    ok9 = ok2 + ok8

    # Sums of side lengths: s1+s2+s5+s7, s1+s2+s3+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ol0, ol3, ol4, ol5, ol6, ol7, ol8, ol9.
    ol0 = max(ok5, ok9)
    ol1 = oi8 + ol0
    ol2 = ok4 + ok8
    ol3 = max(ol1, ol2)
    ol4 = b3 + d6
    ol5 = c4 + ol4
    ol6 = max(ad2, ed4)
    ol7 = max(ol5, ol6)
    ol8 = max(of0, ol7)
    ol9 = ok0 + ol8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: om7, om9.
    om0 = max(j1, ol9)
    om1 = ol3 + om0
    om2 = hp3 + om1
    om3 = ol3 + ol8
    om4 = ol0 + om0
    om5 = max(om3, om4)
    om6 = hp3 + om5
    om7 = max(om1, om6)
    om8 = c8 + om7
    om9 = max(om2, om8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: on0, on4, on9.
    on0 = oi6 + om9
    on1 = of9 + oi5
    on2 = oh5 + oi4
    on3 = oh8 + oi2
    on4 = max(on2, on3)
    on5 = og2 + on4
    on6 = max(on1, on5)
    on7 = om9 + on6
    on8 = oi6 + om7
    on9 = max(on7, on8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oo0, oo5, oo7, oo9.
    oo0 = max(fj2, jz6)
    oo1 = on9 + oo0
    oo2 = max(on0, oo1)
    oo3 = bl9 + oo2
    oo4 = on0 + oo0
    oo5 = max(oo3, oo4)
    oo6 = oe8 + oo5
    oo7 = oe1 + oe6
    oo8 = oo2 + oo7
    oo9 = max(oo6, oo8)

    # Sums of side lengths: s1+s5+s6+s8+s10, s0+s5+s6+s10, s0+s1+s3+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: op2, op3, op4, op5, op6, op7, op8, op9.
    op0 = ny0 + oo9
    op1 = oo5 + oo7
    op2 = max(op0, op1)
    op3 = s8 + aa1
    op4 = s10 + c3
    op5 = max(fa5, op4)
    op6 = max(op3, op5)
    op7 = s8 + fm3
    op8 = max(ol6, op7)
    op9 = op6 + op8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oq0, oq1, oq2, oq3, oq4, oq5, oq6, oq7, oq8, oq9.
    oq0 = max(j1, op9)
    oq1 = max(dq8, ek5)
    oq2 = max(r3, gv8)
    oq3 = max(eq1, nf0)
    oq4 = max(op4, oq3)
    oq5 = max(hv5, oq4)
    oq6 = max(er9, ml5)
    oq7 = max(dr6, ml5)
    oq8 = oq6 + oq7
    oq9 = oq5 + oq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: or1, or2, or9.
    or0 = oq2 + oq9
    or1 = oq1 + or0
    or2 = oq0 + or1
    or3 = max(oq6, oq7)
    or4 = oq5 + or3
    or5 = max(oq8, or4)
    or6 = oq2 + or5
    or7 = max(oq9, or6)
    or8 = oq1 + or7
    or9 = max(or0, or8)

    # Sums of side lengths: s1+s2+s4+s5+s6+s7+s9, s0+s3+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ot0, ot1, ot2, ot6, ot8, ot9.
    ot0 = d0 + bd4
    ot1 = s8 + v0
    ot2 = op6 + ot1
    ot3 = ot0 + ot2
    ot4 = max(du7, nf0)
    ot5 = oq0 + ot4
    ot6 = max(ot3, ot5)
    ot7 = or9 + ot6
    ot8 = max(or2, ot7)
    ot9 = max(dj2, oq4)

    # Sums of side lengths: s1+s5+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ou0, ou4, ou5, ou7, ou9.
    ou0 = s10 + fc2
    ou1 = ot9 + ou0
    ou2 = dj2 + oq4
    ou3 = max(ou1, ou2)
    ou4 = er9 + ou3
    ou5 = hn5 + ou4
    ou6 = er9 + ot9
    ou7 = max(ou3, ou6)
    ou8 = hn5 + nz3
    ou9 = max(j1, ou8)

    # Sums of side lengths: s0+s2+s3+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ov1, ov2, ov3, ov4, ov5, ov6, ov7, ov8, ov9.
    ov0 = ou7 + ou9
    ov1 = max(ou5, ov0)
    ov2 = max(o1, hj9)
    ov3 = max(q9, hj9)
    ov4 = max(ov2, ov3)
    ov5 = j1 + ov4
    ov6 = max(d7, db1)
    ov7 = ov5 + ov6
    ov8 = o5 + ej2
    ov9 = max(iu5, ov8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ow0, ow6, ow7, ow8, ow9.
    ow0 = max(iu7, ov9)
    ow1 = ov4 + ow0
    ow2 = max(j1, ow1)
    ow3 = ov6 + ow2
    ow4 = max(ov5, ow3)
    ow5 = fj2 + ow4
    ow6 = max(ov7, ow5)
    ow7 = ov1 + ow6
    ow8 = ot8 + ow7
    ow9 = ov1 + ow4

    # Sums of side lengths: s0+s1+s3+s5+s7+s8, s0+s2+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ox3, ox5, ox6, ox7, ox8, ox9.
    ox0 = hn5 + ou7
    ox1 = ow6 + ox0
    ox2 = max(ow9, ox1)
    ox3 = or1 + ot6
    ox4 = ox2 + ox3
    ox5 = max(ow8, ox4)
    ox6 = max(dk4, mj4)
    ox7 = a9 + cv2
    ox8 = max(ad2, ox7)
    ox9 = d6 + cx1

    # Sums of side lengths: s0+s2+s4+s5+s6+s8, s0+s2+s4+s5+s7+s8+s9, s2+s3+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oy0, oy1, oy2, oy3, oy4, oy5, oy6, oy9.
    oy0 = s8 + ox9
    oy1 = b6 + bu7
    oy2 = max(hk0, oy1)
    oy3 = max(oy0, oy2)
    oy4 = s3 + at3
    oy5 = max(r9, oy4)
    oy6 = dj3 + oy5
    oy7 = max(r2, bg6)
    oy8 = oy5 + oy7
    oy9 = max(dj3, oy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: oz1, oz4, oz7, oz8, oz9.
    oz0 = r0 + oy9
    oz1 = max(oy6, oz0)
    oz2 = oy3 + oz1
    oz3 = j1 + oy9
    oz4 = max(oz2, oz3)
    oz5 = ox8 + oz4
    oz6 = oy3 + oz3
    oz7 = max(oz5, oz6)
    oz8 = ot2 + oz7
    oz9 = max(op6, ot1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pa0, pa2, pa5, pa6, pa7, pa9.
    pa0 = j1 + oz4
    pa1 = oz9 + pa0
    pa2 = max(oz8, pa1)
    pa3 = ox6 + pa2
    pa4 = ot2 + pa0
    pa5 = max(pa3, pa4)
    pa6 = max(g4, db1)
    pa7 = max(fa5, pa6)
    pa8 = ou0 + oz9
    pa9 = max(ot2, pa8)

    # Sums of side lengths: s3+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pb1, pb2, pb4, pb5, pb6, pb7, pb8, pb9.
    pb0 = max(oc5, op4)
    pb1 = max(o1, q9)
    pb2 = pb0 + pb1
    pb3 = np9 + pb2
    pb4 = pa9 + pb3
    pb5 = pa7 + pb4
    pb6 = oz9 + pb3
    pb7 = max(pb0, pb1)
    pb8 = np9 + pb7
    pb9 = f8 + o7

    # Sums of side lengths: s3+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pc0, pc1, pc5, pc6, pc8, pc9.
    pc0 = m5 + pb9
    pc1 = max(fz6, pc0)
    pc2 = pb2 + pc1
    pc3 = max(pb8, pc2)
    pc4 = pa9 + pc3
    pc5 = max(pb6, pc4)
    pc6 = d7 + pa6
    pc7 = pc5 + pc6
    pc8 = max(pb5, pc7)
    pc9 = gv8 + pc8

    # Sums of side lengths: s1+s5+s7+s8+s9+s10, s2+s4+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pd1, pd2, pd3, pd4, pd5, pd6, pd7, pd8, pd9.
    pd0 = pb4 + pc6
    pd1 = max(pc9, pd0)
    pd2 = s7 + an8
    pd3 = max(dr5, nz3)
    pd4 = max(pd2, pd3)
    pd5 = pd1 + pd4
    pd6 = s10 + v6
    pd7 = oy0 + pb1
    pd8 = mi2 + pd7
    pd9 = pd6 + pd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pe0, pe1, pe3, pe5, pe6, pe8, pe9.
    pe0 = max(eh5, oy0)
    pe1 = fq3 + pe0
    pe2 = fv2 + pe1
    pe3 = max(ad2, oi1)
    pe4 = pd7 + pe3
    pe5 = max(pe2, pe4)
    pe6 = max(pd8, pe5)
    pe7 = t9 + pe6
    pe8 = max(pd9, pe7)
    pe9 = nz3 + pe6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pf0, pf1, pf2, pf3, pf4, pf6, pf7, pf8, pf9.
    pf0 = max(pe8, pe9)
    pf1 = max(fa5, nz3)
    pf2 = max(op4, pf1)
    pf3 = max(an8, nd1)
    pf4 = max(g3, cd1)
    pf5 = pf3 + pf4
    pf6 = max(dj3, pf5)
    pf7 = j1 + pf6
    pf8 = pf2 + pf7
    pf9 = pf0 + pf8

    # Sums of side lengths: s0+s2+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pg1, pg2, pg3, pg4, pg9.
    pg0 = pd5 + pf9
    pg1 = pa5 + pg0
    pg2 = ox5 + pg1
    pg3 = pa2 + pg0
    pg4 = s0 + ax5
    pg5 = max(nk7, pg4)
    pg6 = pf6 + pg5
    pg7 = j1 + pf4
    pg8 = max(pg6, pg7)
    pg9 = pf2 + pg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ph9.
    ph0 = max(pf7, pg9)
    ph1 = pf0 + ph0
    ph2 = pe6 + pf8
    ph3 = max(ph1, ph2)
    ph4 = pd5 + ph3
    ph5 = pc8 + pd4
    ph6 = max(pd1, ph5)
    ph7 = pf9 + ph6
    ph8 = max(ph4, ph7)
    ph9 = pa5 + ph8

    # Sums of side lengths: s0+s4+s8+s9+s10, s0+s4+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pi3, pi5, pi6, pi7, pi8, pi9.
    pi0 = max(pg3, ph9)
    pi1 = ek4 + ox5
    pi2 = ow7 + ox3
    pi3 = max(pi1, pi2)
    pi4 = pi0 + pi3
    pi5 = max(pg2, pi4)
    pi6 = i8 + bf7
    pi7 = d3 + z1
    pi8 = max(o1, pi7)
    pi9 = max(pi6, pi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pj0, pj1, pj2, pj3, pj4, pj5, pj6, pj9.
    pj0 = j1 + pi9
    pj1 = max(cq4, ol6)
    pj2 = max(mp3, pj1)
    pj3 = max(ob4, pj2)
    pj4 = j1 + pj3
    pj5 = pj0 + pj4
    pj6 = max(cl1, hk1)
    pj7 = pi9 + pj6
    pj8 = max(j1, pj7)
    pj9 = pj4 + pj8

    # Sums of side lengths: s1+s2+s4+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pk0, pk2, pk3, pk4, pk6, pk8, pk9.
    pk0 = e7 + pj2
    pk1 = ob3 + pk0
    pk2 = c8 + o2
    pk3 = max(ad2, og6)
    pk4 = max(pk2, pk3)
    pk5 = pj3 + pk4
    pk6 = max(pk1, pk5)
    pk7 = pj0 + pk6
    pk8 = max(pj9, pk7)
    pk9 = max(cg7, nc1)

    # Sums of side lengths: s0+s3+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pl1, pl2, pl4, pl5, pl6, pl7, pl8, pl9.
    pl0 = pk8 + pk9
    pl1 = max(pj5, pl0)
    pl2 = s10 + r9
    pl3 = max(ok0, pl2)
    pl4 = max(oq7, pl3)
    pl5 = max(o1, fk6)
    pl6 = j1 + pl5
    pl7 = max(er9, mz6)
    pl8 = max(av8, pb9)
    pl9 = max(pl7, pl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pm1, pm6, pm8, pm9.
    pm0 = pl6 + pl9
    pm1 = max(bl9, ek4)
    pm2 = max(mp5, pk2)
    pm3 = pl5 + pm2
    pm4 = max(j1, pm3)
    pm5 = pl9 + pm4
    pm6 = max(pl6, pm5)
    pm7 = pm1 + pm6
    pm8 = max(pm0, pm7)
    pm9 = pl4 + pm8

    # Sums of side lengths: s0+s4+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pn1, pn3, pn6, pn8, pn9.
    pn0 = j1 + na5
    pn1 = max(cl1, eh6)
    pn2 = mz8 + pn1
    pn3 = max(pn0, pn2)
    pn4 = j1 + pi8
    pn5 = mv5 + pi8
    pn6 = max(j1, pn5)
    pn7 = fc5 + pn6
    pn8 = max(pn4, pn7)
    pn9 = s10 + ai5

    # Sums of side lengths: s0+s3+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: po0, po1, po3, po4, po7, po9.
    po0 = max(fc5, pn9)
    po1 = max(cj8, cl1)
    po2 = po0 + po1
    po3 = max(j1, po2)
    po4 = s7 + t9
    po5 = po3 + po4
    po6 = po1 + po4
    po7 = max(po3, po6)
    po8 = mm0 + po7
    po9 = max(po5, po8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pp0, pp2, pp5, pp9.
    pp0 = pn8 + po9
    pp1 = pn3 + pp0
    pp2 = pm9 + pp1
    pp3 = pl4 + pm6
    pp4 = max(pm8, pp3)
    pp5 = pp1 + pp4
    pp6 = pn8 + po7
    pp7 = pn6 + po9
    pp8 = max(pp6, pp7)
    pp9 = pn3 + pp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pq6, pq7, pq8, pq9.
    pq0 = na5 + pn1
    pq1 = pp0 + pq0
    pq2 = max(pp9, pq1)
    pq3 = pm9 + pq2
    pq4 = max(pp5, pq3)
    pq5 = z0 + pq4
    pq6 = max(pp2, pq5)
    pq7 = pl1 + pq6
    pq8 = max(r9, cx1)
    pq9 = pl1 + pq4

    # Sums of side lengths: s0+s2+s3+s4+s5+s6, s1+s3+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pr1, pr3, pr4, pr5, pr6, pr8, pr9.
    pr0 = pk8 + pq6
    pr1 = max(pq9, pr0)
    pr2 = pq8 + pr1
    pr3 = max(pq7, pr2)
    pr4 = s3 + ox9
    pr5 = max(ad2, pr4)
    pr6 = max(me4, pr5)
    pr7 = gg1 + pr6
    pr8 = max(j1, pr7)
    pr9 = b3 + c4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pt0, pt3, pt5, pt6, pt9.
    pt0 = max(mm0, pr9)
    pt1 = mq0 + pt0
    pt2 = max(gq2, pt1)
    pt3 = max(dw0, op4)
    pt4 = pt0 + pt3
    pt5 = max(pt2, pt4)
    pt6 = dr5 + pt5
    pt7 = du9 + pt5
    pt8 = pt2 + pt3
    pt9 = max(pt7, pt8)

    # Sums of side lengths: s3+s4+s5+s6, s0+s2+s3+s4+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pu0, pu1, pu2, pu3, pu4, pu5, pu6, pu8, pu9.
    pu0 = max(pt6, pt9)
    pu1 = c5 + o7
    pu2 = ov6 + pu1
    pu3 = j1 + pu2
    pu4 = pu0 + pu3
    pu5 = pt5 + pu3
    pu6 = c0 + po4
    pu7 = max(ot0, pu6)
    pu8 = pu2 + pu7
    pu9 = max(it1, pu1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pv0, pv1, pv2, pv3, pv5, pv8, pv9.
    pv0 = hy0 + pu9
    pv1 = jj8 + pv0
    pv2 = max(ad2, op7)
    pv3 = max(oy0, pv2)
    pv4 = pu2 + pv3
    pv5 = max(pv1, pv4)
    pv6 = max(pu8, pv5)
    pv7 = pu0 + pv6
    pv8 = max(pu5, pv7)
    pv9 = ml5 + pv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pw4, pw6, pw7, pw8, pw9.
    pw0 = max(pu4, pv9)
    pw1 = pr8 + pw0
    pw2 = pr6 + pw0
    pw3 = pr8 + pv8
    pw4 = max(pw2, pw3)
    pw5 = p4 + pw4
    pw6 = max(pw1, pw5)
    pw7 = lx9 + pb4
    pw8 = ly2 + pb4
    pw9 = lx9 + pc5

    # Sums of side lengths: s0+s5+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: px1, px5, px6, px7, px8, px9.
    px0 = max(pw8, pw9)
    px1 = s5 + g4
    px2 = max(mq0, px1)
    px3 = px0 + px2
    px4 = max(pw7, px3)
    px5 = max(mw3, op4)
    px6 = max(nz3, px5)
    px7 = px4 + px6
    px8 = z0 + px4
    px9 = pw7 + px2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: py4, py6, py7, py8, py9.
    py0 = max(px8, px9)
    py1 = max(px7, py0)
    py2 = aj4 + py1
    py3 = px6 + py0
    py4 = max(py2, py3)
    py5 = pw6 + py4
    py6 = pr3 + py5
    py7 = pi5 + py6
    py8 = pr1 + py5
    py9 = pw6 + py1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: pz6, pz9.
    pz0 = pw4 + py4
    pz1 = max(py9, pz0)
    pz2 = pr3 + pz1
    pz3 = max(py8, pz2)
    pz4 = pg1 + pi3
    pz5 = pz3 + pz4
    pz6 = max(py7, pz5)
    pz7 = i5 + pz6
    pz8 = py6 + pz4
    pz9 = max(pz7, pz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qa0, qa1, qa3, qa4, qa6, qa7, qa8, qa9.
    qa0 = max(e7, l1)
    qa1 = max(mb0, qa0)
    qa2 = max(eo4, er9)
    qa3 = max(lz7, qa2)
    qa4 = max(iu7, jm7)
    qa5 = d7 + qa4
    qa6 = max(j1, qa5)
    qa7 = hm3 + qa6
    qa8 = qa3 + qa7
    qa9 = hm3 + qa4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qb5, qb8, qb9.
    qb0 = hm0 + qa6
    qb1 = max(qa9, qb0)
    qb2 = qa3 + qb1
    qb3 = max(qa7, qb2)
    qb4 = dr5 + qb3
    qb5 = max(qa8, qb4)
    qb6 = j7 + qb5
    qb7 = dr5 + qa8
    qb8 = max(qb6, qb7)
    qb9 = qa1 + qb8

    # Sums of side lengths: s1+s2+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qc1, qc3, qc4, qc5, qc6, qc7, qc8, qc9.
    qc0 = max(kl2, oh9)
    qc1 = max(pj1, qc0)
    qc2 = be8 + qc1
    qc3 = max(j1, qc2)
    qc4 = k7 + q8
    qc5 = max(cr2, oe3)
    qc6 = max(op4, qc5)
    qc7 = qc4 + qc6
    qc8 = max(qc4, qc6)
    qc9 = be8 + qc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qd1, qd2, qd3, qd5, qd8, qd9.
    qd0 = max(qc7, qc9)
    qd1 = max(c9, dw0)
    qd2 = qd0 + qd1
    qd3 = qc3 + qd2
    qd4 = qc8 + qd1
    qd5 = max(qd0, qd4)
    qd6 = qc3 + qd5
    qd7 = qc1 + qd2
    qd8 = max(qd6, qd7)
    qd9 = max(l3, cr2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qe0, qe2, qe5, qe7, qe9.
    qe0 = max(bl9, qd9)
    qe1 = qd8 + qe0
    qe2 = max(qd3, qe1)
    qe3 = ov4 + pu9
    qe4 = max(o4, qe3)
    qe5 = e7 + qe4
    qe6 = e7 + pu9
    qe7 = max(qe4, qe6)
    qe8 = ab9 + qe7
    qe9 = max(qe5, qe8)

    # Sums of side lengths: s2+s4+s5+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qf0, qf3, qf6, qf8, qf9.
    qf0 = s2 + ab0
    qf1 = max(ml5, qf0)
    qf2 = j1 + qf1
    qf3 = max(ad2, ad7)
    qf4 = max(oi1, qf3)
    qf5 = qf1 + qf4
    qf6 = max(j1, qf5)
    qf7 = hj9 + qf6
    qf8 = max(qf2, qf7)
    qf9 = qe9 + qf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qg0, qg3, qg5, qg6, qg7, qg9.
    qg0 = max(j9, l1)
    qg1 = qe7 + qf8
    qg2 = qe9 + qf6
    qg3 = max(qg1, qg2)
    qg4 = qg0 + qg3
    qg5 = max(qf9, qg4)
    qg6 = qe2 + qg5
    qg7 = qb9 + qg6
    qg8 = qa1 + qb5
    qg9 = max(qb8, qg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qh6, qh8, qh9.
    qh0 = qg6 + qg9
    qh1 = qd8 + qg5
    qh2 = qe2 + qg3
    qh3 = max(qh1, qh2)
    qh4 = qb9 + qh3
    qh5 = max(qh0, qh4)
    qh6 = max(j7, m2)
    qh7 = qh5 + qh6
    qh8 = max(qg7, qh7)
    qh9 = max(c9, ov6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qi3, qi5, qi6, qi7, qi8, qi9.
    qi0 = hn7 + jh4
    qi1 = hn7 + jh5
    qi2 = hn5 + jh4
    qi3 = max(qi1, qi2)
    qi4 = cq0 + qi3
    qi5 = max(qi0, qi4)
    qi6 = qh9 + qi5
    qi7 = max(gv8, op4)
    qi8 = qi6 + qi7
    qi9 = max(iu5, pr5)

    # Sums of side lengths: s0+s5+s7+s8+s10, s0+s1+s5+s6+s7+s8+s10, s1+s2+s3+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qj1, qj2, qj3, qj4, qj5, qj6, qj7, qj9.
    qj0 = ib4 + qi9
    qj1 = max(j1, qj0)
    qj2 = a2 + am6
    qj3 = a7 + qj2
    qj4 = max(h7, cb3)
    qj5 = qj3 + qj4
    qj6 = ac9 + bt6
    qj7 = max(og6, qj6)
    qj8 = an6 + qj7
    qj9 = max(qj5, qj8)

    # Sums of side lengths: s0+s2+s4+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qk2, qk3, qk4, qk5, qk6, qk7, qk9.
    qk0 = e7 + qj9
    qk1 = an6 + qj5
    qk2 = max(qk0, qk1)
    qk3 = c0 + cu9
    qk4 = max(p4, ew7)
    qk5 = qk3 + qk4
    qk6 = op4 + qk5
    qk7 = max(hk0, jj8)
    qk8 = c3 + qk7
    qk9 = max(qk5, qk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ql0, ql2, ql3, ql4, ql5, ql7, ql8, ql9.
    ql0 = max(e7, r2)
    ql1 = qk9 + ql0
    ql2 = max(qk6, ql1)
    ql3 = qk2 + ql2
    ql4 = qj1 + ql3
    ql5 = max(d7, fb7)
    ql6 = max(fa5, mw3)
    ql7 = ql5 + ql6
    ql8 = j1 + ql7
    ql9 = max(mw3, ql5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qm2, qm4, qm5, qm6, qm9.
    qm0 = j1 + ql9
    qm1 = mp4 + ql7
    qm2 = max(qm0, qm1)
    qm3 = aj4 + qm2
    qm4 = max(ql8, qm3)
    qm5 = ql4 + qm4
    qm6 = qi8 + qm5
    qm7 = qh9 + qi3
    qm8 = max(qi5, qm7)
    qm9 = qi7 + qm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qn1, qn2, qn8, qn9.
    qn0 = max(qi6, qm9)
    qn1 = qm5 + qn0
    qn2 = ql4 + qm2
    qn3 = qi9 + ql3
    qn4 = qk2 + qk9
    qn5 = qj9 + ql2
    qn6 = max(qn4, qn5)
    qn7 = qj1 + qn6
    qn8 = max(qn3, qn7)
    qn9 = qm4 + qn8

    # Sums of side lengths: s1+s3+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qo3, qo5, qo6, qo7, qo8, qo9.
    qo0 = max(qn2, qn9)
    qo1 = qi8 + qo0
    qo2 = max(qn1, qo1)
    qo3 = max(o1, aj4)
    qo4 = qo2 + qo3
    qo5 = max(qm6, qo4)
    qo6 = s8 + jf7
    qo7 = max(oe3, qo6)
    qo8 = max(dq5, hj9)
    qo9 = ov9 + qo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qp4, qp5, qp8, qp9.
    qp0 = max(j1, qo9)
    qp1 = max(fv2, qf3)
    qp2 = hj9 + qp1
    qp3 = max(j1, qp2)
    qp4 = qp0 + qp3
    qp5 = qo7 + qp4
    qp6 = ov9 + qp3
    qp7 = qp0 + qp1
    qp8 = max(qp6, qp7)
    qp9 = e7 + qo7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qq0, qq2, qq4, qq6, qq9.
    qq0 = max(o4, qp9)
    qq1 = qp8 + qq0
    qq2 = max(qp5, qq1)
    qq3 = qe9 + qq2
    qq4 = qp4 + qq0
    qq5 = qe7 + qq4
    qq6 = max(qq3, qq5)
    qq7 = a8 + qq6
    qq8 = qe9 + qq4
    qq9 = max(qq7, qq8)

    # Sums of side lengths: s1+s4+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qr1, qr3, qr5, qr6, qr7, qr8, qr9.
    qr0 = qo5 + qq9
    qr1 = qm6 + qo3
    qr2 = qq6 + qr1
    qr3 = max(qr0, qr2)
    qr4 = o1 + pe0
    qr5 = max(ad3, qr4)
    qr6 = s8 + fc5
    qr7 = qr5 + qr6
    qr8 = gv8 + qr7
    qr9 = max(d7, hj9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qt1, qt3, qt5, qt7, qt8, qt9.
    qt0 = pe0 + qr6
    qt1 = max(qr5, qt0)
    qt2 = gv8 + qt1
    qt3 = max(qr7, qt2)
    qt4 = qr9 + qt3
    qt5 = max(qr8, qt4)
    qt6 = ar8 + qj7
    qt7 = max(qj5, qt6)
    qt8 = e7 + qt7
    qt9 = ar8 + qj5

    # Sums of side lengths: s0+s2+s4+s5+s6+s8+s9, s0+s3+s4+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qu0, qu1, qu2, qu3, qu5, qu6, qu7, qu9.
    qu0 = max(qt8, qt9)
    qu1 = s9 + oy0
    qu2 = max(ad2, qu1)
    qu3 = max(gf0, qu2)
    qu4 = c9 + qu3
    qu5 = max(j1, qu4)
    qu6 = a6 + w8
    qu7 = max(pv2, qu6)
    qu8 = ml5 + qu7
    qu9 = max(j1, qu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qv0, qv1, qv2, qv3, qv6, qv9.
    qv0 = qu5 + qu9
    qv1 = qu0 + qv0
    qv2 = qt5 + qv1
    qv3 = qr3 + qv2
    qv4 = qu5 + qu7
    qv5 = qu3 + qu9
    qv6 = max(qv4, qv5)
    qv7 = qu0 + qv6
    qv8 = qt7 + qv0
    qv9 = max(qv7, qv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qw5, qw8, qw9.
    qw0 = qt5 + qv9
    qw1 = qt3 + qv1
    qw2 = max(qw0, qw1)
    qw3 = qq9 + qr1
    qw4 = qw2 + qw3
    qw5 = max(qv3, qw4)
    qw6 = ek4 + qw5
    qw7 = qv2 + qw3
    qw8 = max(qw6, qw7)
    qw9 = qh8 + qw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qx6, qx8, qx9.
    qx0 = qg7 + qh6
    qx1 = qw5 + qx0
    qx2 = max(qw9, qx1)
    qx3 = pz9 + qx2
    qx4 = cr2 + qx2
    qx5 = qw8 + qx0
    qx6 = max(qx4, qx5)
    qx7 = pz6 + qx6
    qx8 = max(qx3, qx7)
    qx9 = e8 + qx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qy1, qy2, qy3, qy5, qy6, qy7, qy9.
    qy0 = pz9 + qx6
    qy1 = max(qx9, qy0)
    qy2 = op2 + qy1
    qy3 = max(c8, ek4)
    qy4 = pe5 + qy3
    qy5 = max(pd9, qy4)
    qy6 = max(mm0, qy3)
    qy7 = max(oc1, pg4)
    qy8 = ou0 + qy7
    qy9 = max(ad3, qy8)

    # Sums of side lengths: s0+s1+s3+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: qz2, qz4, qz5, qz6, qz7, qz9.
    qz0 = qy6 + qy9
    qz1 = qy6 + qy7
    qz2 = max(qy9, qz1)
    qz3 = eq1 + qz2
    qz4 = max(qz0, qz3)
    qz5 = a6 + bn9
    qz6 = max(pe3, qz5)
    qz7 = max(qk7, qz6)
    qz8 = t9 + qz7
    qz9 = max(j1, qz8)

    # Sums of side lengths: s2+s4+s5+s8+s10, s0+s4+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ra0, ra1, ra2, ra5, ra7, ra8, ra9.
    ra0 = s2 + al2
    ra1 = max(fc1, nc1)
    ra2 = max(ra0, ra1)
    ra3 = qz9 + ra2
    ra4 = qz7 + ra2
    ra5 = max(qz9, ra4)
    ra6 = c8 + ra5
    ra7 = max(ra3, ra6)
    ra8 = s7 + bl9
    ra9 = max(t9, go9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rb0, rb3, rb6, rb7, rb9.
    rb0 = max(fl4, ra9)
    rb1 = ra8 + rb0
    rb2 = fl4 + ra9
    rb3 = max(rb1, rb2)
    rb4 = jt2 + rb0
    rb5 = max(rb3, rb4)
    rb6 = ra7 + rb5
    rb7 = jt2 + rb3
    rb8 = max(dt1, nf0)
    rb9 = rb5 + rb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rc2, rc5, rc6, rc7, rc8, rc9.
    rc0 = max(rb7, rb9)
    rc1 = ra5 + rc0
    rc2 = max(rb6, rc1)
    rc3 = cg6 + rc2
    rc4 = ra7 + rc0
    rc5 = max(rc3, rc4)
    rc6 = qz4 + rc5
    rc7 = qy5 + rc6
    rc8 = pe5 + rc6
    rc9 = qz4 + rc2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rd1, rd4, rd5, rd7, rd9.
    rd0 = qz2 + rc5
    rd1 = max(rc9, rd0)
    rd2 = qy5 + rd1
    rd3 = max(rc8, rd2)
    rd4 = max(mm0, nz3)
    rd5 = max(v0, rd4)
    rd6 = rd3 + rd5
    rd7 = max(rc7, rd6)
    rd8 = mw1 + rd1
    rd9 = max(rc6, rd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: re0, re2, re5, re6, re8, re9.
    re0 = max(aj4, ou0)
    re1 = max(v0, z0)
    re2 = max(re0, re1)
    re3 = max(lk6, pd6)
    re4 = max(dv0, mj4)
    re5 = max(re3, re4)
    re6 = max(fa5, mq0)
    re7 = max(eh4, re6)
    re8 = max(cr5, mi3)
    re9 = re7 + re8

    # Sums of side lengths: s0+s1+s4+s5+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rf0, rf1, rf2, rf3, rf4, rf8, rf9.
    rf0 = max(ad3, re9)
    rf1 = re5 + rf0
    rf2 = max(b6, ae5)
    rf3 = a6 + my1
    rf4 = rf2 + rf3
    rf5 = max(c8, k9)
    rf6 = max(db1, ef9)
    rf7 = rf2 + rf6
    rf8 = max(dj3, rf7)
    rf9 = rf5 + rf8

    # Sums of side lengths: s3+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rg4, rg5, rg7, rg8, rg9.
    rg0 = max(rf4, rf9)
    rg1 = max(ek4, nf0)
    rg2 = rg0 + rg1
    rg3 = rf8 + rg1
    rg4 = max(rg0, rg3)
    rg5 = max(fa5, fr1)
    rg6 = rg4 + rg5
    rg7 = max(rg2, rg6)
    rg8 = max(du6, ra8)
    rg9 = c4 + g7

    # Sums of side lengths: s1+s2+s3+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rh5, rh6, rh9.
    rh0 = l1 + rg9
    rh1 = max(qu1, rh0)
    rh2 = max(ed4, rh1)
    rh3 = mn1 + rh2
    rh4 = max(j1, rh3)
    rh5 = mm2 + rh4
    rh6 = rg8 + rh5
    rh7 = mm4 + rh4
    rh8 = mm2 + rh2
    rh9 = max(rh7, rh8)

    # Sums of side lengths: s2+s5+s7+s8+s9, s1+s2+s3+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ri1, ri3, ri4, ri5, ri6, ri7, ri8, ri9.
    ri0 = rg8 + rh9
    ri1 = max(rh5, ri0)
    ri2 = z0 + ri1
    ri3 = max(rh6, ri2)
    ri4 = max(l1, v0)
    ri5 = s7 + f9
    ri6 = max(y5, ri5)
    ri7 = max(v0, ek5)
    ri8 = a8 + m1
    ri9 = max(fj8, ri8)

    # Sums of side lengths: s0+s1+s3+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rj1, rj4, rj7, rj8, rj9.
    rj0 = ri7 + ri9
    rj1 = max(z0, ek4)
    rj2 = ri9 + rj1
    rj3 = max(j1, rj2)
    rj4 = max(rj0, rj3)
    rj5 = ri6 + rj4
    rj6 = ri7 + rj3
    rj7 = max(rj5, rj6)
    rj8 = max(v0, op3)
    rj9 = c4 + mp2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rk0, rk2, rk3, rk4, rk5, rk6, rk7, rk8, rk9.
    rk0 = max(oy0, rj9)
    rk1 = fc1 + rk0
    rk2 = max(kp8, rk1)
    rk3 = j1 + rk2
    rk4 = rj8 + rk3
    rk5 = rj7 + rk4
    rk6 = ri4 + rk5
    rk7 = j1 + rk0
    rk8 = max(oc1, ol6)
    rk9 = rk2 + rk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rl7, rl9.
    rl0 = max(rk7, rk9)
    rl1 = rj8 + rl0
    rl2 = max(rk3, rl1)
    rl3 = rj7 + rl2
    rl4 = rj4 + rk4
    rl5 = max(rl3, rl4)
    rl6 = ri4 + rl5
    rl7 = max(rk5, rl6)
    rl8 = cg7 + rl7
    rl9 = max(rk6, rl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rm1, rm2, rm3, rm4, rm5, rm6, rm9.
    rm0 = ri3 + rl9
    rm1 = rg7 + rm0
    rm2 = rf1 + rm1
    rm3 = re2 + rm2
    rm4 = rd9 + rm3
    rm5 = rd7 + rm4
    rm6 = rg4 + rm0
    rm7 = ri3 + rl7
    rm8 = ri1 + rl9
    rm9 = max(rm7, rm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rn9.
    rn0 = rg7 + rm9
    rn1 = max(rm6, rn0)
    rn2 = rf1 + rn1
    rn3 = re5 + re8
    rn4 = max(rf0, rn3)
    rn5 = rm1 + rn4
    rn6 = max(rn2, rn5)
    rn7 = re2 + rn6
    rn8 = max(rm2, rn7)
    rn9 = rd9 + rn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ro4, ro6, ro7, ro9.
    ro0 = rd1 + rm3
    ro1 = max(rn9, ro0)
    ro2 = t9 + rd7
    ro3 = rc7 + rd5
    ro4 = max(ro2, ro3)
    ro5 = ro1 + ro4
    ro6 = max(rm5, ro5)
    ro7 = max(a8, cd0)
    ro8 = max(t9, ro7)
    ro9 = e7 + ro8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rp0, rp3, rp5, rp7, rp9.
    rp0 = qd1 + ro9
    rp1 = qc3 + rp0
    rp2 = qc1 + rp0
    rp3 = max(e7, ro7)
    rp4 = qd1 + rp3
    rp5 = max(ro9, rp4)
    rp6 = qc3 + rp5
    rp7 = max(rp2, rp6)
    rp8 = qe0 + rp7
    rp9 = max(rp1, rp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rq3, rq5, rq7, rq8, rq9.
    rq0 = ro6 + rp9
    rq1 = rm4 + ro4
    rq2 = gl7 + ro6
    rq3 = max(rq1, rq2)
    rq4 = rp7 + rq3
    rq5 = max(rq0, rq4)
    rq6 = gn0 + nd1
    rq7 = max(gm8, rq6)
    rq8 = max(cx1, dw0)
    rq9 = gn0 + rq8

    # Sums of side lengths: s0+s3+s4+s6+s7+s8+s9+s10, s1+s2+s3+s6, s1+s2+s3+s4+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rr1, rr3, rr4, rr5, rr6, rr7, rr8, rr9.
    rr0 = max(rq7, rq9)
    rr1 = an5 + pn9
    rr2 = max(mv4, rr1)
    rr3 = max(fj8, rr2)
    rr4 = j1 + rr3
    rr5 = rr0 + rr4
    rr6 = fj8 + rr2
    rr7 = s6 + bh6
    rr8 = g8 + rr7
    rr9 = max(ad2, oy1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rt0, rt2, rt3, rt5, rt6, rt7, rt8, rt9.
    rt0 = max(rr8, rr9)
    rt1 = rr3 + rt0
    rt2 = max(rr6, rt1)
    rt3 = rq7 + rq8
    rt4 = rt2 + rt3
    rt5 = max(rr5, rt4)
    rt6 = max(dr5, dw0)
    rt7 = max(fc1, rt6)
    rt8 = pd6 + rt7
    rt9 = fc1 + rt6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ru1, ru2, ru4, ru7, ru8, ru9.
    ru0 = og3 + rt7
    ru1 = max(rt9, ru0)
    ru2 = max(rt8, ru1)
    ru3 = fk4 + mn1
    ru4 = max(fk4, mn1)
    ru5 = max(z0, pi7)
    ru6 = ru4 + ru5
    ru7 = max(ru3, ru6)
    ru8 = ru2 + ru7
    ru9 = rt5 + ru8

    # Sums of side lengths: s2+s4+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rv6, rv8, rv9.
    rv0 = ru2 + ru4
    rv1 = rt7 + ru7
    rv2 = max(rv0, rv1)
    rv3 = rr4 + rt3
    rv4 = rv2 + rv3
    rv5 = max(ru9, rv4)
    rv6 = i8 + at3
    rv7 = rv5 + rv6
    rv8 = ru8 + rv3
    rv9 = max(rv7, rv8)

    # Sums of side lengths: s1+s3+s4+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rw2, rw5, rw8, rw9.
    rw0 = cf7 + rv9
    rw1 = rv6 + rv8
    rw2 = max(rw0, rw1)
    rw3 = ne7 + rw2
    rw4 = ne7 + no3
    rw5 = max(ne3, rw4)
    rw6 = rv9 + rw5
    rw7 = max(rw3, rw6)
    rw8 = j1 + rw7
    rw9 = s4 + jf7

    # Sums of side lengths: s1+s2+s3+s4+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rx0, rx1, rx3, rx5, rx6, rx7, rx8, rx9.
    rx0 = s2 + rw9
    rx1 = max(eh6, nk7)
    rx2 = max(rx0, rx1)
    rx3 = rw2 + rw5
    rx4 = rx2 + rx3
    rx5 = max(rw8, rx4)
    rx6 = max(mt3, mw1)
    rx7 = pi6 + rx6
    rx8 = max(mm0, op4)
    rx9 = rx7 + rx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ry0, ry2, ry4, ry7, ry9.
    ry0 = max(pi6, rx6)
    ry1 = rx8 + ry0
    ry2 = max(rx7, ry1)
    ry3 = ml5 + ry2
    ry4 = max(rx9, ry3)
    ry5 = mn2 + rx8
    ry6 = mn6 + rx8
    ry7 = max(mn2, ry6)
    ry8 = fj2 + ry7
    ry9 = max(ry5, ry8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: rz1, rz7, rz9.
    rz0 = oq7 + ry9
    rz1 = ry4 + rz0
    rz2 = oq7 + ry7
    rz3 = max(ry9, rz2)
    rz4 = ry4 + rz3
    rz5 = ry2 + rz0
    rz6 = max(rz4, rz5)
    rz7 = max(mn1, oq6)
    rz8 = rz6 + rz7
    rz9 = max(rz1, rz8)

    # Sums of side lengths: s4+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ta2, ta3, ta6, ta7, ta9.
    ta0 = i5 + rz9
    ta1 = rz1 + rz7
    ta2 = max(ta0, ta1)
    ta3 = max(aj4, fa5)
    ta4 = max(mw3, ta3)
    ta5 = max(qy3, ta4)
    ta6 = a5 + ab0
    ta7 = max(bt6, ta6)
    ta8 = ta5 + ta7
    ta9 = max(j5, ta8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tb2, tb3, tb5, tb7, tb8, tb9.
    tb0 = max(dr5, mj8)
    tb1 = cg7 + pc1
    tb2 = max(np9, tb1)
    tb3 = tb0 + tb2
    tb4 = pc1 + tb0
    tb5 = max(tb2, tb4)
    tb6 = pf1 + tb5
    tb7 = max(tb3, tb6)
    tb8 = aj4 + tb7
    tb9 = pf1 + tb3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tc2, tc8, tc9.
    tc0 = max(tb8, tb9)
    tc1 = ta9 + tc0
    tc2 = ta2 + tc1
    tc3 = ta7 + tc0
    tc4 = ta9 + tb7
    tc5 = max(tc3, tc4)
    tc6 = ta2 + tc5
    tc7 = rz9 + tc1
    tc8 = max(tc6, tc7)
    tc9 = if6 + tc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: td0, td1, td2, td3, td5, td6, td8, td9.
    td0 = max(tc2, tc9)
    td1 = max(cx1, fc9)
    td2 = max(ec5, mq0)
    td3 = max(td1, td2)
    td4 = max(i5, dk4)
    td5 = max(q9, jf8)
    td6 = max(td4, td5)
    td7 = mp7 + td6
    td8 = max(mo8, td7)
    td9 = max(be8, qc6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: te0, te3, te4, te5, te6, te7, te8, te9.
    te0 = max(pi7, td9)
    te1 = my2 + px1
    te2 = hv5 + my2
    te3 = max(oa4, te2)
    te4 = max(te1, te3)
    te5 = j1 + te4
    te6 = max(be8, go9)
    te7 = te5 + te6
    te8 = te0 + te7
    te9 = td8 + te8

    # Sums of side lengths: s2+s3+s4+s6+s8, s0+s2+s3+s4+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tf2, tf3, tf4, tf5, tf9.
    tf0 = mo8 + td6
    tf1 = dw0 + td8
    tf2 = max(tf0, tf1)
    tf3 = h6 + i3
    tf4 = s0 + tf3
    tf5 = my3 + tf4
    tf6 = max(mi2, mv5)
    tf7 = te4 + tf6
    tf8 = max(tf5, tf7)
    tf9 = te6 + tf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tg4, tg7, tg8, tg9.
    tg0 = max(te5, tf9)
    tg1 = te0 + tg0
    tg2 = max(te7, tg1)
    tg3 = tf2 + tg2
    tg4 = max(te9, tg3)
    tg5 = cx1 + tg4
    tg6 = te8 + tf2
    tg7 = max(tg5, tg6)
    tg8 = max(aj4, mq0)
    tg9 = max(r3, re2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: th1, th3, th4, th9.
    th0 = max(tg8, tg9)
    th1 = max(mq0, pi7)
    th2 = th0 + th1
    th3 = tg7 + th2
    th4 = td3 + th3
    th5 = max(th0, th1)
    th6 = tg7 + th5
    th7 = tg4 + th2
    th8 = max(th6, th7)
    th9 = td3 + th8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ti0, ti2, ti3, ti4, ti5, ti6, ti7, ti8, ti9.
    ti0 = max(th3, th9)
    ti1 = z0 + ti0
    ti2 = max(th4, ti1)
    ti3 = max(fc1, pi7)
    ti4 = max(go9, ti3)
    ti5 = max(eq1, ti4)
    ti6 = max(fc1, jt1)
    ti7 = eq1 + ti6
    ti8 = max(c8, go9)
    ti9 = max(e5, ti8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tj0, tj2, tj5, tj6, tj8, tj9.
    tj0 = max(eq1, ti6)
    tj1 = ti9 + tj0
    tj2 = max(ti7, tj1)
    tj3 = ti5 + tj2
    tj4 = mj4 + ti5
    tj5 = eq1 + ti4
    tj6 = max(tj4, tj5)
    tj7 = tj0 + tj6
    tj8 = max(tj3, tj7)
    tj9 = ok0 + tj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tk1, tk2, tk4, tk5, tk6, tk7, tk9.
    tk0 = tj2 + tj6
    tk1 = max(tj9, tk0)
    tk2 = max(oq4, ou0)
    tk3 = max(dr5, mv3)
    tk4 = j1 + tk3
    tk5 = ov6 + tk4
    tk6 = tk2 + tk5
    tk7 = max(t9, mj4)
    tk8 = pe3 + tk3
    tk9 = max(j1, tk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tl1, tl3, tl7, tl8, tl9.
    tl0 = ov6 + tk9
    tl1 = max(tk4, tl0)
    tl2 = tk2 + tl1
    tl3 = max(tk5, tl2)
    tl4 = tk7 + tl3
    tl5 = max(tk6, tl4)
    tl6 = tk1 + tl5
    tl7 = ti2 + tl6
    tl8 = ti0 + tl6
    tl9 = tj8 + tl5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tm6, tm7, tm8, tm9.
    tm0 = tk1 + tl3
    tm1 = max(tl9, tm0)
    tm2 = ti2 + tm1
    tm3 = max(tl8, tm2)
    tm4 = fc2 + tm3
    tm5 = max(tl7, tm4)
    tm6 = td0 + tm5
    tm7 = rx5 + tm6
    tm8 = tc8 + tm5
    tm9 = td0 + tm3

    # Sums of side lengths: s0+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tn3, tn6, tn7, tn8, tn9.
    tn0 = max(tm8, tm9)
    tn1 = j1 + rx3
    tn2 = tn0 + tn1
    tn3 = max(tm7, tn2)
    tn4 = cv2 + tn3
    tn5 = tm6 + tn1
    tn6 = max(tn4, tn5)
    tn7 = z1 + ac1
    tn8 = max(t9, tn7)
    tn9 = max(op5, tn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: to3, to5, to6, to7, to8, to9.
    to0 = j1 + ou4
    to1 = j1 + ou7
    to2 = ou4 + qz6
    to3 = max(to1, to2)
    to4 = t9 + to3
    to5 = max(to0, to4)
    to6 = eq1 + ra2
    to7 = max(du6, gm9)
    to8 = max(eq1, ra2)
    to9 = to7 + to8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tp0, tp7, tp9.
    tp0 = max(to6, to9)
    tp1 = to5 + tp0
    tp2 = tn9 + tp1
    tp3 = to5 + to8
    tp4 = to3 + tp0
    tp5 = max(tp3, tp4)
    tp6 = tn9 + tp5
    tp7 = max(tp1, tp6)
    tp8 = nf0 + tp7
    tp9 = max(tp2, tp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tq1, tq3, tq5, tq6, tq7, tq9.
    tq0 = j1 + te3
    tq1 = max(gv9, mp4)
    tq2 = te3 + tq1
    tq3 = max(tf5, tq2)
    tq4 = jc4 + tq3
    tq5 = max(tq0, tq4)
    tq6 = tp9 + tq5
    tq7 = max(r3, fk7)
    tq8 = max(gm9, ra0)
    tq9 = tj0 + tq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tr1, tr3, tr7, tr9.
    tr0 = max(tj2, tq9)
    tr1 = tg9 + tr0
    tr2 = tq7 + tr1
    tr3 = tq6 + tr2
    tr4 = tp9 + tq3
    tr5 = tp7 + tq5
    tr6 = max(tr4, tr5)
    tr7 = tr2 + tr6
    tr8 = tg9 + tj0
    tr9 = max(tr0, tr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tt3, tt5, tt6, tt7, tt9.
    tt0 = tq7 + tr9
    tt1 = max(tr1, tt0)
    tt2 = tq6 + tt1
    tt3 = max(tr7, tt2)
    tt4 = fc2 + tt3
    tt5 = max(tr3, tt4)
    tt6 = max(cg6, fc1)
    tt7 = tp0 + tt6
    tt8 = v0 + nf4
    tt9 = max(j1, tt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tu1, tu9.
    tu0 = fm0 + tt9
    tu1 = tt7 + tu0
    tu2 = fn2 + tt9
    tu3 = fm0 + nf4
    tu4 = max(tu2, tu3)
    tu5 = tt7 + tu4
    tu6 = to8 + tt6
    tu7 = max(tp0, tu6)
    tu8 = tu0 + tu7
    tu9 = max(tu5, tu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tv1, tv2, tv3, tv5, tv7, tv8, tv9.
    tv0 = hz0 + tu9
    tv1 = max(tu1, tv0)
    tv2 = max(j9, be8)
    tv3 = max(v0, tv2)
    tv4 = dq3 + tv3
    tv5 = max(dq3, tv3)
    tv6 = fj2 + tv5
    tv7 = max(tv4, tv6)
    tv8 = max(hz0, nh8)
    tv9 = max(q9, fj2)

    # Sums of side lengths: s1+s2+s3+s4+s5+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tw0, tw1, tw2, tw3, tw4, tw6, tw7, tw8, tw9.
    tw0 = max(dr6, tv9)
    tw1 = max(dq5, tw0)
    tw2 = j1 + tw1
    tw3 = tv8 + tw2
    tw4 = tv7 + tw3
    tw5 = max(fc2, ra0)
    tw6 = max(be8, tw5)
    tw7 = ng9 + tw6
    tw8 = s8 + bd1
    tw9 = tw7 + tw8

    # Sums of side lengths: s1+s3+s7+s8+s9+s10, s2+s3+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tx2, tx3, tx6, tx8, tx9.
    tx0 = max(ng9, tw6)
    tx1 = tw8 + tx0
    tx2 = o5 + cd5
    tx3 = s2 + gd6
    tx4 = max(tx2, tx3)
    tx5 = tw7 + tx4
    tx6 = max(tx1, tx5)
    tx7 = jc5 + tx6
    tx8 = max(tw9, tx7)
    tx9 = max(b4, t9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ty0, ty1, ty2, ty3, ty6, ty8, ty9.
    ty0 = max(mz6, tx9)
    ty1 = max(a8, ty0)
    ty2 = max(bl9, fa5)
    ty3 = max(aa1, ty2)
    ty4 = j1 + ty3
    ty5 = ol6 + ty3
    ty6 = max(j1, ty5)
    ty7 = dq4 + ty6
    ty8 = max(ty4, ty7)
    ty9 = ty1 + ty8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: tz0, tz3, tz4, tz5, tz6, tz9.
    tz0 = tx8 + ty9
    tz1 = tw4 + tz0
    tz2 = tv1 + tz1
    tz3 = tt5 + tz2
    tz4 = tt3 + tz2
    tz5 = tu9 + tz1
    tz6 = tx6 + ty9
    tz7 = ty1 + ty6
    tz8 = max(ty8, tz7)
    tz9 = tx8 + tz8

    # Sums of side lengths: s1+s2+s3+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ua1, ua2, ua3, ua4, ua9.
    ua0 = max(tz6, tz9)
    ua1 = tw4 + ua0
    ua2 = tv5 + tw3
    ua3 = c0 + ac9
    ua4 = max(nk7, ua3)
    ua5 = tw1 + ua4
    ua6 = max(j1, ua5)
    ua7 = tv8 + ua6
    ua8 = max(tw2, ua7)
    ua9 = tv7 + ua8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ub6, ub8, ub9.
    ub0 = max(ua2, ua9)
    ub1 = tz0 + ub0
    ub2 = max(ua1, ub1)
    ub3 = tv1 + ub2
    ub4 = max(tz5, ub3)
    ub5 = tt5 + ub4
    ub6 = max(tz4, ub5)
    ub7 = ek4 + ub6
    ub8 = max(tz3, ub7)
    ub9 = tn6 + ub8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uc6, uc9.
    uc0 = rq5 + ub9
    uc1 = tn3 + ub8
    uc2 = tn6 + ub6
    uc3 = max(uc1, uc2)
    uc4 = rp9 + rq3
    uc5 = uc3 + uc4
    uc6 = max(uc0, uc5)
    uc7 = ac2 + uc6
    uc8 = ub9 + uc4
    uc9 = max(uc7, uc8)

    # Sums of side lengths: s1+s2+s3+s5+s6+s7+s8, s0+s2+s3+s5+s8+s9+s10, s0+s2+s3+s5+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ud0, ud1, ud2, ud3, ud5, ud6, ud7, ud8, ud9.
    ud0 = aw8 + dk1
    ud1 = max(ad2, ud0)
    ud2 = max(jj8, ud1)
    ud3 = max(ak5, fj2)
    ud4 = ud2 + ud3
    ud5 = max(j1, ud4)
    ud6 = max(e8, ef9)
    ud7 = ud5 + ud6
    ud8 = i2 + m2
    ud9 = s6 + ud8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ue0, ue1, ue4, ue7, ue8, ue9.
    ue0 = max(ak5, ew7)
    ue1 = ud6 + ue0
    ue2 = max(ud9, ue1)
    ue3 = ud2 + ue2
    ue4 = max(ud7, ue3)
    ue5 = fj6 + ue4
    ue6 = er9 + ue4
    ue7 = ud5 + ue2
    ue8 = max(ue6, ue7)
    ue9 = max(ue5, ue8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uf6, uf7, uf9.
    uf0 = t9 + ue9
    uf1 = max(gg1, qf0)
    uf2 = uf0 + uf1
    uf3 = t9 + ue4
    uf4 = max(ue9, uf3)
    uf5 = uf1 + uf4
    uf6 = max(uf0, uf5)
    uf7 = max(q9, hy0)
    uf8 = uf6 + uf7
    uf9 = max(uf2, uf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ug0, ug2, ug5, ug6, ug7, ug8, ug9.
    ug0 = max(an8, ef9)
    ug1 = max(dq9, fj6)
    ug2 = max(ug0, ug1)
    ug3 = v0 + ug2
    ug4 = ug0 + ug1
    ug5 = max(ug3, ug4)
    ug6 = max(d7, qf0)
    ug7 = gf4 + ug6
    ug8 = j1 + ug7
    ug9 = max(gf4, ug6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uh1, uh3, uh5, uh6, uh7, uh9.
    uh0 = j1 + ug9
    uh1 = max(fj8, qk3)
    uh2 = ug7 + uh1
    uh3 = max(uh0, uh2)
    uh4 = qk4 + uh3
    uh5 = max(ug8, uh4)
    uh6 = gi5 + uh5
    uh7 = ug5 + uh6
    uh8 = a9 + gg8
    uh9 = max(fj8, uh8)

    # Sums of side lengths: s2+s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ui0, ui2, ui3, ui4, ui6, ui7, ui8, ui9.
    ui0 = k4 + av8
    ui1 = uh9 + ui0
    ui2 = max(j1, ui1)
    ui3 = max(ad2, cl1)
    ui4 = max(rr1, ui3)
    ui5 = t9 + ui4
    ui6 = max(j1, ui5)
    ui7 = ui2 + ui6
    ui8 = uh7 + ui7
    ui9 = uf9 + ui8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uj0, uj7, uj8, uj9.
    uj0 = uf6 + ui8
    uj1 = ug2 + uh6
    uj2 = gi5 + uh3
    uj3 = gj0 + uh5
    uj4 = max(uj2, uj3)
    uj5 = ug5 + uj4
    uj6 = max(uj1, uj5)
    uj7 = ui7 + uj6
    uj8 = uh9 + ui6
    uj9 = ui2 + ui4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uk6, uk7, uk8, uk9.
    uk0 = max(uj8, uj9)
    uk1 = uh7 + uk0
    uk2 = max(uj7, uk1)
    uk3 = uf9 + uk2
    uk4 = max(uj0, uk3)
    uk5 = hz1 + uk4
    uk6 = max(ui9, uk5)
    uk7 = uc9 + uk6
    uk8 = qy2 + uk7
    uk9 = uc9 + uk4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ul7, ul9.
    ul0 = uc6 + uk6
    ul1 = max(uk9, ul0)
    ul2 = qy2 + ul1
    ul3 = op2 + qx8
    ul4 = oo9 + qy1
    ul5 = max(ul3, ul4)
    ul6 = uk7 + ul5
    ul7 = max(ul2, ul6)
    ul8 = v6 + ul7
    ul9 = max(uk8, ul8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: um0, um1, um2, um6, um7, um8, um9.
    um0 = max(av8, bj3)
    um1 = max(ad2, ov9)
    um2 = max(eh6, iu5)
    um3 = hy0 + um2
    um4 = max(j1, um3)
    um5 = cj4 + qk7
    um6 = max(j1, um5)
    um7 = um4 + um6
    um8 = gf4 + um7
    um9 = qk7 + um4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: un1, un5, un8, un9.
    un0 = um2 + um6
    un1 = max(um9, un0)
    un2 = gf4 + un1
    un3 = max(um7, un2)
    un4 = q9 + un3
    un5 = max(um8, un4)
    un6 = um1 + un5
    un7 = j1 + un3
    un8 = max(un6, un7)
    un9 = max(ad7, ob4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uo2, uo7, uo8, uo9.
    uo0 = ew7 + un9
    uo1 = max(j1, uo0)
    uo2 = max(fc5, hy0)
    uo3 = il5 + uo2
    uo4 = max(il5, uo2)
    uo5 = be8 + uo4
    uo6 = max(uo3, uo5)
    uo7 = uo1 + uo6
    uo8 = uo1 + uo4
    uo9 = un9 + uo6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: up0, up2, up3, up5, up6, up7, up8, up9.
    up0 = max(uo8, uo9)
    up1 = dw0 + up0
    up2 = max(uo7, up1)
    up3 = max(be8, er9)
    up4 = max(ew7, up3)
    up5 = max(ew7, mw3)
    up6 = up4 + up5
    up7 = ew7 + up3
    up8 = max(an8, dw0)
    up9 = up4 + up8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uq1, uq4, uq5, uq6, uq9.
    uq0 = max(up7, up9)
    uq1 = max(up6, uq0)
    uq2 = ay0 + uq1
    uq3 = up5 + uq0
    uq4 = max(uq2, uq3)
    uq5 = up2 + uq4
    uq6 = un8 + uq5
    uq7 = up0 + uq4
    uq8 = up2 + uq1
    uq9 = max(uq7, uq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ur0, ur4, ur7, ur8, ur9.
    ur0 = j1 + un5
    ur1 = be8 + un8
    ur2 = max(ur0, ur1)
    ur3 = uq9 + ur2
    ur4 = max(uq6, ur3)
    ur5 = ad5 + ur4
    ur6 = uq5 + ur2
    ur7 = max(ur5, ur6)
    ur8 = max(c9, v0)
    ur9 = gh1 + ur8

    # Sums of side lengths: s0+s1+s3+s4+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ut0, ut2, ut3, ut4, ut6, ut8, ut9.
    ut0 = max(b0, bf7)
    ut1 = ur9 + ut0
    ut2 = max(gh1, ur8)
    ut3 = bc0 + hy0
    ut4 = max(p4, r9)
    ut5 = ut0 + ut4
    ut6 = max(ut3, ut5)
    ut7 = ut2 + ut6
    ut8 = max(ut1, ut7)
    ut9 = ur7 + ut8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uu6, uu8, uu9.
    uu0 = ur9 + ut6
    uu1 = max(q9, qd9)
    uu2 = ut8 + uu1
    uu3 = max(uu0, uu2)
    uu4 = ur4 + uu3
    uu5 = max(ut9, uu4)
    uu6 = max(mj9, qk4)
    uu7 = uu5 + uu6
    uu8 = ur7 + uu3
    uu9 = max(uu7, uu8)

    # Sums of side lengths: s1+s2+s3+s4+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uv0, uv1, uv2, uv3, uv4, uv6, uv7, uv9.
    uv0 = max(ef9, tv9)
    uv1 = jf7 + mm0
    uv2 = max(dw0, jf7)
    uv3 = max(j3, uv2)
    uv4 = max(p4, fc1)
    uv5 = uv3 + uv4
    uv6 = max(uv1, uv5)
    uv7 = uv0 + uv6
    uv8 = max(bv2, mw3)
    uv9 = max(cv2, uv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uw0, uw1, uw2, uw5, uw6, uw7, uw8, uw9.
    uw0 = max(eo4, gg1)
    uw1 = max(bj3, uw0)
    uw2 = max(t9, cd5)
    uw3 = ad5 + uw2
    uw4 = kl6 + uw2
    uw5 = max(ut3, uw4)
    uw6 = max(uw3, uw5)
    uw7 = uw1 + uw6
    uw8 = bj3 + uw0
    uw9 = max(q7, du9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ux3, ux5, ux6, ux7, ux9.
    ux0 = uw1 + uw9
    ux1 = max(uw8, ux0)
    ux2 = uw2 + ux1
    ux3 = max(uw7, ux2)
    ux4 = er9 + ux3
    ux5 = uw6 + ux1
    ux6 = max(ux4, ux5)
    ux7 = max(ad2, iu4)
    ux8 = v0 + ux7
    ux9 = max(j1, ux8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uy5, uy8, uy9.
    uy0 = my5 + ux9
    uy1 = my5 + ux7
    uy2 = max(ux9, uy1)
    uy3 = bk0 + uy2
    uy4 = max(uy0, uy3)
    uy5 = ux6 + uy4
    uy6 = ux3 + uy4
    uy7 = ux6 + uy2
    uy8 = max(uy6, uy7)
    uy9 = p4 + uy8

    # Sums of side lengths: s1+s2+s3+s4+s5+s9, s1+s2+s3+s4+s5+s7+s9, s1+s4+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: uz0, uz1, uz2, uz3, uz6, uz8, uz9.
    uz0 = max(uy5, uy9)
    uz1 = s9 + ua3
    uz2 = s7 + uz1
    uz3 = max(iu5, uz2)
    uz4 = j1 + uz3
    uz5 = d7 + uz3
    uz6 = max(j1, uz5)
    uz7 = um1 + uz6
    uz8 = max(uz4, uz7)
    uz9 = s4 + bk0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: va6, va7, va8, va9.
    va0 = max(cl9, uz9)
    va1 = ml0 + va0
    va2 = max(fc7, va1)
    va3 = uz8 + va2
    va4 = j1 + uz6
    va5 = va0 + va4
    va6 = max(va3, va5)
    va7 = max(ad5, au2)
    va8 = va6 + va7
    va9 = va2 + va4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vb1, vb3, vb6, vb9.
    vb0 = max(va8, va9)
    vb1 = uz0 + vb0
    vb2 = uv9 + vb1
    vb3 = uv7 + vb2
    vb4 = uv0 + uv3
    vb5 = max(uv6, vb4)
    vb6 = vb2 + vb5
    vb7 = uz0 + va6
    vb8 = uy8 + vb0
    vb9 = max(vb7, vb8)

    # Sums of side lengths: s0+s3+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vc3, vc5, vc7, vc8, vc9.
    vc0 = uv9 + vb9
    vc1 = max(vb1, vc0)
    vc2 = uv7 + vc1
    vc3 = max(vb6, vc2)
    vc4 = fz6 + vc3
    vc5 = max(vb3, vc4)
    vc6 = ad5 + un8
    vc7 = max(ur0, vc6)
    vc8 = s3 + bg6
    vc9 = max(mn1, vc8)

    # Sums of side lengths: s0+s1+s3+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vd0, vd1, vd2, vd3, vd6, vd8, vd9.
    vd0 = j1 + qk5
    vd1 = vc9 + vd0
    vd2 = ad3 + qk7
    vd3 = ac9 + dj9
    vd4 = max(fr3, vd3)
    vd5 = qk5 + vd4
    vd6 = max(vd2, vd5)
    vd7 = vc9 + vd6
    vd8 = max(vd0, vd7)
    vd9 = dk4 + vd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ve3, ve4, ve5, ve6, ve9.
    ve0 = max(vd1, vd9)
    ve1 = vc7 + ve0
    ve2 = gg1 + ut0
    ve3 = max(ut3, ve2)
    ve4 = ve1 + ve3
    ve5 = px1 + ve4
    ve6 = ut0 + ve1
    ve7 = vc7 + vd8
    ve8 = un8 + ve0
    ve9 = max(ve7, ve8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vf6, vf7, vf8, vf9.
    vf0 = ve3 + ve9
    vf1 = max(ve6, vf0)
    vf2 = px1 + vf1
    vf3 = max(ve4, vf2)
    vf4 = fj2 + vf3
    vf5 = max(ve5, vf4)
    vf6 = vc5 + vf5
    vf7 = uu9 + vf6
    vf8 = vc5 + vf3
    vf9 = vc3 + vf5

    # Sums of side lengths: s0+s2+s3+s4+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vg3, vg5, vg6, vg7, vg8, vg9.
    vg0 = max(vf8, vf9)
    vg1 = ay0 + uu9
    vg2 = uu6 + uu8
    vg3 = max(vg1, vg2)
    vg4 = vg0 + vg3
    vg5 = max(vf7, vg4)
    vg6 = c0 + gv8
    vg7 = max(bw3, dr5)
    vg8 = vg6 + vg7
    vg9 = d7 + iu6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vh1, vh3, vh5, vh7, vh8, vh9.
    vh0 = max(j1, vg9)
    vh1 = vg8 + vh0
    vh2 = iu6 + vg8
    vh3 = max(hh1, pu6)
    vh4 = vh0 + vh3
    vh5 = max(vh2, vh4)
    vh6 = cj4 + vh5
    vh7 = max(vh1, vh6)
    vh8 = er9 + vh7
    vh9 = cj4 + vh1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vi0, vi2, vi3, vi5, vi6, vi8, vi9.
    vi0 = max(vh8, vh9)
    vi1 = max(y5, nf0)
    vi2 = max(l3, ak5)
    vi3 = max(vi1, vi2)
    vi4 = vh7 + vi3
    vi5 = max(vi0, vi4)
    vi6 = max(ax5, ml4)
    vi7 = dw0 + vi6
    vi8 = max(gq2, vi7)
    vi9 = mw3 + vi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vj4, vj5, vj6, vj7, vj8, vj9.
    vj0 = mw3 + vi6
    vj1 = max(vi8, vj0)
    vj2 = ak5 + vj1
    vj3 = max(vi9, vj2)
    vj4 = j1 + vj3
    vj5 = vi5 + vj4
    vj6 = j1 + vj1
    vj7 = max(ad2, qk3)
    vj8 = max(op7, vj7)
    vj9 = vj3 + vj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vk1, vk3, vk4, vk5, vk6, vk8, vk9.
    vk0 = max(vj6, vj9)
    vk1 = vi0 + vi3
    vk2 = vk0 + vk1
    vk3 = max(vj5, vk2)
    vk4 = max(an8, er9)
    vk5 = j1 + vk4
    vk6 = max(hk0, ox8)
    vk7 = vk4 + vk6
    vk8 = max(j1, vk7)
    vk9 = va7 + vk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vl6, vl9.
    vl0 = max(vk5, vk9)
    vl1 = vk3 + vl0
    vl2 = vj4 + vk1
    vl3 = p4 + vk3
    vl4 = max(vl2, vl3)
    vl5 = vk8 + vl4
    vl6 = max(vl1, vl5)
    vl7 = ew7 + vl6
    vl8 = vl0 + vl4
    vl9 = max(vl7, vl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vm0, vm1, vm2, vm3, vm4, vm5, vm6, vm8, vm9.
    vm0 = max(e8, be8)
    vm1 = max(ak5, vm0)
    vm2 = max(dq8, vm1)
    vm3 = max(ak5, dq4)
    vm4 = max(ac1, dj9)
    vm5 = aa6 + vm4
    vm6 = max(of1, vm5)
    vm7 = au2 + vm6
    vm8 = max(ad3, vm7)
    vm9 = max(c8, fb7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vn0, vn1, vn3, vn4, vn9.
    vn0 = max(y5, cg7)
    vn1 = vm9 + vn0
    vn2 = vm8 + vn1
    vn3 = vm3 + vn2
    vn4 = max(vm9, vn0)
    vn5 = vm8 + vn4
    vn6 = vm6 + vn1
    vn7 = max(vn5, vn6)
    vn8 = vm3 + vn7
    vn9 = max(vn2, vn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vo2, vo5, vo6, vo7, vo8, vo9.
    vo0 = max(ay0, be8)
    vo1 = vn9 + vo0
    vo2 = max(vn3, vo1)
    vo3 = cu9 + vo2
    vo4 = vn3 + vo0
    vo5 = max(vo3, vo4)
    vo6 = max(fz6, vm9)
    vo7 = vo5 + vo6
    vo8 = max(q4, ar1)
    vo9 = max(bj3, dq3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vp1, vp2, vp3, vp5, vp7, vp8, vp9.
    vp0 = j1 + vo9
    vp1 = max(hk0, of0)
    vp2 = max(of0, oi1)
    vp3 = max(vp1, vp2)
    vp4 = vo9 + vp3
    vp5 = max(j1, vp4)
    vp6 = oh6 + vp5
    vp7 = max(vp0, vp6)
    vp8 = mf2 + vp7
    vp9 = mf2 + vp5

    # Sums of side lengths: s0+s2+s3+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vq1, vq3, vq4, vq6, vq7, vq8, vq9.
    vq0 = me9 + vp7
    vq1 = max(vp9, vq0)
    vq2 = ak5 + vq1
    vq3 = max(vp8, vq2)
    vq4 = max(ed4, ud1)
    vq5 = c8 + vq4
    vq6 = max(j1, vq5)
    vq7 = da2 + oy4
    vq8 = vq6 + vq7
    vq9 = max(y5, fz6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vr0, vr3, vr5, vr6, vr7, vr8, vr9.
    vr0 = max(am2, bg6)
    vr1 = vq6 + vr0
    vr2 = vq4 + vq7
    vr3 = max(vr1, vr2)
    vr4 = vq9 + vr3
    vr5 = max(vq8, vr4)
    vr6 = vq3 + vr5
    vr7 = vo8 + vr6
    vr8 = vo7 + vr7
    vr9 = vq3 + vr3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vt8, vt9.
    vt0 = vq1 + vr5
    vt1 = max(vr9, vt0)
    vt2 = vo8 + vt1
    vt3 = max(vr6, vt2)
    vt4 = vo7 + vt3
    vt5 = vo2 + vo6
    vt6 = max(vo5, vt5)
    vt7 = vr7 + vt6
    vt8 = max(vt4, vt7)
    vt9 = nv6 + vt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vu0, vu1, vu4, vu7, vu8, vu9.
    vu0 = max(vr8, vt9)
    vu1 = max(b0, cd5)
    vu2 = up3 + vu1
    vu3 = max(ut3, vu2)
    vu4 = max(be8, hy0)
    vu5 = uv2 + vu4
    vu6 = max(bj7, vu5)
    vu7 = vu3 + vu6
    vu8 = uv2 + vu3
    vu9 = vu1 + vu6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vv3, vv6, vv7, vv9.
    vv0 = max(vu8, vu9)
    vv1 = max(dw0, nf0)
    vv2 = vv0 + vv1
    vv3 = max(vu7, vv2)
    vv4 = ak5 + vv3
    vv5 = vu7 + vv1
    vv6 = max(vv4, vv5)
    vv7 = max(at8, fc1)
    vv8 = br3 + vv7
    vv9 = max(bq9, vv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vw2, vw4, vw5, vw6, vw9.
    vw0 = bw3 + vv9
    vw1 = br3 + bw3
    vw2 = max(vv9, vw1)
    vw3 = cg7 + vw2
    vw4 = max(vw0, vw3)
    vw5 = max(cg7, dq3)
    vw6 = max(ou0, vw5)
    vw7 = max(c8, vi2)
    vw8 = ut0 + vw7
    vw9 = max(ut6, vw8)

    # Sums of side lengths: s1+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vx0, vx1, vx2, vx3, vx4, vx5, vx6, vx7, vx8, vx9.
    vx0 = s5 + q7
    vx1 = max(mm0, vx0)
    vx2 = vw9 + vx1
    vx3 = j1 + vx2
    vx4 = vw6 + vx3
    vx5 = tb3 + vx4
    vx6 = vw4 + vx5
    vx7 = vv6 + vx6
    vx8 = vu0 + vx7
    vx9 = vm2 + vx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vy0, vy1, vy2, vy3, vy4, vy7, vy9.
    vy0 = vl9 + vx9
    vy1 = vg5 + vy0
    vy2 = vt8 + vx7
    vy3 = vv3 + vx6
    vy4 = tb5 + vx4
    vy5 = ut0 + vx1
    vy6 = max(vw9, vy5)
    vy7 = j1 + vy6
    vy8 = max(nk7, oc1)
    vy9 = vx2 + vy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: vz9.
    vz0 = max(vy7, vy9)
    vz1 = vw6 + vz0
    vz2 = max(vx3, vz1)
    vz3 = tb3 + vz2
    vz4 = max(vy4, vz3)
    vz5 = vw4 + vz4
    vz6 = vw2 + vx5
    vz7 = max(vz5, vz6)
    vz8 = vv6 + vz7
    vz9 = max(vy3, vz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wa7, wa9.
    wa0 = vu0 + vz9
    wa1 = max(vy2, wa0)
    wa2 = vm2 + wa1
    wa3 = max(vx8, wa2)
    wa4 = vl9 + wa3
    wa5 = vl6 + vx9
    wa6 = max(wa4, wa5)
    wa7 = vf6 + vg3
    wa8 = wa6 + wa7
    wa9 = max(vy1, wa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wb2, wb3, wb5, wb7, wb9.
    wb0 = um0 + wa9
    wb1 = vy0 + wa7
    wb2 = max(wb0, wb1)
    wb3 = max(cg7, vv7)
    wb4 = max(ra1, vx1)
    wb5 = wb3 + wb4
    wb6 = max(wb3, wb4)
    wb7 = max(qf0, vm3)
    wb8 = wb6 + wb7
    wb9 = max(wb5, wb8)

    # Sums of side lengths: s0+s1+s2+s3+s6+s7, s0+s1+s2+s3+s4+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wc0, wc1, wc2, wc7, wc8, wc9.
    wc0 = s3 + fo1
    wc1 = ab0 + wc0
    wc2 = max(fj4, fj8)
    wc3 = p4 + wc2
    wc4 = max(wc1, wc3)
    wc5 = bn9 + wc2
    wc6 = max(wc4, wc5)
    wc7 = ra7 + wc6
    wc8 = ew7 + wc4
    wc9 = jz6 + wc6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wd5, wd7, wd8, wd9.
    wd0 = max(wc8, wc9)
    wd1 = ra5 + wd0
    wd2 = max(wc7, wd1)
    wd3 = ak5 + wd2
    wd4 = ra7 + wd0
    wd5 = max(wd3, wd4)
    wd6 = uq4 + vr5
    wd7 = wd5 + wd6
    wd8 = wb9 + wd7
    wd9 = wd2 + wd6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: we5, we8, we9.
    we0 = uq1 + vr5
    we1 = uq4 + vr3
    we2 = max(we0, we1)
    we3 = wd5 + we2
    we4 = max(wd9, we3)
    we5 = wb5 + wb7
    we6 = we4 + we5
    we7 = max(wd8, we6)
    we8 = max(jz7, qf0)
    we9 = we7 + we8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wf5, wf7, wf9.
    wf0 = wd7 + we5
    wf1 = max(we9, wf0)
    wf2 = wb2 + wf1
    wf3 = we8 + wf0
    wf4 = cu9 + wf1
    wf5 = max(wf3, wf4)
    wf6 = wa9 + wf5
    wf7 = max(wf2, wf6)
    wf8 = max(au2, cg7)
    wf9 = max(iq6, wf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wg1, wg6, wg9.
    wg0 = max(cg7, dr6)
    wg1 = max(hy0, pi7)
    wg2 = max(wg0, wg1)
    wg3 = max(t9, wg2)
    wg4 = max(bw3, pf1)
    wg5 = wg3 + wg4
    wg6 = wf9 + wg5
    wg7 = max(wg3, wg4)
    wg8 = wf9 + wg7
    wg9 = max(wg5, wg8)

    # Sums of side lengths: s1+s4+s5+s9+s10, s3+s4+s6+s10, s3+s4+s5+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wh1, wh4, wh5, wh6, wh7, wh8, wh9.
    wh0 = rd5 + wg9
    wh1 = max(wg6, wh0)
    wh2 = if6 + wh1
    wh3 = rd5 + wg6
    wh4 = max(wh2, wh3)
    wh5 = j7 + wh4
    wh6 = g7 + aa6
    wh7 = i8 + o7
    wh8 = s5 + wh7
    wh9 = max(wh6, wh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wi4, wi5, wi6, wi8, wi9.
    wi0 = fb7 + wh9
    wi1 = max(o4, wi0)
    wi2 = max(an5, er9)
    wi3 = max(bf8, wi2)
    wi4 = wi1 + wi3
    wi5 = d7 + wi4
    wi6 = max(p4, ob3)
    wi7 = wh9 + wi3
    wi8 = max(wi1, wi7)
    wi9 = d7 + wi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wj0, wj2, wj6, wj8, wj9.
    wj0 = max(wi4, wi9)
    wj1 = wi6 + wj0
    wj2 = max(wi5, wj1)
    wj3 = up3 + wj2
    wj4 = max(cj4, cr2)
    wj5 = up3 + wj0
    wj6 = max(wj2, wj5)
    wj7 = wj4 + wj6
    wj8 = max(wj3, wj7)
    wj9 = max(bq3, hk0)

    # Sums of side lengths: s1+s2+s3+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wk0, wk1, wk3, wk4, wk6, wk8, wk9.
    wk0 = max(mi5, wj9)
    wk1 = max(z0, dw0)
    wk2 = wk0 + wk1
    wk3 = max(j1, wk2)
    wk4 = a1 + nq0
    wk5 = max(cm6, wk4)
    wk6 = max(ox7, wk5)
    wk7 = t9 + wk6
    wk8 = max(j1, wk7)
    wk9 = max(v0, nc1)

    # Sums of side lengths: s1+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wl4, wl5, wl7, wl8, wl9.
    wl0 = wk8 + wk9
    wl1 = wk6 + wk9
    wl2 = max(wk8, wl1)
    wl3 = ml8 + wl2
    wl4 = max(wl0, wl3)
    wl5 = b5 + ab9
    wl6 = max(jc4, wl5)
    wl7 = wl4 + wl6
    wl8 = wk3 + wl7
    wl9 = wl2 + wl6

    # Sums of side lengths: s1+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wm5, wm6, wm9.
    wm0 = max(wl4, wl9)
    wm1 = wk3 + wm0
    wm2 = wk0 + wl7
    wm3 = max(wm1, wm2)
    wm4 = oc5 + wm3
    wm5 = max(wl8, wm4)
    wm6 = s7 + i5
    wm7 = wm5 + wm6
    wm8 = oc5 + wl8
    wm9 = max(wm7, wm8)

    # Take maxima of the preceding terms.
    # Used in later blocks: wn0, wn1, wn2, wn3, wn5, wn6, wn7, wn8, wn9.
    wn0 = max(dw0, ew7)
    wn1 = max(an8, eh4)
    wn2 = max(wn0, wn1)
    wn3 = max(eh4, go9)
    wn4 = max(v0, wn3)
    wn5 = max(mj4, wn4)
    wn6 = max(wn2, wn5)
    wn7 = max(dr6, ew7)
    wn8 = max(eh4, wn7)
    wn9 = max(jf8, mw3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wo1, wo2, wo3, wo4, wo5, wo6, wo7, wo9.
    wo0 = max(wn1, wn9)
    wo1 = max(jf8, mm0)
    wo2 = j1 + wo1
    wo3 = td6 + wo2
    wo4 = th1 + wo3
    wo5 = ou0 + wo4
    wo6 = wo0 + wo5
    wo7 = max(ad2, fj4)
    wo8 = max(hg5, hk1)
    wo9 = max(wo7, wo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wp3, wp8, wp9.
    wp0 = wo1 + wo9
    wp1 = max(j1, wp0)
    wp2 = td6 + wp1
    wp3 = max(wo2, wp2)
    wp4 = th1 + wp3
    wp5 = max(wo3, wp4)
    wp6 = ou0 + wp5
    wp7 = max(wo4, wp6)
    wp8 = wn1 + wn9
    wp9 = wp7 + wp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wq0, wq3, wq5, wq8, wq9.
    wq0 = max(wo6, wp9)
    wq1 = be8 + wq0
    wq2 = wo5 + wp8
    wq3 = max(wq1, wq2)
    wq4 = max(eq1, mn1)
    wq5 = max(fc1, wq4)
    wq6 = ok0 + wq5
    wq7 = fc1 + wq4
    wq8 = max(wq6, wq7)
    wq9 = dw0 + wq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wr1, wr4, wr5, wr6, wr9.
    wr0 = dw0 + wq5
    wr1 = max(wq8, wr0)
    wr2 = cf7 + wr1
    wr3 = max(wq9, wr2)
    wr4 = wq3 + wr3
    wr5 = wn8 + wr4
    wr6 = wn6 + wr5
    wr7 = wq3 + wr1
    wr8 = wq0 + wr3
    wr9 = max(wr7, wr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wt2, wt4, wt6, wt7, wt9.
    wt0 = wn8 + wr9
    wt1 = max(wr4, wt0)
    wt2 = wn2 + wn5
    wt3 = wt1 + wt2
    wt4 = max(wr6, wt3)
    wt5 = max(r3, rg5)
    wt6 = op7 + wt5
    wt7 = max(oe9, uz1)
    wt8 = wt5 + wt7
    wt9 = max(j1, wt8)

    # Sums of side lengths: s0+s1+s4+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wu1, wu2, wu3, wu5, wu6, wu8, wu9.
    wu0 = max(wt6, wt9)
    wu1 = j1 + wu0
    wu2 = fl8 + wu1
    wu3 = fn0 + wu1
    wu4 = op7 + wt9
    wu5 = a0 + o3
    wu6 = max(ad2, wu5)
    wu7 = wu0 + wu6
    wu8 = max(wu4, wu7)
    wu9 = fl8 + wu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wv0, wv2, wv3, wv7, wv8, wv9.
    wv0 = max(wu3, wu9)
    wv1 = hz0 + wv0
    wv2 = max(wu2, wv1)
    wv3 = max(gm9, nf0)
    wv4 = eq1 + hv6
    wv5 = fr1 + hv6
    wv6 = max(hv8, wv5)
    wv7 = max(wv4, wv6)
    wv8 = wu1 + wv7
    wv9 = eq1 + wv6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ww3, ww6, ww7, ww8, ww9.
    ww0 = ra0 + wv7
    ww1 = max(wv9, ww0)
    ww2 = wu8 + ww1
    ww3 = max(wv8, ww2)
    ww4 = wv3 + ww3
    ww5 = wu1 + ww1
    ww6 = max(ww4, ww5)
    ww7 = max(dq8, fr1)
    ww8 = j1 + ww7
    ww9 = max(oh9, ol6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wx4, wx5, wx6, wx7, wx8, wx9.
    wx0 = max(cl1, ww9)
    wx1 = ww7 + wx0
    wx2 = max(j1, wx1)
    wx3 = be8 + wx2
    wx4 = max(ww8, wx3)
    wx5 = ww6 + wx4
    wx6 = wv2 + wx5
    wx7 = e7 + wx6
    wx8 = max(ak5, bl9)
    wx9 = ww6 + wx2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wy6, wy8, wy9.
    wy0 = ww3 + wx4
    wy1 = max(wx9, wy0)
    wy2 = wv2 + wy1
    wy3 = wv0 + wx5
    wy4 = max(wy2, wy3)
    wy5 = e7 + wy4
    wy6 = max(wx6, wy5)
    wy7 = wx8 + wy6
    wy8 = max(wx7, wy7)
    wy9 = wt4 + wy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: wz2, wz4, wz5, wz6, wz7, wz8, wz9.
    wz0 = cv2 + wt4
    wz1 = wr5 + wt2
    wz2 = max(wz0, wz1)
    wz3 = wy6 + wz2
    wz4 = max(wy9, wz3)
    wz5 = max(mh9, mm0)
    wz6 = dr6 + wz5
    wz7 = max(dr6, wz5)
    wz8 = max(aa7, dw0)
    wz9 = wz7 + wz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xa0, xa1, xa2, xa3, xa4, xa5, xa6, xa7, xa9.
    xa0 = max(wz6, wz9)
    xa1 = max(gi2, mh9)
    xa2 = j1 + ti3
    xa3 = max(aa7, cm5)
    xa4 = max(wz8, xa3)
    xa5 = xa2 + xa4
    xa6 = xa1 + xa5
    xa7 = max(hk1, pe3)
    xa8 = max(vg6, xa7)
    xa9 = ti3 + xa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xb0, xb4, xb6, xb7, xb8, xb9.
    xb0 = max(j1, xa9)
    xb1 = xa4 + xb0
    xb2 = max(xa2, xb1)
    xb3 = xa1 + xb2
    xb4 = max(xa5, xb3)
    xb5 = cf7 + xb4
    xb6 = max(xa6, xb5)
    xb7 = xa0 + xb6
    xb8 = gv8 + xa0
    xb9 = wz6 + wz8

    # Sums of side lengths: s1+s3+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xc0, xc2, xc3, xc4, xc5, xc6, xc7, xc8, xc9.
    xc0 = max(xb8, xb9)
    xc1 = xb4 + xc0
    xc2 = max(xb7, xc1)
    xc3 = max(ec5, ml8)
    xc4 = max(vx0, xc3)
    xc5 = g7 + bq2
    xc6 = max(gv8, pi7)
    xc7 = max(oc5, xc6)
    xc8 = max(xc5, xc7)
    xc9 = max(hz0, to7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xd0, xd1, xd2, xd3, xd4, xd5, xd6, xd7, xd9.
    xd0 = max(go9, vx0)
    xd1 = e7 + ve3
    xd2 = xd0 + xd1
    xd3 = xc9 + xd2
    xd4 = xc8 + xd3
    xd5 = xc4 + xd4
    xd6 = max(cr6, ot0)
    xd7 = max(ol5, xd6)
    xd8 = wn7 + xd7
    xd9 = max(j1, xd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xe0, xe2, xe5, xe7, xe9.
    xe0 = max(g4, ar2)
    xe1 = s4 + xe0
    xe2 = j1 + wz8
    xe3 = xe1 + xe2
    xe4 = vj7 + wz8
    xe5 = max(j1, xe4)
    xe6 = xe1 + xe5
    xe7 = max(xe2, xe6)
    xe8 = ew7 + xe7
    xe9 = max(xe3, xe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xf1, xf6, xf9.
    xf0 = xd9 + xe9
    xf1 = max(cf7, mn1)
    xf2 = xd7 + xe9
    xf3 = xd9 + xe7
    xf4 = max(xf2, xf3)
    xf5 = xf1 + xf4
    xf6 = max(xf0, xf5)
    xf7 = ok0 + xf6
    xf8 = xf0 + xf1
    xf9 = max(xf7, xf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xg2, xg6, xg9.
    xg0 = dw5 + tj5
    xg1 = rx6 + xg0
    xg2 = max(ot0, ui3)
    xg3 = ti4 + xg2
    xg4 = max(j1, xg3)
    xg5 = rx6 + xg4
    xg6 = max(xg0, xg5)
    xg7 = max(cg7, mw1)
    xg8 = xg6 + xg7
    xg9 = max(xg1, xg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xh0, xh1, xh2, xh4, xh6, xh9.
    xh0 = xf9 + xg9
    xh1 = xd5 + xh0
    xh2 = xc2 + xh1
    xh3 = e7 + ut0
    xh4 = max(ve3, xh3)
    xh5 = xd0 + xh4
    xh6 = max(xd1, xh5)
    xh7 = xc9 + xh6
    xh8 = max(xd2, xh7)
    xh9 = xc8 + xh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xi8, xi9.
    xi0 = max(xd3, xh9)
    xi1 = xc4 + xi0
    xi2 = max(xd4, xi1)
    xi3 = xh0 + xi2
    xi4 = xf9 + xg6
    xi5 = xf6 + xg9
    xi6 = max(xi4, xi5)
    xi7 = xd5 + xi6
    xi8 = max(xi3, xi7)
    xi9 = xb6 + xc0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xj3, xj4, xj6, xj8, xj9.
    xj0 = xi8 + xi9
    xj1 = max(xh2, xj0)
    xj2 = rv6 + xj1
    xj3 = xh1 + xi9
    xj4 = max(xj2, xj3)
    xj5 = po1 + wz5
    xj6 = max(po3, xj5)
    xj7 = ve3 + xj6
    xj8 = max(lz5, ud3)
    xj9 = xj7 + xj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xk0, xk1, xk2, xk3, xk4, xk8, xk9.
    xk0 = max(fk6, hy0)
    xk1 = j1 + xk0
    xk2 = max(k5, gd6)
    xk3 = max(pl7, xk2)
    xk4 = xk1 + xk3
    xk5 = xg2 + xk0
    xk6 = max(j1, xk5)
    xk7 = xk3 + xk6
    xk8 = max(xk1, xk7)
    xk9 = wx8 + xk8

    # Sums of side lengths: s0+s1+s4+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xl0, xl2, xl3, xl6, xl8, xl9.
    xl0 = max(xk4, xk9)
    xl1 = j1 + wg1
    xl2 = a0 + o2
    xl3 = max(xd6, xl2)
    xl4 = max(mi6, xl3)
    xl5 = wg1 + xl4
    xl6 = max(j1, xl5)
    xl7 = fc5 + xl6
    xl8 = max(xl1, xl7)
    xl9 = xl0 + xl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xm0, xm1, xm5, xm9.
    xm0 = xj9 + xl9
    xm1 = mz7 + xm0
    xm2 = po1 + xj8
    xm3 = max(xj6, xm2)
    xm4 = xl9 + xm3
    xm5 = ve3 + xm4
    xm6 = xk8 + xl8
    xm7 = xl0 + xl6
    xm8 = max(xm6, xm7)
    xm9 = xj9 + xm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xn4, xn6, xn8, xn9.
    xn0 = max(xm5, xm9)
    xn1 = mz7 + xn0
    xn2 = max(xm0, xn1)
    xn3 = be8 + xn2
    xn4 = max(xm1, xn3)
    xn5 = xj4 + xn4
    xn6 = rv6 + xj3
    xn7 = xn2 + xn6
    xn8 = max(xn5, xn7)
    xn9 = e8 + xn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xo7, xo8, xo9.
    xo0 = xn4 + xn6
    xo1 = max(xn9, xo0)
    xo2 = wz4 + xo1
    xo3 = ac2 + wz4
    xo4 = wy8 + wz2
    xo5 = max(xo3, xo4)
    xo6 = xn8 + xo5
    xo7 = max(xo2, xo6)
    xo8 = ay0 + xo7
    xo9 = xo1 + xo5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xp0, xp1, xp3, xp4, xp6, xp7, xp8, xp9.
    xp0 = max(xo8, xo9)
    xp1 = max(v0, hj9)
    xp2 = ut0 + xp1
    xp3 = max(ut3, xp2)
    xp4 = max(kl2, pe3)
    xp5 = uv4 + xp4
    xp6 = max(j1, xp5)
    xp7 = j1 + xp6
    xp8 = max(k8, er9)
    xp9 = xp7 + xp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xq5, xq7, xq8, xq9.
    xq0 = j1 + xp4
    xq1 = max(pu6, pv2)
    xq2 = xp6 + xq1
    xq3 = max(xq0, xq2)
    xq4 = xp8 + xq3
    xq5 = max(xp7, xq4)
    xq6 = iw1 + xq5
    xq7 = max(xp9, xq6)
    xq8 = max(vg6, ww9)
    xq9 = dq7 + xq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xr1, xr4, xr5, xr9.
    xr0 = max(j1, xq9)
    xr1 = max(dj5, qf0)
    xr2 = xr0 + xr1
    xr3 = max(du7, op3)
    xr4 = xr2 + xr3
    xr5 = max(dq9, fk6)
    xr6 = xq8 + xr1
    xr7 = max(xr0, xr6)
    xr8 = xr3 + xr7
    xr9 = max(xr2, xr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xt5, xt8, xt9.
    xt0 = xr5 + xr9
    xt1 = max(xr4, xt0)
    xt2 = xq7 + xt1
    xt3 = xr4 + xr5
    xt4 = xq5 + xt3
    xt5 = max(xt2, xt4)
    xt6 = p4 + xt5
    xt7 = xq7 + xt3
    xt8 = max(xt6, xt7)
    xt9 = xp3 + xt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xu2, xu4, xu5, xu7, xu9.
    xu0 = ut3 + xp1
    xu1 = tv9 + xp3
    xu2 = max(xu0, xu1)
    xu3 = xt5 + xu2
    xu4 = max(xt9, xu3)
    xu5 = max(fj8, vg6)
    xu6 = nz3 + xu5
    xu7 = max(j1, xu6)
    xu8 = fj2 + um1
    xu9 = max(j1, xu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xv0, xv1, xv2, xv5, xv8, xv9.
    xv0 = ou9 + xu9
    xv1 = xu7 + xv0
    xv2 = xu4 + xv1
    xv3 = hn5 + xu9
    xv4 = ou9 + um1
    xv5 = max(xv3, xv4)
    xv6 = xu7 + xv5
    xv7 = xu5 + xv0
    xv8 = max(xv6, xv7)
    xv9 = xt8 + xu2

    # Sums of side lengths: s2+s3+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xw1, xw2, xw4, xw5, xw6, xw8, xw9.
    xw0 = xv8 + xv9
    xw1 = max(xv2, xw0)
    xw2 = s2 + au3
    xw3 = max(ay0, xw2)
    xw4 = max(q9, fc1)
    xw5 = max(ok0, xw4)
    xw6 = xw3 + xw5
    xw7 = max(xw3, xw5)
    xw8 = max(dk4, op3)
    xw9 = xw7 + xw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xx1, xx2, xx4, xx5, xx6, xx7, xx8, xx9.
    xx0 = max(xw6, xw9)
    xx1 = max(hh1, hk1)
    xx2 = max(xl2, xx1)
    xx3 = dr6 + xx2
    xx4 = max(j1, xx3)
    xx5 = max(an8, pi7)
    xx6 = wo3 + xx5
    xx7 = vg7 + xx6
    xx8 = xx4 + xx7
    xx9 = xx0 + xx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xy7, xy9.
    xy0 = xx2 + xx7
    xy1 = wp3 + xx5
    xy2 = max(wo3, xy1)
    xy3 = vg7 + xy2
    xy4 = max(xx6, xy3)
    xy5 = xx4 + xy4
    xy6 = max(xy0, xy5)
    xy7 = xw6 + xw8
    xy8 = xy6 + xy7
    xy9 = max(xx9, xy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: xz1, xz3, xz7, xz9.
    xz0 = max(nz3, td5)
    xz1 = pd3 + xz0
    xz2 = xy9 + xz1
    xz3 = max(dr5, jf8)
    xz4 = max(xz0, xz3)
    xz5 = xx8 + xy7
    xz6 = au2 + xy9
    xz7 = max(xz5, xz6)
    xz8 = xz4 + xz7
    xz9 = max(xz2, xz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ya2, ya6, ya8, ya9.
    ya0 = ef9 + xz9
    ya1 = xz1 + xz7
    ya2 = max(ya0, ya1)
    ya3 = xw1 + ya2
    ya4 = bl9 + xw1
    ya5 = xv1 + xv9
    ya6 = max(ya4, ya5)
    ya7 = xz9 + ya6
    ya8 = max(ya3, ya7)
    ya9 = go4 + qo6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yb0, yb3, yb5, yb6, yb8, yb9.
    yb0 = max(j1, ya9)
    yb1 = dq5 + yb0
    yb2 = dq5 + go4
    yb3 = max(yb0, yb2)
    yb4 = mm0 + yb3
    yb5 = max(yb1, yb4)
    yb6 = aj3 + go4
    yb7 = jf7 + od0
    yb8 = max(kp8, yb7)
    yb9 = max(yb6, yb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yc2, yc3, yc4, yc7, yc9.
    yc0 = wn9 + yb9
    yc1 = ef9 + yb8
    yc2 = max(yc0, yc1)
    yc3 = yb5 + yc2
    yc4 = max(ec5, op3)
    yc5 = yb5 + yb9
    yc6 = yb3 + yc2
    yc7 = max(yc5, yc6)
    yc8 = yc4 + yc7
    yc9 = max(yc3, yc8)

    # Sums of side lengths: s0+s2+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yd2, yd4, yd5, yd7, yd9.
    yd0 = cg7 + yc9
    yd1 = yc3 + yc4
    yd2 = max(yd0, yd1)
    yd3 = ny1 + vh1
    yd4 = j1 + yd3
    yd5 = d3 + bm5
    yd6 = max(pv2, yd5)
    yd7 = yd3 + yd6
    yd8 = ny1 + vh5
    yd9 = max(vh1, yd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ye1, ye3, ye4, ye5, ye6, ye8, ye9.
    ye0 = j1 + yd9
    ye1 = max(yd7, ye0)
    ye2 = p4 + ye1
    ye3 = max(yd4, ye2)
    ye4 = yd2 + ye3
    ye5 = max(q9, bj3)
    ye6 = max(td5, ye5)
    ye7 = mm0 + ye6
    ye8 = td5 + ye5
    ye9 = max(ye7, ye8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yf7, yf9.
    yf0 = j1 + ye9
    yf1 = max(l1, jf8)
    yf2 = yf0 + yf1
    yf3 = j1 + ye6
    yf4 = xx2 + ye9
    yf5 = max(yf3, yf4)
    yf6 = yf1 + yf5
    yf7 = max(yf0, yf6)
    yf8 = ef9 + yf7
    yf9 = max(yf2, yf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yg2, yg5, yg6, yg9.
    yg0 = yb9 + yf9
    yg1 = yc2 + yf7
    yg2 = max(yg0, yg1)
    yg3 = nz3 + yg2
    yg4 = yc2 + yf9
    yg5 = max(yg3, yg4)
    yg6 = ye4 + yg5
    yg7 = yc9 + ye3
    yg8 = yd2 + ye1
    yg9 = max(yg7, yg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yh2, yh4, yh6, yh9.
    yh0 = yg5 + yg9
    yh1 = ye4 + yg2
    yh2 = max(yh0, yh1)
    yh3 = fc9 + yh2
    yh4 = max(yg6, yh3)
    yh5 = max(mh9, op3)
    yh6 = xa2 + yh5
    yh7 = xb0 + yh5
    yh8 = max(xa2, yh7)
    yh9 = dr6 + yh8

    # Sums of side lengths: s0+s2+s3+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yi0, yi2, yi3, yi4, yi6, yi7, yi8, yi9.
    yi0 = max(yh6, yh9)
    yi1 = qr6 + xu5
    yi2 = max(j1, yi1)
    yi3 = s0 + be9
    yi4 = max(mp3, yi3)
    yi5 = vx0 + yi4
    yi6 = max(j1, yi5)
    yi7 = yi2 + yi6
    yi8 = max(fj8, ia1)
    yi9 = hx8 + yi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yj0, yj1, yj2, yj6, yj8, yj9.
    yj0 = max(j1, yi9)
    yj1 = yi7 + yj0
    yj2 = yi0 + yj1
    yj3 = yi7 + yi8
    yj4 = xu5 + yi6
    yj5 = yi2 + yi4
    yj6 = max(yj4, yj5)
    yj7 = yj0 + yj6
    yj8 = max(yj3, yj7)
    yj9 = t9 + yi0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yk3, yk6, yk7, yk8, yk9.
    yk0 = dr6 + yh6
    yk1 = max(yj9, yk0)
    yk2 = yj8 + yk1
    yk3 = max(yj2, yk2)
    yk4 = bg5 + yk3
    yk5 = yj1 + yk1
    yk6 = max(yk4, yk5)
    yk7 = max(h8, xp1)
    yk8 = ac5 + jm9
    yk9 = td5 + yk8

    # Sums of side lengths: s2+s3+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yl2, yl4, yl5, yl6, yl7, yl8, yl9.
    yl0 = max(ac5, jm9)
    yl1 = td5 + yl0
    yl2 = max(yk8, yl1)
    yl3 = ml2 + yl2
    yl4 = max(yk9, yl3)
    yl5 = q8 + ef6
    yl6 = xd1 + yl5
    yl7 = yl4 + yl6
    yl8 = yk7 + yl7
    yl9 = yk6 + yl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ym0, ym1, ym9.
    ym0 = yh4 + yl9
    ym1 = ya8 + ym0
    ym2 = xh4 + yl5
    ym3 = max(xd1, ym2)
    ym4 = yl4 + ym3
    ym5 = yl2 + yl6
    ym6 = max(ym4, ym5)
    ym7 = yk7 + ym6
    ym8 = max(yl7, ym7)
    ym9 = yk6 + ym8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yn7, yn8, yn9.
    yn0 = yk3 + yl8
    yn1 = max(ym9, yn0)
    yn2 = yh4 + yn1
    yn3 = yh2 + yl9
    yn4 = max(yn2, yn3)
    yn5 = ya2 + ya6
    yn6 = yn4 + yn5
    yn7 = max(ym1, yn6)
    yn8 = fz6 + yn7
    yn9 = ym0 + yn5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yo0, yo4, yo7, yo8, yo9.
    yo0 = max(yn8, yn9)
    yo1 = xp0 + yo0
    yo2 = wm9 + yo1
    yo3 = wj8 + yo2
    yo4 = wh5 + yo3
    yo5 = j7 + wh1
    yo6 = max(wh4, yo5)
    yo7 = yo3 + yo6
    yo8 = wj6 + yo2
    yo9 = wm5 + yo1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yp8, yp9.
    yp0 = xp0 + yn7
    yp1 = xo7 + yo0
    yp2 = max(yp0, yp1)
    yp3 = wm9 + yp2
    yp4 = max(yo9, yp3)
    yp5 = wj8 + yp4
    yp6 = max(yo8, yp5)
    yp7 = wh5 + yp6
    yp8 = max(yo7, yp7)
    yp9 = cx1 + yp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yq0, yq2, yq3, yq4, yq5, yq6, yq7, yq9.
    yq0 = max(yo4, yp9)
    yq1 = max(r9, dr6)
    yq2 = max(wm6, yq1)
    yq3 = max(q9, oy4)
    yq4 = max(h8, ov2)
    yq5 = max(r9, gq9)
    yq6 = max(uv4, yq5)
    yq7 = yq4 + yq6
    yq8 = max(r9, fz6)
    yq9 = max(jh6, yq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yr0, yr1, yr2, yr3, yr4, yr5, yr6, yr7, yr8, yr9.
    yr0 = max(mj4, yq9)
    yr1 = max(o1, dr6)
    yr2 = max(ec5, yr1)
    yr3 = max(tk7, yr2)
    yr4 = ut6 + yr3
    yr5 = yr0 + yr4
    yr6 = yq7 + yr5
    yr7 = yq3 + yr6
    yr8 = max(mj4, pb1)
    yr9 = j1 + yr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yt0, yt2, yt4, yt5, yt6, yt7, yt8, yt9.
    yt0 = max(fj4, ri8)
    yt1 = yr8 + yt0
    yt2 = max(j1, yt1)
    yt3 = ug0 + yt2
    yt4 = max(yr9, yt3)
    yt5 = max(d7, ef9)
    yt6 = max(z8, yt5)
    yt7 = max(r9, uv0)
    yt8 = max(o1, go9)
    yt9 = j1 + yt8

    # Sums of side lengths: s1+s2+s3+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yu0, yu1, yu2, yu3, yu4, yu5, yu7, yu8, yu9.
    yu0 = max(fr2, hk0)
    yu1 = cr2 + eq4
    yu2 = max(yd5, yu1)
    yu3 = max(ad2, ri8)
    yu4 = max(jh9, yu3)
    yu5 = max(yu2, yu4)
    yu6 = max(yt0, yu5)
    yu7 = max(fu6, yu6)
    yu8 = max(yu0, yu7)
    yu9 = yt8 + yu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yv0, yv2, yv3, yv4, yv5, yv6, yv7, yv9.
    yv0 = max(j1, yu9)
    yv1 = ob2 + yv0
    yv2 = max(yt9, yv1)
    yv3 = yt7 + yv2
    yv4 = yt6 + yv3
    yv5 = max(p4, du9)
    yv6 = max(ri8, yu1)
    yv7 = max(mv4, yv6)
    yv8 = yv5 + yv7
    yv9 = max(j1, yv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yw5, yw8, yw9.
    yw0 = ny1 + pu3
    yw1 = ny1 + pv5
    yw2 = max(pu3, yw1)
    yw3 = p4 + yw2
    yw4 = max(yw0, yw3)
    yw5 = yv9 + yw4
    yw6 = yv7 + yw4
    yw7 = yv9 + yw2
    yw8 = max(yw6, yw7)
    yw9 = max(bv3, xf1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yx1, yx4, yx5, yx7, yx8, yx9.
    yx0 = yw8 + yw9
    yx1 = max(yw5, yx0)
    yx2 = ml5 + yx1
    yx3 = yw5 + yw9
    yx4 = max(yx2, yx3)
    yx5 = xd1 + yx4
    yx6 = yv4 + yx5
    yx7 = yt4 + yx6
    yx8 = yr7 + yx7
    yx9 = yt2 + yx6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yy9.
    yy0 = yt7 + yv0
    yy1 = max(yv2, yy0)
    yy2 = yt6 + yy1
    yy3 = max(yv3, yy2)
    yy4 = yx5 + yy3
    yy5 = xd1 + yx1
    yy6 = xh4 + yx4
    yy7 = max(yy5, yy6)
    yy8 = yv4 + yy7
    yy9 = max(yy4, yy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: yz2, yz3, yz4, yz9.
    yz0 = yt4 + yy9
    yz1 = max(yx9, yz0)
    yz2 = yr7 + yz1
    yz3 = max(yq4, yq6)
    yz4 = yr5 + yz3
    yz5 = ut0 + yr3
    yz6 = max(ut6, yz5)
    yz7 = yr0 + yz6
    yz8 = max(yr4, yz7)
    yz9 = yq7 + yz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: za4, za6, za7, za8, za9.
    za0 = max(yz4, yz9)
    za1 = yq3 + za0
    za2 = max(yr6, za1)
    za3 = yx7 + za2
    za4 = max(yz2, za3)
    za5 = bv2 + za4
    za6 = max(yx8, za5)
    za7 = max(dr0, hy0)
    za8 = max(eo4, za7)
    za9 = ut3 + za8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zb1, zb3, zb7, zb9.
    zb0 = ut0 + za8
    zb1 = max(ut3, zb0)
    zb2 = fj2 + zb1
    zb3 = max(za9, zb2)
    zb4 = max(fl4, pt3)
    zb5 = j1 + zb4
    zb6 = op8 + zb4
    zb7 = max(j1, zb6)
    zb8 = nf0 + zb7
    zb9 = max(zb5, zb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zc0, zc4, zc6, zc8, zc9.
    zc0 = zb3 + zb9
    zc1 = zb3 + zb7
    zc2 = zb1 + zb9
    zc3 = max(zc1, zc2)
    zc4 = max(dj2, fl4)
    zc5 = zc3 + zc4
    zc6 = max(zc0, zc5)
    zc7 = max(er9, ew7)
    zc8 = max(cj4, gv8)
    zc9 = zc7 + zc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zd1, zd5, zd7, zd8, zd9.
    zd0 = max(iu2, zc9)
    zd1 = wn7 + zd0
    zd2 = zc6 + zd1
    zd3 = wn7 + zc8
    zd4 = max(zd0, zd3)
    zd5 = zc0 + zc4
    zd6 = zd4 + zd5
    zd7 = max(zd2, zd6)
    zd8 = pt9 + pu3
    zd9 = max(cr6, vj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ze3, ze5, ze7, ze8, ze9.
    ze0 = pu2 + zd9
    ze1 = max(pv1, ze0)
    ze2 = pt9 + ze1
    ze3 = max(pu5, ze2)
    ze4 = qk4 + ze3
    ze5 = max(zd8, ze4)
    ze6 = cf7 + vw2
    ze7 = max(vw4, ze6)
    ze8 = ze5 + ze7
    ze9 = zd7 + ze8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zf5, zf7, zf8, zf9.
    zf0 = vw2 + ze5
    zf1 = ze3 + ze7
    zf2 = max(zf0, zf1)
    zf3 = ak5 + zd7
    zf4 = zd1 + zd5
    zf5 = max(zf3, zf4)
    zf6 = zf2 + zf5
    zf7 = max(ze9, zf6)
    zf8 = max(q9, td2)
    zf9 = oz4 + pk2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zg1, zg3, zg6, zg7, zg8, zg9.
    zg0 = max(oz7, zf9)
    zg1 = max(q9, xc5)
    zg2 = zg0 + zg1
    zg3 = max(pa0, zg2)
    zg4 = mj4 + zg3
    zg5 = pa0 + zg1
    zg6 = max(zg4, zg5)
    zg7 = zf8 + zg6
    zg8 = q9 + td2
    zg9 = po4 + zf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zh0, zh2, zh3, zh5, zh7, zh8, zh9.
    zh0 = max(zg8, zg9)
    zh1 = zg3 + zh0
    zh2 = max(zg7, zh1)
    zh3 = max(ad2, xl2)
    zh4 = qk5 + zh3
    zh5 = max(vd2, zh4)
    zh6 = aj4 + zh5
    zh7 = max(vd0, zh6)
    zh8 = max(pl2, re0)
    zh9 = zh5 + zh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zi3, zi6, zi7, zi8, zi9.
    zi0 = max(zh7, zh9)
    zi1 = dk0 + zi0
    zi2 = zh7 + zh8
    zi3 = max(zi1, zi2)
    zi4 = be8 + zi3
    zi5 = dk0 + zi2
    zi6 = max(zi4, zi5)
    zi7 = max(dv0, pd2)
    zi8 = zi6 + zi7
    zi9 = zh2 + zi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zj4, zj7, zj8, zj9.
    zj0 = zi3 + zi7
    zj1 = max(zi6, zj0)
    zj2 = zg6 + zh0
    zj3 = zj1 + zj2
    zj4 = max(zi9, zj3)
    zj5 = ef9 + zj4
    zj6 = zi8 + zj2
    zj7 = max(zj5, zj6)
    zj8 = xd2 + zj7
    zj9 = zf7 + zj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zk5, zk8, zk9.
    zk0 = xh6 + zj7
    zk1 = xd2 + zj4
    zk2 = max(zk0, zk1)
    zk3 = ze8 + zf5
    zk4 = zk2 + zk3
    zk5 = max(zj9, zk4)
    zk6 = r9 + zk5
    zk7 = zj8 + zk3
    zk8 = max(zk6, zk7)
    zk9 = za6 + zk8

    # Sums of side lengths: s0+s2+s4+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zl2, zl4, zl5, zl6, zl8, zl9.
    zl0 = max(ew7, if6)
    zl1 = mt6 + zl0
    zl2 = max(mt4, zl1)
    zl3 = j1 + od2
    zl4 = d3 + k5
    zl5 = max(fr2, zl4)
    zl6 = od2 + zl5
    zl7 = dr6 + zl6
    zl8 = max(zl3, zl7)
    zl9 = j1 + zl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zm1, zm2, zm3, zm6, zm8, zm9.
    zm0 = max(gp1, zl6)
    zm1 = j1 + zm0
    zm2 = max(hk1, yu1)
    zm3 = max(ri8, zm2)
    zm4 = zl8 + zm3
    zm5 = max(zm1, zm4)
    zm6 = max(dq3, pd2)
    zm7 = zm5 + zm6
    zm8 = max(zl9, zm7)
    zm9 = mj4 + zm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zn1, zn2, zn3, zn4, zn5, zn6, zn7, zn8, zn9.
    zn0 = zl9 + zm6
    zn1 = max(zm9, zn0)
    zn2 = max(dq3, mn1)
    zn3 = max(j3, ew7)
    zn4 = max(db1, zn3)
    zn5 = max(ew7, ov6)
    zn6 = max(zn4, zn5)
    zn7 = fj5 + zn6
    zn8 = dq3 + zn7
    zn9 = zn2 + zn8

    # Sums of side lengths: s2+s3+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zo2, zo4, zo6, zo7, zo8, zo9.
    zo0 = max(fr3, iu5)
    zo1 = zn6 + zo0
    zo2 = max(j1, zo1)
    zo3 = zn2 + zo2
    zo4 = max(zn8, zo3)
    zo5 = ak5 + zo4
    zo6 = max(zn9, zo5)
    zo7 = zn1 + zo6
    zo8 = s6 + fa5
    zo9 = max(re6, zo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zp1, zp2, zp3, zp4, zp5, zp6, zp7, zp9.
    zp0 = re8 + zo9
    zp1 = max(ad3, zp0)
    zp2 = max(dq3, fj2)
    zp3 = max(cf7, zp2)
    zp4 = j1 + zp3
    zp5 = zp1 + zp4
    zp6 = zo7 + zp5
    zp7 = re8 + zp4
    zp8 = rx1 + zp3
    zp9 = max(j1, zp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zq7, zq9.
    zq0 = zp1 + zp9
    zq1 = max(zp7, zq0)
    zq2 = zo7 + zq1
    zq3 = zn1 + zo4
    zq4 = zm8 + zo6
    zq5 = max(zq3, zq4)
    zq6 = zp5 + zq5
    zq7 = max(zq2, zq6)
    zq8 = fj2 + zq7
    zq9 = max(zp6, zq8)

    # Sums of side lengths: s1+s3+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zr0, zr1, zr2, zr4, zr5, zr7, zr8, zr9.
    zr0 = max(fm3, oy0)
    zr1 = max(zm3, zr0)
    zr2 = max(ed4, zr1)
    zr3 = nc2 + zr2
    zr4 = max(j1, zr3)
    zr5 = max(er9, pd2)
    zr6 = wz7 + zr5
    zr7 = max(wz6, zr6)
    zr8 = s3 + cb3
    zr9 = zr7 + zr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zt1, zt2, zt4, zt6, zt7, zt8, zt9.
    zt0 = wz6 + zr5
    zt1 = max(zr9, zt0)
    zt2 = max(mh9, ou0)
    zt3 = max(er9, mq0)
    zt4 = max(zt2, zt3)
    zt5 = px5 + zt4
    zt6 = zt2 + zt3
    zt7 = max(zt5, zt6)
    zt8 = aj4 + zt7
    zt9 = px5 + zt6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zu0, zu2, zu5, zu8, zu9.
    zu0 = max(zt8, zt9)
    zu1 = ew7 + vj7
    zu2 = max(j1, zu1)
    zu3 = zt7 + zu2
    zu4 = vj7 + zt9
    zu5 = max(zu3, zu4)
    zu6 = mw1 + zu5
    zu7 = zt9 + zu2
    zu8 = max(zu6, zu7)
    zu9 = zu0 + zu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zv0, zv1, zv2, zv3, zv4, zv8, zv9.
    zv0 = zt1 + zu9
    zv1 = zr4 + zv0
    zv2 = ac5 + nc2
    zv3 = zv1 + zv2
    zv4 = zq9 + zv3
    zv5 = zt7 + zu8
    zv6 = zu0 + zu5
    zv7 = max(zv5, zv6)
    zv8 = zt1 + zv7
    zv9 = zr7 + zu9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zw5, zw9.
    zw0 = max(zv8, zv9)
    zw1 = zr4 + zw0
    zw2 = zr2 + zv0
    zw3 = max(zw1, zw2)
    zw4 = zv2 + zw3
    zw5 = max(go9, pn9)
    zw6 = max(i2, zw5)
    zw7 = zv1 + zw6
    zw8 = max(zw4, zw7)
    zw9 = zq9 + zw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zx4, zx5, zx9.
    zx0 = zq7 + zv3
    zx1 = max(zw9, zx0)
    zx2 = pr9 + zx1
    zx3 = max(zv4, zx2)
    zx4 = zl2 + zx3
    zx5 = zk9 + zx4
    zx6 = zl2 + zx1
    zx7 = mt6 + zx3
    zx8 = max(zx6, zx7)
    zx9 = zk9 + zx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zy4, zy6, zy7, zy8, zy9.
    zy0 = za4 + zk8
    zy1 = za6 + zk5
    zy2 = max(zy0, zy1)
    zy3 = zx4 + zy2
    zy4 = max(zx9, zy3)
    zy5 = ay0 + zy4
    zy6 = max(zx5, zy5)
    zy7 = max(t9, fc1)
    zy8 = max(zt2, zy7)
    zy9 = max(hy0, nc1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: zz3, zz8, zz9.
    zz0 = vv7 + zy9
    zz1 = max(iu2, zz0)
    zz2 = j1 + zz1
    zz3 = zy8 + zz2
    zz4 = j1 + zy9
    zz5 = rk8 + zz1
    zz6 = max(zz4, zz5)
    zz7 = zy8 + zz6
    zz8 = max(zz2, zz7)
    zz9 = cg7 + zz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aaa3, aaa6, aaa9.
    aaa0 = max(zz3, zz9)
    aaa1 = max(au2, av8)
    aaa2 = max(rz7, aaa1)
    aaa3 = aaa0 + aaa2
    aaa4 = max(mw1, rd4)
    aaa5 = max(fc1, aaa4)
    aaa6 = aaa3 + aaa5
    aaa7 = zz8 + aaa2
    aaa8 = max(aaa0, aaa7)
    aaa9 = aaa5 + aaa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aab1, aab3, aab6, aab7, aab9.
    aab0 = max(aaa3, aaa9)
    aab1 = max(xw4, yq9)
    aab2 = aab0 + aab1
    aab3 = max(aaa6, aab2)
    aab4 = gl7 + aab3
    aab5 = aaa6 + aab1
    aab6 = max(aab4, aab5)
    aab7 = max(aj4, fc1)
    aab8 = max(wb3, aab7)
    aab9 = max(hy0, aab8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aac1, aac3, aac9.
    aac0 = mm1 + aab9
    aac1 = xu9 + aac0
    aac2 = max(op6, ta3)
    aac3 = max(cg7, aac2)
    aac4 = max(mm1, aab9)
    aac5 = xu9 + aac4
    aac6 = um1 + aac0
    aac7 = max(aac5, aac6)
    aac8 = aac3 + aac7
    aac9 = max(aac1, aac8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aad0, aad2, aad5, aad7, aad9.
    aad0 = max(p4, er9)
    aad1 = max(g4, bl9)
    aad2 = max(v0, dr0)
    aad3 = s8 + fc3
    aad4 = aad2 + aad3
    aad5 = aad1 + aad4
    aad6 = max(aad1, aad3)
    aad7 = max(e8, dk4)
    aad8 = aad6 + aad7
    aad9 = aad2 + aad8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aae4, aae6, aae8, aae9.
    aae0 = max(aad5, aad9)
    aae1 = q9 + aae0
    aae2 = aad5 + aad7
    aae3 = max(aae1, aae2)
    aae4 = nc3 + aae3
    aae5 = nc3 + aae0
    aae6 = max(aae3, aae5)
    aae7 = iv5 + aae6
    aae8 = max(aae4, aae7)
    aae9 = j1 + yr1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aaf1, aaf2, aaf4, aaf6, aaf9.
    aaf0 = rx8 + aae9
    aaf1 = aae8 + aaf0
    aaf2 = vk4 + aaf1
    aaf3 = vj7 + yr1
    aaf4 = max(j1, aaf3)
    aaf5 = rx8 + aaf4
    aaf6 = max(aae9, aaf5)
    aaf7 = aae8 + aaf6
    aaf8 = aae6 + aaf0
    aaf9 = max(aaf7, aaf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aag4, aag5, aag6, aag9.
    aag0 = vk4 + aaf9
    aag1 = max(aaf1, aag0)
    aag2 = au2 + aag1
    aag3 = max(aaf2, aag2)
    aag4 = aad0 + aag3
    aag5 = px6 + aag4
    aag6 = max(dr6, mt2)
    aag7 = aad0 + aag1
    aag8 = max(aag3, aag7)
    aag9 = px6 + aag8

    # Sums of side lengths: s0+s4+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aah2, aah5, aah6, aah7, aah8, aah9.
    aah0 = max(aag4, aag9)
    aah1 = aag6 + aah0
    aah2 = max(aag5, aah1)
    aah3 = ew7 + aah2
    aah4 = aag5 + aag6
    aah5 = max(aah3, aah4)
    aah6 = s8 + mw1
    aah7 = max(wb3, aah6)
    aah8 = aah5 + aah7
    aah9 = aac9 + aah8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aai4, aai7, aai8, aai9.
    aai0 = aah2 + aah7
    aai1 = max(aah5, aai0)
    aai2 = aac1 + aac3
    aai3 = aai1 + aai2
    aai4 = max(aah9, aai3)
    aai5 = if6 + aai4
    aai6 = aah8 + aai2
    aai7 = max(aai5, aai6)
    aai8 = aab6 + aai7
    aai9 = zy6 + aai8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aaj0, aaj8, aaj9.
    aaj0 = yq2 + aai9
    aaj1 = aab3 + aai7
    aaj2 = aab6 + aai4
    aaj3 = max(aaj1, aaj2)
    aaj4 = zy6 + aaj3
    aaj5 = zy4 + aai8
    aaj6 = max(aaj4, aaj5)
    aaj7 = yq2 + aaj6
    aaj8 = max(aai9, aaj7)
    aaj9 = eo4 + aaj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aak1, aak6, aak8, aak9.
    aak0 = max(aaj0, aaj9)
    aak1 = yq0 + aak0
    aak2 = wf7 + aak1
    aak3 = yp8 + aak0
    aak4 = yq0 + aaj8
    aak5 = max(aak3, aak4)
    aak6 = wb2 + wf5
    aak7 = aak5 + aak6
    aak8 = max(aak2, aak7)
    aak9 = dw4 + aak8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aal1, aal2, aal3, aal5, aal6, aal8, aal9.
    aal0 = aak1 + aak6
    aal1 = max(aak9, aal0)
    aal2 = ul9 + aal1
    aal3 = max(hj7, mi5)
    aal4 = l1 + aal3
    aal5 = max(dk3, aal4)
    aal6 = max(v0, bh7)
    aal7 = d7 + aal6
    aal8 = max(rr1, aal7)
    aal9 = aal5 + aal8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aam5, aam7, aam8, aam9.
    aam0 = du9 + aal9
    aam1 = aal5 + aal6
    aam2 = aal3 + aal8
    aam3 = max(aam1, aam2)
    aam4 = du9 + aam3
    aam5 = max(aal9, aam4)
    aam6 = e7 + aam5
    aam7 = max(aam0, aam6)
    aam8 = max(ac5, gg1)
    aam9 = max(am8, bd4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aan2, aan3, aan4, aan5, aan8, aan9.
    aan0 = aam8 + aam9
    aan1 = max(j5, aan0)
    aan2 = ve3 + aan1
    aan3 = aam7 + aan2
    aan4 = dv0 + aan3
    aan5 = yf7 + aan4
    aan6 = ve3 + aam9
    aan7 = ut0 + aan1
    aan8 = max(aan6, aan7)
    aan9 = aam7 + aan8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aao3, aao5, aao6, aao7, aao8, aao9.
    aao0 = aam5 + aan2
    aao1 = max(aan9, aao0)
    aao2 = dv0 + aao1
    aao3 = max(aan3, aao2)
    aao4 = yf9 + aao3
    aao5 = max(aan5, aao4)
    aao6 = max(cg7, fc9)
    aao7 = max(ug6, aao6)
    aao8 = max(l1, fc9)
    aao9 = max(b6, d8)

    # Sums of side lengths: s3+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aap0, aap1, aap2, aap4, aap5, aap6, aap7, aap8, aap9.
    aap0 = max(dq8, aao9)
    aap1 = max(aao8, aap0)
    aap2 = max(yv5, aao6)
    aap3 = ml2 + nr9
    aap4 = max(j1, aap3)
    aap5 = max(ak5, qo6)
    aap6 = max(vw5, aap5)
    aap7 = aap4 + aap6
    aap8 = aap2 + aap7
    aap9 = s10 + ef6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aaq0, aaq1, aaq2, aaq3, aaq4, aaq9.
    aaq0 = max(qa0, aap9)
    aaq1 = aap8 + aaq0
    aaq2 = aap1 + aaq1
    aaq3 = aao7 + aaq2
    aaq4 = aao5 + aaq3
    aaq5 = nr9 + aap6
    aaq6 = max(aap4, aaq5)
    aaq7 = aap2 + aaq6
    aaq8 = max(aap7, aaq7)
    aaq9 = aaq0 + aaq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aar5, aar7, aar8, aar9.
    aar0 = max(aap8, aaq9)
    aar1 = aap1 + aar0
    aar2 = max(aaq1, aar1)
    aar3 = aao7 + aar2
    aar4 = max(aaq2, aar3)
    aar5 = yf9 + aan4
    aar6 = aar4 + aar5
    aar7 = max(aaq4, aar6)
    aar8 = max(o0, og0)
    aar9 = hm1 + aar8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aat2, aat3, aat4, aat5, aat6, aat9.
    aat0 = cj4 + aar8
    aat1 = o0 + og0
    aat2 = max(aat0, aat1)
    aat3 = max(aar9, aat2)
    aat4 = max(j3, er9)
    aat5 = j1 + aat4
    aat6 = max(ad2, oh9)
    aat7 = max(fv2, aat6)
    aat8 = aat4 + aat7
    aat9 = max(j1, aat8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aau1, aau2, aau5, aau7, aau9.
    aau0 = dq7 + aat9
    aau1 = max(aat5, aau0)
    aau2 = aat3 + aau1
    aau3 = fj2 + fz9
    aau4 = max(ga4, aau3)
    aau5 = hp2 + aau4
    aau6 = fz9 + hp2
    aau7 = max(aau4, aau6)
    aau8 = ac5 + aau7
    aau9 = max(aau5, aau8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aav3, aav5, aav6, aav7, aav8, aav9.
    aav0 = ut3 + aau9
    aav1 = ut3 + aau7
    aav2 = ut0 + aau9
    aav3 = max(aav1, aav2)
    aav4 = l1 + aav3
    aav5 = max(aav0, aav4)
    aav6 = max(dr0, fl2)
    aav7 = aav5 + aav6
    aav8 = max(bv2, gq9)
    aav9 = max(fb7, aav8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aaw1, aaw8, aaw9.
    aaw0 = qp4 + aav9
    aaw1 = aav7 + aaw0
    aaw2 = aav3 + aav6
    aaw3 = max(aav5, aaw2)
    aaw4 = aaw0 + aaw3
    aaw5 = qp8 + aav9
    aaw6 = max(qp4, aaw5)
    aaw7 = aav7 + aaw6
    aaw8 = max(aaw4, aaw7)
    aaw9 = fj2 + aaw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aax0, aax5, aax7, aax8, aax9.
    aax0 = max(aaw1, aaw9)
    aax1 = max(l1, hp4)
    aax2 = dk3 + aax1
    aax3 = max(cq4, gm1)
    aax4 = aax1 + aax3
    aax5 = max(dk3, aax4)
    aax6 = e7 + aax5
    aax7 = max(aax2, aax6)
    aax8 = aax0 + aax7
    aax9 = aau2 + aax8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aay8, aay9.
    aay0 = aar8 + aau1
    aay1 = aat3 + aat9
    aay2 = max(aay0, aay1)
    aay3 = aax8 + aay2
    aay4 = aax0 + aax5
    aay5 = aaw8 + aax7
    aay6 = max(aay4, aay5)
    aay7 = aau2 + aay6
    aay8 = max(aay3, aay7)
    aay9 = bl9 + aay8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aaz4, aaz7, aaz8, aaz9.
    aaz0 = max(aax9, aay9)
    aaz1 = aar7 + aaz0
    aaz2 = aaq3 + aar5
    aaz3 = aay8 + aaz2
    aaz4 = max(aaz1, aaz3)
    aaz5 = a8 + aaz4
    aaz6 = aaz0 + aaz2
    aaz7 = max(aaz5, aaz6)
    aaz8 = ix7 + jq5
    aaz9 = ck2 + aaz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aba0, aba1, aba2, aba3, aba4, aba6, aba9.
    aba0 = max(et5, fa5)
    aba1 = max(ac5, aba0)
    aba2 = aaz9 + aba1
    aba3 = ac5 + aba0
    aba4 = max(r9, hj9)
    aba5 = aba1 + aba4
    aba6 = max(aba3, aba5)
    aba7 = ix5 + jq5
    aba8 = ix7 + jq3
    aba9 = max(aba7, aba8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abb1, abb5, abb7, abb9.
    abb0 = ck2 + aba9
    abb1 = max(aaz8, abb0)
    abb2 = aba6 + abb1
    abb3 = max(aba2, abb2)
    abb4 = qq4 + abb3
    abb5 = aaz9 + aba6
    abb6 = qq2 + abb5
    abb7 = max(abb4, abb6)
    abb8 = ho5 + uz9
    abb9 = max(ho0, abb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abc0, abc2, abc3, abc5, abc6, abc7, abc8, abc9.
    abc0 = max(mp3, ol6)
    abc1 = du7 + abc0
    abc2 = max(j1, abc1)
    abc3 = max(ad7, me4)
    abc4 = fj2 + abc3
    abc5 = max(j1, abc4)
    abc6 = abc2 + abc5
    abc7 = abb9 + abc6
    abc8 = max(y6, du7)
    abc9 = max(oi7, px1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abd1, abd3, abd4, abd5, abd6, abd7, abd8, abd9.
    abd0 = max(er9, il5)
    abd1 = max(abc9, abd0)
    abd2 = uz9 + abd1
    abd3 = abc9 + abd0
    abd4 = max(abd2, abd3)
    abd5 = j1 + abd4
    abd6 = abc8 + abd5
    abd7 = abc7 + abd6
    abd8 = abc2 + abc3
    abd9 = abc0 + abc5

    # Sums of side lengths: s0+s2+s3+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abe0, abe4, abe6, abe9.
    abe0 = max(abd8, abd9)
    abe1 = abb9 + abe0
    abe2 = ho5 + abc6
    abe3 = max(abe1, abe2)
    abe4 = abd6 + abe3
    abe5 = j1 + abd1
    abe6 = s0 + ic4
    abe7 = max(nk7, abe6)
    abe8 = abd4 + abe7
    abe9 = max(abe5, abe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abf3, abf5, abf6, abf9.
    abf0 = abc8 + abe9
    abf1 = max(abd5, abf0)
    abf2 = abc7 + abf1
    abf3 = max(abe4, abf2)
    abf4 = iv8 + abf3
    abf5 = max(abd7, abf4)
    abf6 = abb7 + abf5
    abf7 = qq4 + abb5
    abf8 = bv2 + abb7
    abf9 = max(abf7, abf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abg1, abg3, abg4, abg7, abg9.
    abg0 = abf3 + abf9
    abg1 = max(abf6, abg0)
    abg2 = gg1 + abc3
    abg3 = max(abc5, abg2)
    abg4 = max(z0, iw2)
    abg5 = max(gq9, abg4)
    abg6 = mp4 + abg5
    abg7 = max(j1, abg6)
    abg8 = y6 + mp4
    abg9 = max(abg7, abg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abh1, abh3, abh7, abh8, abh9.
    abh0 = dk4 + abg9
    abh1 = y6 + abg7
    abh2 = max(abh0, abh1)
    abh3 = abg3 + abh2
    abh4 = abg3 + abg9
    abh5 = abc3 + abh2
    abh6 = max(abh4, abh5)
    abh7 = max(ec5, fc9)
    abh8 = max(nz3, abh7)
    abh9 = abh6 + abh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abi0, abi3, abi4, abi6, abi7, abi8, abi9.
    abi0 = max(abh3, abh9)
    abi1 = bg5 + abi0
    abi2 = abh3 + abh8
    abi3 = max(abi1, abi2)
    abi4 = max(hg7, ou0)
    abi5 = max(mf6, abi4)
    abi6 = max(am8, abi5)
    abi7 = max(qo6, xw2)
    abi8 = max(op3, abi7)
    abi9 = max(aa7, xw2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abj1, abj2, abj4, abj6, abj8, abj9.
    abj0 = max(y3, abi9)
    abj1 = max(abi8, abj0)
    abj2 = max(e7, h8)
    abj3 = u7 + abj2
    abj4 = max(u3, abj3)
    abj5 = max(jf8, oa4)
    abj6 = pc6 + abj5
    abj7 = pa7 + abj5
    abj8 = max(pc6, abj7)
    abj9 = qr6 + abj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abk1, abk2, abk3, abk4, abk5, abk9.
    abk0 = max(abj6, abj9)
    abk1 = abj4 + abk0
    abk2 = abj1 + abk1
    abk3 = abi6 + abk2
    abk4 = abi3 + abk3
    abk5 = abg1 + abk4
    abk6 = u7 + abk0
    abk7 = abj4 + abj8
    abk8 = max(abk6, abk7)
    abk9 = abj1 + abk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abl8, abl9.
    abl0 = max(abk1, abk9)
    abl1 = abi6 + abl0
    abl2 = max(abk2, abl1)
    abl3 = abi3 + abl2
    abl4 = abi0 + abk3
    abl5 = max(abl3, abl4)
    abl6 = abf5 + abf9
    abl7 = bl9 + abg1
    abl8 = max(abl6, abl7)
    abl9 = abl5 + abl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abm0, abm3, abm5, abm6, abm8, abm9.
    abm0 = max(abk5, abl9)
    abm1 = b4 + abm0
    abm2 = abk4 + abl8
    abm3 = max(abm1, abm2)
    abm4 = max(cj4, pr9)
    abm5 = max(cd6, abm4)
    abm6 = ec5 + oa2
    abm7 = ec5 + oa0
    abm8 = max(oa2, abm7)
    abm9 = c8 + abm8

    # Sums of side lengths: s2+s5+s8+s9+s10, s1+s2+s3+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abn1, abn4, abn5, abn7, abn8, abn9.
    abn0 = max(abm6, abm9)
    abn1 = l1 + abn0
    abn2 = l1 + abm8
    abn3 = max(abn0, abn2)
    abn4 = s9 + ch4
    abn5 = max(iw2, abn4)
    abn6 = abn3 + abn5
    abn7 = max(abn1, abn6)
    abn8 = bp7 + ol4
    abn9 = max(ob4, abn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abo1, abo2, abo3, abo4, abo5, abo8, abo9.
    abo0 = fc9 + abn9
    abo1 = max(j1, abo0)
    abo2 = dq6 + abo1
    abo3 = max(y5, ac9)
    abo4 = max(o1, op4)
    abo5 = j1 + abo4
    abo6 = max(qj2, abo4)
    abo7 = abo0 + abo6
    abo8 = max(abo5, abo7)
    abo9 = abo3 + abo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abp6, abp9.
    abp0 = max(abo2, abo9)
    abp1 = abn7 + abp0
    abp2 = bc0 + abn7
    abp3 = abn1 + abn5
    abp4 = max(abp2, abp3)
    abp5 = abo8 + abp4
    abp6 = max(abp1, abp5)
    abp7 = ac9 + abp6
    abp8 = abp0 + abp4
    abp9 = max(abp7, abp8)

    # Sums of side lengths: s2+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abq0, abq1, abq2, abq7, abq8, abq9.
    abq0 = s2 + ee3
    abq1 = max(y5, abq0)
    abq2 = abp9 + abq1
    abq3 = abp6 + abq1
    abq4 = max(abp9, abq3)
    abq5 = vm9 + abq4
    abq6 = max(abq2, abq5)
    abq7 = max(iw2, pr9)
    abq8 = max(aa7, abq7)
    abq9 = abq6 + abq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abr6, abr7, abr8, abr9.
    abr0 = vm9 + abq2
    abr1 = max(abq9, abr0)
    abr2 = abm5 + abr1
    abr3 = abq8 + abr0
    abr4 = max(abr2, abr3)
    abr5 = abm3 + abr4
    abr6 = aaz7 + abr5
    abr7 = aaz4 + abr5
    abr8 = abm0 + abr4
    abr9 = abm3 + abr1

    # Sums of side lengths: s0+s1+s5+s6+s7+s9+s10, s2+s5+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abt2, abt4, abt5, abt6, abt7, abt8, abt9.
    abt0 = max(abr8, abr9)
    abt1 = aaz7 + abt0
    abt2 = max(abr7, abt1)
    abt3 = cx1 + abt2
    abt4 = max(abr6, abt3)
    abt5 = max(cb3, iv3)
    abt6 = g3 + aa1
    abt7 = abt5 + abt6
    abt8 = s10 + k5
    abt9 = max(er9, abt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abu0, abu1, abu4, abu6, abu8, abu9.
    abu0 = max(gd6, abt8)
    abu1 = max(abt9, abu0)
    abu2 = abt7 + abu1
    abu3 = max(j7, ob3)
    abu4 = max(eo5, og6)
    abu5 = abu1 + abu4
    abu6 = max(abt7, abu5)
    abu7 = abu3 + abu6
    abu8 = max(abu2, abu7)
    abu9 = am8 + abu6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abv0, abv2, abv3, abv4, abv5, abv6, abv7, abv9.
    abv0 = max(abu8, abu9)
    abv1 = iv5 + abv0
    abv2 = am8 + abu8
    abv3 = max(abv1, abv2)
    abv4 = max(er9, hz0)
    abv5 = max(rv6, abv4)
    abv6 = max(g6, pi6)
    abv7 = j1 + abv6
    abv8 = zr1 + abv6
    abv9 = max(j1, abv8)

    # Sums of side lengths: s1+s3+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abw1, abw2, abw3, abw5, abw6, abw7, abw8, abw9.
    abw0 = hz0 + abv9
    abw1 = max(abv7, abw0)
    abw2 = s10 + ml5
    abw3 = max(qz5, zl4)
    abw4 = abw2 + abw3
    abw5 = max(j1, abw4)
    abw6 = max(gu8, hk4)
    abw7 = max(ed3, abw6)
    abw8 = jf8 + abw7
    abw9 = oy1 + abw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abx1, abx5, abx7, abx9.
    abx0 = abw5 + abw9
    abx1 = max(y3, nc1)
    abx2 = abw3 + abw9
    abx3 = ed4 + abw6
    abx4 = yu3 + abw7
    abx5 = max(abx3, abx4)
    abx6 = abw5 + abx5
    abx7 = max(abx2, abx6)
    abx8 = abx1 + abx7
    abx9 = max(abx0, abx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aby0, aby2, aby3, aby4, aby5, aby7, aby9.
    aby0 = max(of0, qk3)
    aby1 = mw1 + aby0
    aby2 = max(j1, aby1)
    aby3 = abx9 + aby2
    aby4 = abw1 + aby3
    aby5 = abv5 + aby4
    aby6 = op7 + abw7
    aby7 = max(abx5, aby6)
    aby8 = zr8 + aby7
    aby9 = max(abw9, aby8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: abz0, abz1, abz4, abz5, abz6, abz9.
    abz0 = zp4 + aby9
    abz1 = aby5 + abz0
    abz2 = zp9 + aby9
    abz3 = zp4 + aby7
    abz4 = max(abz2, abz3)
    abz5 = aby5 + abz4
    abz6 = abv9 + aby3
    abz7 = abx9 + aby0
    abz8 = abx7 + aby2
    abz9 = max(abz7, abz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aca5, aca7, aca8, aca9.
    aca0 = abw1 + abz9
    aca1 = max(abz6, aca0)
    aca2 = abv5 + aca1
    aca3 = max(aby4, aca2)
    aca4 = abz0 + aca3
    aca5 = max(abz5, aca4)
    aca6 = ak5 + aca5
    aca7 = max(abz1, aca6)
    aca8 = abv3 + aca7
    aca9 = iv5 + abv2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acb1, acb3, acb4, acb5, acb6, acb7, acb8, acb9.
    acb0 = ut4 + abv3
    acb1 = max(aca9, acb0)
    acb2 = aca5 + acb1
    acb3 = max(aca8, acb2)
    acb4 = max(gg1, tn7)
    acb5 = max(hy0, og3)
    acb6 = max(gg1, il5)
    acb7 = max(ac2, acb6)
    acb8 = max(acb5, acb7)
    acb9 = acb4 + acb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acc0, acc6, acc7, acc8, acc9.
    acc0 = max(ov2, uw0)
    acc1 = max(acb4, acb8)
    acc2 = acc0 + acc1
    acc3 = max(acb9, acc2)
    acc4 = e7 + acc3
    acc5 = acb9 + acc0
    acc6 = max(acc4, acc5)
    acc7 = qe5 + acc6
    acc8 = e7 + acc5
    acc9 = qe7 + acc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acd0, acd1, acd3, acd4, acd6, acd8, acd9.
    acd0 = max(acc7, acc9)
    acd1 = max(pd2, wh6)
    acd2 = max(aa1, pn9)
    acd3 = ac5 + acd2
    acd4 = j1 + acd3
    acd5 = yu0 + acd3
    acd6 = max(ac5, acd2)
    acd7 = j1 + acd6
    acd8 = max(acd5, acd7)
    acd9 = mj4 + acd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ace0, ace1, ace4, ace8, ace9.
    ace0 = max(acd4, acd9)
    ace1 = max(dq3, gn3)
    ace2 = max(mj4, ace1)
    ace3 = ace0 + ace2
    ace4 = acd1 + ace3
    ace5 = acd8 + ace2
    ace6 = max(ace0, ace5)
    ace7 = acd1 + ace6
    ace8 = max(ace3, ace7)
    ace9 = max(fc5, fj2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acf1, acf2, acf4, acf7, acf8, acf9.
    acf0 = ace8 + ace9
    acf1 = max(ace4, acf0)
    acf2 = max(bd2, zo8)
    acf3 = nc1 + acf2
    acf4 = max(nc1, acf2)
    acf5 = max(mq0, mt3)
    acf6 = acf4 + acf5
    acf7 = max(acf3, acf6)
    acf8 = acf1 + acf7
    acf9 = acd0 + acf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acg0, acg1, acg9.
    acg0 = max(d7, nc1)
    acg1 = acf9 + acg0
    acg2 = qe7 + acc6
    acg3 = acf8 + acg2
    acg4 = acf1 + acf4
    acg5 = ace8 + acf7
    acg6 = max(acg4, acg5)
    acg7 = acd0 + acg6
    acg8 = max(acg3, acg7)
    acg9 = acg0 + acg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ach0, ach2, ach4, ach6, ach7, ach8, ach9.
    ach0 = max(acf9, acg9)
    ach1 = a8 + ach0
    ach2 = max(acg1, ach1)
    ach3 = max(l1, fj2)
    ach4 = max(zn7, zo2)
    ach5 = ach3 + ach4
    ach6 = max(zn8, ach5)
    ach7 = max(fp9, ud1)
    ach8 = max(fr2, ach7)
    ach9 = fj2 + ach8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aci0, aci1, aci3, aci4, aci5, aci6, aci7, aci8, aci9.
    aci0 = max(j1, ach9)
    aci1 = max(aw4, zl4)
    aci2 = tw0 + aci1
    aci3 = max(j1, aci2)
    aci4 = zp2 + aci3
    aci5 = aci0 + aci4
    aci6 = max(q9, fz6)
    aci7 = max(nc1, aci6)
    aci8 = max(abw2, aci7)
    aci9 = aci5 + aci8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acj7, acj9.
    acj0 = zp2 + aci1
    acj1 = max(aci3, acj0)
    acj2 = aci0 + acj1
    acj3 = ach8 + aci4
    acj4 = max(acj2, acj3)
    acj5 = aci8 + acj4
    acj6 = max(aci5, acj5)
    acj7 = max(er9, nc1)
    acj8 = acj6 + acj7
    acj9 = max(aci9, acj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ack4, ack5, ack6, ack9.
    ack0 = am8 + acj9
    ack1 = aci9 + acj7
    ack2 = max(ack0, ack1)
    ack3 = ach6 + ack2
    ack4 = ach2 + ack3
    ack5 = acb3 + ack4
    ack6 = ach0 + ack3
    ack7 = ach6 + acj9
    ack8 = ach4 + ack2
    ack9 = max(ack7, ack8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acl2, acl4, acl6, acl7, acl8, acl9.
    acl0 = ach2 + ack9
    acl1 = max(ack6, acl0)
    acl2 = aca7 + acb1
    acl3 = acl1 + acl2
    acl4 = max(ack5, acl3)
    acl5 = max(w2, ab6)
    acl6 = cm5 + acl5
    acl7 = max(cm5, acl5)
    acl8 = max(l1, t9)
    acl9 = acl7 + acl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acm0, acm2, acm4, acm5, acm8, acm9.
    acm0 = max(acl6, acl9)
    acm1 = max(bv2, gg1)
    acm2 = max(mb0, acm1)
    acm3 = mb0 + acm2
    acm4 = max(z4, acm3)
    acm5 = de9 + acm4
    acm6 = h8 + de9
    acm7 = ck8 + de9
    acm8 = max(df2, acm7)
    acm9 = max(acm6, acm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acn1, acn4, acn5, acn7, acn8, acn9.
    acn0 = acm2 + acm9
    acn1 = max(acm5, acn0)
    acn2 = aam8 + acn1
    acn3 = acm4 + acm9
    acn4 = max(acn2, acn3)
    acn5 = max(gl7, oa4)
    acn6 = y3 + acn5
    acn7 = max(dq6, acn6)
    acn8 = max(cf7, yv5)
    acn9 = acn7 + acn8

    # Sums of side lengths: s0+s1+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aco1, aco2, aco4, aco5, aco6, aco7, aco9.
    aco0 = acn5 + acn8
    aco1 = max(acn7, aco0)
    aco2 = max(q9, go9)
    aco3 = aco1 + aco2
    aco4 = max(acn9, aco3)
    aco5 = max(g6, ec5)
    aco6 = max(cf7, aco5)
    aco7 = a1 + ra8
    aco8 = max(hk0, aco7)
    aco9 = max(ach7, aco8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acp1, acp3, acp5, acp6, acp8, acp9.
    acp0 = y3 + aco9
    acp1 = max(j1, acp0)
    acp2 = pu2 + ach7
    acp3 = max(pv1, acp2)
    acp4 = l1 + acp3
    acp5 = max(pu3, acp4)
    acp6 = acp1 + acp5
    acp7 = aco6 + acp6
    acp8 = aco4 + acp7
    acp9 = aco1 + acp7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acq6, acq8, acq9.
    acq0 = aco9 + acp5
    acq1 = acp1 + acp3
    acq2 = max(acq0, acq1)
    acq3 = aco6 + acq2
    acq4 = max(acp6, acq3)
    acq5 = aco4 + acq4
    acq6 = max(acp9, acq5)
    acq7 = max(bg5, mj4)
    acq8 = max(a8, ec5)
    acq9 = max(acq7, acq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acr1, acr4, acr7, acr8, acr9.
    acr0 = acq6 + acq9
    acr1 = max(acp8, acr0)
    acr2 = ml5 + acr1
    acr3 = acp8 + acq9
    acr4 = max(acr2, acr3)
    acr5 = l1 + aco2
    acr6 = max(l1, aco2)
    acr7 = o1 + acr6
    acr8 = max(acr5, acr7)
    acr9 = j1 + acr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: act5, act6, act7, act8, act9.
    act0 = qu1 + acr7
    act1 = yu8 + acr8
    act2 = max(act0, act1)
    act3 = ef9 + act2
    act4 = max(acr9, act3)
    act5 = acr4 + act4
    act6 = acn4 + act5
    act7 = aao3 + act6
    act8 = acr1 + act4
    act9 = acr4 + act2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acu5, acu7, acu8, acu9.
    acu0 = max(act8, act9)
    acu1 = acn4 + acu0
    acu2 = acn1 + act5
    acu3 = max(acu1, acu2)
    acu4 = aan4 + acu3
    acu5 = max(act7, acu4)
    acu6 = h8 + yz3
    acu7 = max(yq7, acu6)
    acu8 = max(dq3, oy4)
    acu9 = max(bx5, jl7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acv3, acv4, acv5, acv6, acv7, acv9.
    acv0 = e7 + acu9
    acv1 = max(bo2, acv0)
    acv2 = max(g6, oy4)
    acv3 = acv1 + acv2
    acv4 = acu8 + acv3
    acv5 = kq1 + acv4
    acv6 = acu7 + acv5
    acv7 = acu5 + acv6
    acv8 = acu9 + acv2
    acv9 = max(acv1, acv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acw7, acw9.
    acw0 = acu8 + acv9
    acw1 = max(acv3, acw0)
    acw2 = kq1 + acw1
    acw3 = max(acv4, acw2)
    acw4 = acu7 + acw3
    acw5 = yz3 + acv5
    acw6 = max(acw4, acw5)
    acw7 = aan4 + act6
    acw8 = acw6 + acw7
    acw9 = max(acv7, acw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acx3, acx4, acx7, acx8, acx9.
    acx0 = bv2 + acw9
    acx1 = acv6 + acw7
    acx2 = max(acx0, acx1)
    acx3 = acm0 + acx2
    acx4 = acl4 + acx3
    acx5 = acm0 + acw9
    acx6 = acl7 + acx2
    acx7 = max(acx5, acx6)
    acx8 = ack4 + acl2
    acx9 = pr9 + acl4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acy5, acy7, acy9.
    acy0 = max(acx8, acx9)
    acy1 = acx7 + acy0
    acy2 = max(acx4, acy1)
    acy3 = abt4 + acy2
    acy4 = acx3 + acy0
    acy5 = max(b4, eo4)
    acy6 = acy2 + acy5
    acy7 = max(acy4, acy6)
    acy8 = abt2 + acy7
    acy9 = max(acy3, acy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: acz5, acz7, acz8, acz9.
    acz0 = xc3 + zg8
    acz1 = ou0 + acz0
    acz2 = xc3 + zf8
    acz3 = max(zg8, acz2)
    acz4 = ou0 + acz3
    acz5 = max(acz0, acz4)
    acz6 = fc2 + acz5
    acz7 = max(acz1, acz6)
    acz8 = no6 + acz7
    acz9 = y5 + no6

    # Sums of side lengths: s0+s1+s4+s5+s6, s0+s3+s4+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ada0, ada2, ada3, ada4, ada5, ada6, ada7, ada8, ada9.
    ada0 = max(no4, acz9)
    ada1 = acz5 + ada0
    ada2 = max(acz8, ada1)
    ada3 = c5 + gm0
    ada4 = max(yu1, ada3)
    ada5 = d3 + au0
    ada6 = max(ud1, ada5)
    ada7 = max(ada4, ada6)
    ada8 = max(vp1, ada7)
    ada9 = c8 + ada8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adb4, adb7, adb8, adb9.
    adb0 = max(j1, ada9)
    adb1 = ada2 + adb0
    adb2 = acz7 + ada0
    adb3 = ada8 + adb2
    adb4 = max(adb1, adb3)
    adb5 = cv2 + adb4
    adb6 = adb0 + adb2
    adb7 = max(adb5, adb6)
    adb8 = max(of0, yu1)
    adb9 = bc0 + adb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adc0, adc2, adc7, adc8, adc9.
    adc0 = max(j1, adb9)
    adc1 = ec5 + adb8
    adc2 = max(adc0, adc1)
    adc3 = bg0 + adc2
    adc4 = ec5 + adc0
    adc5 = max(c8, gd6)
    adc6 = adc2 + adc5
    adc7 = max(adc4, adc6)
    adc8 = max(adc3, adc7)
    adc9 = max(p4, hv0)

    # Sums of side lengths: s2+s3+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: add1, add7, add8, add9.
    add0 = adc8 + adc9
    add1 = adb7 + add0
    add2 = adc2 + adc9
    add3 = max(adc8, add2)
    add4 = adb7 + add3
    add5 = adb4 + add0
    add6 = max(add4, add5)
    add7 = s8 + be9
    add8 = max(d4, add7)
    add9 = add6 + add8

    # Sums of side lengths: s0+s1+s3+s4+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ade0, ade2, ade6, ade8, ade9.
    ade0 = max(add1, add9)
    ade1 = max(db1, hy0)
    ade2 = max(am2, ade1)
    ade3 = dj3 + ov6
    ade4 = max(am2, hm1)
    ade5 = ov6 + ade4
    ade6 = max(dj3, ade5)
    ade7 = am2 + ade6
    ade8 = max(ade3, ade7)
    ade9 = ec5 + qo6

    # Sums of side lengths: s1+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adf0, adf2, adf3, adf4, adf5, adf8, adf9.
    adf0 = max(dq7, iv8)
    adf1 = aa1 + adf0
    adf2 = max(ade9, adf1)
    adf3 = ade8 + adf2
    adf4 = ade2 + adf3
    adf5 = a1 + b5
    adf6 = ade8 + adf0
    adf7 = ade6 + adf2
    adf8 = max(adf6, adf7)
    adf9 = ade2 + adf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adg0, adg2, adg3, adg5, adg8, adg9.
    adg0 = max(adf3, adf9)
    adg1 = adf5 + adg0
    adg2 = max(adf4, adg1)
    adg3 = max(aw4, hk0)
    adg4 = r2 + adg3
    adg5 = max(j1, adg4)
    adg6 = ic3 + adg5
    adg7 = ic7 + adg3
    adg8 = max(adg6, adg7)
    adg9 = o4 + adg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adh5, adh8, adh9.
    adh0 = ai5 + adg8
    adh1 = ic7 + adg5
    adh2 = max(adh0, adh1)
    adh3 = max(bc4, lt2)
    adh4 = adh2 + adh3
    adh5 = max(adg9, adh4)
    adh6 = e7 + adh5
    adh7 = o4 + adh2
    adh8 = max(adh6, adh7)
    adh9 = adg2 + adh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adi5, adi7, adi8, adi9.
    adi0 = max(uz3, wu5)
    adi1 = j1 + adi0
    adi2 = uz3 + wu5
    adi3 = max(ad2, tf4)
    adi4 = adi0 + adi3
    adi5 = max(adi2, adi4)
    adi6 = adf5 + adi5
    adi7 = max(adi1, adi6)
    adi8 = za8 + adi7
    adi9 = adh9 + adi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adj7, adj9.
    adj0 = adg2 + adh5
    adj1 = adg0 + adh8
    adj2 = max(adj0, adj1)
    adj3 = adi8 + adj2
    adj4 = za8 + adi5
    adj5 = max(adi7, adj4)
    adj6 = adh9 + adj5
    adj7 = max(adj3, adj6)
    adj8 = t9 + adj7
    adj9 = max(adi9, adj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adk2, adk4, adk5, adk7, adk9.
    adk0 = max(cx1, fc2)
    adk1 = max(aad2, adk0)
    adk2 = max(bt5, cc4)
    adk3 = adk1 + adk2
    adk4 = max(ar3, adk3)
    adk5 = db1 + adk4
    adk6 = db1 + adk2
    adk7 = max(adk4, adk6)
    adk8 = ic4 + adk7
    adk9 = max(adk5, adk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adl5, adl7, adl8, adl9.
    adl0 = ac5 + hb5
    adl1 = max(ie5, adl0)
    adl2 = iu2 + adl1
    adl3 = hb5 + iu2
    adl4 = ix5 + adl1
    adl5 = max(adl3, adl4)
    adl6 = c8 + adl5
    adl7 = max(adl2, adl6)
    adl8 = adk9 + adl7
    adl9 = max(jh4, pr4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adm0, adm2, adm4, adm6, adm7, adm8, adm9.
    adm0 = max(of0, adl9)
    adm1 = fc1 + adm0
    adm2 = max(j1, adm1)
    adm3 = max(ac5, cb3)
    adm4 = max(aa1, ec5)
    adm5 = adm3 + adm4
    adm6 = max(db2, adm5)
    adm7 = adm2 + adm6
    adm8 = adl8 + adm7
    adm9 = max(ac5, adm4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adn8, adn9.
    adn0 = adm2 + adm9
    adn1 = adm0 + adm6
    adn2 = max(adn0, adn1)
    adn3 = adl8 + adn2
    adn4 = adk7 + adl7
    adn5 = adk9 + adl5
    adn6 = max(adn4, adn5)
    adn7 = adm7 + adn6
    adn8 = max(adn3, adn7)
    adn9 = h8 + adn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ado0, ado2, ado3, ado4, ado5, ado6, ado7, ado9.
    ado0 = max(adm8, adn9)
    ado1 = d7 + zc8
    ado2 = max(iu2, ado1)
    ado3 = max(j3, eo4)
    ado4 = max(v0, ado3)
    ado5 = ado2 + ado4
    ado6 = ac5 + ado5
    ado7 = max(eo4, qf0)
    ado8 = zc8 + ado4
    ado9 = max(ado2, ado8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adp3, adp6, adp8, adp9.
    adp0 = ac5 + ado9
    adp1 = max(ado5, adp0)
    adp2 = ado7 + adp1
    adp3 = max(ado6, adp2)
    adp4 = za7 + acd3
    adp5 = za7 + acd6
    adp6 = max(acd3, adp5)
    adp7 = ib4 + adp6
    adp8 = max(adp4, adp7)
    adp9 = adp3 + adp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adq4, adq7, adq8, adq9.
    adq0 = ado6 + ado7
    adq1 = ew7 + adp3
    adq2 = max(adq0, adq1)
    adq3 = adp6 + adq2
    adq4 = max(adp9, adq3)
    adq5 = ai5 + adq4
    adq6 = adp8 + adq2
    adq7 = max(adq5, adq6)
    adq8 = ado0 + adq7
    adq9 = adj9 + adq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adr6, adr7, adr9.
    adr0 = adj7 + adq8
    adr1 = ado0 + adq4
    adr2 = adn8 + adq7
    adr3 = max(adr1, adr2)
    adr4 = adj9 + adr3
    adr5 = max(adr0, adr4)
    adr6 = max(eo4, fc1)
    adr7 = max(hz0, adr6)
    adr8 = adr5 + adr7
    adr9 = max(adq9, adr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adt7, adt9.
    adt0 = max(e8, j3)
    adt1 = max(bv9, adk2)
    adt2 = adt0 + adt1
    adt3 = max(bw8, adt2)
    adt4 = xc3 + adt3
    adt5 = max(ty3, adf5)
    adt6 = xc3 + adt1
    adt7 = max(adt3, adt6)
    adt8 = adt5 + adt7
    adt9 = max(adt4, adt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adu0, adu1, adu2, adu7, adu9.
    adu0 = max(nd1, xc5)
    adu1 = adt9 + adu0
    adu2 = max(fj5, fv2)
    adu3 = h8 + adu2
    adu4 = max(j1, adu3)
    adu5 = ek4 + adu4
    adu6 = hz2 + oh9
    adu7 = max(adu4, adu6)
    adu8 = nv6 + adu7
    adu9 = max(adu5, adu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adv0, adv1, adv2, adv6, adv9.
    adv0 = max(hy0, adf5)
    adv1 = ng3 + adv0
    adv2 = max(cf5, uz9)
    adv3 = bu8 + adv2
    adv4 = max(y5, be5)
    adv5 = cg8 + adv4
    adv6 = max(adv3, adv5)
    adv7 = cj4 + adv6
    adv8 = adv3 + adv4
    adv9 = max(adv7, adv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adw0, adw1, adw4, adw5, adw6, adw7, adw8, adw9.
    adw0 = adv1 + adv9
    adw1 = adu9 + adw0
    adw2 = max(hm1, ic4)
    adw3 = max(j3, bj3)
    adw4 = max(adw2, adw3)
    adw5 = max(j3, bq8)
    adw6 = max(o0, ew7)
    adw7 = adw5 + adw6
    adw8 = adw4 + adw7
    adw9 = max(bk0, dr5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adx0, adx1, adx5, adx9.
    adx0 = adw8 + adw9
    adx1 = adw1 + adx0
    adx2 = adu7 + adw0
    adx3 = adv1 + adv6
    adx4 = du8 + adv0
    adx5 = max(ng3, adx4)
    adx6 = adv9 + adx5
    adx7 = max(adx3, adx6)
    adx8 = adu9 + adx7
    adx9 = max(adx2, adx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ady7, ady9.
    ady0 = adx0 + adx9
    ady1 = max(adw5, adw6)
    ady2 = adw4 + ady1
    ady3 = max(adw7, ady2)
    ady4 = adw9 + ady3
    ady5 = max(adw8, ady4)
    ady6 = adw1 + ady5
    ady7 = max(ady0, ady6)
    ady8 = cx1 + ady7
    ady9 = max(adx1, ady8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: adz0, adz2, adz3, adz4, adz5, adz6, adz7, adz8, adz9.
    adz0 = max(q7, hy0)
    adz1 = max(bl9, ic4)
    adz2 = max(adz0, adz1)
    adz3 = ady9 + adz2
    adz4 = max(cd1, fc1)
    adz5 = max(adz1, adz4)
    adz6 = j1 + adz5
    adz7 = adz3 + adz6
    adz8 = max(r9, cb3)
    adz9 = max(qi9, yu1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aea6, aea8, aea9.
    aea0 = adz5 + adz9
    aea1 = max(j1, aea0)
    aea2 = adz3 + aea1
    aea3 = ady7 + adz2
    aea4 = max(ady9, aea3)
    aea5 = adz6 + aea4
    aea6 = max(aea2, aea5)
    aea7 = adz8 + aea6
    aea8 = max(adz7, aea7)
    aea9 = max(h8, y5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aeb0, aeb1, aeb2, aeb4, aeb5, aeb6, aeb7, aeb8, aeb9.
    aeb0 = max(d4, aea9)
    aeb1 = max(jh9, qk3)
    aeb2 = max(ij2, aeb1)
    aeb3 = pd6 + aeb2
    aeb4 = max(j1, aeb3)
    aeb5 = max(v0, be5)
    aeb6 = max(db1, aeb5)
    aeb7 = max(adw6, aeb6)
    aeb8 = max(o0, dq7)
    aeb9 = max(v0, aeb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aec0, aec1, aec3, aec4, aec5, aec6, aec8, aec9.
    aec0 = j1 + aeb9
    aec1 = dt3 + aec0
    aec2 = aeb7 + aec1
    aec3 = aeb4 + aec2
    aec4 = aeb0 + aec3
    aec5 = aeb2 + aec2
    aec6 = dt7 + aec0
    aec7 = pv2 + aeb9
    aec8 = max(j1, aec7)
    aec9 = dt3 + aec8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aed6, aed8, aed9.
    aed0 = max(aec6, aec9)
    aed1 = aeb7 + aed0
    aed2 = max(aec1, aed1)
    aed3 = aeb4 + aed2
    aed4 = max(aec5, aed3)
    aed5 = aeb0 + aed4
    aed6 = max(aec3, aed5)
    aed7 = be5 + aed6
    aed8 = max(aec4, aed7)
    aed9 = aea8 + aed8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aee0, aee1, aee9.
    aee0 = adu1 + aed9
    aee1 = adr9 + aee0
    aee2 = adt7 + adu0
    aee3 = max(adt9, aee2)
    aee4 = aed9 + aee3
    aee5 = aea8 + aed6
    aee6 = aea6 + aed8
    aee7 = max(aee5, aee6)
    aee8 = adu1 + aee7
    aee9 = max(aee4, aee8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aef4, aef7, aef8, aef9.
    aef0 = adq9 + adr7
    aef1 = bc0 + adr9
    aef2 = max(aef0, aef1)
    aef3 = aee9 + aef2
    aef4 = max(aee1, aef3)
    aef5 = ak5 + aef4
    aef6 = aee0 + aef2
    aef7 = max(aef5, aef6)
    aef8 = max(mn1, pn9)
    aef9 = max(op3, aef8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aeg2, aeg3, aeg5, aeg7, aeg8, aeg9.
    aeg0 = dk4 + aef9
    aeg1 = op3 + aef8
    aeg2 = max(aeg0, aeg1)
    aeg3 = max(bj3, cv2)
    aeg4 = max(wk4, yu1)
    aeg5 = max(qu6, aeg4)
    aeg6 = dk4 + aeg5
    aeg7 = max(j1, aeg6)
    aeg8 = max(dr5, nc1)
    aeg9 = aeg7 + aeg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aeh2, aeh7, aeh8, aeh9.
    aeh0 = aeg3 + aeg9
    aeh1 = aeg5 + aeg8
    aeh2 = max(aeg7, aeh1)
    aeh3 = aeg3 + aeh2
    aeh4 = max(aeg9, aeh3)
    aeh5 = ml8 + aeh4
    aeh6 = max(aeh0, aeh5)
    aeh7 = aeg2 + aeh6
    aeh8 = aeg2 + aeh4
    aeh9 = aef9 + aeh6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aei0, aei3, aei4, aei6, aei7, aei8, aei9.
    aei0 = max(aeh8, aeh9)
    aei1 = aci7 + aei0
    aei2 = max(aeh7, aei1)
    aei3 = max(hb3, ml2)
    aei4 = max(ye5, aei3)
    aei5 = pd3 + aei4
    aei6 = aae4 + aei5
    aei7 = aei2 + aei6
    aei8 = aae6 + aei5
    aei9 = max(pd3, aei4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aej2, aej4, aej5, aej6, aej7, aej9.
    aej0 = aae4 + aei9
    aej1 = max(aei8, aej0)
    aej2 = aci7 + aeh7
    aej3 = aej1 + aej2
    aej4 = max(aei7, aej3)
    aej5 = max(bw8, qk3)
    aej6 = pd6 + aej5
    aej7 = max(q9, og3)
    aej8 = aej5 + aej7
    aej9 = max(j1, aej8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aek2, aek6, aek8, aek9.
    aek0 = max(aej6, aej9)
    aek1 = j1 + aek0
    aek2 = j1 + aej5
    aek3 = max(ij3, ud0)
    aek4 = max(xx1, aek3)
    aek5 = aek0 + aek4
    aek6 = max(aek2, aek5)
    aek7 = c9 + aek6
    aek8 = max(aek1, aek7)
    aek9 = an6 + kl3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ael0, ael1, ael2, ael3, ael4, ael5, ael7, ael8, ael9.
    ael0 = max(lb9, aek9)
    ael1 = max(bl9, cd5)
    ael2 = cm6 + ael1
    ael3 = qa6 + qg0
    ael4 = ael2 + ael3
    ael5 = ael0 + ael4
    ael6 = qa4 + qg0
    ael7 = max(qa6, ael6)
    ael8 = ael2 + ael7
    ael9 = max(b4, la9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aem1, aem6, aem8, aem9.
    aem0 = ael1 + ael9
    aem1 = max(cm6, aem0)
    aem2 = ael3 + aem1
    aem3 = max(ael8, aem2)
    aem4 = ael0 + aem3
    aem5 = kl3 + ael4
    aem6 = max(aem4, aem5)
    aem7 = e7 + aem6
    aem8 = max(ael5, aem7)
    aem9 = max(iu5, vj7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aen1, aen2, aen4, aen8, aen9.
    aen0 = ew7 + aem9
    aen1 = max(j1, aen0)
    aen2 = zn6 + aen1
    aen3 = max(h0, bl9)
    aen4 = max(ac5, aen3)
    aen5 = zn6 + aem9
    aen6 = max(aen1, aen5)
    aen7 = aen4 + aen6
    aen8 = max(aen2, aen7)
    aen9 = l1 + aen8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aeo1, aeo3, aeo4, aeo5, aeo6, aeo7, aeo8, aeo9.
    aeo0 = aen2 + aen4
    aeo1 = max(aen9, aeo0)
    aeo2 = bd6 + aam8
    aeo3 = max(j5, aeo2)
    aeo4 = max(y6, nc1)
    aeo5 = aeo3 + aeo4
    aeo6 = acg0 + aeo5
    aeo7 = lz7 + aeo6
    aeo8 = aeo1 + aeo7
    aeo9 = max(a3, ml0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aep0, aep2, aep4, aep5, aep6, aep7, aep8, aep9.
    aep0 = max(me4, qu6)
    aep1 = gg1 + aep0
    aep2 = max(j1, aep1)
    aep3 = dk4 + yu0
    aep4 = max(j1, aep3)
    aep5 = aep2 + aep4
    aep6 = aeo9 + aep5
    aep7 = aeg9 + aep6
    aep8 = aeo8 + aep7
    aep9 = aem8 + aep8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aeq0, aeq6, aeq8, aeq9.
    aeq0 = aek8 + aep9
    aeq1 = max(eo5, adg3)
    aeq2 = p4 + aeq1
    aeq3 = max(j1, aeq2)
    aeq4 = jk9 + aeq3
    aeq5 = jk9 + aeq1
    aeq6 = max(aeq3, aeq5)
    aeq7 = cq0 + aeq6
    aeq8 = max(aeq4, aeq7)
    aeq9 = max(bx6, gg1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aer0, aer2, aer4, aer6, aer7, aer8, aer9.
    aer0 = max(og7, aeq9)
    aer1 = y6 + aer0
    aer2 = max(y6, aer0)
    aer3 = cq0 + aer2
    aer4 = max(aer1, aer3)
    aer5 = j7 + z5
    aer6 = max(z7, aer5)
    aer7 = aer4 + aer6
    aer8 = aeq8 + aer7
    aer9 = aeq0 + aer8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aet3, aet6, aet7, aet9.
    aet0 = aeq6 + aer7
    aet1 = z5 + aer4
    aet2 = aer2 + aer6
    aet3 = max(aet1, aet2)
    aet4 = aeq8 + aet3
    aet5 = max(aet0, aet4)
    aet6 = aeq0 + aet5
    aet7 = aek6 + aep9
    aet8 = bd6 + aeo4
    aet9 = max(aeo3, aet8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aeu7, aeu8, aeu9.
    aeu0 = acg0 + aet9
    aeu1 = max(aeo5, aeu0)
    aeu2 = lz7 + aeu1
    aeu3 = max(aeo6, aeu2)
    aeu4 = aeo1 + aeu3
    aeu5 = aen8 + aeo7
    aeu6 = max(aeu4, aeu5)
    aeu7 = aep7 + aeu6
    aeu8 = aeh2 + aep6
    aeu9 = yu0 + aep2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aev8, aev9.
    aev0 = aep0 + aep4
    aev1 = max(aeu9, aev0)
    aev2 = aeo9 + aev1
    aev3 = max(aep5, aev2)
    aev4 = aeg9 + aev3
    aev5 = max(aeu8, aev4)
    aev6 = aeo8 + aev5
    aev7 = max(aeu7, aev6)
    aev8 = aem8 + aev7
    aev9 = aem6 + aep8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aew4, aew6, aew7, aew8, aew9.
    aew0 = max(aev8, aev9)
    aew1 = aek8 + aew0
    aew2 = max(aet7, aew1)
    aew3 = aer8 + aew2
    aew4 = max(aet6, aew3)
    aew5 = cr2 + aew4
    aew6 = max(aer9, aew5)
    aew7 = aej4 + aew6
    aew8 = i5 + aej4
    aew9 = aei6 + aej2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aex0, aex2, aex4, aex8, aex9.
    aex0 = max(aew8, aew9)
    aex1 = aew4 + aex0
    aex2 = max(aew7, aex1)
    aex3 = d7 + aeb4
    aex4 = adm4 + aex3
    aex5 = d7 + aeb2
    aex6 = max(aeb4, aex5)
    aex7 = adm4 + aex6
    aex8 = max(aex3, aex7)
    aex9 = mj4 + aex8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aey5, aey8, aey9.
    aey0 = max(aex4, aex9)
    aey1 = aeb2 + aey0
    aey2 = pf3 + aeb2
    aey3 = max(j1, aey2)
    aey4 = aex8 + aey3
    aey5 = max(aey1, aey4)
    aey6 = ew7 + aey5
    aey7 = aey0 + aey3
    aey8 = max(aey6, aey7)
    aey9 = cj4 + adk5

    # Sums of side lengths: s0+s4+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aez1, aez2, aez7, aez9.
    aez0 = iw3 + aey9
    aez1 = a2 + ai5
    aez2 = bn9 + adk2
    aez3 = aez1 + aez2
    aez4 = mo6 + adk4
    aez5 = max(aez3, aez4)
    aez6 = iw3 + aez5
    aez7 = max(aey9, aez6)
    aez8 = q9 + aez7
    aez9 = max(aez0, aez8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afa6, afa8, afa9.
    afa0 = j1 + aez9
    afa1 = jm5 + afa0
    afa2 = j1 + aez7
    afa3 = mp4 + aez9
    afa4 = max(afa2, afa3)
    afa5 = jm5 + afa4
    afa6 = max(afa0, afa5)
    afa7 = bl9 + afa6
    afa8 = max(afa1, afa7)
    afa9 = max(ad5, ml8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afb1, afb4, afb5, afb7, afb8, afb9.
    afb0 = max(ml8, op4)
    afb1 = j1 + afb0
    afb2 = cl1 + afb0
    afb3 = hk1 + afb0
    afb4 = max(j1, afb3)
    afb5 = max(afb2, afb4)
    afb6 = nc1 + afb5
    afb7 = max(afb1, afb6)
    afb8 = max(q9, gv8)
    afb9 = afb7 + afb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afc1, afc8, afc9.
    afc0 = afa9 + afb9
    afc1 = afa8 + afc0
    afc2 = afa6 + afc0
    afc3 = afb5 + afb8
    afc4 = max(afb7, afc3)
    afc5 = afa9 + afc4
    afc6 = max(afb9, afc5)
    afc7 = afa8 + afc6
    afc8 = max(afc2, afc7)
    afc9 = fc2 + afc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afd0, afd5, afd6, afd7, afd9.
    afd0 = max(afc1, afc9)
    afd1 = max(et5, oh6)
    afd2 = max(iw3, afd1)
    afd3 = ml3 + afd2
    afd4 = iw3 + afd1
    afd5 = max(afd3, afd4)
    afd6 = bl9 + afd5
    afd7 = ml3 + afd4
    afd8 = max(y5, gq9)
    afd9 = afd5 + afd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afe0, afe1, afe2, afe5, afe6, afe9.
    afe0 = max(afd7, afd9)
    afe1 = max(afd6, afe0)
    afe2 = max(av9, nr9)
    afe3 = max(c8, cb3)
    afe4 = afe2 + afe3
    afe5 = max(j1, afe4)
    afe6 = dj3 + afe5
    afe7 = dj3 + afe2
    afe8 = vr0 + afe5
    afe9 = max(afe7, afe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aff1, aff2, aff3, aff4, aff6, aff9.
    aff0 = nv6 + afe9
    aff1 = max(afe6, aff0)
    aff2 = afe1 + aff1
    aff3 = oz1 + aff2
    aff4 = afd0 + aff3
    aff5 = e8 + adz9
    aff6 = max(j1, aff5)
    aff7 = ux3 + aff6
    aff8 = ux5 + adz9
    aff9 = max(aff7, aff8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afg1, afg7, afg8, afg9.
    afg0 = max(h8, dq3)
    afg1 = max(cd1, afg0)
    afg2 = max(ab6, fk4)
    afg3 = aa1 + afg2
    afg4 = ab6 + fk4
    afg5 = q7 + afg2
    afg6 = max(afg4, afg5)
    afg7 = max(afg3, afg6)
    afg8 = cj4 + afg7
    afg9 = aa1 + afg6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afh1, afh2, afh3, afh4, afh6, afh9.
    afh0 = max(afg8, afg9)
    afh1 = aam8 + afh0
    afh2 = afg1 + afh1
    afh3 = aff9 + afh2
    afh4 = ux5 + aff6
    afh5 = yq5 + aff9
    afh6 = max(afh4, afh5)
    afh7 = aam8 + afg7
    afh8 = max(afh0, afh7)
    afh9 = afg1 + afh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afi0, afi2, afi3, afi4, afi5, afi7, afi8, afi9.
    afi0 = max(afh1, afh9)
    afi1 = afh6 + afi0
    afi2 = max(afh3, afi1)
    afi3 = max(fc1, pq8)
    afi4 = max(ew7, yc4)
    afi5 = max(db1, gg1)
    afi6 = max(hy0, afi5)
    afi7 = zn5 + afi6
    afi8 = aen1 + afi7
    afi9 = max(zn5, afi6)

    # Sums of side lengths: s3+s5+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afj2, afj4, afj5, afj6, afj7, afj8, afj9.
    afj0 = aen1 + afi9
    afj1 = aem9 + afi7
    afj2 = max(afj0, afj1)
    afj3 = i5 + afj2
    afj4 = max(afi8, afj3)
    afj5 = afi4 + afj4
    afj6 = afi3 + afj5
    afj7 = max(j3, t9)
    afj8 = s3 + cv3
    afj9 = max(au0, afj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afk5, afk7, afk8, afk9.
    afk0 = max(j0, afj9)
    afk1 = afj7 + afk0
    afk2 = max(o4, afk1)
    afk3 = be5 + afk2
    afk4 = be5 + afk0
    afk5 = max(afk2, afk4)
    afk6 = ty3 + afk5
    afk7 = max(afk3, afk6)
    afk8 = max(bc0, fc1)
    afk9 = max(db1, afk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afl3, afl4, afl9.
    afl0 = max(g4, afk9)
    afl1 = max(gq9, adr6)
    afl2 = my6 + afl1
    afl3 = nd9 + afl2
    afl4 = afl0 + afl3
    afl5 = mz0 + afl1
    afl6 = max(my6, afl5)
    afl7 = nd9 + afl6
    afl8 = max(afl2, afl7)
    afl9 = afl0 + afl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afm0, afm2, afm3, afm4, afm5, afm9.
    afm0 = max(afl3, afl9)
    afm1 = e8 + afm0
    afm2 = max(afl4, afm1)
    afm3 = afk7 + afm2
    afm4 = afj6 + afm3
    afm5 = afi2 + afm4
    afm6 = afi4 + afj2
    afm7 = max(afj4, afm6)
    afm8 = afi3 + afm7
    afm9 = max(afj5, afm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afn6, afn8, afn9.
    afn0 = afm3 + afm9
    afn1 = afk5 + afm2
    afn2 = afk7 + afm0
    afn3 = max(afn1, afn2)
    afn4 = afj6 + afn3
    afn5 = max(afn0, afn4)
    afn6 = afh2 + afh6
    afn7 = afn5 + afn6
    afn8 = max(afm5, afn7)
    afn9 = p4 + afn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afo1, afo2, afo3, afo4, afo5, afo6, afo7, afo8, afo9.
    afo0 = afm4 + afn6
    afo1 = max(afn9, afo0)
    afo2 = max(t9, pd2)
    afo3 = max(ml8, ta3)
    afo4 = e7 + afo3
    afo5 = max(gq9, jc5)
    afo6 = max(vm9, afo5)
    afo7 = afo4 + afo6
    afo8 = afo2 + afo7
    afo9 = afo1 + afo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afp1, afp2, afp3, afp4, afp9.
    afp0 = aff4 + afo9
    afp1 = aey8 + afp0
    afp2 = aey5 + afp0
    afp3 = afn8 + afo8
    afp4 = max(e7, afo3)
    afp5 = afo6 + afp4
    afp6 = max(afo4, afp5)
    afp7 = afo2 + afp6
    afp8 = max(afo7, afp7)
    afp9 = afo1 + afp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afq1, afq2, afq9.
    afq0 = max(afp3, afp9)
    afq1 = aff4 + afq0
    afq2 = afc8 + aff3
    afq3 = oy9 + aff2
    afq4 = afd5 + aff1
    afq5 = afe1 + afe9
    afq6 = max(afq4, afq5)
    afq7 = oz1 + afq6
    afq8 = max(afq3, afq7)
    afq9 = afd0 + afq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afr6, afr7, afr8, afr9.
    afr0 = max(afq2, afq9)
    afr1 = afo9 + afr0
    afr2 = max(afq1, afr1)
    afr3 = aey8 + afr2
    afr4 = max(afp2, afr3)
    afr5 = bl7 + afr4
    afr6 = max(afp1, afr5)
    afr7 = aex2 + afr6
    afr8 = aew6 + aex0
    afr9 = afr4 + afr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aft4, aft5, aft8, aft9.
    aft0 = max(afr7, afr9)
    aft1 = ai5 + aft0
    aft2 = afr6 + afr8
    aft3 = max(aft1, aft2)
    aft4 = aef7 + aft3
    aft5 = ade0 + aft4
    aft6 = aef4 + aft3
    aft7 = aef7 + aft0
    aft8 = max(aft6, aft7)
    aft9 = add1 + add8

    # Sums of side lengths: s2+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afu1, afu4, afu5, afu6, afu7, afu8, afu9.
    afu0 = aft8 + aft9
    afu1 = max(aft5, afu0)
    afu2 = hb3 + afu1
    afu3 = aft4 + aft9
    afu4 = max(afu2, afu3)
    afu5 = s6 + bv9
    afu6 = max(aa7, afu5)
    afu7 = max(zo8, afu6)
    afu8 = max(nd1, afu7)
    afu9 = acd8 + afu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afv0, afv2, afv4, afv6, afv7, afv8, afv9.
    afv0 = max(ace0, afu9)
    afv1 = bq2 + yb6
    afv2 = max(go4, mi2)
    afv3 = qz5 + afv2
    afv4 = max(afv1, afv3)
    afv5 = zl5 + afv2
    afv6 = max(afv4, afv5)
    afv7 = nk7 + zv2
    afv8 = afv6 + afv7
    afv9 = max(mi6, yu3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afw2, afw4, afw7, afw8, afw9.
    afw0 = zw5 + afv9
    afw1 = max(j1, afw0)
    afw2 = j1 + afv2
    afw3 = afw1 + afw2
    afw4 = max(afv8, afw3)
    afw5 = fc5 + afw4
    afw6 = afv7 + afw2
    afw7 = max(afw5, afw6)
    afw8 = gg1 + afw7
    afw9 = afv0 + afw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afx2, afx4, afx7, afx8, afx9.
    afx0 = gg1 + afw4
    afx1 = max(afw7, afx0)
    afx2 = ace0 + afu8
    afx3 = afx1 + afx2
    afx4 = max(afw9, afx3)
    afx5 = my2 + abw2
    afx6 = max(oa4, afx5)
    afx7 = afb1 + afx6
    afx8 = zt4 + afx7
    afx9 = afb4 + afx6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afy0, afy7, afy8, afy9.
    afy0 = tf5 + abo4
    afy1 = max(afx9, afy0)
    afy2 = zt6 + afy1
    afy3 = max(afx8, afy2)
    afy4 = nc1 + afy3
    afy5 = zt6 + afx7
    afy6 = max(afy4, afy5)
    afy7 = rx7 + afy6
    afy8 = rx7 + afy3
    afy9 = ry0 + afy6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: afz0, afz2, afz3, afz5, afz7, afz8, afz9.
    afz0 = max(afy8, afy9)
    afz1 = fc2 + afz0
    afz2 = max(afy7, afz1)
    afz3 = d7 + zr5
    afz4 = adm9 + afz3
    afz5 = max(d7, zr5)
    afz6 = adm6 + afz5
    afz7 = max(afz4, afz6)
    afz8 = zr8 + afz7
    afz9 = adm6 + afz3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aga0, aga1, aga2, aga3, aga4, aga5, aga6, aga7, aga8, aga9.
    aga0 = max(afz8, afz9)
    aga1 = max(pn9, re0)
    aga2 = tg8 + aga1
    aga3 = max(dq3, hp3)
    aga4 = max(xf1, aga3)
    aga5 = aga2 + aga4
    aga6 = afo4 + aga5
    aga7 = tx2 + aga6
    aga8 = aga0 + aga7
    aga9 = afz2 + aga8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agb0, agb1, agb9.
    agb0 = afx4 + aga9
    agb1 = afz7 + aga7
    agb2 = max(tg8, aga1)
    agb3 = aga4 + agb2
    agb4 = max(aga2, agb3)
    agb5 = afo4 + agb4
    agb6 = afp4 + aga5
    agb7 = max(agb5, agb6)
    agb8 = tx2 + agb7
    agb9 = max(aga6, agb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agc7, agc9.
    agc0 = aga0 + agb9
    agc1 = max(agb1, agc0)
    agc2 = afz2 + agc1
    agc3 = afz0 + aga8
    agc4 = max(agc2, agc3)
    agc5 = fj2 + afx4
    agc6 = afw8 + afx2
    agc7 = max(agc5, agc6)
    agc8 = agc4 + agc7
    agc9 = max(agb0, agc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agd2, agd3, agd6, agd8, agd9.
    agd0 = eo4 + agc9
    agd1 = aga9 + agc7
    agd2 = max(agd0, agd1)
    agd3 = max(fj5, qz5)
    agd4 = max(qk3, agd3)
    agd5 = gv3 + agd4
    agd6 = max(j1, agd5)
    agd7 = nd1 + agd6
    agd8 = max(gw1, agd7)
    agd9 = cd0 + abw3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: age1, age3, age7, age8, age9.
    age0 = max(dk3, agd9)
    age1 = pd6 + age0
    age2 = w0 + abw3
    age3 = max(age0, age2)
    age4 = max(d7, dt1)
    age5 = age3 + age4
    age6 = max(age1, age5)
    age7 = agd8 + age6
    age8 = zr8 + age6
    age9 = age1 + age4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agf0, agf2, agf3, agf7, agf9.
    agf0 = max(age8, age9)
    agf1 = agd6 + agf0
    agf2 = max(age7, agf1)
    agf3 = max(db1, acl8)
    agf4 = tk5 + um7
    agf5 = tl1 + um7
    agf6 = tk5 + un1
    agf7 = max(agf5, agf6)
    agf8 = fc2 + agf7
    agf9 = max(agf4, agf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agg3, agg5, agg6, agg7, agg8, agg9.
    agg0 = j1 + agf9
    agg1 = pn1 + agf9
    agg2 = j1 + agf7
    agg3 = max(agg1, agg2)
    agg4 = t9 + agg3
    agg5 = max(agg0, agg4)
    agg6 = agf3 + agg5
    agg7 = j1 + age1
    agg8 = j1 + age3
    agg9 = gp2 + age1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agh0, agh2, agh3, agh4, agh8, agh9.
    agh0 = max(agg8, agg9)
    agh1 = ha4 + agh0
    agh2 = max(agg7, agh1)
    agh3 = max(gg1, qo6)
    agh4 = max(dr9, agh3)
    agh5 = max(fj8, mi2)
    agh6 = max(zr0, agh5)
    agh7 = g5 + agh6
    agh8 = max(j1, agh7)
    agh9 = hz0 + agh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agi2, agi3, agi4, agi9.
    agi0 = max(hb8, agh9)
    agi1 = agh4 + agi0
    agi2 = agh2 + agi1
    agi3 = agg6 + agi2
    agi4 = agf2 + agi3
    agi5 = agh4 + agh8
    agi6 = max(agi0, agi5)
    agi7 = agh2 + agi6
    agi8 = agh0 + agi1
    agi9 = max(agi7, agi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agj7, agj8, agj9.
    agj0 = agg6 + agi9
    agj1 = agf3 + agg3
    agj2 = max(agg5, agj1)
    agj3 = agi2 + agj2
    agj4 = max(agj0, agj3)
    agj5 = agd8 + agf0
    agj6 = agj4 + agj5
    agj7 = max(agi4, agj6)
    agj8 = agd2 + agj7
    agj9 = agi3 + agj5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agk1, agk3, agk4, agk5, agk6, agk7, agk9.
    agk0 = ak5 + agj7
    agk1 = max(agj9, agk0)
    agk2 = agc9 + agk1
    agk3 = max(agj8, agk2)
    agk4 = max(cm5, ty1)
    agk5 = max(db1, agk4)
    agk6 = max(fc1, op4)
    agk7 = zm1 + agk6
    agk8 = fv9 + agk6
    agk9 = max(j1, agk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agl1, agl4, agl5, agl6, agl7, agl8, agl9.
    agl0 = zl8 + agk9
    agl1 = max(agk7, agl0)
    agl2 = max(d7, eo4)
    agl3 = max(az4, my5)
    agl4 = agl2 + agl3
    agl5 = gt3 + op4
    agl6 = agl4 + agl5
    agl7 = afv6 + agl6
    agl8 = max(eo4, agl3)
    agl9 = agl5 + agl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agm1, agm3, agm5, agm8, agm9.
    agm0 = gu1 + op4
    agm1 = max(gt3, agm0)
    agm2 = agl4 + agm1
    agm3 = max(agl9, agm2)
    agm4 = afw2 + agm3
    agm5 = max(agl7, agm4)
    agm6 = bc0 + agm5
    agm7 = afw2 + agl6
    agm8 = max(agm6, agm7)
    agm9 = agl1 + agm8

    # Sums of side lengths: s1+s3+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agn0, agn5, agn8, agn9.
    agn0 = j1 + agk6
    agn1 = zl8 + agn0
    agn2 = be5 + agl1
    agn3 = max(agn1, agn2)
    agn4 = agm5 + agn3
    agn5 = max(agm9, agn4)
    agn6 = fj2 + agn5
    agn7 = agm8 + agn3
    agn8 = max(agn6, agn7)
    agn9 = s5 + bq2

    # Sums of side lengths: s1+s2+s3+s4+s5+s6+s7+s8+s10, s0+s2+s4+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ago0, ago1, ago2, ago3, ago4, ago5, ago6, ago7, ago8, ago9.
    ago0 = max(g4, agn9)
    ago1 = max(dq3, pd6)
    ago2 = max(d8, nd1)
    ago3 = uz6 + ago2
    ago4 = h8 + j4
    ago5 = f7 + lk6
    ago6 = max(qz5, ago5)
    ago7 = max(bj7, ago6)
    ago8 = s6 + ago7
    ago9 = max(ago4, ago8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agp2, agp4, agp5, agp6, agp7, agp8, agp9.
    agp0 = b6 + ago9
    agp1 = a2 + ago7
    agp2 = max(ago9, agp1)
    agp3 = cr4 + agp2
    agp4 = max(agp0, agp3)
    agp5 = rv6 + agp4
    agp6 = ago3 + agp5
    agp7 = ago1 + agp6
    agp8 = gw1 + agp7
    agp9 = ago0 + agp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agq1, agq4, agq9.
    agq0 = uz3 + ago2
    agq1 = max(uz6, agq0)
    agq2 = agp5 + agq1
    agq3 = cl8 + agp2
    agq4 = max(agp4, agq3)
    agq5 = ago3 + agq4
    agq6 = max(agq2, agq5)
    agq7 = ago1 + agq6
    agq8 = max(agp6, agq7)
    agq9 = gw1 + agq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agr4, agr6, agr7, agr8, agr9.
    agr0 = max(gw0, gw4)
    agr1 = agp7 + agr0
    agr2 = max(agq9, agr1)
    agr3 = ago0 + agr2
    agr4 = max(agp8, agr3)
    agr5 = cf7 + agr4
    agr6 = max(agp9, agr5)
    agr7 = agn8 + agr6
    agr8 = max(cb3, hp3)
    agr9 = nm0 + agr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agt0, agt3, agt4, agt6, agt7, agt8, agt9.
    agt0 = max(nm3, agr9)
    agt1 = fc2 + agt0
    agt2 = nm3 + agr8
    agt3 = max(agt1, agt2)
    agt4 = max(mh9, aeo4)
    agt5 = gx5 + pb1
    agt6 = max(bo2, agt5)
    agt7 = max(dr6, zr8)
    agt8 = agt6 + agt7
    agt9 = zp3 + agt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agu0, agu3, agu4, agu8, agu9.
    agu0 = agt4 + agt9
    agu1 = vp7 + agu0
    agu2 = agt3 + agu1
    agu3 = agr7 + agu2
    agu4 = agk5 + agu3
    agu5 = agn8 + agr4
    agu6 = agn5 + agr6
    agu7 = max(agu5, agu6)
    agu8 = agu2 + agu7
    agu9 = agt0 + agu1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agv9.
    agv0 = vp5 + agu0
    agv1 = pb1 + agt7
    agv2 = max(agt6, agv1)
    agv3 = zp3 + agv2
    agv4 = max(agt8, agv3)
    agv5 = agt4 + agv4
    agv6 = max(agt9, agv5)
    agv7 = vp7 + agv6
    agv8 = max(agv0, agv7)
    agv9 = agt3 + agv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agw4, agw6, agw7, agw8, agw9.
    agw0 = max(agu9, agv9)
    agw1 = agr7 + agw0
    agw2 = max(agu8, agw1)
    agw3 = agk5 + agw2
    agw4 = max(agu3, agw3)
    agw5 = ek4 + agw4
    agw6 = max(agu4, agw5)
    agw7 = max(dq3, rd4)
    agw8 = max(dk4, ml8)
    agw9 = aeh7 + agw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agx0, agx6, agx8, agx9.
    agx0 = agw7 + agw9
    agx1 = aei0 + agw8
    agx2 = max(aeh7, agx1)
    agx3 = agw7 + agx2
    agx4 = max(agw9, agx3)
    agx5 = vw6 + agx4
    agx6 = max(agx0, agx5)
    agx7 = max(fc2, mw3)
    agx8 = max(iv5, agx7)
    agx9 = qy7 + abi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agy0, agy2, agy6, agy7, agy8, agy9.
    agy0 = max(qy9, agx9)
    agy1 = mm7 + afo6
    agy2 = max(mm9, agy1)
    agy3 = ad5 + agy2
    agy4 = mm9 + afo6
    agy5 = max(agy3, agy4)
    agy6 = agy0 + agy5
    agy7 = agx8 + agy6
    agy8 = agx6 + agy7
    agy9 = qy7 + agy5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: agz6, agz8, agz9.
    agz0 = agy0 + agy2
    agz1 = max(agy9, agz0)
    agz2 = agx8 + agz1
    agz3 = max(agy6, agz2)
    agz4 = qo6 + agx6
    agz5 = vw6 + agx0
    agz6 = max(agz4, agz5)
    agz7 = agz3 + agz6
    agz8 = max(agy8, agz7)
    agz9 = cx1 + agz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aha2, aha7, aha9.
    aha0 = agy7 + agz6
    aha1 = max(agz9, aha0)
    aha2 = agw6 + aha1
    aha3 = agk3 + aha2
    aha4 = agw6 + agz8
    aha5 = agw4 + aha1
    aha6 = max(aha4, aha5)
    aha7 = agd2 + agk1
    aha8 = aha6 + aha7
    aha9 = max(aha3, aha8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahb0, ahb1, ahb3, ahb4, ahb5, ahb9.
    ahb0 = max(du8, fk6)
    ahb1 = max(dq5, fj2)
    ahb2 = max(iv8, ahb1)
    ahb3 = xv0 + abc6
    ahb4 = ahb2 + ahb3
    ahb5 = ahb0 + ahb4
    ahb6 = xv0 + abe0
    ahb7 = xv5 + abc6
    ahb8 = max(ahb6, ahb7)
    ahb9 = ahb2 + ahb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahc4, ahc6, ahc9.
    ahc0 = max(ahb3, ahb9)
    ahc1 = ahb0 + ahc0
    ahc2 = max(ahb4, ahc1)
    ahc3 = max(fa5, qf0)
    ahc4 = max(du7, ahc3)
    ahc5 = ahc2 + ahc4
    ahc6 = max(ahb5, ahc5)
    ahc7 = pm1 + ahc6
    ahc8 = ahb5 + ahc4
    ahc9 = max(ahc7, ahc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahd3, ahd6, ahd8, ahd9.
    ahd0 = max(o8, aj5)
    ahd1 = jf8 + ahd0
    ahd2 = max(nk7, ahd1)
    ahd3 = vg8 + ahd2
    ahd4 = vg8 + ahd0
    ahd5 = iu8 + ahd2
    ahd6 = max(ahd4, ahd5)
    ahd7 = gg1 + ahd6
    ahd8 = max(ahd3, ahd7)
    ahd9 = max(hk1, yd5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahe5, ahe8, ahe9.
    ahe0 = vg8 + abi4
    ahe1 = ahd9 + ahe0
    ahe2 = vh3 + abi4
    ahe3 = max(vg8, ahe2)
    ahe4 = j1 + ahe3
    ahe5 = max(ahe1, ahe4)
    ahe6 = aao6 + ahe5
    ahe7 = j1 + ahe0
    ahe8 = max(ahe6, ahe7)
    ahe9 = ru7 + wo2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahf5, ahf7, ahf9.
    ahf0 = ru4 + wo2
    ahf1 = max(mv5, vk6)
    ahf2 = wo1 + ahf1
    ahf3 = max(j1, ahf2)
    ahf4 = ru7 + ahf3
    ahf5 = max(ahf0, ahf4)
    ahf6 = dk4 + ahf5
    ahf7 = max(ahe9, ahf6)
    ahf8 = ml2 + xx1
    ahf9 = max(j1, ahf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahg0, ahg4, ahg5, ahg6, ahg7, ahg8, ahg9.
    ahg0 = max(do9, eh6)
    ahg1 = bg5 + ahg0
    ahg2 = max(jf8, qr9)
    ahg3 = ahg0 + ahg2
    ahg4 = max(j1, ahg3)
    ahg5 = max(ahg1, ahg4)
    ahg6 = ahf9 + ahg5
    ahg7 = ahf7 + ahg6
    ahg8 = ahe8 + ahg7
    ahg9 = ahd8 + ahg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahh0, ahh2, ahh3, ahh5, ahh6, ahh7, ahh9.
    ahh0 = e7 + aam8
    ahh1 = max(dv0, oa4)
    ahh2 = ahh0 + ahh1
    ahh3 = ahg9 + ahh2
    ahh4 = abh8 + ahh3
    ahh5 = ahc9 + ahh4
    ahh6 = yg2 + ahh5
    ahh7 = ahc6 + ahh4
    ahh8 = max(e7, aam8)
    ahh9 = ahh1 + ahh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahi1, ahi2, ahi3, ahi6, ahi9.
    ahi0 = max(ahh0, ahh9)
    ahi1 = ahg9 + ahi0
    ahi2 = ahd6 + ahg8
    ahi3 = ahe5 + ahg7
    ahi4 = ahf9 + ahg0
    ahi5 = xx1 + ahg5
    ahi6 = max(ahi4, ahi5)
    ahi7 = ahf7 + ahi6
    ahi8 = ahf5 + ahg6
    ahi9 = max(ahi7, ahi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahj9.
    ahj0 = ahe8 + ahi9
    ahj1 = max(ahi3, ahj0)
    ahj2 = ahd8 + ahj1
    ahj3 = max(ahi2, ahj2)
    ahj4 = ahh2 + ahj3
    ahj5 = max(ahi1, ahj4)
    ahj6 = abh8 + ahj5
    ahj7 = max(ahh3, ahj6)
    ahj8 = ahc9 + ahj7
    ahj9 = max(ahh7, ahj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahk1, ahk4, ahk5, ahk6, ahk8, ahk9.
    ahk0 = yg5 + ahj9
    ahk1 = max(ahh6, ahk0)
    ahk2 = i5 + ahk1
    ahk3 = yg5 + ahh5
    ahk4 = max(ahk2, ahk3)
    ahk5 = max(f9, fq3)
    ahk6 = j1 + qo8
    ahk7 = qo8 + um1
    ahk8 = max(j1, ahk7)
    ahk9 = hm1 + ahk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahl0, ahl1, ahl3, ahl4, ahl6, ahl7, ahl8, ahl9.
    ahl0 = max(ahk6, ahk9)
    ahl1 = ahk5 + ahl0
    ahl2 = ahk5 + ahk8
    ahl3 = max(ahl0, ahl2)
    ahl4 = max(fl2, adf5)
    ahl5 = ahl3 + ahl4
    ahl6 = max(ahl1, ahl5)
    ahl7 = max(bj3, bl9)
    ahl8 = max(j3, ahl7)
    ahl9 = max(o0, cb3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahm0, ahm2, ahm4, ahm5, ahm8, ahm9.
    ahm0 = max(k8, bj3)
    ahm1 = max(ahl9, ahm0)
    ahm2 = max(cu4, ob4)
    ahm3 = ahm1 + ahm2
    ahm4 = max(j1, ahm3)
    ahm5 = dj5 + ahm4
    ahm6 = max(z8, ad5)
    ahm7 = adz8 + ahm6
    ahm8 = max(if8, ahm7)
    ahm9 = ahm5 + ahm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahn0, ahn1, ahn8, ahn9.
    ahn0 = ahl8 + ahm9
    ahn1 = ahl6 + ahn0
    ahn2 = adz8 + ahm5
    ahn3 = dj5 + ahm2
    ahn4 = max(ahm4, ahn3)
    ahn5 = ahm8 + ahn4
    ahn6 = max(ahn2, ahn5)
    ahn7 = ahl8 + ahn6
    ahn8 = max(ahm9, ahn7)
    ahn9 = ahl1 + ahl4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aho3, aho6, aho7, aho9.
    aho0 = fj2 + ahl6
    aho1 = max(ahn9, aho0)
    aho2 = ahn8 + aho1
    aho3 = max(ahn1, aho2)
    aho4 = hm1 + aho3
    aho5 = ahn0 + aho1
    aho6 = max(aho4, aho5)
    aho7 = j3 + aat2
    aho8 = j3 + aar8
    aho9 = max(aat2, aho8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahp2, ahp5, ahp7, ahp8, ahp9.
    ahp0 = bk0 + aho9
    ahp1 = max(aho7, ahp0)
    ahp2 = uw5 + ahp1
    ahp3 = uw2 + ahp1
    ahp4 = uw5 + aho9
    ahp5 = max(ahp3, ahp4)
    ahp6 = bq8 + ahp5
    ahp7 = max(ahp2, ahp6)
    ahp8 = aho6 + ahp7
    ahp9 = aho6 + ahp5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahq1, ahq3, ahq6, ahq7, ahq8, ahq9.
    ahq0 = aho3 + ahp7
    ahq1 = max(ahp9, ahq0)
    ahq2 = bl9 + ahq1
    ahq3 = max(ahp8, ahq2)
    ahq4 = gg1 + uy8
    ahq5 = max(uy5, ahq4)
    ahq6 = ahg4 + ahq5
    ahq7 = yt6 + ahq6
    ahq8 = ahq3 + ahq7
    ahq9 = ahg0 + ahq5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahr7, ahr9.
    ahr0 = uy8 + ahg4
    ahr1 = max(ahq9, ahr0)
    ahr2 = yt6 + ahr1
    ahr3 = max(ahq6, ahr2)
    ahr4 = ahq3 + ahr3
    ahr5 = ahq1 + ahq7
    ahr6 = max(ahr4, ahr5)
    ahr7 = max(d7, ae6)
    ahr8 = ahr6 + ahr7
    ahr9 = max(ahq8, ahr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aht6, aht8, aht9.
    aht0 = e5 + ahr9
    aht1 = ahq8 + ahr7
    aht2 = max(aht0, aht1)
    aht3 = ahk4 + aht2
    aht4 = ahk1 + aht2
    aht5 = ahk4 + ahr9
    aht6 = max(aht4, aht5)
    aht7 = cx1 + aht6
    aht8 = max(aht3, aht7)
    aht9 = aha9 + aht8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahu2, ahu4, ahu5, ahu7, ahu8, ahu9.
    ahu0 = aha2 + aha7
    ahu1 = pr9 + aha9
    ahu2 = max(ahu0, ahu1)
    ahu3 = aht6 + ahu2
    ahu4 = max(aht9, ahu3)
    ahu5 = max(oi1, ri8)
    ahu6 = aea9 + ahu5
    ahu7 = max(j1, ahu6)
    ahu8 = ng3 + ahu7
    ahu9 = max(cf7, abw2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahv3, ahv4, ahv6, ahv7, ahv8, ahv9.
    ahv0 = od0 + ahm8
    ahv1 = od0 + pd6
    ahv2 = od0 + oq7
    ahv3 = max(j1, ahv2)
    ahv4 = max(ahv1, ahv3)
    ahv5 = adz8 + ahv4
    ahv6 = max(ahv0, ahv5)
    ahv7 = max(t9, hj9)
    ahv8 = acc0 + ahv7
    ahv9 = nf9 + ahv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahw2, ahw4, ahw5, ahw8, ahw9.
    ahw0 = max(acc0, ahv7)
    ahw1 = nf9 + ahw0
    ahw2 = max(ahv8, ahw1)
    ahw3 = o1 + ahw2
    ahw4 = max(ahv9, ahw3)
    ahw5 = j1 + agl6
    ahw6 = j1 + agm3
    ahw7 = pv3 + agl6
    ahw8 = max(ahw6, ahw7)
    ahw9 = ml5 + ahw8

    # Sums of side lengths: s3+s4+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahx0, ahx1, ahx2, ahx3, ahx4, ahx5, ahx6, ahx7, ahx8, ahx9.
    ahx0 = max(ahw5, ahw9)
    ahx1 = s8 + bj9
    ahx2 = max(kd4, ahx1)
    ahx3 = max(n5, ahx2)
    ahx4 = max(am2, fc2)
    ahx5 = max(bl7, fb7)
    ahx6 = max(e5, ahx5)
    ahx7 = ahx4 + ahx6
    ahx8 = ahx3 + ahx7
    ahx9 = max(aa1, bk0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahy3, ahy4, ahy7, ahy8, ahy9.
    ahy0 = max(k8, ahx9)
    ahy1 = max(r9, ahy0)
    ahy2 = ahx3 + ahy1
    ahy3 = max(o4, ahy2)
    ahy4 = max(ahx4, ahx6)
    ahy5 = ahy3 + ahy4
    ahy6 = max(ahx8, ahy5)
    ahy7 = max(r9, et5)
    ahy8 = ahy6 + ahy7
    ahy9 = ahx7 + ahy3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ahz5, ahz6, ahz7, ahz8, ahz9.
    ahz0 = max(ahy8, ahy9)
    ahz1 = bl9 + ahz0
    ahz2 = ahy7 + ahy9
    ahz3 = max(ahz1, ahz2)
    ahz4 = ahx0 + ahz3
    ahz5 = ahw4 + ahz4
    ahz6 = ahv6 + ahz5
    ahz7 = ahw2 + ahz4
    ahz8 = ahx0 + ahz0
    ahz9 = ahw8 + ahz3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aia5, aia8, aia9.
    aia0 = max(ahz8, ahz9)
    aia1 = ahw4 + aia0
    aia2 = max(ahz7, aia1)
    aia3 = ahm8 + ahv4
    aia4 = aia2 + aia3
    aia5 = max(ahz6, aia4)
    aia6 = ai5 + aia5
    aia7 = ahz5 + aia3
    aia8 = max(aia6, aia7)
    aia9 = xu9 + adf3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aib5, aib6, aib9.
    aib0 = xu9 + adf8
    aib1 = um1 + adf3
    aib2 = max(aib0, aib1)
    aib3 = t9 + aib2
    aib4 = max(aia9, aib3)
    aib5 = aia8 + aib4
    aib6 = ahu9 + aib5
    aib7 = aia8 + aib2
    aib8 = aia5 + aib4
    aib9 = max(aib7, aib8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aic1, aic3, aic5, aic7, aic8, aic9.
    aic0 = ahu9 + aib9
    aic1 = max(aib5, aic0)
    aic2 = hm1 + aic1
    aic3 = max(aib6, aic2)
    aic4 = eo4 + afi0
    aic5 = max(afh2, aic4)
    aic6 = aic3 + aic5
    aic7 = afh4 + aic6
    aic8 = ahu8 + aic7
    aic9 = aff9 + aic6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aid5, aid9.
    aid0 = afi0 + aic3
    aid1 = aic1 + aic5
    aid2 = max(aid0, aid1)
    aid3 = afh4 + aid2
    aid4 = max(aic9, aid3)
    aid5 = ahu8 + aid4
    aid6 = du8 + ahu7
    aid7 = ng3 + ahu5
    aid8 = max(aid6, aid7)
    aid9 = aic7 + aid8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aie2, aie3, aie5, aie6, aie7, aie8, aie9.
    aie0 = max(aid5, aid9)
    aie1 = cb3 + aie0
    aie2 = max(aic8, aie1)
    aie3 = max(ek5, fc1)
    aie4 = aie0 + aie3
    aie5 = max(aie2, aie4)
    aie6 = j1 + dt2
    aie7 = fq5 + aie6
    aie8 = dt5 + fq6
    aie9 = dt2 + fr5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aif2, aif4, aif6, aif7, aif8, aif9.
    aif0 = max(aie8, aie9)
    aif1 = nv6 + aif0
    aif2 = max(aie7, aif1)
    aif3 = fq3 + qr5
    aif4 = max(pe1, qr5)
    aif5 = qf0 + aif4
    aif6 = max(aif3, aif5)
    aif7 = max(z8, ef9)
    aif8 = max(bj3, aif7)
    aif9 = max(dq5, go9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aig2, aig3, aig4, aig5, aig9.
    aig0 = aif8 + aif9
    aig1 = op4 + aig0
    aig2 = aif6 + aig1
    aig3 = ty3 + aig2
    aig4 = aif2 + aig3
    aig5 = aif4 + aig1
    aig6 = max(aif8, aif9)
    aig7 = op4 + aig6
    aig8 = max(aig0, aig7)
    aig9 = aif6 + aig8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aih3, aih5, aih6, aih7, aih9.
    aih0 = max(aig5, aig9)
    aih1 = ty3 + aih0
    aih2 = max(aig2, aih1)
    aih3 = nv6 + aie7
    aih4 = aih2 + aih3
    aih5 = max(aig4, aih4)
    aih6 = max(go9, abw2)
    aih7 = yr1 + agl8
    aih8 = z8 + agl8
    aih9 = max(agl4, aih8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aii4, aii5, aii6, aii9.
    aii0 = max(aih7, aih9)
    aii1 = ef9 + aii0
    aii2 = yr1 + aih9
    aii3 = max(aii1, aii2)
    aii4 = ahv3 + aii3
    aii5 = aih6 + aii4
    aii6 = aih5 + aii5
    aii7 = od0 + aii3
    aii8 = ahv3 + aii0
    aii9 = max(aii7, aii8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aij1, aij4, aij7, aij8, aij9.
    aij0 = aih6 + aii9
    aij1 = max(aii4, aij0)
    aij2 = aig3 + aih3
    aij3 = aij1 + aij2
    aij4 = max(aii6, aij3)
    aij5 = be5 + aij4
    aij6 = aii5 + aij2
    aij7 = max(aij5, aij6)
    aij8 = r8 + agl4
    aij9 = r8 + agl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aik4, aik5, aik6, aik9.
    aik0 = t0 + agl4
    aik1 = max(aij9, aik0)
    aik2 = ql0 + aik1
    aik3 = max(aij8, aik2)
    aik4 = qq0 + aik3
    aik5 = aij7 + aik4
    aik6 = aie5 + aik5
    aik7 = qq0 + aik1
    aik8 = qo7 + aik3
    aik9 = max(aik7, aik8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ail5, ail8, ail9.
    ail0 = aij7 + aik9
    ail1 = aij4 + aik4
    ail2 = max(ail0, ail1)
    ail3 = aie2 + aie3
    ail4 = ail2 + ail3
    ail5 = max(aik6, ail4)
    ail6 = ek4 + ail5
    ail7 = aik5 + ail3
    ail8 = max(ail6, ail7)
    ail9 = max(bl7, eo4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aim0, aim2, aim3, aim4, aim5, aim8, aim9.
    aim0 = max(ml5, adm4)
    aim1 = aij1 + aim0
    aim2 = max(aii5, aim1)
    aim3 = j1 + td2
    aim4 = max(jh9, pk3)
    aim5 = max(oy0, aim4)
    aim6 = max(hk0, aim5)
    aim7 = td2 + aim6
    aim8 = max(j1, aim7)
    aim9 = cf7 + aim8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ain7, ain8, ain9.
    ain0 = max(aim3, aim9)
    ain1 = max(d7, yr2)
    ain2 = ain0 + ain1
    ain3 = bg5 + ain1
    ain4 = d7 + yr2
    ain5 = max(ain3, ain4)
    ain6 = aim8 + ain5
    ain7 = max(ain2, ain6)
    ain8 = ml5 + ain7
    ain9 = ain0 + ain5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aio0, aio4, aio6, aio8, aio9.
    aio0 = max(ain8, ain9)
    aio1 = aim2 + aio0
    aio2 = mj4 + aim2
    aio3 = aii5 + aim0
    aio4 = max(aio2, aio3)
    aio5 = ain7 + aio4
    aio6 = max(aio1, aio5)
    aio7 = ad5 + ql9
    aio8 = max(ql7, aio7)
    aio9 = j1 + px5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aip7, aip9.
    aip0 = pj6 + px5
    aip1 = max(j1, aip0)
    aip2 = mw1 + aip1
    aip3 = max(aio9, aip2)
    aip4 = aio8 + aip3
    aip5 = ql9 + aip3
    aip6 = aio8 + aip1
    aip7 = max(aip5, aip6)
    aip8 = fc2 + aip7
    aip9 = max(aip4, aip8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aiq0, aiq3, aiq6, aiq8, aiq9.
    aiq0 = mz4 + aip9
    aiq1 = max(aa1, mh9)
    aiq2 = j1 + aiq1
    aiq3 = max(ad2, yu1)
    aiq4 = max(mi3, aiq3)
    aiq5 = aiq1 + aiq4
    aiq6 = max(j1, aiq5)
    aiq7 = tk7 + aiq6
    aiq8 = max(aiq2, aiq7)
    aiq9 = max(bf8, afi5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: air0, air2, air3, air4, air7, air9.
    air0 = aiq8 + aiq9
    air1 = e7 + qm4
    air2 = air0 + air1
    air3 = aiq0 + air2
    air4 = aio6 + air3
    air5 = aiq6 + aiq9
    air6 = max(aiq8, air5)
    air7 = air1 + air6
    air8 = e7 + qm2
    air9 = max(qm4, air8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ait8, ait9.
    ait0 = air0 + air9
    ait1 = max(air7, ait0)
    ait2 = aiq0 + ait1
    ait3 = mz4 + aip7
    ait4 = mz2 + aip9
    ait5 = max(ait3, ait4)
    ait6 = air2 + ait5
    ait7 = max(ait2, ait6)
    ait8 = aio0 + aio4
    ait9 = ait7 + ait8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aiu0, aiu3, aiu5, aiu8, aiu9.
    aiu0 = max(air4, ait9)
    aiu1 = ail9 + aiu0
    aiu2 = air3 + ait8
    aiu3 = max(aiu1, aiu2)
    aiu4 = adw9 + ahx3
    aiu5 = max(ahy3, aiu4)
    aiu6 = cx1 + aiu5
    aiu7 = adw9 + ahy3
    aiu8 = max(aiu6, aiu7)
    aiu9 = max(o1, qf0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aiv0, aiv1, aiv3, aiv5, aiv7, aiv9.
    aiv0 = max(be5, aiu9)
    aiv1 = aeb8 + ahl4
    aiv2 = j1 + aiv1
    aiv3 = max(aeb8, ahl4)
    aiv4 = j1 + aiv3
    aiv5 = max(pr4, yu1)
    aiv6 = aiv1 + aiv5
    aiv7 = max(aiv4, aiv6)
    aiv8 = eo4 + aiv7
    aiv9 = max(aiv2, aiv8)

    # Sums of side lengths: s2+s3+s4+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aiw0, aiw5, aiw6, aiw7, aiw8, aiw9.
    aiw0 = adf2 + adv9
    aiw1 = adf2 + adv6
    aiw2 = adf0 + adv9
    aiw3 = max(aiw1, aiw2)
    aiw4 = ahx4 + aiw3
    aiw5 = max(aiw0, aiw4)
    aiw6 = s3 + bt5
    aiw7 = max(cg7, aiw6)
    aiw8 = ov2 + aiw7
    aiw9 = max(o1, bl9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aix1, aix6, aix7, aix8, aix9.
    aix0 = aiw7 + aiw9
    aix1 = max(gq2, aix0)
    aix2 = max(aiw8, aix1)
    aix3 = e8 + aix2
    aix4 = ov2 + aix1
    aix5 = max(aix3, aix4)
    aix6 = j1 + aix5
    aix7 = aiw5 + aix6
    aix8 = pr5 + aix5
    aix9 = bw8 + aix3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aiy0, aiy3, aiy6, aiy7, aiy8, aiy9.
    aiy0 = max(aix8, aix9)
    aiy1 = ahx4 + aiw0
    aiy2 = aiy0 + aiy1
    aiy3 = max(aix7, aiy2)
    aiy4 = t9 + aiy3
    aiy5 = aix6 + aiy1
    aiy6 = max(aiy4, aiy5)
    aiy7 = du1 + aiy6
    aiy8 = aiv9 + aiy7
    aiy9 = aiv0 + aiy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aiz7, aiz9.
    aiz0 = aiv7 + aiy7
    aiz1 = dt9 + aiy6
    aiz2 = du1 + aiy3
    aiz3 = max(aiz1, aiz2)
    aiz4 = aiv9 + aiz3
    aiz5 = max(aiz0, aiz4)
    aiz6 = aiv0 + aiz5
    aiz7 = max(aiy8, aiz6)
    aiz8 = cb3 + aiz7
    aiz9 = max(aiy9, aiz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aja0, aja1, aja5, aja6, aja8, aja9.
    aja0 = ahm4 + aiz9
    aja1 = max(v6, hb4)
    aja2 = abj2 + aja1
    aja3 = max(c8, ea4)
    aja4 = aja1 + aja3
    aja5 = max(z4, aja4)
    aja6 = max(aja2, aja5)
    aja7 = max(ai5, nd1)
    aja8 = max(fc1, aja7)
    aja9 = aja6 + aja8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajb2, ajb3, ajb7, ajb9.
    ajb0 = ql0 + aja9
    ajb1 = aja0 + ajb0
    ajb2 = aiu8 + ajb1
    ajb3 = aiu5 + ajb1
    ajb4 = ahm2 + aiz9
    ajb5 = ahm4 + aiz7
    ajb6 = max(ajb4, ajb5)
    ajb7 = ajb0 + ajb6
    ajb8 = aja1 + aja8
    ajb9 = max(aja6, ajb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajc5, ajc7, ajc8, ajc9.
    ajc0 = ql0 + ajb9
    ajc1 = max(aja9, ajc0)
    ajc2 = aja0 + ajc1
    ajc3 = max(ajb7, ajc2)
    ajc4 = aiu8 + ajc3
    ajc5 = max(ajb3, ajc4)
    ajc6 = h8 + ajc5
    ajc7 = max(ajb2, ajc6)
    ajc8 = aiu3 + ajc7
    ajc9 = ail8 + ajc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajd5, ajd7, ajd8, ajd9.
    ajd0 = aiu0 + ajc7
    ajd1 = aiu3 + ajc5
    ajd2 = max(ajd0, ajd1)
    ajd3 = ail8 + ajd2
    ajd4 = ail5 + ajc8
    ajd5 = max(ajd3, ajd4)
    ajd6 = bv2 + ajd5
    ajd7 = max(ajc9, ajd6)
    ajd8 = ahu4 + ajd7
    ajd9 = aht8 + ahu2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aje5, aje6, aje9.
    aje0 = ajd5 + ajd9
    aje1 = max(ajd8, aje0)
    aje2 = v6 + aje1
    aje3 = ajd7 + ajd9
    aje4 = max(aje2, aje3)
    aje5 = afu4 + aje4
    aje6 = acy9 + aje5
    aje7 = afu1 + aje4
    aje8 = afu4 + aje1
    aje9 = max(aje7, aje8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajf2, ajf5, ajf7, ajf8, ajf9.
    ajf0 = abt4 + acy7
    ajf1 = aje9 + ajf0
    ajf2 = max(aje6, ajf1)
    ajf3 = fz6 + ajf2
    ajf4 = aje5 + ajf0
    ajf5 = max(ajf3, ajf4)
    ajf6 = max(gl7, mh9)
    ajf7 = max(z0, ajf6)
    ajf8 = max(r9, ak5)
    ajf9 = qn8 + afo3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajg0, ajg1, ajg2, ajg4, ajg8, ajg9.
    ajg0 = max(ql4, ajf9)
    ajg1 = max(gg1, za7)
    ajg2 = j1 + ado2
    ajg3 = j1 + zc8
    ajg4 = o2 + oh6
    ajg5 = max(yu1, ajg4)
    ajg6 = max(zd9, ajg5)
    ajg7 = ado2 + ajg6
    ajg8 = max(ajg3, ajg7)
    ajg9 = ew7 + ajg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajh2, ajh3, ajh8, ajh9.
    ajh0 = max(ajg2, ajg9)
    ajh1 = zh7 + ajh0
    ajh2 = ajg1 + ajh1
    ajh3 = ajg0 + ajh2
    ajh4 = zh5 + ajh0
    ajh5 = zh7 + ajg8
    ajh6 = max(ajh4, ajh5)
    ajh7 = ajg1 + ajh6
    ajh8 = max(ajh1, ajh7)
    ajh9 = ql4 + afo3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aji1, aji4, aji5, aji7, aji8, aji9.
    aji0 = ajh8 + ajh9
    aji1 = max(ajh3, aji0)
    aji2 = ajf8 + aji1
    aji3 = ajh2 + ajh9
    aji4 = max(aji2, aji3)
    aji5 = max(d0, ae3)
    aji6 = cv8 + aji5
    aji7 = max(ic2, aji6)
    aji8 = cm5 + aji7
    aji9 = max(bt6, cv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajj1, ajj3, ajj5, ajj6, ajj7, ajj8, ajj9.
    ajj0 = cm5 + aji5
    ajj1 = max(aji7, ajj0)
    ajj2 = aji9 + ajj1
    ajj3 = max(aji8, ajj2)
    ajj4 = max(gl7, ml8)
    ajj5 = max(z0, fl1)
    ajj6 = max(o1, abn4)
    ajj7 = max(ajj5, ajj6)
    ajj8 = max(ajj4, ajj7)
    ajj9 = ajj1 + ajj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajk0, ajk3, ajk4, ajk6, ajk8, ajk9.
    ajk0 = max(ajj3, ajj9)
    ajk1 = eo4 + ajk0
    ajk2 = ajj3 + ajj8
    ajk3 = max(ajk1, ajk2)
    ajk4 = max(t9, ac5)
    ajk5 = aw8 + ajk4
    ajk6 = qu6 + ajk5
    ajk7 = max(qk3, zm2)
    ajk8 = max(bv5, ajk5)
    ajk9 = ajk7 + ajk8

    # Sums of side lengths: s1+s2+s3+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajl0, ajl1, ajl2, ajl3, ajl4, ajl5, ajl6, ajl7, ajl9.
    ajl0 = max(ajk6, ajk9)
    ajl1 = max(q9, aah6)
    ajl2 = max(c9, ov4)
    ajl3 = ajl1 + ajl2
    ajl4 = ta3 + ajl3
    ajl5 = max(fr2, gf0)
    ajl6 = s5 + rr7
    ajl7 = max(ajl5, ajl6)
    ajl8 = er9 + ajl7
    ajl9 = max(ad3, ajl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajm0, ajm1, ajm7, ajm8, ajm9.
    ajm0 = ajl4 + ajl9
    ajm1 = ajl0 + ajm0
    ajm2 = ajl4 + ajl7
    ajm3 = max(ajl1, ajl2)
    ajm4 = ta3 + ajm3
    ajm5 = max(ajl3, ajm4)
    ajm6 = ajl9 + ajm5
    ajm7 = max(ajm2, ajm6)
    ajm8 = j1 + ajk8
    ajm9 = qk4 + ajl0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajn2, ajn5, ajn6, ajn7, ajn8, ajn9.
    ajn0 = max(ajm8, ajm9)
    ajn1 = ajm7 + ajn0
    ajn2 = max(ajm1, ajn1)
    ajn3 = if6 + ajn2
    ajn4 = ajm0 + ajn0
    ajn5 = max(ajn3, ajn4)
    ajn6 = ajk3 + ajn5
    ajn7 = aji4 + ajn6
    ajn8 = max(r2, er9)
    ajn9 = ajn8 + ajn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajo0, ajo1, ajo3, ajo4, ajo5, ajo6, ajo7, ajo8, ajo9.
    ajo0 = max(bq3, ajn9)
    ajo1 = max(ac5, ahy7)
    ajo2 = hn5 + ajo1
    ajo3 = max(hn7, ajo2)
    ajo4 = max(dw0, et5)
    ajo5 = max(iu7, og6)
    ajo6 = g4 + ajo5
    ajo7 = max(r6, da1)
    ajo8 = ajo6 + ajo7
    ajo9 = ajo4 + ajo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajp1, ajp3, ajp6, ajp8, ajp9.
    ajp0 = ajo3 + ajo9
    ajp1 = max(dw7, og6)
    ajp2 = ajo7 + ajp1
    ajp3 = max(ajo6, ajp2)
    ajp4 = ajo4 + ajp3
    ajp5 = max(ajo8, ajp4)
    ajp6 = hn7 + ajo1
    ajp7 = ajp5 + ajp6
    ajp8 = max(ajp0, ajp7)
    ajp9 = bp7 + ajp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajq2, ajq7, ajq9.
    ajq0 = ajo9 + ajp6
    ajq1 = max(ajp9, ajq0)
    ajq2 = ajo0 + ajq1
    ajq3 = ajn8 + ajq1
    ajq4 = ajo0 + ajp8
    ajq5 = max(ajq3, ajq4)
    ajq6 = ar8 + ajq5
    ajq7 = max(ajq2, ajq6)
    ajq8 = z0 + pj2
    ajq9 = max(j1, ajq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajr2, ajr4, ajr5, ajr6, ajr7, ajr8, ajr9.
    ajr0 = e7 + ajq9
    ajr1 = max(r9, iv8)
    ajr2 = max(pk0, ajq9)
    ajr3 = ajr1 + ajr2
    ajr4 = max(ajr0, ajr3)
    ajr5 = max(be8, qc4)
    ajr6 = j1 + ajr5
    ajr7 = max(hv5, iv8)
    ajr8 = ajr6 + ajr7
    ajr9 = max(fu6, kl2)

    # Sums of side lengths: s3+s4+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajt4, ajt6, ajt7, ajt8, ajt9.
    ajt0 = max(abc0, ajr9)
    ajt1 = ajr5 + ajt0
    ajt2 = max(j1, ajt1)
    ajt3 = ajr7 + ajt2
    ajt4 = max(ajr6, ajt3)
    ajt5 = abg4 + ajt4
    ajt6 = max(ajr8, ajt5)
    ajt7 = s5 + dd7
    ajt8 = max(h8, bw2)
    ajt9 = max(ajt7, ajt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aju3, aju9.
    aju0 = wk1 + ajt9
    aju1 = max(fc7, aju0)
    aju2 = rp0 + aju1
    aju3 = ajt6 + aju2
    aju4 = ajt4 + aju2
    aju5 = rp0 + ajt9
    aju6 = rp5 + aju1
    aju7 = max(aju5, aju6)
    aju8 = ajt6 + aju7
    aju9 = max(aju4, aju8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajv2, ajv3, ajv6, ajv9.
    ajv0 = ac2 + aju9
    ajv1 = max(aju3, ajv0)
    ajv2 = ajr4 + ajv1
    ajv3 = ajq7 + ajv2
    ajv4 = ajr4 + aju9
    ajv5 = ajr2 + ajv1
    ajv6 = max(ajv4, ajv5)
    ajv7 = j7 + ajq7
    ajv8 = ar8 + ajq2
    ajv9 = max(ajv7, ajv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajw1, ajw4, ajw5, ajw6, ajw7, ajw9.
    ajw0 = ajv6 + ajv9
    ajw1 = max(ajv3, ajw0)
    ajw2 = bl9 + ajw1
    ajw3 = ajv2 + ajv9
    ajw4 = max(ajw2, ajw3)
    ajw5 = max(mf5, pi7)
    ajw6 = j1 + ajw5
    ajw7 = max(bf7, fc5)
    ajw8 = max(bl2, oc5)
    ajw9 = max(ajw7, ajw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajx4, ajx6, ajx7, ajx9.
    ajx0 = ajw6 + ajw9
    ajx1 = rx1 + ajw5
    ajx2 = max(j1, ajx1)
    ajx3 = ajw9 + ajx2
    ajx4 = max(ajw6, ajx3)
    ajx5 = cv2 + ajx4
    ajx6 = max(ajx0, ajx5)
    ajx7 = m2 + ajo8
    ajx8 = m2 + ajp3
    ajx9 = max(ajo8, ajx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajy7, ajy8, ajy9.
    ajy0 = g5 + ajx9
    ajy1 = max(ajx7, ajy0)
    ajy2 = m1 + ajy1
    ajy3 = g5 + ajx7
    ajy4 = max(ajy2, ajy3)
    ajy5 = max(d7, cb3)
    ajy6 = ajy1 + ajy5
    ajy7 = max(ajy4, ajy6)
    ajy8 = j7 + ajy7
    ajy9 = ajy4 + ajy5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ajz4, ajz6, ajz7, ajz8, ajz9.
    ajz0 = max(ajy8, ajy9)
    ajz1 = ajx6 + ajz0
    ajz2 = ajx6 + ajy7
    ajz3 = ajx4 + ajz0
    ajz4 = max(ajz2, ajz3)
    ajz5 = cx1 + ajz4
    ajz6 = max(ajz1, ajz5)
    ajz7 = ajw4 + ajz6
    ajz8 = ajn7 + ajz7
    ajz9 = ajf7 + ajz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aka6, aka9.
    aka0 = ajk0 + ajn5
    aka1 = ajk3 + ajn2
    aka2 = max(aka0, aka1)
    aka3 = aji4 + aka2
    aka4 = aji1 + ajn6
    aka5 = max(aka3, aka4)
    aka6 = ajz7 + aka5
    aka7 = ajw1 + ajz6
    aka8 = ajw4 + ajz4
    aka9 = max(aka7, aka8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akb3, akb5, akb6, akb8, akb9.
    akb0 = ajn7 + aka9
    akb1 = max(aka6, akb0)
    akb2 = ajf7 + akb1
    akb3 = max(ajz8, akb2)
    akb4 = b4 + akb3
    akb5 = max(ajz9, akb4)
    akb6 = j9 + lb3
    akb7 = j9 + ld4
    akb8 = max(lb3, akb7)
    akb9 = max(fj2, hp0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akc2, akc5, akc8, akc9.
    akc0 = akb8 + akb9
    akc1 = max(akb6, akc0)
    akc2 = aeq9 + akc1
    akc3 = wj0 + akc2
    akc4 = aeq9 + akb8
    akc5 = max(akc1, akc4)
    akc6 = wj2 + akc5
    akc7 = max(akc3, akc6)
    akc8 = ud3 + akc7
    akc9 = wj2 + akc2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akd0, akd1, akd3, akd4, akd9.
    akd0 = max(akc8, akc9)
    akd1 = max(gf4, gu8)
    akd2 = au7 + akd1
    akd3 = fc1 + akd2
    akd4 = et1 + akd3
    akd5 = au5 + akd1
    akd6 = max(au7, akd5)
    akd7 = fc1 + akd6
    akd8 = max(akd2, akd7)
    akd9 = et1 + akd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ake2, ake6, ake8, ake9.
    ake0 = max(akd3, akd9)
    ake1 = r7 + ake0
    ake2 = max(akd4, ake1)
    ake3 = akd0 + ake2
    ake4 = cd5 + akd0
    ake5 = ud3 + akc9
    ake6 = max(ake4, ake5)
    ake7 = ake0 + ake6
    ake8 = max(ake3, ake7)
    ake9 = max(cv8, acq8)

    # Sums of side lengths: s0+s1+s2+s3+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akf5, akf7, akf8, akf9.
    akf0 = aa1 + jn2
    akf1 = xw4 + akf0
    akf2 = aa1 + jn7
    akf3 = max(jn2, akf2)
    akf4 = xw4 + akf3
    akf5 = max(akf0, akf4)
    akf6 = hk4 + akf5
    akf7 = max(akf1, akf6)
    akf8 = ac5 + fc9
    akf9 = max(ko3, akf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akg4, akg7, akg8, akg9.
    akg0 = mz6 + akf9
    akg1 = max(j1, akg0)
    akg2 = lc6 + akg1
    akg3 = lc8 + akf9
    akg4 = max(akg2, akg3)
    akg5 = a8 + akg4
    akg6 = lc8 + akg1
    akg7 = max(akg5, akg6)
    akg8 = akf7 + akg7
    akg9 = cv4 + ec8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akh1, akh3, akh4, akh5, akh6, akh7, akh8, akh9.
    akh0 = cv4 + ec6
    akh1 = max(ec8, akh0)
    akh2 = l1 + akh1
    akh3 = max(akg9, akh2)
    akh4 = aji7 + akh3
    akh5 = akg8 + akh4
    akh6 = au1 + akh5
    akh7 = ake9 + akh6
    akh8 = ake8 + akh7
    akh9 = akf5 + akg7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aki9.
    aki0 = akf7 + akg4
    aki1 = max(akh9, aki0)
    aki2 = akh4 + aki1
    aki3 = aji7 + akh1
    aki4 = aji5 + akh3
    aki5 = max(aki3, aki4)
    aki6 = akg8 + aki5
    aki7 = max(aki2, aki6)
    aki8 = au1 + aki7
    aki9 = max(akh5, aki8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akj4, akj6, akj7, akj9.
    akj0 = ake9 + aki9
    akj1 = max(akh6, akj0)
    akj2 = au2 + ake8
    akj3 = ake2 + ake6
    akj4 = max(akj2, akj3)
    akj5 = akj1 + akj4
    akj6 = max(akh8, akj5)
    akj7 = ad3 + kf5
    akj8 = ef6 + kf5
    akj9 = max(kg0, akj8)

    # Sums of side lengths: s3+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akk2, akk3, akk6, akk7, akk9.
    akk0 = kl3 + akj9
    akk1 = max(akj7, akk0)
    akk2 = d5 + m5
    akk3 = max(r6, akk2)
    akk4 = kl3 + akk3
    akk5 = max(lb9, akk4)
    akk6 = akk1 + akk5
    akk7 = le1 + akk6
    akk8 = lc0 + le0
    akk9 = akk1 + akk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akl0, akl3, akl4, akl5, akl8, akl9.
    akl0 = max(akk7, akk9)
    akl1 = a8 + akl0
    akl2 = lc2 + akk6
    akl3 = max(akl1, akl2)
    akl4 = max(r7, dq3)
    akl5 = max(a8, cv8)
    akl6 = max(au3, akl5)
    akl7 = kl3 + akl6
    akl8 = max(lb9, akl7)
    akl9 = akd1 + akl8

    # Sums of side lengths: s1+s3+s4+s5, s1+s3+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akm0, akm2, akm3, akm4, akm5, akm7, akm8, akm9.
    akm0 = akl4 + akl9
    akm1 = lz5 + wi8
    akm2 = max(wi4, akm1)
    akm3 = s5 + b0
    akm4 = s9 + akm3
    akm5 = max(hl5, akm4)
    akm6 = lf1 + akm5
    akm7 = max(fc7, akm6)
    akm8 = j1 + akm7
    akm9 = ld0 + akm8

    # Sums of side lengths: s0+s1+s2+s4+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akn2, akn7, akn9.
    akn0 = max(ae3, ee3)
    akn1 = j1 + akm5
    akn2 = a0 + cf7
    akn3 = max(aj7, akn2)
    akn4 = akm7 + akn3
    akn5 = max(akn1, akn4)
    akn6 = ld0 + akn5
    akn7 = max(akm8, akn6)
    akn8 = akn0 + akn7
    akn9 = max(akm9, akn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ako0, ako3, ako4, ako5, ako6, ako8, ako9.
    ako0 = max(hj3, jx2)
    ako1 = gg1 + ako0
    ako2 = hj3 + jx2
    ako3 = max(ako1, ako2)
    ako4 = afe5 + ako3
    ako5 = akn9 + ako4
    ako6 = akm2 + ako5
    ako7 = akm0 + ako6
    ako8 = akl3 + ako7
    ako9 = akl0 + ako7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akp4, akp5, akp9.
    akp0 = kl3 + akd1
    akp1 = max(akl8, akp0)
    akp2 = akl4 + akp1
    akp3 = max(akl9, akp2)
    akp4 = ako6 + akp3
    akp5 = wi8 + ako5
    akp6 = afe5 + ako0
    akp7 = afe2 + ako3
    akp8 = max(akp6, akp7)
    akp9 = akn9 + akp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akq7, akq9.
    akq0 = akn7 + ako4
    akq1 = max(akp9, akq0)
    akq2 = akm2 + akq1
    akq3 = max(akp5, akq2)
    akq4 = akm0 + akq3
    akq5 = max(akp4, akq4)
    akq6 = akl3 + akq5
    akq7 = max(ako9, akq6)
    akq8 = cx1 + akq7
    akq9 = max(ako8, akq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akr4, akr6, akr9.
    akr0 = max(bj6, eh1)
    akr1 = max(pn9, akl5)
    akr2 = akr0 + akr1
    akr3 = max(akr0, akr1)
    akr4 = max(l1, ef7)
    akr5 = akr3 + akr4
    akr6 = max(akr2, akr5)
    akr7 = bt6 + akr6
    akr8 = akr2 + akr4
    akr9 = max(akr7, akr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akt0, akt7, akt9.
    akt0 = akq9 + akr9
    akt1 = akj6 + akt0
    akt2 = akq9 + akr6
    akt3 = akq7 + akr9
    akt4 = max(akt2, akt3)
    akt5 = akh7 + akj4
    akt6 = ee3 + akj6
    akt7 = max(akt5, akt6)
    akt8 = akt4 + akt7
    akt9 = max(akt1, akt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aku2, aku3, aku5, aku7, aku9.
    aku0 = dg4 + akt9
    aku1 = akt0 + akt7
    aku2 = max(aku0, aku1)
    aku3 = akb5 + aku2
    aku4 = max(j3, ajo7)
    aku5 = bx4 + aku4
    aku6 = j3 + ajo7
    aku7 = max(aku5, aku6)
    aku8 = fb7 + kx8
    aku9 = max(ky0, aku8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akv1, akv7, akv9.
    akv0 = aku7 + aku9
    akv1 = h0 + akv0
    akv2 = kx9 + aku7
    akv3 = aku5 + aku9
    akv4 = max(akv2, akv3)
    akv5 = s10 + akv4
    akv6 = max(akv0, akv5)
    akv7 = max(q9, bk0)
    akv8 = akv6 + akv7
    akv9 = max(akv1, akv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akw2, akw3, akw6, akw7, akw9.
    akw0 = j7 + akv9
    akw1 = akv1 + akv7
    akw2 = max(akw0, akw1)
    akw3 = max(c8, gq9)
    akw4 = max(p4, akw3)
    akw5 = mz0 + akw4
    akw6 = max(my6, akw5)
    akw7 = max(y5, ml3)
    akw8 = mz0 + akw7
    akw9 = max(akw6, akw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akx1, akx5, akx7, akx9.
    akx0 = bd2 + akw9
    akx1 = akw6 + akw7
    akx2 = max(akx0, akx1)
    akx3 = akw2 + akx2
    akx4 = bd2 + akx1
    akx5 = max(q9, gq9)
    akx6 = akx2 + akx5
    akx7 = max(akx4, akx6)
    akx8 = akv9 + akx7
    akx9 = max(akx3, akx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aky1, aky3, aky4, aky6, aky8, aky9.
    aky0 = max(ae3, bu8)
    aky1 = max(d7, cd5)
    aky2 = hk0 + aky1
    aky3 = aky0 + aky2
    aky4 = o0 + aky3
    aky5 = kg5 + aky0
    aky6 = max(aky2, aky5)
    aky7 = o0 + aky6
    aky8 = max(aky3, aky7)
    aky9 = bx4 + aky8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: akz0, akz2, akz3, akz4, akz6, akz9.
    akz0 = max(aky4, aky9)
    akz1 = max(r6, cx1)
    akz2 = max(aj5, au3)
    akz3 = max(akz1, akz2)
    akz4 = akz0 + akz3
    akz5 = max(dq7, eg0)
    akz6 = aj5 + akz5
    akz7 = max(da1, ef6)
    akz8 = akz5 + akz7
    akz9 = max(cv1, akz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ala0, ala1, ala2, ala4, ala5, ala6, ala9.
    ala0 = max(akz6, akz9)
    ala1 = max(ac9, bx4)
    ala2 = max(ef6, ala1)
    ala3 = fl2 + ala2
    ala4 = ef6 + ala1
    ala5 = max(ala3, ala4)
    ala6 = ala0 + ala5
    ala7 = cd5 + ala0
    ala8 = aj5 + akz9
    ala9 = max(ala7, ala8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alb7, alb8, alb9.
    alb0 = ala2 + ala9
    alb1 = max(ala6, alb0)
    alb2 = akz4 + alb1
    alb3 = ala5 + ala9
    alb4 = aky8 + akz3
    alb5 = max(akz0, alb4)
    alb6 = alb3 + alb5
    alb7 = max(alb2, alb6)
    alb8 = e7 + alb7
    alb9 = akz4 + alb3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alc3, alc5, alc9.
    alc0 = max(alb8, alb9)
    alc1 = akw2 + alc0
    alc2 = max(bm5, fb7)
    alc3 = alc1 + alc2
    alc4 = max(bu8, dq7)
    alc5 = alc3 + alc4
    alc6 = alb7 + alc2
    alc7 = max(alc0, alc6)
    alc8 = alc4 + alc7
    alc9 = akw2 + alc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ald1, ald3, ald6, ald7, ald8, ald9.
    ald0 = max(alc3, alc9)
    ald1 = max(bv9, fl2)
    ald2 = ald0 + ald1
    ald3 = max(alc5, ald2)
    ald4 = bl9 + ald3
    ald5 = alc5 + ald1
    ald6 = max(ald4, ald5)
    ald7 = ln5 + ala9
    ald8 = eg6 + ald7
    ald9 = ln3 + ala9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ale6, ale7, ale9.
    ale0 = ln5 + ala0
    ale1 = max(ald9, ale0)
    ale2 = eg9 + ale1
    ale3 = max(ald8, ale2)
    ale4 = e7 + ale3
    ale5 = eg9 + ald7
    ale6 = max(ale4, ale5)
    ale7 = max(q3, dq3)
    ale8 = ale3 + ale7
    ale9 = max(ale6, ale8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alf2, alf3, alf5, alf8, alf9.
    alf0 = cx1 + ale9
    alf1 = ale6 + ale7
    alf2 = max(alf0, alf1)
    alf3 = max(ac5, bt6)
    alf4 = df6 + alf3
    alf5 = max(dg3, alf4)
    alf6 = eb4 + ln8
    alf7 = bc3 + eb4
    alf8 = max(ea5, alf7)
    alf9 = max(alf6, alf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alg2, alg7, alg8, alg9.
    alg0 = akz3 + alf9
    alg1 = ln8 + alf8
    alg2 = max(alg0, alg1)
    alg3 = e7 + alg2
    alg4 = akz3 + alg1
    alg5 = max(alg3, alg4)
    alg6 = alf5 + alg5
    alg7 = alf2 + alg6
    alg8 = ale9 + alg6
    alg9 = df6 + alg5

    # Sums of side lengths: s0+s2+s3+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alh3, alh5, alh6, alh7, alh8, alh9.
    alh0 = alf5 + alg2
    alh1 = max(alg9, alh0)
    alh2 = alf2 + alh1
    alh3 = max(alg8, alh2)
    alh4 = l1 + alh3
    alh5 = max(alg7, alh4)
    alh6 = max(dd5, wc0)
    alh7 = c2 + bv2
    alh8 = max(dw7, alh7)
    alh9 = dq7 + alh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ali0, ali3, ali5, ali7, ali8, ali9.
    ali0 = max(kp8, alh9)
    ali1 = max(o4, pv0)
    ali2 = j1 + ali1
    ali3 = max(ad2, uz2)
    ali4 = ali1 + ali3
    ali5 = max(pv1, ali4)
    ali6 = dr0 + ali5
    ali7 = max(ali2, ali6)
    ali8 = ali0 + ali7
    ali9 = alh6 + ali8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alj2, alj8, alj9.
    alj0 = alh8 + ali7
    alj1 = ali0 + ali5
    alj2 = max(alj0, alj1)
    alj3 = e7 + alh6
    alj4 = max(j1, alj3)
    alj5 = alj2 + alj4
    alj6 = max(ali9, alj5)
    alj7 = zn4 + alj6
    alj8 = ali8 + alj4
    alj9 = max(alj7, alj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alk2, alk3, alk4, alk5, alk6, alk7, alk8, alk9.
    alk0 = ak5 + alj9
    alk1 = zn4 + alj8
    alk2 = max(alk0, alk1)
    alk3 = max(db1, yq6)
    alk4 = max(e7, gq9)
    alk5 = alk3 + alk4
    alk6 = alk2 + alk5
    alk7 = alh5 + alk6
    alk8 = ald6 + alk7
    alk9 = akx9 + alk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: all9.
    all0 = ald3 + alk7
    all1 = alj9 + alk5
    all2 = max(alk3, alk4)
    all3 = alk2 + all2
    all4 = max(all1, all3)
    all5 = alh5 + all4
    all6 = alh3 + alk6
    all7 = max(all5, all6)
    all8 = ald6 + all7
    all9 = max(all0, all8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alm2, alm5, alm6, alm7, alm8, alm9.
    alm0 = akw2 + akx7
    alm1 = all9 + alm0
    alm2 = max(alk9, alm1)
    alm3 = r9 + alm2
    alm4 = alk8 + alm0
    alm5 = max(alm3, alm4)
    alm6 = max(cb3, ec3)
    alm7 = cr1 + acm8
    alm8 = cq1 + acm8
    alm9 = cr1 + de9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aln4, aln6, aln7, aln8, aln9.
    aln0 = max(alm8, alm9)
    aln1 = ec4 + aln0
    aln2 = max(alm7, aln1)
    aln3 = alm6 + aln2
    aln4 = ec4 + alm7
    aln5 = max(aln3, aln4)
    aln6 = max(w2, cg3)
    aln7 = max(j9, aln6)
    aln8 = aln5 + aln7
    aln9 = alf3 + aln5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alo4, alo5, alo6, alo9.
    alo0 = alm6 + aln4
    alo1 = max(aln9, alo0)
    alo2 = max(aln8, alo1)
    alo3 = cm5 + alo2
    alo4 = aln7 + alo1
    alo5 = max(alo3, alo4)
    alo6 = max(bc7, ly0)
    alo7 = dk8 + kj5
    alo8 = dk6 + kj8
    alo9 = max(alo7, alo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alp3, alp5, alp6, alp7, alp8, alp9.
    alp0 = ef6 + alo9
    alp1 = dk8 + kj8
    alp2 = max(alp0, alp1)
    alp3 = max(ae3, gl7)
    alp4 = aj5 + alp3
    alp5 = max(dj3, alp4)
    alp6 = alp2 + alp5
    alp7 = alo6 + alp6
    alp8 = alp2 + alp3
    alp9 = alo9 + alp5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alq2, alq4, alq5, alq6, alq7, alq9.
    alq0 = max(alp8, alp9)
    alq1 = alo6 + alq0
    alq2 = max(alp6, alq1)
    alq3 = cx1 + alq2
    alq4 = max(alp7, alq3)
    alq5 = max(aj5, ajn8)
    alq6 = alq4 + alq5
    alq7 = max(ab9, ar2)
    alq8 = eb2 + alq7
    alq9 = max(ea3, alq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alr2, alr5, alr7, alr8, alr9.
    alr0 = bp7 + alq9
    alr1 = ea3 + alq7
    alr2 = max(alr0, alr1)
    alr3 = dz9 + ed1
    alr4 = dz7 + ed1
    alr5 = max(dz9, alr4)
    alr6 = bc7 + alr5
    alr7 = max(alr3, alr6)
    alr8 = max(ab9, aj5)
    alr9 = alr7 + alr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alt1, alt4, alt9.
    alt0 = alr2 + alr9
    alt1 = alq6 + alt0
    alt2 = alq2 + alq5
    alt3 = max(alq4, alt2)
    alt4 = alt0 + alt3
    alt5 = alr5 + alr8
    alt6 = max(alr7, alt5)
    alt7 = alr2 + alt6
    alt8 = alq9 + alr9
    alt9 = max(alt7, alt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alu3, alu5, alu7, alu8, alu9.
    alu0 = alq6 + alt9
    alu1 = max(alt4, alu0)
    alu2 = e7 + alu1
    alu3 = max(alt1, alu2)
    alu4 = alo5 + alu3
    alu5 = cm5 + alo4
    alu6 = alu1 + alu5
    alu7 = max(alu4, alu6)
    alu8 = kh3 + alp5
    alu9 = kh3 + la9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alv2, alv5, alv8, alv9.
    alv0 = max(kg9, alu9)
    alv1 = alp3 + alv0
    alv2 = max(alu8, alv1)
    alv3 = e7 + alv2
    alv4 = alp5 + alv0
    alv5 = max(alv3, alv4)
    alv6 = r6 + aln6
    alv7 = max(r6, aln6)
    alv8 = f9 + alv7
    alv9 = max(alv6, alv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alw0, alw2, alw3, alw4, alw5, alw7, alw8, alw9.
    alw0 = abn4 + alv9
    alw1 = ahl1 + alw0
    alw2 = jv3 + alw1
    alw3 = ed1 + alw2
    alw4 = kh9 + alw3
    alw5 = ju8 + alw1
    alw6 = s10 + alv8
    alw7 = max(alv9, alw6)
    alw8 = ahl1 + alw7
    alw9 = ahl3 + alw0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alx7, alx9.
    alx0 = max(alw8, alw9)
    alx1 = jv3 + alx0
    alx2 = max(alw5, alx1)
    alx3 = ed1 + alx2
    alx4 = max(alw2, alx3)
    alx5 = kh9 + alx4
    alx6 = kg3 + alw3
    alx7 = max(alx5, alx6)
    alx8 = ef6 + alx7
    alx9 = max(alw4, alx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aly5, aly8, aly9.
    aly0 = alv5 + alx9
    aly1 = alv2 + alx9
    aly2 = alv5 + alx7
    aly3 = max(aly1, aly2)
    aly4 = it2 + aly3
    aly5 = max(aly0, aly4)
    aly6 = bl9 + aly5
    aly7 = it2 + aly0
    aly8 = max(aly6, aly7)
    aly9 = o1 + ajx7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: alz6, alz7, alz8, alz9.
    alz0 = ql5 + aly9
    alz1 = o1 + ajx9
    alz2 = max(ajx7, alz1)
    alz3 = ql5 + alz2
    alz4 = max(aly9, alz3)
    alz5 = m1 + alz4
    alz6 = max(alz0, alz5)
    alz7 = max(d7, t9)
    alz8 = max(bk0, alz7)
    alz9 = alz4 + alz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ama4, ama5, ama8, ama9.
    ama0 = max(alz6, alz9)
    ama1 = j7 + ama0
    ama2 = alz6 + alz8
    ama3 = max(ama1, ama2)
    ama4 = aly8 + ama3
    ama5 = alu7 + ama4
    ama6 = aly5 + ama3
    ama7 = aly8 + ama0
    ama8 = max(ama6, ama7)
    ama9 = alu3 + alu5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amb4, amb6, amb8, amb9.
    amb0 = l1 + alu7
    amb1 = max(ama9, amb0)
    amb2 = ama8 + amb1
    amb3 = max(ama5, amb2)
    amb4 = alm5 + amb3
    amb5 = ama4 + amb1
    amb6 = max(e8, eo4)
    amb7 = amb3 + amb6
    amb8 = max(amb5, amb7)
    amb9 = alm2 + amb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amc0, amc3, amc5, amc6, amc7, amc9.
    amc0 = max(amb4, amb9)
    amc1 = a8 + amc0
    amc2 = alm5 + amb8
    amc3 = max(amc1, amc2)
    amc4 = lb2 + aeq9
    amc5 = aj8 + amc4
    amc6 = nh9 + amc5
    amc7 = max(a3, fj2)
    amc8 = max(lb2, aeq9)
    amc9 = nh9 + amc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amd1, amd3, amd5, amd6, amd8, amd9.
    amd0 = aj8 + amc9
    amd1 = max(amc5, amd0)
    amd2 = amc7 + amd1
    amd3 = max(amc6, amd2)
    amd4 = gf4 + akc5
    amd5 = max(akc2, amd4)
    amd6 = amd3 + amd5
    amd7 = dg1 + acy5
    amd8 = max(dd4, amd7)
    amd9 = max(a8, r9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ame1, ame4, ame7, ame8, ame9.
    ame0 = acy5 + amd9
    ame1 = max(amd8, ame0)
    ame2 = lf8 + ame1
    ame3 = amd8 + amd9
    ame4 = max(ame2, ame3)
    ame5 = z5 + acb1
    ame6 = abv3 + aer6
    ame7 = max(ame5, ame6)
    ame8 = max(d7, ob3)
    ame9 = by6 + ame8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amf5, amf7, amf8, amf9.
    amf0 = by3 + ame8
    amf1 = max(by6, amf0)
    amf2 = p5 + amf1
    amf3 = max(ame9, amf2)
    amf4 = ame7 + amf3
    amf5 = acb1 + aer6
    amf6 = amf1 + amf5
    amf7 = max(amf4, amf6)
    amf8 = r9 + amf7
    amf9 = amf3 + amf5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amg0, amg5, amg6, amg9.
    amg0 = max(amf8, amf9)
    amg1 = aj7 + cx1
    amg2 = max(j1, amg1)
    amg3 = a8 + dk5
    amg4 = max(dj3, amg3)
    amg5 = amg2 + amg4
    amg6 = kl3 + amg5
    amg7 = dk5 + amg2
    amg8 = aj7 + amg4
    amg9 = max(amg7, amg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amh3, amh6, amh8, amh9.
    amh0 = ar7 + kl3
    amh1 = max(ad3, amh0)
    amh2 = amg9 + amh1
    amh3 = max(amg6, amh2)
    amh4 = ae3 + amh3
    amh5 = amg5 + amh1
    amh6 = max(amh4, amh5)
    amh7 = cq1 + ec5
    amh8 = max(cr0, amh7)
    amh9 = r9 + amh8

    # Sums of side lengths: s0+s2+s3+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ami2, ami3, ami5, ami6, ami7, ami8, ami9.
    ami0 = cr0 + ec5
    ami1 = max(amh9, ami0)
    ami2 = i2 + fo8
    ami3 = max(ed6, ami2)
    ami4 = a3 + ami3
    ami5 = max(j1, ami4)
    ami6 = ami1 + ami5
    ami7 = iq6 + ami6
    ami8 = ami1 + ami3
    ami9 = amh8 + ami5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amj2, amj4, amj5, amj6, amj7, amj9.
    amj0 = max(ami8, ami9)
    amj1 = iq6 + amj0
    amj2 = max(ami6, amj1)
    amj3 = l1 + amj2
    amj4 = max(ami7, amj3)
    amj5 = amh6 + amj4
    amj6 = amg0 + amj5
    amj7 = pd7 + aga3
    amj8 = pe0 + aga3
    amj9 = max(pd7, amj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amk1, amk3, amk4, amk5, amk6, amk7, amk8, amk9.
    amk0 = hk4 + amj9
    amk1 = max(amj7, amk0)
    amk2 = mz7 + acy5
    amk3 = max(dd4, amk2)
    amk4 = amk1 + amk3
    amk5 = amj6 + amk4
    amk6 = ame4 + amk5
    amk7 = hp5 + amk6
    amk8 = amd6 + amk7
    amk9 = akc5 + amd3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aml2, aml3, aml7, aml8, aml9.
    aml0 = amd1 + amd5
    aml1 = max(amk9, aml0)
    aml2 = amk7 + aml1
    aml3 = ame1 + amk5
    aml4 = acy5 + amk1
    aml5 = amj9 + amk3
    aml6 = max(aml4, aml5)
    aml7 = amj6 + aml6
    aml8 = amh3 + amj4
    aml9 = amh6 + amj2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amm0, amm8, amm9.
    amm0 = max(aml8, aml9)
    amm1 = amg0 + amm0
    amm2 = amf7 + amj5
    amm3 = max(amm1, amm2)
    amm4 = amk4 + amm3
    amm5 = max(aml7, amm4)
    amm6 = ame4 + amm5
    amm7 = max(aml3, amm6)
    amm8 = hp5 + amm7
    amm9 = hp7 + amk6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amn2, amn4, amn5, amn6, amn7, amn9.
    amn0 = max(amm8, amm9)
    amn1 = amd6 + amn0
    amn2 = max(aml2, amn1)
    amn3 = acy5 + amn2
    amn4 = max(amk8, amn3)
    amn5 = max(ji7, up3)
    amn6 = max(o2, be8)
    amn7 = max(amn5, amn6)
    amn8 = dz5 + akk2
    amn9 = max(dj3, amn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amo0, amo4, amo6, amo7, amo8, amo9.
    amo0 = max(cd5, akk3)
    amo1 = amn9 + amo0
    amo2 = r9 + amo0
    amo3 = cd5 + akk3
    amo4 = max(amo2, amo3)
    amo5 = dz5 + amo4
    amo6 = max(amo1, amo5)
    amo7 = max(akb9, amn5)
    amo8 = am5 + amo7
    amo9 = jc3 + amo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amp6, amp9.
    amp0 = amo6 + amo9
    amp1 = max(e8, aj5)
    amp2 = amo7 + amp1
    amp3 = max(am5, amp2)
    amp4 = jc3 + amp3
    amp5 = max(amo8, amp4)
    amp6 = amn9 + amo4
    amp7 = amp5 + amp6
    amp8 = max(amp0, amp7)
    amp9 = amn7 + amp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amq0, amq1, amq3, amq6, amq7, amq9.
    amq0 = amo9 + amp6
    amq1 = max(amp9, amq0)
    amq2 = dz2 + amo6
    amq3 = max(amp6, amq2)
    amq4 = l1 + amq3
    amq5 = dz2 + amp6
    amq6 = max(amq4, amq5)
    amq7 = max(bf8, amn6)
    amq8 = nr9 + amq7
    amq9 = max(j1, amq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amr4, amr7, amr8, amr9.
    amr0 = amq6 + amq9
    amr1 = nr9 + amq6
    amr2 = amq3 + amq9
    amr3 = max(amr1, amr2)
    amr4 = max(dq3, dw0)
    amr5 = max(hk4, amr4)
    amr6 = amr3 + amr5
    amr7 = max(amr0, amr6)
    amr8 = cx1 + amr7
    amr9 = amr0 + amr5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amt6, amt9.
    amt0 = max(amr8, amr9)
    amt1 = amq1 + amt0
    amt2 = amn7 + amq0
    amt3 = bl9 + amq1
    amt4 = max(amt2, amt3)
    amt5 = amr7 + amt4
    amt6 = max(amt1, amt5)
    amt7 = a8 + amt6
    amt8 = amt0 + amt4
    amt9 = max(amt7, amt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amu3, amu5, amu6, amu7, amu8, amu9.
    amu0 = amn4 + amt9
    amu1 = amn4 + amt6
    amu2 = amn2 + amt9
    amu3 = max(amu1, amu2)
    amu4 = ka4 + amu3
    amu5 = max(amu0, amu4)
    amu6 = amc3 + amu5
    amu7 = aku3 + amu6
    amu8 = ajf5 + amu7
    amu9 = aal2 + amu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amv0, amv1, amv5, amv9.
    amv0 = nx8 + amu9
    amv1 = ajf2 + amu7
    amv2 = akb3 + aku2
    amv3 = akb5 + akt9
    amv4 = max(amv2, amv3)
    amv5 = amu6 + amv4
    amv6 = amc3 + amu3
    amv7 = amc0 + amu5
    amv8 = max(amv6, amv7)
    amv9 = aku3 + amv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amw9.
    amw0 = max(amv5, amv9)
    amw1 = ajf5 + amw0
    amw2 = max(amv1, amw1)
    amw3 = aal2 + amw2
    amw4 = ul7 + aal1
    amw5 = ul9 + aak8
    amw6 = max(amw4, amw5)
    amw7 = amu8 + amw6
    amw8 = max(amw3, amw7)
    amw9 = nx8 + amw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amx1, amx3, amx6, amx9.
    amx0 = nx6 + amu9
    amx1 = max(amw9, amx0)
    amx2 = b0 + amx1
    amx3 = max(amv0, amx2)
    amx4 = cx1 + dz7
    amx5 = max(dz9, amx4)
    amx6 = ami5 + amx5
    amx7 = dz7 + ami5
    amx8 = ami3 + amx5
    amx9 = max(amx7, amx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amy1, amy2, amy3, amy7, amy8, amy9.
    amy0 = cw6 + amx9
    amy1 = max(amx6, amy0)
    amy2 = max(o0, bh7)
    amy3 = max(ab6, gf4)
    amy4 = fj2 + amy3
    amy5 = ab6 + gf4
    amy6 = be8 + amy3
    amy7 = max(amy5, amy6)
    amy8 = max(amy4, amy7)
    amy9 = j1 + amy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: amz1, amz2, amz6, amz8, amz9.
    amz0 = amy2 + amy9
    amz1 = j1 + amy3
    amz2 = max(bq1, ob4)
    amz3 = amy8 + amz2
    amz4 = max(amz1, amz3)
    amz5 = amy2 + amz4
    amz6 = max(amy9, amz5)
    amz7 = er9 + amz6
    amz8 = max(amz0, amz7)
    amz9 = max(aa1, bh7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ana6, ana8, ana9.
    ana0 = j1 + amy7
    ana1 = amz9 + ana0
    ana2 = max(qu1, amz2)
    ana3 = amy7 + ana2
    ana4 = max(amz1, ana3)
    ana5 = amz9 + ana4
    ana6 = max(ana0, ana5)
    ana7 = rq8 + ana6
    ana8 = max(ana1, ana7)
    ana9 = amz8 + ana8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anb2, anb4, anb5, anb6, anb9.
    anb0 = amz6 + ana8
    anb1 = amz8 + ana6
    anb2 = max(anb0, anb1)
    anb3 = f9 + anb2
    anb4 = max(ana9, anb3)
    anb5 = max(aj2, db2)
    anb6 = dm0 + anb5
    anb7 = max(cg3, cx1)
    anb8 = anb5 + anb7
    anb9 = max(j1, anb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anc4, anc6, anc7, anc8, anc9.
    anc0 = max(anb6, anb9)
    anc1 = d7 + anc0
    anc2 = dm0 + anb9
    anc3 = max(anc1, anc2)
    anc4 = anb4 + anc3
    anc5 = dl7 + anc4
    anc6 = ej1 + anc5
    anc7 = ei8 + anc5
    anc8 = anb4 + anc0
    anc9 = anb2 + anc3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: and6, and8, and9.
    and0 = max(anc8, anc9)
    and1 = dl7 + and0
    and2 = dm7 + anc4
    and3 = max(and1, and2)
    and4 = ej1 + and3
    and5 = max(anc7, and4)
    and6 = max(at3, og4)
    and7 = and5 + and6
    and8 = max(anc6, and7)
    and9 = ef6 + and8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ane1, ane6, ane8, ane9.
    ane0 = anc6 + and6
    ane1 = max(and9, ane0)
    ane2 = amy1 + ane1
    ane3 = cw6 + amx6
    ane4 = max(e7, ab1)
    ane5 = amy1 + ane4
    ane6 = max(ane3, ane5)
    ane7 = and8 + ane6
    ane8 = max(ane2, ane7)
    ane9 = ab8 + ib7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anf0, anf1, anf3, anf5, anf8, anf9.
    anf0 = max(ib9, ane9)
    anf1 = max(aw1, rf2)
    anf2 = acm4 + anf1
    anf3 = aw1 + rf2
    anf4 = acm2 + anf3
    anf5 = max(anf2, anf4)
    anf6 = gg1 + anf5
    anf7 = acm4 + anf3
    anf8 = max(anf6, anf7)
    anf9 = anf0 + anf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ang2, ang3, ang6, ang9.
    ang0 = alz8 + anf9
    ang1 = max(h8, ab9)
    ang2 = fr6 + ang1
    ang3 = ang0 + ang2
    ang4 = fp7 + ang1
    ang5 = max(fr6, ang4)
    ang6 = ang0 + ang5
    ang7 = ib7 + anf8
    ang8 = anf0 + anf5
    ang9 = max(ang7, ang8)

    # Sums of side lengths: s2+s4+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anh3, anh5, anh6, anh7, anh8, anh9.
    anh0 = alz8 + ang9
    anh1 = max(anf9, anh0)
    anh2 = ang2 + anh1
    anh3 = max(ang6, anh2)
    anh4 = bv2 + anh3
    anh5 = max(ang3, anh4)
    anh6 = max(ae5, pu1)
    anh7 = max(cb3, anh6)
    anh8 = max(a3, h8)
    anh9 = s9 + e5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ani0, ani1, ani3, ani5, ani6, ani7, ani8, ani9.
    ani0 = max(hz1, anh9)
    ani1 = max(aam9, ani0)
    ani2 = gg1 + ani1
    ani3 = max(j5, ani2)
    ani4 = t9 + ael7
    ani5 = max(ael3, ani4)
    ani6 = ani3 + ani5
    ani7 = anh8 + ani6
    ani8 = ef9 + ani7
    ani9 = anh7 + ani8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anj0, anj7, anj8, anj9.
    anj0 = ic5 + ani9
    anj1 = ael7 + ani3
    anj2 = ani1 + ani5
    anj3 = max(anj1, anj2)
    anj4 = anh8 + anj3
    anj5 = max(ani6, anj4)
    anj6 = ef9 + anj5
    anj7 = max(ani7, anj6)
    anj8 = cb3 + anh6
    anj9 = alz7 + anh7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ank0, ank3, ank6, ank7, ank8, ank9.
    ank0 = max(anj8, anj9)
    ank1 = ic5 + ank0
    ank2 = anj7 + ank1
    ank3 = max(anj0, ank2)
    ank4 = cx1 + ank3
    ank5 = ani8 + ank1
    ank6 = max(ank4, ank5)
    ank7 = max(am8, oo0)
    ank8 = ank6 + ank7
    ank9 = aaq0 + ank8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anl7, anl9.
    anl0 = anh5 + ank9
    anl1 = anh3 + ank9
    anl2 = ank3 + ank7
    anl3 = max(ank6, anl2)
    anl4 = aaq0 + anl3
    anl5 = max(ank8, anl4)
    anl6 = anh5 + anl5
    anl7 = max(anl1, anl6)
    anl8 = v0 + anl7
    anl9 = max(anl0, anl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anm0, anm2, anm6, anm8, anm9.
    anm0 = max(bv2, ml5)
    anm1 = td1 + anm0
    anm2 = max(fj2, pr9)
    anm3 = anm1 + anm2
    anm4 = max(td1, anm0)
    anm5 = anm2 + anm4
    anm6 = max(anm1, anm5)
    anm7 = d7 + anm6
    anm8 = max(anm3, anm7)
    anm9 = max(dq5, fc9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ann2, ann3, ann4, ann9.
    ann0 = anm8 + anm9
    ann1 = max(c9, hb3)
    ann2 = max(r4, ann1)
    ann3 = ann0 + ann2
    ann4 = anl9 + ann3
    ann5 = anm6 + anm9
    ann6 = max(anm8, ann5)
    ann7 = ann2 + ann6
    ann8 = max(ann0, ann7)
    ann9 = anl9 + ann8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ano1, ano3, ano5, ano6, ano7, ano8, ano9.
    ano0 = anl7 + ann3
    ano1 = max(ann9, ano0)
    ano2 = fz6 + ano1
    ano3 = max(ann4, ano2)
    ano4 = et0 + anb5
    ano5 = max(anb9, ano4)
    ano6 = max(aa1, ab8)
    ano7 = gq2 + ano6
    ano8 = max(ae5, dw0)
    ano9 = max(at3, ano8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anp1, anp4, anp6, anp8, anp9.
    anp0 = max(cf7, ml2)
    anp1 = s4 + ano8
    anp2 = max(anp0, anp1)
    anp3 = ano6 + anp2
    anp4 = max(gq2, anp3)
    anp5 = ano9 + anp4
    anp6 = max(ano7, anp5)
    anp7 = ano5 + anp6
    anp8 = ajo0 + anp7
    anp9 = ajn8 + anp7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anq7, anq8, anq9.
    anq0 = anb5 + anp6
    anq1 = ano5 + anp4
    anq2 = max(anq0, anq1)
    anq3 = ajo0 + anq2
    anq4 = max(anp9, anq3)
    anq5 = amn5 + anq4
    anq6 = max(anp8, anq5)
    anq7 = np3 + anq6
    anq8 = e8 + anq6
    anq9 = amn5 + anp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anr0, anr1, anr2, anr5, anr8, anr9.
    anr0 = max(anq8, anq9)
    anr1 = max(anq7, anr0)
    anr2 = max(bh6, cd5)
    anr3 = cf9 + kn5
    anr4 = cf9 + xk2
    anr5 = max(j5, anr4)
    anr6 = kn3 + anr5
    anr7 = max(anr3, anr6)
    anr8 = al6 + dl9
    anr9 = anr7 + anr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ant7, ant8, ant9.
    ant0 = max(al6, dl9)
    ant1 = kn5 + anr5
    ant2 = ant0 + ant1
    ant3 = max(anr9, ant2)
    ant4 = la7 + ant3
    ant5 = cx1 + ant3
    ant6 = anr8 + ant1
    ant7 = max(ant5, ant6)
    ant8 = max(ant4, ant7)
    ant9 = gd6 + ant8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anu0, anu1, anu4, anu5, anu7, anu8, anu9.
    anu0 = la7 + ant7
    anu1 = max(ant9, anu0)
    anu2 = bo3 + anu1
    anu3 = gd6 + anu0
    anu4 = max(anu2, anu3)
    anu5 = max(bu7, kd3)
    anu6 = max(gd6, anu5)
    anu7 = anu4 + anu6
    anu8 = a3 + anu6
    anu9 = gd6 + anu5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anv0, anv2, anv3, anv5, anv8, anv9.
    anv0 = max(anu8, anu9)
    anv1 = anu1 + anv0
    anv2 = max(anu7, anv1)
    anv3 = max(r9, av8)
    anv4 = da0 + anv3
    anv5 = max(av9, anv4)
    anv6 = cp7 + anv5
    anv7 = cp9 + anv3
    anv8 = max(anv6, anv7)
    anv9 = cd6 + anv8

    # Sums of side lengths: s3+s4+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anw1, anw5, anw7, anw8, anw9.
    anw0 = cp9 + anv5
    anw1 = max(anv9, anw0)
    anw2 = anv2 + anw1
    anw3 = ac5 + anv2
    anw4 = anu4 + anv0
    anw5 = max(anw3, anw4)
    anw6 = anv8 + anw5
    anw7 = max(anw2, anw6)
    anw8 = c4 + p3
    anw9 = max(cd6, anw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anx0, anx1, anx4, anx7, anx9.
    anx0 = max(aw8, eq4)
    anx1 = max(anw9, anx0)
    anx2 = aj9 + anx1
    anx3 = anw9 + anx0
    anx4 = max(anx2, anx3)
    anx5 = bm5 + vm4
    anx6 = max(jh9, anx5)
    anx7 = e8 + anx6
    anx8 = e8 + vm4
    anx9 = max(anx6, anx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: any2, any7, any9.
    any0 = bt5 + anx9
    any1 = max(anx7, any0)
    any2 = anx4 + any1
    any3 = anw7 + any2
    any4 = anx1 + any1
    any5 = anx4 + anx9
    any6 = max(any4, any5)
    any7 = anw1 + anw5
    any8 = any6 + any7
    any9 = max(any3, any8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: anz1, anz3, anz7, anz9.
    anz0 = max(aw8, bt5)
    anz1 = max(e8, av8)
    anz2 = anz0 + anz1
    anz3 = max(av9, anz2)
    anz4 = any9 + anz3
    anz5 = k5 + any9
    anz6 = any2 + any7
    anz7 = max(anz5, anz6)
    anz8 = anz1 + anz7
    anz9 = max(anz4, anz8)

    # Sums of side lengths: s0+s1+s4+s5+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoa2, aoa7, aoa9.
    aoa0 = anr2 + anz9
    aoa1 = anz3 + anz7
    aoa2 = max(aoa0, aoa1)
    aoa3 = j1 + aln7
    aoa4 = s10 + aco7
    aoa5 = max(aj8, aoa4)
    aoa6 = aln7 + aoa5
    aoa7 = max(j1, aoa6)
    aoa8 = amc7 + aoa7
    aoa9 = max(aoa3, aoa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aob0, aob1, aob3, aob5, aob6, aob7, aob8, aob9.
    aob0 = agr8 + aoa9
    aob1 = max(fr2, oi2)
    aob2 = ab9 + aob1
    aob3 = max(ad3, aob2)
    aob4 = hb3 + aem1
    aob5 = max(ael2, aob4)
    aob6 = aob3 + aob5
    aob7 = aau5 + aob6
    aob8 = aob0 + aob7
    aob9 = agr8 + aoa7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoc0, aoc9.
    aoc0 = max(aoa9, aob9)
    aoc1 = aob7 + aoc0
    aoc2 = aau7 + aob6
    aoc3 = aob1 + aob5
    aoc4 = aem1 + aob3
    aoc5 = max(aoc3, aoc4)
    aoc6 = aau5 + aoc5
    aoc7 = max(aoc2, aoc6)
    aoc8 = aob0 + aoc7
    aoc9 = max(aoc1, aoc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aod5, aod6, aod9.
    aod0 = hp4 + aoc9
    aod1 = max(aob8, aod0)
    aod2 = fz6 + aod1
    aod3 = hp4 + aob8
    aod4 = max(aod2, aod3)
    aod5 = aoa2 + aod4
    aod6 = anr1 + aod5
    aod7 = aoa2 + aod1
    aod8 = anz9 + aod4
    aod9 = max(aod7, aod8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoe2, aoe5, aoe6, aoe7, aoe8, aoe9.
    aoe0 = np3 + anr0
    aoe1 = aod9 + aoe0
    aoe2 = max(aod6, aoe1)
    aoe3 = v0 + aoe2
    aoe4 = aod5 + aoe0
    aoe5 = max(aoe3, aoe4)
    aoe6 = max(bd8, bm5)
    aoe7 = max(pl8, aoe6)
    aoe8 = max(ac5, ae5)
    aoe9 = aoe7 + aoe8

    # Sums of side lengths: s3+s5+s6+s8+s9, s0+s1+s3+s5+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aof1, aof3, aof4, aof5, aof6, aof7, aof9.
    aof0 = pl8 + aoe6
    aof1 = max(aoe9, aof0)
    aof2 = j7 + ir1
    aof3 = max(iq7, aof2)
    aof4 = aky3 + aof3
    aof5 = s6 + m1
    aof6 = a0 + aof5
    aof7 = max(bu4, aof6)
    aof8 = cd5 + aof7
    aof9 = max(j1, aof8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aog3, aog5, aog6, aog9.
    aog0 = dj1 + aof9
    aog1 = max(bc0, fl9)
    aog2 = dj1 + aof7
    aog3 = max(aof9, aog2)
    aog4 = aog1 + aog3
    aog5 = max(aog0, aog4)
    aog6 = aof4 + aog5
    aog7 = aky6 + aof3
    aog8 = ir1 + aky3
    aog9 = max(aog7, aog8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoh2, aoh4, aoh5, aoh6, aoh7, aoh9.
    aoh0 = aog5 + aog9
    aoh1 = aof4 + aog3
    aoh2 = max(aoh0, aoh1)
    aoh3 = ax7 + aoh2
    aoh4 = max(aog6, aoh3)
    aoh5 = aof1 + aoh4
    aoh6 = max(bv9, fu5)
    aoh7 = kn5 + aoh6
    aoh8 = kn3 + aoh6
    aoh9 = max(kn5, aoh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoi0, aoi2, aoi5, aoi6, aoi7, aoi8, aoi9.
    aoi0 = max(f9, bh7)
    aoi1 = aoh9 + aoi0
    aoi2 = max(aoh7, aoi1)
    aoi3 = jx2 + aoi2
    aoi4 = aoh7 + aoi0
    aoi5 = max(aoi3, aoi4)
    aoi6 = max(at8, bm5)
    aoi7 = max(e8, bv9)
    aoi8 = max(at8, aoi7)
    aoi9 = max(bo3, cc4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoj7, aoj9.
    aoj0 = anx9 + aoi9
    aoj1 = max(anx7, aoj0)
    aoj2 = aoi8 + aoj1
    aoj3 = aoi6 + aoj2
    aoj4 = anx9 + aoi8
    aoj5 = max(aoj1, aoj4)
    aoj6 = aoi6 + aoj5
    aoj7 = max(aoj2, aoj6)
    aoj8 = uw2 + aoj7
    aoj9 = max(aoj3, aoj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aok1, aok5, aok8, aok9.
    aok0 = aoi5 + aoj9
    aok1 = aoh5 + aok0
    aok2 = aoi2 + aoj9
    aok3 = aoi5 + aoj7
    aok4 = max(aok2, aok3)
    aok5 = aoh5 + aok4
    aok6 = aoe7 + aoh4
    aok7 = aof1 + aoh2
    aok8 = max(aok6, aok7)
    aok9 = aok0 + aok8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aol6, aol8, aol9.
    aol0 = max(aok5, aok9)
    aol1 = bh6 + aol0
    aol2 = max(aok1, aol1)
    aol3 = aoe5 + aol2
    aol4 = aoe5 + aol0
    aol5 = aoe2 + aol2
    aol6 = max(aol4, aol5)
    aol7 = bl9 + aol6
    aol8 = max(aol3, aol7)
    aol9 = ano3 + aol8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aom6, aom8, aom9.
    aom0 = ane8 + aol9
    aom1 = ano1 + aol8
    aom2 = ano3 + aol6
    aom3 = max(aom1, aom2)
    aom4 = ane1 + ane6
    aom5 = e8 + ane8
    aom6 = max(aom4, aom5)
    aom7 = aom3 + aom6
    aom8 = max(aom0, aom7)
    aom9 = max(r3, eq6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aon2, aon4, aon6, aon7, aon8, aon9.
    aon0 = max(ahx2, aom9)
    aon1 = y6 + aon0
    aon2 = max(q9, cd5)
    aon3 = aon0 + aon2
    aon4 = max(o4, aon3)
    aon5 = max(aon1, aon4)
    aon6 = q4 + kq0
    aon7 = aon5 + aon6
    aon8 = max(q4, kq0)
    aon9 = t9 + aon5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoo1, aoo3, aoo4, aoo5, aoo8, aoo9.
    aoo0 = y6 + aon4
    aoo1 = max(aon9, aoo0)
    aoo2 = aon8 + aoo1
    aoo3 = max(aon7, aoo2)
    aoo4 = max(j1, k6)
    aoo5 = p0 + aoo4
    aoo6 = max(t9, cc4)
    aoo7 = p0 + aoo6
    aoo8 = max(o4, aoo7)
    aoo9 = i0 + aoo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aop3, aop5, aop7, aop8, aop9.
    aop0 = max(aoo5, aoo9)
    aop1 = av8 + aop0
    aop2 = aoo4 + aoo8
    aop3 = max(aop1, aop2)
    aop4 = cd6 + anv3
    aop5 = max(anv5, aop4)
    aop6 = anz3 + aop5
    aop7 = aop3 + aop6
    aop8 = aop0 + aop6
    aop9 = anv3 + anz3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoq5, aoq8, aoq9.
    aoq0 = anz1 + aop5
    aoq1 = max(aop9, aoq0)
    aoq2 = aop3 + aoq1
    aoq3 = max(aop8, aoq2)
    aoq4 = y7 + aoq3
    aoq5 = max(aop7, aoq4)
    aoq6 = cx1 + aoq5
    aoq7 = y7 + aop7
    aoq8 = max(aoq6, aoq7)
    aoq9 = max(mq0, ahx2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aor7, aor9.
    aor0 = au2 + aoq9
    aor1 = t9 + aoq9
    aor2 = max(o4, aor1)
    aor3 = max(aor0, aor2)
    aor4 = aoq8 + aor3
    aor5 = au2 + aor2
    aor6 = aoi6 + aor3
    aor7 = max(aor5, aor6)
    aor8 = aoq5 + aor7
    aor9 = max(aor4, aor8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aot2, aot4, aot6, aot7, aot9.
    aot0 = j9 + aor9
    aot1 = aoq8 + aor7
    aot2 = max(aot0, aot1)
    aot3 = aoo3 + aot2
    aot4 = aon6 + aoo1
    aot5 = aor9 + aot4
    aot6 = max(aot3, aot5)
    aot7 = w8 + cj9
    aot8 = cj9 + anx0
    aot9 = max(ck1, aot8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aou1, aou4, aou6, aou7, aou8, aou9.
    aou0 = max(aot7, aot9)
    aou1 = pl8 + anw9
    aou2 = aou0 + aou1
    aou3 = max(pl8, anw9)
    aou4 = w8 + aot9
    aou5 = aou3 + aou4
    aou6 = max(aou2, aou5)
    aou7 = max(cn5, cx1)
    aou8 = j1 + aou7
    aou9 = max(bl3, kn2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aov1, aov3, aov4, aov6, aov7, aov8, aov9.
    aov0 = aou7 + aou9
    aov1 = max(j1, aov0)
    aov2 = t9 + aov1
    aov3 = max(aou8, aov2)
    aov4 = max(ab2, ad1)
    aov5 = w8 + aov4
    aov6 = max(aa8, aov5)
    aov7 = ahx2 + aov6
    aov8 = s10 + bv6
    aov9 = max(o4, aov8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aow1, aow4, aow5, aow6, aow7, aow9.
    aow0 = aov4 + aov9
    aow1 = max(aov7, aow0)
    aow2 = g0 + aow1
    aow3 = aov6 + aov9
    aow4 = max(aow2, aow3)
    aow5 = aov3 + aow4
    aow6 = aou6 + aow5
    aow7 = aou1 + aou4
    aow8 = max(ab6, cx1)
    aow9 = aou6 + aow8

    # Sums of side lengths: s2+s5+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aox5, aox8, aox9.
    aox0 = max(aow7, aow9)
    aox1 = aov3 + aow1
    aox2 = aov1 + aow4
    aox3 = max(aox1, aox2)
    aox4 = aox0 + aox3
    aox5 = max(aow6, aox4)
    aox6 = ac5 + aox5
    aox7 = aow5 + aox0
    aox8 = max(aox6, aox7)
    aox9 = s7 + ch4

    # Sums of side lengths: s0+s2+s3+s4+s6+s9+s10+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoy4, aoy5, aoy6, aoy9.
    aoy0 = d4 + zo8
    aoy1 = max(aov8, aoy0)
    aoy2 = i2 + aoy1
    aoy3 = max(j1, aoy2)
    aoy4 = aox9 + aoy3
    aoy5 = max(g0, bf8)
    aoy6 = aoy4 + aoy5
    aoy7 = bm5 + aoy1
    aoy8 = max(aoy3, aoy7)
    aoy9 = aoy5 + aoy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aoz0, aoz2, aoz5, aoz8, aoz9.
    aoz0 = max(aoy4, aoy9)
    aoz1 = aoe6 + aoz0
    aoz2 = max(aoy6, aoz1)
    aoz3 = ri5 + aov9
    aoz4 = ri5 + ahx2
    aoz5 = max(aov9, aoz4)
    aoz6 = max(bm5, wh7)
    aoz7 = aoz5 + aoz6
    aoz8 = max(aoz3, aoz7)
    aoz9 = aoz2 + aoz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apa0, apa2, apa3, apa4, apa5, apa9.
    apa0 = y8 + aoz9
    apa1 = aox8 + apa0
    apa2 = ay6 + bf9
    apa3 = apa1 + apa2
    apa4 = aot6 + apa3
    apa5 = ay6 + apa1
    apa6 = aoz0 + aoz8
    apa7 = aoz2 + aoz5
    apa8 = max(apa6, apa7)
    apa9 = y8 + apa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apb8, apb9.
    apb0 = max(aoz9, apa9)
    apb1 = aox8 + apb0
    apb2 = aox5 + apa0
    apb3 = max(apb1, apb2)
    apb4 = apa2 + apb3
    apb5 = max(apa5, apb4)
    apb6 = v0 + aot6
    apb7 = aot2 + aot4
    apb8 = max(apb6, apb7)
    apb9 = apb5 + apb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apc0, apc3, apc5, apc6, apc7, apc9.
    apc0 = max(apa4, apb9)
    apc1 = q3 + apc0
    apc2 = apa3 + apb8
    apc3 = max(apc1, apc2)
    apc4 = hn2 + ant8
    apc5 = max(anu0, apc4)
    apc6 = max(an6, qc4)
    apc7 = max(bm2, bv4)
    apc8 = ac5 + apc7
    apc9 = max(j1, apc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apd0, apd3, apd5, apd7, apd8, apd9.
    apd0 = aoy5 + apc9
    apd1 = apc6 + apd0
    apd2 = aoy5 + apc7
    apd3 = max(apc9, apd2)
    apd4 = apc6 + apd3
    apd5 = max(apd0, apd4)
    apd6 = al6 + apd5
    apd7 = max(apd1, apd6)
    apd8 = max(la7, aoy5)
    apd9 = max(cn5, wi6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ape0, ape1, ape2, ape4, ape5, ape6, ape7, ape8, ape9.
    ape0 = max(n5, ac5)
    ape1 = max(c6, ur8)
    ape2 = ape0 + ape1
    ape3 = max(n5, y6)
    ape4 = max(g0, ape3)
    ape5 = ape2 + ape4
    ape6 = apd9 + ape5
    ape7 = max(co4, fu5)
    ape8 = ape6 + ape7
    ape9 = au8 + ape8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apf0, apf1, apf2, apf3, apf7, apf9.
    apf0 = apd8 + ape9
    apf1 = apd7 + apf0
    apf2 = apc5 + apf1
    apf3 = apc3 + apf2
    apf4 = max(ab1, ec3)
    apf5 = anz7 + apf4
    apf6 = aoi9 + apf4
    apf7 = max(aa8, apf6)
    apf8 = any9 + apf7
    apf9 = max(apf5, apf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apg5, apg8, apg9.
    apg0 = max(fu5, aoi8)
    apg1 = apf9 + apg0
    apg2 = anz7 + apf7
    apg3 = cx1 + apf9
    apg4 = max(apg2, apg3)
    apg5 = max(apg1, apg4)
    apg6 = ab6 + apg5
    apg7 = apg0 + apg4
    apg8 = max(apg6, apg7)
    apg9 = max(al6, aon2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aph1, aph2, aph5, aph6, aph7, aph9.
    aph0 = apg5 + apg9
    aph1 = max(apg8, aph0)
    aph2 = max(xw4, aou7)
    aph3 = al5 + aph2
    aph4 = xw4 + aou7
    aph5 = max(aph3, aph4)
    aph6 = max(e7, at9)
    aph7 = max(au0, qf0)
    aph8 = cd5 + aph7
    aph9 = max(z4, aph8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: api5, api6, api8, api9.
    api0 = ee0 + aph9
    api1 = ee0 + aph7
    api2 = ee5 + aph9
    api3 = max(api1, api2)
    api4 = ee3 + api3
    api5 = max(api0, api4)
    api6 = eg1 + api5
    api7 = o8 + eg1
    api8 = max(eg3, api7)
    api9 = api3 + api8

    # Sums of side lengths: s0+s4+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apj0, apj1, apj3, apj5, apj8, apj9.
    apj0 = max(api6, api9)
    apj1 = d0 + ef9
    apj2 = max(at9, eo4)
    apj3 = max(ad1, wh7)
    apj4 = apj2 + apj3
    apj5 = max(apj1, apj4)
    apj6 = lc9 + apj5
    apj7 = apj1 + apj3
    apj8 = max(apj6, apj7)
    apj9 = max(c3, apj2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apk4, apk7, apk8, apk9.
    apk0 = apj8 + apj9
    apk1 = iq6 + apj9
    apk2 = max(apj1, apk1)
    apk3 = apj5 + apk2
    apk4 = max(apk0, apk3)
    apk5 = j7 + apk4
    apk6 = apj8 + apk2
    apk7 = max(apk5, apk6)
    apk8 = ee0 + aof9
    apk9 = ej6 + apk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apl2, apl4, apl6, apl8, apl9.
    apl0 = ee0 + aof7
    apl1 = ee5 + aof9
    apl2 = max(apl0, apl1)
    apl3 = ej6 + apl2
    apl4 = max(apk8, apl3)
    apl5 = cx1 + apl4
    apl6 = max(apk9, apl5)
    apl7 = ed1 + apj9
    apl8 = max(apj1, apl7)
    apl9 = apl6 + apl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apm0, apm1, apm8, apm9.
    apm0 = apk7 + apl9
    apm1 = apj0 + apm0
    apm2 = apk4 + apl9
    apm3 = apl4 + apl8
    apm4 = apj9 + apl6
    apm5 = max(apm3, apm4)
    apm6 = apk7 + apm5
    apm7 = max(apm2, apm6)
    apm8 = api5 + api8
    apm9 = apm7 + apm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apn4, apn5, apn8, apn9.
    apn0 = max(apm1, apm9)
    apn1 = aph6 + apn0
    apn2 = apm0 + apm8
    apn3 = max(apn1, apn2)
    apn4 = aph5 + apn3
    apn5 = aph1 + apn4
    apn6 = aph2 + apn3
    apn7 = aph5 + apn0
    apn8 = max(apn6, apn7)
    apn9 = apg8 + apg9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apo1, apo4, apo6, apo7, apo8, apo9.
    apo0 = apn8 + apn9
    apo1 = max(apn5, apo0)
    apo2 = e8 + apo1
    apo3 = apn4 + apn9
    apo4 = max(apo2, apo3)
    apo5 = e4 + adk2
    apo6 = max(ot0, apo5)
    apo7 = fc1 + apo6
    apo8 = aou8 + apo7
    apo9 = max(e7, ob3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: app3, app5, app7, app8, app9.
    app0 = max(aez2, apo6)
    app1 = aou8 + app0
    app2 = aov1 + apo7
    app3 = max(app1, app2)
    app4 = apo9 + app3
    app5 = max(apo8, app4)
    app6 = aoh6 + apd3
    app7 = max(apd0, app6)
    app8 = max(e7, at8)
    app9 = max(r7, app8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apq3, apq4, apq5, apq6, apq7, apq8, apq9.
    apq0 = adk2 + app9
    apq1 = max(bw8, apq0)
    apq2 = al9 + apq1
    apq3 = app7 + apq2
    apq4 = app5 + apq3
    apq5 = apo4 + apq4
    apq6 = apf3 + apq5
    apq7 = apd3 + apq2
    apq8 = al4 + apq1
    apq9 = al9 + adk2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apr9.
    apr0 = max(apq8, apq9)
    apr1 = app7 + apr0
    apr2 = max(apq7, apr1)
    apr3 = app5 + apr2
    apr4 = app3 + apq3
    apr5 = max(apr3, apr4)
    apr6 = apo4 + apr5
    apr7 = apo1 + apq4
    apr8 = max(apr6, apr7)
    apr9 = apf3 + apr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apt0, apt1, apt9.
    apt0 = ant8 + apf1
    apt1 = apd5 + apf0
    apt2 = max(ape0, ape1)
    apt3 = ape4 + apt2
    apt4 = max(ape2, apt3)
    apt5 = apd9 + apt4
    apt6 = max(ape5, apt5)
    apt7 = ape7 + apt6
    apt8 = max(ape6, apt7)
    apt9 = au8 + apt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apu8, apu9.
    apu0 = av1 + ape8
    apu1 = max(apt9, apu0)
    apu2 = apd8 + apu1
    apu3 = max(ape9, apu2)
    apu4 = apd7 + apu3
    apu5 = max(apt1, apu4)
    apu6 = apc5 + apu5
    apu7 = max(apt0, apu6)
    apu8 = apc3 + apu7
    apu9 = apc0 + apf2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apv4, apv5, apv8, apv9.
    apv0 = max(apu8, apu9)
    apv1 = apq5 + apv0
    apv2 = max(apr9, apv1)
    apv3 = bh6 + apv2
    apv4 = max(apq6, apv3)
    apv5 = aom8 + apv4
    apv6 = c1 + aom8
    apv7 = aol9 + aom6
    apv8 = max(apv6, apv7)
    apv9 = apv2 + apv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apw0, apw3, apw4, apw5, apw6, apw7, apw8, apw9.
    apw0 = max(apv5, apv9)
    apw1 = eo4 + apw0
    apw2 = apv4 + apv8
    apw3 = max(apw1, apw2)
    apw4 = amx3 + apw3
    apw5 = iq2 + apw4
    apw6 = do8 + apw5
    apw7 = cc2 + apw6
    apw8 = bj0 + cc1
    apw9 = bj2 + cb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apx1, apx2, apx9.
    apx0 = max(apw8, apw9)
    apx1 = apw6 + apx0
    apx2 = do6 + apw5
    apx3 = iq0 + apw4
    apx4 = amx3 + apw0
    apx5 = amx1 + apw3
    apx6 = max(apx4, apx5)
    apx7 = iq2 + apx6
    apx8 = max(apx3, apx7)
    apx9 = do8 + apx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apy2, apy4, apy5, apy6, apy9.
    apy0 = max(apx2, apx9)
    apy1 = cc2 + apy0
    apy2 = max(apx1, apy1)
    apy3 = c3 + apy2
    apy4 = max(apw7, apy3)
    apy5 = max(fj9, uz2)
    apy6 = max(ft6, apy5)
    apy7 = max(s1, k4)
    apy8 = apy6 + apy7
    apy9 = max(rf3, apy8)

    # Sums of side lengths: s1+s2+s3+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: apz1, apz4, apz5, apz6, apz7, apz8, apz9.
    apz0 = aj3 + apy9
    apz1 = k4 + bh6
    apz2 = max(cj8, apy6)
    apz3 = apz1 + apz2
    apz4 = max(apz0, apz3)
    apz5 = max(fa5, fq3)
    apz6 = v0 + apz5
    apz7 = max(bl2, er9)
    apz8 = apz6 + apz7
    apz9 = max(v0, apz5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqa1, aqa3, aqa4, aqa7, aqa8, aqa9.
    aqa0 = apz7 + apz9
    aqa1 = max(apz6, aqa0)
    aqa2 = dq7 + aqa1
    aqa3 = max(apz8, aqa2)
    aqa4 = fj8 + apz6
    aqa5 = wu5 + apz5
    aqa6 = fv9 + apz5
    aqa7 = max(j1, aqa6)
    aqa8 = max(aqa5, aqa7)
    aqa9 = be5 + aqa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqb5, aqb7, aqb8, aqb9.
    aqb0 = max(aqa4, aqa9)
    aqb1 = amq7 + aqb0
    aqb2 = amq7 + aqa8
    aqb3 = max(aqb0, aqb2)
    aqb4 = hl5 + aqb3
    aqb5 = max(aqb1, aqb4)
    aqb6 = aqa3 + aqb5
    aqb7 = apz4 + aqb6
    aqb8 = apy9 + aqb6
    aqb9 = aqa3 + aqb3

    # Sums of side lengths: s0+s1+s2+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqc3, aqc5, aqc6, aqc7, aqc8, aqc9.
    aqc0 = aqa1 + aqb5
    aqc1 = max(aqb9, aqc0)
    aqc2 = apz4 + aqc1
    aqc3 = max(aqb8, aqc2)
    aqc4 = gd7 + aqc3
    aqc5 = max(aqb7, aqc4)
    aqc6 = max(dd7, du7)
    aqc7 = aa6 + de2
    aqc8 = max(ar3, aqc7)
    aqc9 = max(apj1, aqc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqd1, aqd4, aqd5, aqd6, aqd7, aqd9.
    aqd0 = gv6 + aqc9
    aqd1 = max(j1, aqd0)
    aqd2 = bh6 + aqc9
    aqd3 = max(j1, aqd2)
    aqd4 = aqd1 + aqd3
    aqd5 = go6 + aqd4
    aqd6 = j1 + aqd5
    aqd7 = gp1 + aqd4
    aqd8 = max(aqd1, aqd3)
    aqd9 = aqc9 + aqd8

    # Sums of side lengths: s1+s2+s4+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqe1, aqe3, aqe5, aqe7, aqe8, aqe9.
    aqe0 = go7 + aqd9
    aqe1 = max(aqd7, aqe0)
    aqe2 = max(fv2, xl2)
    aqe3 = max(wc2, aqe2)
    aqe4 = aqd5 + aqe3
    aqe5 = max(aqe1, aqe4)
    aqe6 = bc0 + aqe5
    aqe7 = max(aqd6, aqe6)
    aqe8 = aqc6 + aqe7
    aqe9 = s4 + c8

    # Sums of side lengths: s2+s3+s4+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqf0, aqf1, aqf3, aqf5, aqf7, aqf8, aqf9.
    aqf0 = max(bf8, aqe9)
    aqf1 = aqe8 + aqf0
    aqf2 = d3 + mv5
    aqf3 = max(ad3, aqf2)
    aqf4 = c1 + mv5
    aqf5 = max(aqf3, aqf4)
    aqf6 = aqf1 + aqf5
    aqf7 = s4 + z0
    aqf8 = max(nr0, aqf7)
    aqf9 = aqf6 + aqf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqg1, aqg3, aqg6, aqg7, aqg9.
    aqg0 = aqc6 + aqe5
    aqg1 = max(aqe7, aqg0)
    aqg2 = aqf0 + aqg1
    aqg3 = max(aqe8, aqg2)
    aqg4 = gv6 + aqf3
    aqg5 = bc4 + aqf5
    aqg6 = max(aqg4, aqg5)
    aqg7 = aqf8 + aqg6
    aqg8 = ajw7 + aqf8
    aqg9 = max(gm8, aqg8)

    # Sums of side lengths: s4+s5+s7+s8+s9+s10, s1+s2+s4+s8, s1+s3+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqh1, aqh3, aqh4, aqh5, aqh6, aqh7, aqh8, aqh9.
    aqh0 = aqf5 + aqg9
    aqh1 = max(aqg7, aqh0)
    aqh2 = aqg3 + aqh1
    aqh3 = max(aqf9, aqh2)
    aqh4 = s10 + ed3
    aqh5 = max(jl7, aqh4)
    aqh6 = s4 + cr2
    aqh7 = max(dj9, aqh6)
    aqh8 = s1 + n5
    aqh9 = max(gm0, aqh8)

    # Sums of side lengths: s0+s4+s5+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqi1, aqi2, aqi4, aqi5, aqi6, aqi7, aqi8, aqi9.
    aqi0 = aqh7 + aqh9
    aqi1 = max(dq6, aqi0)
    aqi2 = max(eq5, fb7)
    aqi3 = gv0 + aqi2
    aqi4 = max(j1, aqi3)
    aqi5 = aqi1 + aqi4
    aqi6 = max(aj3, eu7)
    aqi7 = i4 + mh9
    aqi8 = max(fj8, aqi7)
    aqi9 = max(aqc7, aqi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqj7, aqj9.
    aqj0 = d4 + aqi9
    aqj1 = max(j1, aqj0)
    aqj2 = aqi6 + aqj1
    aqj3 = g4 + aqj2
    aqj4 = aqi6 + aqi9
    aqj5 = max(aqj1, aqj4)
    aqj6 = g4 + aqj5
    aqj7 = max(aqj2, aqj6)
    aqj8 = aqe9 + aqj7
    aqj9 = max(aqj3, aqj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqk0, aqk1, aqk2, aqk9.
    aqk0 = aqi5 + aqj9
    aqk1 = aqh5 + aqk0
    aqk2 = aqh3 + aqk1
    aqk3 = aqh9 + aqi4
    aqk4 = gv0 + aqi1
    aqk5 = max(aqk3, aqk4)
    aqk6 = aqj9 + aqk5
    aqk7 = aqi5 + aqj7
    aqk8 = max(aqk6, aqk7)
    aqk9 = aqh5 + aqk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aql3, aql6, aql7, aql8, aql9.
    aql0 = max(aqk0, aqk9)
    aql1 = aqf1 + aqh1
    aql2 = aql0 + aql1
    aql3 = max(aqk2, aql2)
    aql4 = he9 + aql3
    aql5 = aqk1 + aql1
    aql6 = max(aql4, aql5)
    aql7 = aqc5 + aql6
    aql8 = max(z8, ek4)
    aql9 = cc6 + aql8

    # Sums of side lengths: s0+s2+s4+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqm1, aqm6, aqm8, aqm9.
    aqm0 = max(aa8, aql9)
    aqm1 = cm5 + cx1
    aqm2 = aqm0 + aqm1
    aqm3 = max(q3, cx1)
    aqm4 = ac5 + aqm0
    aqm5 = aa8 + aql8
    aqm6 = max(aqm4, aqm5)
    aqm7 = aqm3 + aqm6
    aqm8 = max(aqm2, aqm7)
    aqm9 = max(k5, ahx1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqn0, aqn2, aqn3, aqn4, aqn5, aqn9.
    aqn0 = max(bp0, bt6)
    aqn1 = max(at3, aqn0)
    aqn2 = bp0 + aqn1
    aqn3 = ay9 + aqn2
    aqn4 = aqm9 + aqn3
    aqn5 = aqm8 + aqn4
    aqn6 = ay7 + aqn2
    aqn7 = ay9 + aqn0
    aqn8 = max(aqn6, aqn7)
    aqn9 = aqm9 + aqn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqo4, aqo5, aqo6, aqo8, aqo9.
    aqo0 = max(aqn3, aqn9)
    aqo1 = aqm1 + aqm6
    aqo2 = aqo0 + aqo1
    aqo3 = max(aqn5, aqo2)
    aqo4 = max(av8, afj8)
    aqo5 = aqd1 + aqo4
    aqo6 = aqo3 + aqo5
    aqo7 = aqc9 + aqo4
    aqo8 = max(aqd1, aqo7)
    aqo9 = aqn4 + aqo1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqp5, aqp8, aqp9.
    aqp0 = aqo8 + aqo9
    aqp1 = max(aqo6, aqp0)
    aqp2 = max(bv9, eu7)
    aqp3 = aqp1 + aqp2
    aqp4 = aqo5 + aqo9
    aqp5 = max(aqp3, aqp4)
    aqp6 = bt6 + aqp5
    aqp7 = aqp2 + aqp4
    aqp8 = max(aqp6, aqp7)
    aqp9 = max(v0, bd4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqq1, aqq4, aqq8, aqq9.
    aqq0 = fi9 + aqc8
    aqq1 = max(j1, aqq0)
    aqq2 = max(j0, aw8)
    aqq3 = aqq1 + aqq2
    aqq4 = dq3 + aqq3
    aqq5 = aqc8 + aqq2
    aqq6 = max(aqq1, aqq5)
    aqq7 = dq3 + aqq6
    aqq8 = max(aqq3, aqq7)
    aqq9 = bt6 + aqq8

    # Sums of side lengths: s3+s5+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqr0, aqr1, aqr3, aqr4, aqr5, aqr6, aqr7, aqr8, aqr9.
    aqr0 = max(aqq4, aqq9)
    aqr1 = max(bd9, bv9)
    aqr2 = aqr1 + aqr1
    aqr3 = max(z4, aqr2)
    aqr4 = s5 + ar7
    aqr5 = max(bo3, aqr4)
    aqr6 = aqr3 + aqr5
    aqr7 = au8 + aqr6
    aqr8 = aqr0 + aqr7
    aqr9 = aqp9 + aqr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqt0, aqt2, aqt9.
    aqt0 = max(bo3, hn2)
    aqt1 = aqr1 + aqr5
    aqt2 = max(aqr3, aqt1)
    aqt3 = au8 + aqt2
    aqt4 = av1 + aqr6
    aqt5 = max(aqt3, aqt4)
    aqt6 = aqr0 + aqt5
    aqt7 = aqq8 + aqr7
    aqt8 = max(aqt6, aqt7)
    aqt9 = aqp9 + aqt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqu6, aqu7, aqu8, aqu9.
    aqu0 = max(aqr8, aqt9)
    aqu1 = aqt0 + aqu0
    aqu2 = max(aqr9, aqu1)
    aqu3 = ai5 + aqu2
    aqu4 = aqr9 + aqt0
    aqu5 = max(aqu3, aqu4)
    aqu6 = aqp8 + aqu5
    aqu7 = ql0 + aqu6
    aqu8 = aqp8 + aqu2
    aqu9 = aqp5 + aqu5

    # Sums of side lengths: s0+s1+s3+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqv2, aqv4, aqv5, aqv6, aqv7, aqv8, aqv9.
    aqv0 = max(aqu8, aqu9)
    aqv1 = ql0 + aqv0
    aqv2 = max(aqu6, aqv1)
    aqv3 = bc0 + aqv2
    aqv4 = max(aqu7, aqv3)
    aqv5 = gg4 + aqv4
    aqv6 = max(v0, aqe9)
    aqv7 = l2 + ad5
    aqv8 = max(if8, aqv7)
    aqv9 = max(abn8, aqv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqw2, aqw4, aqw6, aqw7, aqw8, aqw9.
    aqw0 = jt0 + aqv9
    aqw1 = nq0 + aqv8
    aqw2 = max(dg4, nr0)
    aqw3 = aqv9 + aqw2
    aqw4 = max(aqw1, aqw3)
    aqw5 = eq5 + aqw4
    aqw6 = max(aqw0, aqw5)
    aqw7 = aqc6 + aqi4
    aqw8 = fm1 + aqw7
    aqw9 = aqw6 + aqw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqx0, aqx1, aqx9.
    aqx0 = aqv6 + aqw9
    aqx1 = aqv5 + aqx0
    aqx2 = gv0 + aqc6
    aqx3 = max(aqi4, aqx2)
    aqx4 = fm1 + aqx3
    aqx5 = max(aqw7, aqx4)
    aqx6 = aqw6 + aqx5
    aqx7 = aqw4 + aqw8
    aqx8 = max(aqx6, aqx7)
    aqx9 = aqv6 + aqx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqy5, aqy7, aqy8, aqy9.
    aqy0 = max(aqw9, aqx9)
    aqy1 = aqv5 + aqy0
    aqy2 = gg4 + aqv2
    aqy3 = max(aqv4, aqy2)
    aqy4 = aqx0 + aqy3
    aqy5 = max(aqy1, aqy4)
    aqy6 = bh6 + aqy5
    aqy7 = max(aqx1, aqy6)
    aqy8 = max(ai5, bd9)
    aqy9 = max(fp9, hg5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aqz2, aqz3, aqz4, aqz5, aqz6, aqz9.
    aqz0 = dq3 + aqy9
    aqz1 = max(j1, aqz0)
    aqz2 = apz6 + aqz1
    aqz3 = j1 + aqz2
    aqz4 = max(bp0, fl2)
    aqz5 = aqz3 + aqz4
    aqz6 = apz6 + aqy9
    aqz7 = apz9 + aqz1
    aqz8 = max(aqz6, aqz7)
    aqz9 = j1 + aqz8

    # Sums of side lengths: s0+s3+s4+s6+s7+s8, s0+s1+s2+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ara0, ara1, ara2, ara3, ara8, ara9.
    ara0 = o7 + if6
    ara1 = q2 + ij1
    ara2 = max(gm2, ara1)
    ara3 = max(gu9, ara2)
    ara4 = max(ara0, ara3)
    ara5 = aqz2 + ara4
    ara6 = max(aqz9, ara5)
    ara7 = aqz4 + ara6
    ara8 = max(aqz3, ara7)
    ara9 = max(bv2, fm2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arb6, arb7, arb9.
    arb0 = ara8 + ara9
    arb1 = max(aqz5, arb0)
    arb2 = eq5 + arb1
    arb3 = aqz5 + ara9
    arb4 = max(arb2, arb3)
    arb5 = max(ai5, fq3)
    arb6 = arb4 + arb5
    arb7 = aqy8 + arb6
    arb8 = arb1 + arb5
    arb9 = max(arb4, arb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arc3, arc4, arc6, arc7, arc8, arc9.
    arc0 = aqy8 + arb9
    arc1 = max(arb6, arc0)
    arc2 = aqe9 + arc1
    arc3 = max(arb7, arc2)
    arc4 = max(fd0, gm1)
    arc5 = fq3 + mv5
    arc6 = max(j1, arc5)
    arc7 = aqi4 + arc6
    arc8 = arc4 + arc7
    arc9 = gv0 + arc6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ard1, ard5, ard8, ard9.
    ard0 = mv5 + aqi4
    ard1 = max(arc9, ard0)
    ard2 = fi9 + arc4
    ard3 = max(j1, ard2)
    ard4 = ard1 + ard3
    ard5 = max(arc8, ard4)
    ard6 = ml2 + ard5
    ard7 = arc7 + ard3
    ard8 = max(ard6, ard7)
    ard9 = max(fj8, yu1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: are0, are2, are3, are6, are8, are9.
    are0 = max(ada4, ard9)
    are1 = ml2 + are0
    are2 = max(j1, are1)
    are3 = acm0 + are2
    are4 = acl7 + are2
    are5 = acm0 + are0
    are6 = max(are4, are5)
    are7 = cm5 + are6
    are8 = max(are3, are7)
    are9 = ard8 + are8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arf0, arf1, arf2, arf4, arf5, arf6, arf7, arf8, arf9.
    arf0 = max(fm1, gn3)
    arf1 = max(fj8, hj7)
    arf2 = max(adu2, arf1)
    arf3 = bc4 + arf2
    arf4 = max(j1, arf3)
    arf5 = aqc6 + arf4
    arf6 = max(t9, ea4)
    arf7 = arf5 + arf6
    arf8 = max(bc5, wh8)
    arf9 = arf7 + arf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arg0, arg8, arg9.
    arg0 = arf0 + arf9
    arg1 = aqc6 + arf2
    arg2 = max(arf4, arg1)
    arg3 = arf6 + arg2
    arg4 = max(arf5, arg3)
    arg5 = arf8 + arg4
    arg6 = max(arf7, arg5)
    arg7 = arf0 + arg6
    arg8 = max(arf9, arg7)
    arg9 = ic4 + arg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arh0, arh1, arh3, arh5, arh6, arh7, arh8, arh9.
    arh0 = max(arg0, arg9)
    arh1 = max(da2, fi9)
    arh2 = max(bp0, cz6)
    arh3 = max(arh1, arh2)
    arh4 = j0 + arh3
    arh5 = arh1 + arh2
    arh6 = max(arh4, arh5)
    arh7 = jl9 + apz5
    arh8 = fj8 + apz9
    arh9 = max(ft6, oh9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ari2, ari7, ari8, ari9.
    ari0 = apz5 + arh9
    ari1 = max(arh8, ari0)
    ari2 = max(arh7, ari1)
    ari3 = fj8 + aqz6
    ari4 = xw2 + aqy9
    ari5 = max(j1, ari4)
    ari6 = ari1 + ari5
    ari7 = max(ari3, ari6)
    ari8 = dq7 + ari7
    ari9 = aqa4 + ari5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arj5, arj7, arj9.
    arj0 = max(ari8, ari9)
    arj1 = ari2 + arj0
    arj2 = bv2 + ari2
    arj3 = max(aqa4, arj2)
    arj4 = ari7 + arj3
    arj5 = max(arj1, arj4)
    arj6 = arh6 + arj5
    arj7 = arj0 + arj3
    arj8 = arh3 + arj7
    arj9 = max(arj6, arj8)

    # Sums of side lengths: s3+s4+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ark2, ark4, ark6, ark8, ark9.
    ark0 = j1 + arj9
    ark1 = aqe3 + arj9
    ark2 = j1 + arh3
    ark3 = arj5 + ark2
    ark4 = max(ark1, ark3)
    ark5 = ef9 + ark4
    ark6 = max(ark0, ark5)
    ark7 = fo8 + arj5
    ark8 = max(arj7, ark7)
    ark9 = s9 + pu1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arl0, arl1, arl2, arl3, arl4, arl5, arl7, arl8, arl9.
    arl0 = max(y6, ark9)
    arl1 = max(ai5, du7)
    arl2 = max(fi9, arl1)
    arl3 = max(fj8, mp3)
    arl4 = max(fp9, arl3)
    arl5 = max(fu9, arl4)
    arl6 = du7 + arl5
    arl7 = max(j1, arl6)
    arl8 = arl2 + arl7
    arl9 = ga9 + arl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arm0, arm1, arm3, arm4, arm5, arm6, arm7, arm9.
    arm0 = arl0 + arl9
    arm1 = ark8 + arm0
    arm2 = ark6 + arm1
    arm3 = arh0 + arm2
    arm4 = are9 + arm3
    arm5 = arc3 + arm4
    arm6 = arg8 + arm2
    arm7 = ga6 + arl8
    arm8 = arl2 + arl5
    arm9 = max(arl7, arm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arn9.
    arn0 = ga9 + arm9
    arn1 = max(arm7, arn0)
    arn2 = arl0 + arn1
    arn3 = max(arl9, arn2)
    arn4 = ark8 + arn3
    arn5 = arj5 + arm0
    arn6 = max(arn4, arn5)
    arn7 = ark6 + arn6
    arn8 = ark4 + arm1
    arn9 = max(arn7, arn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aro7, aro8, aro9.
    aro0 = arh0 + arn9
    aro1 = max(arm6, aro0)
    aro2 = are9 + aro1
    aro3 = ard8 + are6
    aro4 = ard5 + are8
    aro5 = max(aro3, aro4)
    aro6 = arm3 + aro5
    aro7 = max(aro2, aro6)
    aro8 = aqe9 + arb7
    aro9 = bd4 + arc3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arp6, arp8, arp9.
    arp0 = max(aro8, aro9)
    arp1 = aro7 + arp0
    arp2 = max(arm5, arp1)
    arp3 = aqy7 + arp2
    arp4 = arm4 + arp0
    arp5 = fz6 + arp2
    arp6 = max(arp4, arp5)
    arp7 = aqy5 + arp6
    arp8 = max(arp3, arp7)
    arp9 = am6 + arp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arq1, arq6, arq9.
    arq0 = aqy7 + arp6
    arq1 = max(arp9, arq0)
    arq2 = d8 + r4
    arq3 = max(d8, r4)
    arq4 = ql5 + arq3
    arq5 = max(arq2, arq4)
    arq6 = yt5 + arq5
    arq7 = bd2 + arq5
    arq8 = ql5 + arq2
    arq9 = max(arq7, arq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arr0, arr1, arr5, arr6, arr7, arr8, arr9.
    arr0 = max(arq6, arq9)
    arr1 = max(bf8, wh8)
    arr2 = ara1 + arr1
    arr3 = gd2 + gn3
    arr4 = max(j1, arr3)
    arr5 = arr2 + arr4
    arr6 = v0 + arr5
    arr7 = gd2 + arr2
    arr8 = max(jl9, ara1)
    arr9 = arr4 + arr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: art2, art4, art6, art8, art9.
    art0 = max(arr7, arr9)
    art1 = v0 + art0
    art2 = max(arr5, art1)
    art3 = gg1 + art2
    art4 = max(arr6, art3)
    art5 = arr0 + art4
    art6 = yt5 + arq9
    art7 = art2 + art6
    art8 = max(art5, art7)
    art9 = d1 + art8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aru1, aru6, aru7, aru9.
    aru0 = art4 + art6
    aru1 = max(art9, aru0)
    aru2 = max(wu5, arf1)
    aru3 = gl5 + aru2
    aru4 = max(j1, aru3)
    aru5 = bc4 + aru4
    aru6 = max(gl6, aru5)
    aru7 = max(o9, z0)
    aru8 = aru4 + aru7
    aru9 = max(aru6, aru8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arv2, arv3, arv4, arv5, arv6, arv7, arv8, arv9.
    arv0 = cv2 + aru9
    arv1 = aru6 + aru7
    arv2 = max(arv0, arv1)
    arv3 = aru1 + arv2
    arv4 = max(bu4, hh2)
    arv5 = j1 + arv4
    arv6 = gq8 + arv5
    arv7 = aqd9 + arv6
    arv8 = gq6 + arv5
    arv9 = bu4 + hh2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arw0, arw2, arw6, arw9.
    arw0 = max(oh9, xl2)
    arw1 = arv4 + arw0
    arw2 = max(arv9, arw1)
    arw3 = gq8 + arw2
    arw4 = max(arv8, arw3)
    arw5 = aqd4 + arw4
    arw6 = max(arv7, arw5)
    arw7 = bc0 + arw6
    arw8 = aqd4 + arv6
    arw9 = max(arw7, arw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arx0, arx1, arx4, arx6, arx9.
    arx0 = max(d7, qo6)
    arx1 = max(abi7, arx0)
    arx2 = bx5 + arx1
    arx3 = bf1 + arx1
    arx4 = abi7 + arx0
    arx5 = max(arx3, arx4)
    arx6 = max(arx2, arx5)
    arx7 = d4 + arx6
    arx8 = bx5 + arx5
    arx9 = max(arx7, arx8)

    # Sums of side lengths: s2+s3+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ary5, ary7, ary8, ary9.
    ary0 = s2 + gu8
    ary1 = max(ny6, ary0)
    ary2 = j1 + ary1
    ary3 = ny6 + uz2
    ary4 = gr9 + ary1
    ary5 = max(ary3, ary4)
    ary6 = aqi2 + ary5
    ary7 = max(ary2, ary6)
    ary8 = arx9 + ary7
    ary9 = arw9 + ary8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: arz5, arz7, arz9.
    arz0 = arw6 + ary8
    arz1 = arx9 + ary5
    arz2 = arx6 + ary7
    arz3 = max(arz1, arz2)
    arz4 = arw9 + arz3
    arz5 = max(arz0, arz4)
    arz6 = lz9 + arz5
    arz7 = max(ary9, arz6)
    arz8 = max(d1, hg7)
    arz9 = max(d4, arz8)

    # Sums of side lengths: s0+s3+s4+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ata0, ata5, ata7, ata8, ata9.
    ata0 = arz7 + arz9
    ata1 = hg8 + aqd1
    ata2 = hg8 + aqc9
    ata3 = max(hg6, hh4)
    ata4 = aqd1 + ata3
    ata5 = max(ata2, ata4)
    ata6 = ai5 + ata5
    ata7 = max(ata1, ata6)
    ata8 = j1 + hg1
    ata9 = c2 + gd6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atb2, atb4, atb5, atb6, atb7, atb8, atb9.
    atb0 = max(ara3, ata9)
    atb1 = hg1 + atb0
    atb2 = max(j1, atb1)
    atb3 = eq5 + atb2
    atb4 = max(ata8, atb3)
    atb5 = ata7 + atb4
    atb6 = fl1 + gr7
    atb7 = max(uz2, atb6)
    atb8 = j1 + atb7
    atb9 = ad3 + gr7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atc4, atc5, atc6, atc9.
    atc0 = aqy9 + atb7
    atc1 = max(atb9, atc0)
    atc2 = aqi2 + atc1
    atc3 = max(atb8, atc2)
    atc4 = fx8 + atc3
    atc5 = atb5 + atc4
    atc6 = ata0 + atc5
    atc7 = fx8 + atc1
    atc8 = fx6 + atc3
    atc9 = max(atc7, atc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atd6, atd9.
    atd0 = atb5 + atc9
    atd1 = ata7 + atb2
    atd2 = ata5 + atb4
    atd3 = max(atd1, atd2)
    atd4 = atc4 + atd3
    atd5 = max(atd0, atd4)
    atd6 = ata0 + atd5
    atd7 = arz5 + arz9
    atd8 = max(arz7, atd7)
    atd9 = atc5 + atd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ate0, ate2, ate6, ate7, ate9.
    ate0 = max(atd6, atd9)
    ate1 = bd2 + ate0
    ate2 = max(atc6, ate1)
    ate3 = max(ar8, bf7)
    ate4 = fi9 + ate3
    ate5 = max(rr1, ate4)
    ate6 = arf8 + ate5
    ate7 = j1 + ate6
    ate8 = arf8 + ate3
    ate9 = max(ate5, ate8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atf4, atf6, atf7, atf8, atf9.
    atf0 = j1 + ate9
    atf1 = max(fj8, jl9)
    atf2 = max(fo1, atf1)
    atf3 = ate6 + atf2
    atf4 = max(atf0, atf3)
    atf5 = bx5 + atf4
    atf6 = max(ate7, atf5)
    atf7 = max(bd2, eu7)
    atf8 = max(bd9, lz9)
    atf9 = atf7 + atf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atg3, atg4, atg7, atg8, atg9.
    atg0 = gn4 + atf9
    atg1 = max(atf7, atf8)
    atg2 = gn4 + atg1
    atg3 = max(atf9, atg2)
    atg4 = max(eo4, ic4)
    atg5 = atg3 + atg4
    atg6 = max(atg0, atg5)
    atg7 = ii0 + atg6
    atg8 = atf6 + atg7
    atg9 = ih6 + atg6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ath5, ath6, ath8, ath9.
    ath0 = ii0 + atg3
    ath1 = max(atg9, ath0)
    ath2 = atf6 + ath1
    ath3 = atf4 + atg7
    ath4 = max(ath2, ath3)
    ath5 = max(al3, bf1)
    ath6 = max(bd4, ath5)
    ath7 = ath4 + ath6
    ath8 = max(atg8, ath7)
    ath9 = hb3 + ath8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ati1, ati2, ati3, ati7, ati9.
    ati0 = atg8 + ath6
    ati1 = max(ath9, ati0)
    ati2 = ate2 + ati1
    ati3 = max(bf8, ark9)
    ati4 = max(d1, bc0)
    ati5 = ad3 + ati4
    ati6 = arc4 + ati4
    ati7 = max(j1, ati6)
    ati8 = a8 + ati7
    ati9 = max(ati5, ati8)

    # Sums of side lengths: s0+s1+s1+s2+s2+s3+s4+s5+s6+s6+s7+s8+s9+s10+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atj2, atj4, atj6, atj7, atj8, atj9.
    atj0 = fb7 + ati9
    atj1 = dj9 + ati7
    atj2 = max(ati9, atj1)
    atj3 = ml2 + atj2
    atj4 = max(atj0, atj3)
    atj5 = max(ad4, fd0)
    atj6 = max(ada5, atj5)
    atj7 = ar3 + akf8
    atj8 = atj6 + atj7
    atj9 = ada5 + atj5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atk4, atk5, atk8, atk9.
    atk0 = apy5 + atj6
    atk1 = max(atj9, atk0)
    atk2 = arr1 + atk1
    atk3 = gn3 + atk2
    atk4 = max(atj8, atk3)
    atk5 = max(mb0, aoe8)
    atk6 = t9 + atk5
    atk7 = mb0 + aoe8
    atk8 = max(atk6, atk7)
    atk9 = atk4 + atk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atl4, atl7, atl8, atl9.
    atl0 = arr1 + atj8
    atl1 = bf1 + atk4
    atl2 = max(atl0, atl1)
    atl3 = atk5 + atl2
    atl4 = max(atk9, atl3)
    atl5 = h8 + atl4
    atl6 = atk8 + atl2
    atl7 = max(atl5, atl6)
    atl8 = max(fu9, od0)
    atl9 = max(r4, gg1)

    # Sums of side lengths: s3+s5+s6+s8+s9+s10, s0+s3+s4+s5+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atm0, atm1, atm7, atm9.
    atm0 = s5 + ar8
    atm1 = eo4 + atm0
    atm2 = max(gl7, atm0)
    atm3 = ef9 + atm2
    atm4 = max(atm1, atm3)
    atm5 = atl9 + atm4
    atm6 = atl9 + atm2
    atm7 = max(atm4, atm6)
    atm8 = gn3 + atm7
    atm9 = max(atm5, atm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atn3, atn4, atn5, atn6, atn9.
    atn0 = max(aj4, atm0)
    atn1 = fi9 + atn0
    atn2 = max(atm1, atn1)
    atn3 = hg8 + atn2
    atn4 = atm9 + atn3
    atn5 = atl8 + atn4
    atn6 = hg8 + atn0
    atn7 = hf9 + arw0
    atn8 = max(hh4, atn7)
    atn9 = atn2 + atn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ato6, ato8, ato9.
    ato0 = max(atn6, atn9)
    ato1 = atm9 + ato0
    ato2 = atm7 + atn3
    ato3 = max(ato1, ato2)
    ato4 = max(j0, bd2)
    ato5 = atl8 + ato4
    ato6 = max(j1, ato5)
    ato7 = ato3 + ato6
    ato8 = max(atn5, ato7)
    ato9 = max(lz9, ahx1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atp5, atp6, atp9.
    atp0 = go4 + ato9
    atp1 = max(yb0, atp0)
    atp2 = max(fk6, aqw2)
    atp3 = r4 + atp2
    atp4 = max(jt0, atp3)
    atp5 = atp1 + atp4
    atp6 = ato8 + atp5
    atp7 = go4 + atp4
    atp8 = atp1 + atp2
    atp9 = max(atp7, atp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atq2, atq5, atq6, atq7, atq8, atq9.
    atq0 = atn4 + ato6
    atq1 = atp9 + atq0
    atq2 = max(atp6, atq1)
    atq3 = dq7 + atq2
    atq4 = atp5 + atq0
    atq5 = max(atq3, atq4)
    atq6 = atl7 + atq5
    atq7 = atj4 + atq6
    atq8 = ati3 + atq7
    atq9 = ati2 + atq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atr3, atr9.
    atr0 = ate2 + ath8
    atr1 = ate0 + ati1
    atr2 = max(atr0, atr1)
    atr3 = atq8 + atr2
    atr4 = atj2 + atq6
    atr5 = atl7 + atq2
    atr6 = atl4 + atq5
    atr7 = max(atr5, atr6)
    atr8 = atj4 + atr7
    atr9 = max(atr4, atr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: att3, att5, att6, att8, att9.
    att0 = ati3 + atr9
    att1 = max(atq7, att0)
    att2 = ati2 + att1
    att3 = max(atr3, att2)
    att4 = fz6 + att3
    att5 = max(atq9, att4)
    att6 = q1 + ke7
    att7 = q1 + jx2
    att8 = max(p7, att7)
    att9 = kf8 + att8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atu0, atu3, atu5, atu6, atu7, atu9.
    atu0 = max(att6, att9)
    atu1 = j1 + ado4
    atu2 = ado4 + aqc8
    atu3 = max(j1, atu2)
    atu4 = gn3 + atu3
    atu5 = max(atu1, atu4)
    atu6 = max(v0, bd2)
    atu7 = max(r4, al5)
    atu8 = atu7 + atu7
    atu9 = max(z4, atu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atv2, atv3, atv9.
    atv0 = atu6 + atu9
    atv1 = z7 + atv0
    atv2 = atu5 + atv1
    atv3 = atu0 + atv2
    atv4 = atu6 + atu7
    atv5 = max(atu9, atv4)
    atv6 = atu5 + atv5
    atv7 = z7 + atv6
    atv8 = atu3 + atv1
    atv9 = max(atv7, atv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atw5, atw8, atw9.
    atw0 = ke7 + att8
    atw1 = atv9 + atw0
    atw2 = max(atv3, atw1)
    atw3 = bt6 + atw2
    atw4 = atv2 + atw0
    atw5 = max(atw3, atw4)
    atw6 = z5 + atw5
    atw7 = z7 + atw2
    atw8 = max(atw6, atw7)
    atw9 = max(f9, o9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atx2, atx7, atx9.
    atx0 = max(ak5, aoe8)
    atx1 = atw9 + atx0
    atx2 = ao2 + atx1
    atx3 = max(atw9, atx0)
    atx4 = ao2 + atx3
    atx5 = ap8 + atx1
    atx6 = max(atx4, atx5)
    atx7 = max(al3, al5)
    atx8 = atx6 + atx7
    atx9 = max(atx2, atx8)

    # Sums of side lengths: s0+s3+s4+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aty2, aty3, aty7, aty8, aty9.
    aty0 = bc0 + atx9
    aty1 = atx2 + atx7
    aty2 = max(aty0, aty1)
    aty3 = max(j0, dq7)
    aty4 = k4 + ata9
    aty5 = max(o9, al3)
    aty6 = am7 + aty5
    aty7 = max(aty4, aty6)
    aty8 = aty3 + aty7
    aty9 = in2 + aty8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: atz0, atz1, atz2, atz3, atz8, atz9.
    atz0 = aty2 + aty9
    atz1 = max(b6, aqi2)
    atz2 = atz0 + atz1
    atz3 = atw8 + atz2
    atz4 = am7 + aty3
    atz5 = max(aty7, atz4)
    atz6 = in2 + atz5
    atz7 = max(aty8, atz6)
    atz8 = aty2 + atz7
    atz9 = atx9 + aty9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aua7, aua8, aua9.
    aua0 = max(atz8, atz9)
    aua1 = atz1 + aua0
    aua2 = max(atz0, aua1)
    aua3 = ai5 + atw8
    aua4 = z7 + atw5
    aua5 = max(aua3, aua4)
    aua6 = aua2 + aua5
    aua7 = max(atz3, aua6)
    aua8 = bh6 + aua7
    aua9 = atz2 + aua5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aub1, aub2, aub6, aub9.
    aub0 = max(aua8, aua9)
    aub1 = att5 + aub0
    aub2 = arv3 + aub1
    aub3 = att5 + aua7
    aub4 = att3 + aub0
    aub5 = max(aub3, aub4)
    aub6 = arv3 + aub5
    aub7 = aru1 + aru9
    aub8 = art8 + arv2
    aub9 = max(aub7, aub8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auc1, auc3, auc4, auc7, auc8, auc9.
    auc0 = aub1 + aub9
    auc1 = max(aub6, auc0)
    auc2 = b6 + auc1
    auc3 = max(aub2, auc2)
    auc4 = max(bh6, dd7)
    auc5 = fi9 + aqg1
    auc6 = max(aqe8, auc5)
    auc7 = j1 + auc6
    auc8 = amr4 + auc7
    auc9 = arl3 + auc6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aud3, aud5, aud6, aud7, aud8, aud9.
    aud0 = j1 + aqg1
    aud1 = max(auc9, aud0)
    aud2 = amr4 + aud1
    aud3 = max(auc7, aud2)
    aud4 = z0 + aud3
    aud5 = max(auc8, aud4)
    aud6 = max(al3, be8)
    aud7 = aud5 + aud6
    aud8 = max(z0, bp0)
    aud9 = aud7 + aud8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aue6, aue8, aue9.
    aue0 = auc4 + aud9
    aue1 = aud3 + aud6
    aue2 = max(aud5, aue1)
    aue3 = aud8 + aue2
    aue4 = max(aud7, aue3)
    aue5 = auc4 + aue4
    aue6 = max(aud9, aue5)
    aue7 = aj3 + aue6
    aue8 = max(aue0, aue7)
    aue9 = max(bl2, dw0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auf0, auf2, auf4, auf6, auf7, auf8, auf9.
    auf0 = aud8 + aue9
    auf1 = hv5 + auf0
    auf2 = max(aud8, aue9)
    auf3 = hv5 + auf2
    auf4 = max(auf0, auf3)
    auf5 = bx5 + auf4
    auf6 = max(auf1, auf5)
    auf7 = max(fl4, fo8)
    auf8 = auf6 + auf7
    auf9 = max(bl2, fa5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aug3, aug5, aug6, aug7, aug8, aug9.
    aug0 = j1 + auf9
    aug1 = max(fu9, ua3)
    aug2 = auf9 + aug1
    aug3 = max(j1, aug2)
    aug4 = dq4 + aug3
    aug5 = max(aug0, aug4)
    aug6 = max(d4, bd4)
    aug7 = aug5 + aug6
    aug8 = max(dt1, ark9)
    aug9 = aug7 + aug8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auh0, auh1, auh4, auh9.
    auh0 = auf8 + aug9
    auh1 = aue8 + auh0
    auh2 = auf4 + auf7
    auh3 = max(auf6, auh2)
    auh4 = aug9 + auh3
    auh5 = aug3 + aug6
    auh6 = max(aug5, auh5)
    auh7 = aug8 + auh6
    auh8 = max(aug7, auh7)
    auh9 = auf8 + auh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aui3, aui5, aui6, aui7, aui8, aui9.
    aui0 = max(auh4, auh9)
    aui1 = aue8 + aui0
    aui2 = aue6 + auh0
    aui3 = max(aui1, aui2)
    aui4 = ac2 + aui3
    aui5 = max(auh1, aui4)
    aui6 = auc3 + aui5
    aui7 = arq1 + aui6
    aui8 = aql7 + aui7
    aui9 = aqc3 + aql6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auj2, auj9.
    auj0 = aqc5 + aql3
    auj1 = max(aui9, auj0)
    auj2 = aui7 + auj1
    auj3 = arp8 + aui6
    auj4 = auc3 + aui3
    auj5 = auc1 + aui5
    auj6 = max(auj4, auj5)
    auj7 = arq1 + auj6
    auj8 = max(auj3, auj7)
    auj9 = aql7 + auj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auk0, auk2, auk5, auk6, auk9.
    auk0 = max(auj2, auj9)
    auk1 = a6 + auk0
    auk2 = max(aui8, auk1)
    auk3 = max(ac1, bd2)
    auk4 = max(gg6, jl7)
    auk5 = auk3 + auk4
    auk6 = max(am8, dj9)
    auk7 = max(auk3, auk4)
    auk8 = auk6 + auk7
    auk9 = max(auk5, auk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aul6, aul8, aul9.
    aul0 = max(g4, ajj5)
    aul1 = auk9 + aul0
    aul2 = auk5 + auk6
    aul3 = arh1 + auk9
    aul4 = max(aul2, aul3)
    aul5 = max(aul1, aul4)
    aul6 = max(be5, fa5)
    aul7 = aul5 + aul6
    aul8 = aul0 + aul4
    aul9 = max(aul7, aul8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aum6, aum8, aum9.
    aum0 = ge9 + aul9
    aum1 = aul6 + aul8
    aum2 = max(aum0, aum1)
    aum3 = auk2 + aum2
    aum4 = auk0 + aum2
    aum5 = auk2 + aul9
    aum6 = max(aum4, aum5)
    aum7 = c1 + aum6
    aum8 = max(aum3, aum7)
    aum9 = max(if6, kd4)

    # Sums of side lengths: s0+s1+s2+s4+s8+s9, s1+s2+s3+s4+s5+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aun0, aun1, aun2, aun6, aun7, aun8, aun9.
    aun0 = max(z0, aum9)
    aun1 = c1 + bf7
    aun2 = bn9 + fj6
    aun3 = max(aun1, aun2)
    aun4 = cl2 + aun3
    aun5 = max(j1, aun4)
    aun6 = auf0 + aun5
    aun7 = fy9 + aun6
    aun8 = auf0 + aun3
    aun9 = auf2 + aun5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auo5, auo7, auo8, auo9.
    auo0 = max(aun8, aun9)
    auo1 = fy9 + ii4
    auo2 = max(fz1, auo1)
    auo3 = auo0 + auo2
    auo4 = max(aun7, auo3)
    auo5 = eq1 + auo4
    auo6 = aun6 + auo2
    auo7 = max(auo5, auo6)
    auo8 = j1 + auo7
    auo9 = max(if6, aof5)

    # Sums of side lengths: s0+s1+s2+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aup2, aup4, aup6, aup7, aup8, aup9.
    aup0 = dw5 + auo5
    aup1 = b4 + d3
    aup2 = max(fj8, aup1)
    aup3 = auo7 + aup2
    aup4 = max(aup0, aup3)
    aup5 = auo9 + aup4
    aup6 = max(auo8, aup5)
    aup7 = gt3 + qc4
    aup8 = gu1 + qc4
    aup9 = max(gt3, aup8)

    # Sums of side lengths: s0+s1+s2+s4+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auq1, auq4, auq6, auq7, auq8, auq9.
    auq0 = be8 + aup9
    auq1 = max(aup7, auq0)
    auq2 = qd1 + auq1
    auq3 = qd1 + aup9
    auq4 = max(auq1, auq3)
    auq5 = hl5 + auq4
    auq6 = max(auq2, auq5)
    auq7 = s0 + aqh6
    auq8 = max(ar0, auq7)
    auq9 = max(wk4, auq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aur0, aur1, aur2, aur3, aur4, aur9.
    aur0 = j1 + auq9
    aur1 = max(w2, bf8)
    aur2 = aur0 + aur1
    aur3 = max(c9, ark9)
    aur4 = wk4 + auq8
    aur5 = max(gf1, ada5)
    aur6 = auq9 + aur5
    aur7 = max(aur4, aur6)
    aur8 = aur1 + aur7
    aur9 = max(aur0, aur8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aut1, aut3, aut6, aut8, aut9.
    aut0 = aur3 + aur9
    aut1 = max(aur2, aut0)
    aut2 = qu6 + aup7
    aut3 = max(og6, ada5)
    aut4 = gt3 + aut3
    aut5 = qu6 + aup8
    aut6 = max(aut4, aut5)
    aut7 = pc0 + aut6
    aut8 = max(aut2, aut7)
    aut9 = max(h6, o6)

    # Sums of side lengths: s3+s5+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auu1, auu2, auu3, auu4, auu6, auu8, auu9.
    auu0 = t9 + aut9
    auu1 = max(z4, auu0)
    auu2 = aut8 + auu1
    auu3 = aut1 + auu2
    auu4 = auq6 + auu3
    auu5 = c4 + da1
    auu6 = arr6 + auu5
    auu7 = art2 + auu5
    auu8 = max(arr6, auu7)
    auu9 = h7 + auu8

    # Sums of side lengths: s1+s2+s3+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auv0, auv1, auv3, auv4, auv5, auv6, auv7, auv8, auv9.
    auv0 = max(auu6, auu9)
    auv1 = max(fu6, gf0)
    auv2 = wh8 + auv1
    auv3 = max(j1, auv2)
    auv4 = max(fa5, mh9)
    auv5 = j1 + auv4
    auv6 = auv3 + auv5
    auv7 = auv1 + auv5
    auv8 = max(fj8, auq7)
    auv9 = o7 + ol4

    # Sums of side lengths: s1+s2+s4+s6, s0+s1+s2+s4+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auw5, auw7, auw8, auw9.
    auw0 = max(aut3, auv9)
    auw1 = max(auv8, auw0)
    auw2 = auv4 + auw1
    auw3 = max(j1, auw2)
    auw4 = auv3 + auw3
    auw5 = max(auv7, auw4)
    auw6 = nc1 + auw5
    auw7 = max(auv6, auw6)
    auw8 = s2 + l2
    auw9 = s0 + auw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aux2, aux3, aux4, aux6, aux7, aux8, aux9.
    aux0 = max(fu9, auw9)
    aux1 = max(ri9, aux0)
    aux2 = max(og6, ri8)
    aux3 = max(ft6, aux2)
    aux4 = max(aux1, aux3)
    aux5 = bd2 + aux4
    aux6 = max(j1, aux5)
    aux7 = auw7 + aux6
    aux8 = auv0 + aux7
    aux9 = auu4 + aux8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auy6, auy7, auy8, auy9.
    auy0 = auw7 + aux4
    auy1 = auw5 + aux6
    auy2 = max(auy0, auy1)
    auy3 = auv0 + auy2
    auy4 = auu8 + aux7
    auy5 = max(auy3, auy4)
    auy6 = auu4 + auy5
    auy7 = auq4 + auu3
    auy8 = aur9 + auu2
    auy9 = aut8 + aut9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: auz1, auz8, auz9.
    auz0 = aut6 + auu1
    auz1 = max(auy9, auz0)
    auz2 = aut1 + auz1
    auz3 = max(auy8, auz2)
    auz4 = auq6 + auz3
    auz5 = max(auy7, auz4)
    auz6 = aux8 + auz5
    auz7 = max(auy6, auz6)
    auz8 = max(mw1, atm0)
    auz9 = auz7 + auz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ava0, ava3, ava4, ava5, ava6, ava7, ava9.
    ava0 = max(aux9, auz9)
    ava1 = o6 + ava0
    ava2 = aux9 + auz8
    ava3 = max(ava1, ava2)
    ava4 = max(k8, ajk4)
    ava5 = max(ad2, wk4)
    ava6 = max(of0, ava5)
    ava7 = max(fj8, ava6)
    ava8 = ark9 + ava7
    ava9 = max(j1, ava8)

    # Sums of side lengths: s0+s3+s4+s5+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avb1, avb2, avb5, avb7, avb9.
    avb0 = ml2 + ada7
    avb1 = max(j1, avb0)
    avb2 = ad5 + fz7
    avb3 = max(hg5, avb2)
    avb4 = max(xl2, avb3)
    avb5 = j1 + avb4
    avb6 = xl2 + avb3
    avb7 = max(ad2, fj5)
    avb8 = avb4 + avb7
    avb9 = max(avb6, avb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avc1, avc2, avc3, avc4, avc5, avc7, avc9.
    avc0 = bd2 + avb9
    avc1 = max(avb5, avc0)
    avc2 = avb1 + avc1
    avc3 = ava9 + avc2
    avc4 = ava4 + avc3
    avc5 = max(oh9, ata9)
    avc6 = kd4 + avc5
    avc7 = max(ad3, avc6)
    avc8 = max(ali3, auv8)
    avc9 = max(ada6, avc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avd3, avd7, avd8, avd9.
    avd0 = ii4 + avc9
    avd1 = max(j1, avd0)
    avd2 = avc7 + avd1
    avd3 = t9 + avd2
    avd4 = max(avc5, auq7)
    avd5 = avd4 + avd0
    avd6 = t9 + avd5
    avd7 = max(avd2, avd6)
    avd8 = max(eg0, iv3)
    avd9 = avd7 + avd8

    # Sums of side lengths: s4+s5+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ave0, ave1, ave2, ave5, ave6, ave8, ave9.
    ave0 = max(avd3, avd9)
    ave1 = s9 + z2
    ave2 = max(be8, ave1)
    ave3 = cm5 + ave2
    ave4 = ave2 + ave2
    ave5 = max(z4, ave4)
    ave6 = max(ave3, ave5)
    ave7 = t9 + ave6
    ave8 = cm5 + ave5
    ave9 = max(ave7, ave8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avf3, avf6, avf9.
    avf0 = max(fo8, pn9)
    avf1 = max(h7, kd4)
    avf2 = avf0 + avf1
    avf3 = max(w2, au0)
    avf4 = avf0 + avf3
    avf5 = max(atm1, avf4)
    avf6 = max(avf2, avf5)
    avf7 = lz9 + avf6
    avf8 = avf1 + avf5
    avf9 = max(avf7, avf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avg0, avg1, avg4, avg6, avg7, avg8, avg9.
    avg0 = ave9 + avf9
    avg1 = max(xl2, auv9)
    avg2 = max(ada5, ara1)
    avg3 = max(ri9, avg2)
    avg4 = max(avg1, avg3)
    avg5 = nc1 + avg4
    avg6 = max(j1, avg5)
    avg7 = j1 + aqq1
    avg8 = j1 + aqc8
    avg9 = max(fj8, hg5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avh2, avh4, avh5, avh6, avh7, avh8, avh9.
    avh0 = max(atb6, avg9)
    avh1 = aqq1 + avh0
    avh2 = max(avg8, avh1)
    avh3 = bd2 + avh2
    avh4 = max(avg7, avh3)
    avh5 = are2 + avh4
    avh6 = avg6 + avh5
    avh7 = avg0 + avh6
    avh8 = ave0 + avh7
    avh9 = avc4 + avh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avi0, avi4, avi7, avi8, avi9.
    avi0 = avd7 + avh7
    avi1 = avg4 + avh5
    avi2 = are2 + avh2
    avi3 = are0 + avh4
    avi4 = max(avi2, avi3)
    avi5 = avg6 + avi4
    avi6 = max(avi1, avi5)
    avi7 = avg0 + avi6
    avi8 = ave9 + avf6
    avi9 = ave6 + avf9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avj5, avj6, avj9.
    avj0 = max(avi8, avi9)
    avj1 = avh6 + avj0
    avj2 = max(avi7, avj1)
    avj3 = ave0 + avj2
    avj4 = max(avi0, avj3)
    avj5 = avc4 + avj4
    avj6 = ava7 + avc2
    avj7 = ada7 + avc1
    avj8 = avb1 + avb9
    avj9 = max(avj7, avj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avk5, avk7, avk8, avk9.
    avk0 = ava9 + avj9
    avk1 = max(avj6, avk0)
    avk2 = ava4 + avk1
    avk3 = max(avc3, avk2)
    avk4 = avh8 + avk3
    avk5 = max(avj5, avk4)
    avk6 = fz6 + avk5
    avk7 = max(avh9, avk6)
    avk8 = ava3 + avk7
    avk9 = aup6 + avk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avl0, avl8, avl9.
    avl0 = aun0 + avk9
    avl1 = aup4 + avk8
    avl2 = ava3 + avk5
    avl3 = ava0 + avk7
    avl4 = max(avl2, avl3)
    avl5 = aup6 + avl4
    avl6 = max(avl1, avl5)
    avl7 = aun0 + avl6
    avl8 = max(avk9, avl7)
    avl9 = eo4 + avl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avm0, avm1, avm5, avm6, avm8, avm9.
    avm0 = max(avl0, avl9)
    avm1 = max(a6, ax5)
    avm2 = gn3 + aup2
    avm3 = max(j1, avm2)
    avm4 = aof5 + avm3
    avm5 = max(atj7, avm4)
    avm6 = rp3 + avm5
    avm7 = cv4 + rp3
    avm8 = max(ro9, avm7)
    avm9 = avm3 + avm8

    # Sums of side lengths: s1+s2+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avn2, avn3, avn4, avn5, avn6, avn7, avn8, avn9.
    avn0 = max(avm6, avm9)
    avn1 = bd4 + avn0
    avn2 = avm5 + avm8
    avn3 = max(avn1, avn2)
    avn4 = d8 + gf4
    avn5 = i3 + y5
    avn6 = max(bp0, lz9)
    avn7 = max(avn5, avn6)
    avn8 = max(d8, gf4)
    avn9 = avn7 + avn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avo3, avo7, avo9.
    avo0 = max(avn4, avn9)
    avo1 = he9 + avo0
    avo2 = avn4 + avn7
    avo3 = max(avo1, avo2)
    avo4 = avn3 + avo3
    avo5 = ai5 + avn3
    avo6 = bd4 + avn2
    avo7 = max(avo5, avo6)
    avo8 = avo0 + avo7
    avo9 = max(avo4, avo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avp2, avp4, avp5, avp7, avp8, avp9.
    avp0 = avm1 + avo9
    avp1 = avo3 + avo7
    avp2 = max(avp0, avp1)
    avp3 = max(fj8, ud0)
    avp4 = max(fu6, avp3)
    avp5 = max(z0, ai5)
    avp6 = avp4 + avp5
    avp7 = max(j1, avp6)
    avp8 = max(cz6, gx0)
    avp9 = avp7 + avp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avq2, avq4, avq5, avq6, avq7, avq9.
    avq0 = avp4 + avp8
    avq1 = max(avp7, avq0)
    avq2 = max(fa5, nc1)
    avq3 = avq1 + avq2
    avq4 = max(avp9, avq3)
    avq5 = max(am8, bd2)
    avq6 = max(bf7, avq5)
    avq7 = max(ft6, abn8)
    avq8 = bl2 + avq7
    avq9 = max(j1, avq8)

    # Sums of side lengths: s1+s2+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avr1, avr4, avr6, avr8, avr9.
    avr0 = go2 + lk9
    avr1 = max(iu7, ara0)
    avr2 = arh1 + avr1
    avr3 = max(ad3, avr2)
    avr4 = max(avr0, avr3)
    avr5 = lz9 + avr4
    avr6 = s1 + an2
    avr7 = avr3 + avr6
    avr8 = max(avr5, avr7)
    avr9 = avq9 + avr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avt5, avt8, avt9.
    avt0 = max(bd4, bg6)
    avt1 = avq7 + avr8
    avt2 = avq9 + avr4
    avt3 = max(avt1, avt2)
    avt4 = avt0 + avt3
    avt5 = max(avr9, avt4)
    avt6 = avq6 + avt5
    avt7 = avr9 + avt0
    avt8 = max(avt6, avt7)
    avt9 = avq4 + avt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avu2, avu7, avu8, avu9.
    avu0 = avp9 + avq2
    avu1 = avt5 + avu0
    avu2 = max(avt9, avu1)
    avu3 = ge9 + avu2
    avu4 = avt8 + avu0
    avu5 = max(avu3, avu4)
    avu6 = avp2 + avu5
    avu7 = avm0 + avu6
    avu8 = avl8 + avu6
    avu9 = avo9 + avu5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avv3, avv5, avv7, avv8, avv9.
    avv0 = avp2 + avu2
    avv1 = max(avu9, avv0)
    avv2 = avm0 + avv1
    avv3 = max(avu8, avv2)
    avv4 = l1 + avv3
    avv5 = max(avu7, avv4)
    avv6 = max(a6, e8)
    avv7 = max(l1, avv6)
    avv8 = aqr3 + atu9
    avv9 = aqr1 + atu9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avw1, avw3, avw5, avw6, avw8, avw9.
    avw0 = aqr3 + atu7
    avw1 = max(avv9, avw0)
    avw2 = r9 + avw1
    avw3 = max(avv8, avw2)
    avw4 = bt6 + jt8
    avw5 = max(jt5, avw4)
    avw6 = avw3 + avw5
    avw7 = atw9 + avw6
    avw8 = ako3 + avw7
    avw9 = ako0 + avw7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avx7, avx9.
    avx0 = jt8 + avw3
    avx1 = avw1 + avw5
    avx2 = max(avx0, avx1)
    avx3 = atw9 + avx2
    avx4 = max(avw6, avx3)
    avx5 = ako3 + avx4
    avx6 = max(avw9, avx5)
    avx7 = max(d7, hk4)
    avx8 = avx6 + avx7
    avx9 = max(avw8, avx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avy2, avy5, avy8, avy9.
    avy0 = b6 + avx9
    avy1 = avw8 + avx7
    avy2 = max(avy0, avy1)
    avy3 = aga3 + aqn0
    avy4 = max(aqn2, avy3)
    avy5 = avy2 + avy4
    avy6 = bt6 + avy4
    avy7 = aga3 + aqn2
    avy8 = max(avy6, avy7)
    avy9 = avx9 + avy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: avz1, avz2, avz5, avz6, avz8, avz9.
    avz0 = max(avy5, avy9)
    avz1 = max(o3, dw0)
    avz2 = ave8 + avz1
    avz3 = avz0 + avz2
    avz4 = ave6 + avz1
    avz5 = max(ave8, avz4)
    avz6 = avy2 + avy8
    avz7 = avz5 + avz6
    avz8 = max(avz3, avz7)
    avz9 = tv2 + avb7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awa0, awa1, awa2, awa4, awa5, awa6, awa7, awa8, awa9.
    awa0 = max(j1, avz9)
    awa1 = hp5 + awa0
    awa2 = max(bx7, wh8)
    awa3 = alf3 + awa2
    awa4 = max(o4, awa3)
    awa5 = cq0 + awa4
    awa6 = ql0 + awa5
    awa7 = awa1 + awa6
    awa8 = avz8 + awa7
    awa9 = hp7 + awa0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awb6, awb8, awb9.
    awb0 = hp5 + avb7
    awb1 = max(awa9, awb0)
    awb2 = awa6 + awb1
    awb3 = cq0 + awa2
    awb4 = max(awa4, awb3)
    awb5 = ql0 + awb4
    awb6 = max(awa5, awb5)
    awb7 = awa1 + awb6
    awb8 = max(awb2, awb7)
    awb9 = avz2 + avz6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awc1, awc3, awc4, awc5, awc8, awc9.
    awc0 = awb8 + awb9
    awc1 = max(awa8, awc0)
    awc2 = max(z0, z3)
    awc3 = aqo4 + aqr5
    awc4 = awc2 + awc3
    awc5 = max(aqo4, aqr5)
    awc6 = awc2 + awc5
    awc7 = max(awc3, awc6)
    awc8 = max(cd5, dg4)
    awc9 = awc7 + awc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awd0, awd1, awd4, awd5, awd6, awd7, awd9.
    awd0 = max(awc4, awc9)
    awd1 = max(aj2, cv1)
    awd2 = max(j9, alf3)
    awd3 = awd1 + awd2
    awd4 = max(j1, awd3)
    awd5 = max(bt5, aof5)
    awd6 = max(eq6, fa5)
    awd7 = awd5 + awd6
    awd8 = awd6 + awd6
    awd9 = max(z4, awd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awe0, awe3, awe5, awe6, awe9.
    awe0 = max(awd7, awd9)
    awe1 = r9 + awe0
    awe2 = awd5 + awd9
    awe3 = max(awe1, awe2)
    awe4 = awa6 + awe3
    awe5 = awd4 + awe4
    awe6 = awd0 + awe5
    awe7 = awa6 + awd1
    awe8 = awb6 + awd4
    awe9 = max(awe7, awe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awf3, awf6, awf9.
    awf0 = awc4 + awc8
    awf1 = awe9 + awf0
    awf2 = awe3 + awf1
    awf3 = max(awe6, awf2)
    awf4 = r9 + awf3
    awf5 = awe5 + awf0
    awf6 = max(awf4, awf5)
    awf7 = mb5 + awa6
    awf8 = ma8 + awb6
    awf9 = max(awf7, awf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awg2, awg3, awg5, awg7, awg9.
    awg0 = b0 + awf9
    awg1 = ma8 + awa6
    awg2 = max(awg0, awg1)
    awg3 = max(og6, ud0)
    awg4 = kd7 + awg3
    awg5 = max(dw0, fb7)
    awg6 = awg3 + awg5
    awg7 = max(j1, awg6)
    awg8 = kd5 + awg7
    awg9 = max(awg4, awg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awh2, awh4, awh7, awh8, awh9.
    awh0 = bt6 + awg9
    awh1 = kd7 + awg7
    awh2 = max(awh0, awh1)
    awh3 = max(be8, mz6)
    awh4 = max(bp9, eo5)
    awh5 = awh3 + awh4
    awh6 = max(j1, awh5)
    awh7 = max(h7, ab9)
    awh8 = awh6 + awh7
    awh9 = j1 + awh3

    # Sums of side lengths: s0+s1+s3+s4, s0+s1+s2+s3+s4.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awi0, awi3, awi4, awi5, awi6, awi7, awi8, awi9.
    awi0 = max(awh8, awh9)
    awi1 = alf3 + awi0
    awi2 = awh7 + awh9
    awi3 = max(awi1, awi2)
    awi4 = avz2 + awi3
    awi5 = awh2 + awi4
    awi6 = awg2 + awi5
    awi7 = max(bx0, ii4)
    awi8 = s0 + b0
    awi9 = s2 + awi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awj0, awj1, awj3, awj4, awj5, awj6, awj8, awj9.
    awj0 = max(kn2, awi9)
    awj1 = max(og6, awj0)
    awj2 = it1 + awj1
    awj3 = max(j1, awj2)
    awj4 = awi7 + awj3
    awj5 = awi6 + awj4
    awj6 = max(h7, dz4)
    awj7 = awj5 + awj6
    awj8 = awf6 + awj7
    awj9 = awf3 + awj7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awk2, awk3, awk9.
    awk0 = awi7 + awj1
    awk1 = max(awj3, awk0)
    awk2 = awi6 + awk1
    awk3 = awf9 + awi5
    awk4 = avz2 + awi0
    awk5 = avz5 + awi3
    awk6 = max(awk4, awk5)
    awk7 = awh2 + awk6
    awk8 = awg9 + awi4
    awk9 = max(awk7, awk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awl7, awl9.
    awl0 = awg2 + awk9
    awl1 = max(awk3, awl0)
    awl2 = awj4 + awl1
    awl3 = max(awk2, awl2)
    awl4 = awj6 + awl3
    awl5 = max(awj5, awl4)
    awl6 = awf6 + awl5
    awl7 = max(awj9, awl6)
    awl8 = eo4 + awl7
    awl9 = max(awj8, awl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awm5, awm8, awm9.
    awm0 = awc1 + awl9
    awm1 = awa7 + awb9
    awm2 = c1 + awc1
    awm3 = max(awm1, awm2)
    awm4 = awl7 + awm3
    awm5 = max(awm0, awm4)
    awm6 = avv7 + awm5
    awm7 = awl9 + awm3
    awm8 = max(awm6, awm7)
    awm9 = avv5 + awm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awn6, awn8, awn9.
    awn0 = aum8 + awm9
    awn1 = aum6 + awm9
    awn2 = avv3 + awm8
    awn3 = avv5 + awm5
    awn4 = max(awn2, awn3)
    awn5 = aum8 + awn4
    awn6 = max(awn1, awn5)
    awn7 = pu1 + awn6
    awn8 = max(awn0, awn7)
    awn9 = max(aun1, aut3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awo3, awo4, awo5, awo9.
    awo0 = max(d7, bc4)
    awo1 = awn9 + awo0
    awo2 = max(j1, awo1)
    awo3 = max(ac2, ew7)
    awo4 = max(o1, awo3)
    awo5 = awo2 + awo4
    awo6 = max(am8, aof5)
    awo7 = awo2 + awo6
    awo8 = j1 + awo0
    awo9 = max(awo7, awo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awp0, awp6, awp7, awp8, awp9.
    awp0 = max(awo5, awo9)
    awp1 = hb4 + arf6
    awp2 = max(z4, awp1)
    awp3 = hb4 + ty0
    awp4 = max(awp2, awp3)
    awp5 = du7 + awp4
    awp6 = ty0 + awp2
    awp7 = max(awp5, awp6)
    awp8 = max(dq7, ic4)
    awp9 = max(ara0, awi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awq5, awq6, awq7, awq8, awq9.
    awq0 = max(ac9, bn4)
    awq1 = s2 + awq0
    awq2 = awp9 + awq1
    awq3 = max(j1, awq2)
    awq4 = ar3 + awq0
    awq5 = max(awq3, awq4)
    awq6 = ad3 + awq5
    awq7 = oi1 + awq3
    awq8 = max(gf0, oe9)
    awq9 = max(eh5, awq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awr1, awr3, awr4, awr6, awr7, awr8, awr9.
    awr0 = awq5 + awq9
    awr1 = max(awq7, awr0)
    awr2 = ac2 + awr1
    awr3 = max(awq6, awr2)
    awr4 = max(c8, iv3)
    awr5 = max(cv4, awr4)
    awr6 = max(ax5, awr5)
    awr7 = avd8 + awr6
    awr8 = awr3 + awr7
    awr9 = dq4 + awr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awt0, awt1, awt4, awt5, awt9.
    awt0 = awp8 + awr9
    awt1 = awp7 + awt0
    awt2 = du7 + awp6
    awt3 = h8 + awp7
    awt4 = max(awt2, awt3)
    awt5 = max(avd8, awr6)
    awt6 = awr3 + awt5
    awt7 = awr1 + awr7
    awt8 = max(awt6, awt7)
    awt9 = dq4 + awt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awu4, awu7, awu8, awu9.
    awu0 = max(awr8, awt9)
    awu1 = awp8 + awu0
    awu2 = max(awr9, awu1)
    awu3 = awt4 + awu2
    awu4 = max(awt1, awu3)
    awu5 = v0 + awu4
    awu6 = awt0 + awt4
    awu7 = max(awu5, awu6)
    awu8 = awp0 + awu7
    awu9 = awo4 + awo9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awv1, awv2, awv3, awv4, awv5, awv6, awv8, awv9.
    awv0 = awu4 + awu9
    awv1 = max(awu8, awv0)
    awv2 = max(m2, avq5)
    awv3 = j1 + aur1
    awv4 = rr1 + awv3
    awv5 = max(t9, ob3)
    awv6 = max(eq4, aur1)
    awv7 = awv5 + awv6
    awv8 = max(rr1, awv7)
    awv9 = j1 + awv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aww1, aww3, aww5, aww7, aww8, aww9.
    aww0 = max(bv5, fv2)
    aww1 = rr1 + awv6
    aww2 = aww0 + aww1
    aww3 = max(awv9, aww2)
    aww4 = gg1 + aww3
    aww5 = max(awv4, aww4)
    aww6 = max(jm7, awg3)
    aww7 = max(hk0, aww6)
    aww8 = j1 + aww7
    aww9 = hk0 + aww6

    # Sums of side lengths: s0+s1+s3+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awx1, awx3, awx4, awx5, awx6, awx8, awx9.
    awx0 = awj0 + aww7
    awx1 = max(aww9, awx0)
    awx2 = it1 + awx1
    awx3 = max(aww8, awx2)
    awx4 = g3 + ad0
    awx5 = max(kg4, ko2)
    awx6 = max(awx4, awx5)
    awx7 = lf1 + akz2
    awx8 = max(db2, awx7)
    awx9 = max(ab1, cv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awy2, awy3, awy6, awy9.
    awy0 = aj6 + awx9
    awy1 = max(am5, awy0)
    awy2 = awx8 + awy1
    awy3 = awx6 + awy2
    awy4 = max(ac9, la9)
    awy5 = awx6 + awy4
    awy6 = max(j1, awy5)
    awy7 = aj6 + awx8
    awy8 = lf1 + awy1
    awy9 = max(awy7, awy8)

    # Sums of side lengths: s0+s2+s3+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: awz1, awz4, awz7, awz8, awz9.
    awz0 = awy6 + awy9
    awz1 = max(awy3, awz0)
    awz2 = max(ar7, de2)
    awz3 = da1 + awz2
    awz4 = i2 + y4
    awz5 = j9 + awz2
    awz6 = max(awz4, awz5)
    awz7 = max(awz3, awz6)
    awz8 = cv8 + awz7
    awz9 = da1 + awz6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axa1, axa3, axa7, axa9.
    axa0 = max(awz8, awz9)
    axa1 = j1 + axa0
    axa2 = j1 + awz7
    axa3 = max(hk0, aqc7)
    axa4 = max(fv2, axa3)
    axa5 = max(awx5, axa4)
    axa6 = axa0 + axa5
    axa7 = max(axa2, axa6)
    axa8 = ef6 + axa7
    axa9 = max(axa1, axa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axb3, axb6, axb7, axb8, axb9.
    axb0 = awz1 + axa9
    axb1 = awy2 + awy6
    axb2 = axa7 + axb1
    axb3 = max(axb0, axb2)
    axb4 = ae3 + axb3
    axb5 = axa9 + axb1
    axb6 = max(axb4, axb5)
    axb7 = awx3 + axb6
    axb8 = max(ac9, bu7)
    axb9 = max(w2, dq3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axc0, axc1, axc2, axc3, axc4, axc6, axc7, axc8, axc9.
    axc0 = og6 + axb9
    axc1 = z4 + ec4
    axc2 = axc0 + axc1
    axc3 = fq3 + axc2
    axc4 = max(d7, et5)
    axc5 = ec4 + anu5
    axc6 = max(z4, axc5)
    axc7 = axc0 + axc6
    axc8 = max(og6, oi1)
    axc9 = axc1 + axc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axd0, axd4, axd7, axd8, axd9.
    axd0 = max(axc7, axc9)
    axd1 = fq3 + axd0
    axd2 = max(axc2, axd1)
    axd3 = axc4 + axd2
    axd4 = max(axc3, axd3)
    axd5 = axb8 + axd4
    axd6 = axc3 + axc4
    axd7 = max(axd5, axd6)
    axd8 = iq6 + ahk5
    axd9 = max(iq6, ahk5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axe0, axe2, axe3, axe4, axe6, axe9.
    axe0 = max(fc1, it1)
    axe1 = axd9 + axe0
    axe2 = max(axd8, axe1)
    axe3 = axd7 + axe2
    axe4 = max(h7, aj5)
    axe5 = alp3 + axe4
    axe6 = max(dj3, axe5)
    axe7 = an8 + axd9
    axe8 = max(axd8, axe7)
    axe9 = aww8 + axe8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axf2, axf5, axf6, axf7, axf8, axf9.
    axf0 = an8 + axd8
    axf1 = awx1 + axf0
    axf2 = max(axe9, axf1)
    axf3 = hm1 + axf2
    axf4 = aww8 + axf0
    axf5 = max(axf3, axf4)
    axf6 = axe6 + axf5
    axf7 = max(ac9, bx0)
    axf8 = j1 + axf7
    axf9 = max(kn2, vp1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axg1, axg3, axg4, axg6, axg9.
    axg0 = axf7 + axf9
    axg1 = max(j1, axg0)
    axg2 = du7 + axg1
    axg3 = max(axf8, axg2)
    axg4 = max(d7, j3)
    axg5 = axd0 + axg4
    axg6 = max(axc2, axg5)
    axg7 = bu7 + axg6
    axg8 = axc2 + axg4
    axg9 = max(axg7, axg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axh1, axh2, axh3, axh9.
    axh0 = awi7 + axg9
    axh1 = atw9 + axh0
    axh2 = max(it1, axg4)
    axh3 = max(abn4, axh2)
    axh4 = awi7 + axg6
    axh5 = max(axg9, axh4)
    axh6 = atw9 + axh5
    axh7 = max(axh0, axh6)
    axh8 = axh3 + axh7
    axh9 = max(axh1, axh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axi0, axi2, axi3, axi4, axi5, axi7, axi9.
    axi0 = max(c1, dw4)
    axi1 = max(il5, og3)
    axi2 = max(ac5, axi1)
    axi3 = axi0 + axi2
    axi4 = aa7 + axi3
    axi5 = fj8 + axi2
    axi6 = max(v0, axi1)
    axi7 = ac5 + axi6
    axi8 = et5 + axi2
    axi9 = max(axi7, axi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axj1, axj2, axj7, axj9.
    axj0 = axi0 + axi9
    axj1 = max(axi5, axj0)
    axj2 = max(axi4, axj1)
    axj3 = k8 + mz7
    axj4 = r6 + axj3
    axj5 = max(z0, cm3)
    axj6 = r6 + axj5
    axj7 = max(axj3, axj6)
    axj8 = ac5 + axj7
    axj9 = max(axj4, axj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axk2, axk5, axk7, axk8, axk9.
    axk0 = aky1 + awg3
    axk1 = max(j1, axk0)
    axk2 = axj9 + axk1
    axk3 = awg3 + axj9
    axk4 = axj7 + axk1
    axk5 = max(axk3, axk4)
    axk6 = a3 + axk5
    axk7 = max(axk2, axk6)
    axk8 = alw0 + axk7
    axk9 = alw0 + axk5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axl4, axl5, axl8, axl9.
    axl0 = alw7 + axk7
    axl1 = max(axk9, axl0)
    axl2 = aoi0 + axl1
    axl3 = max(axk8, axl2)
    axl4 = axj2 + axl3
    axl5 = axh9 + axl4
    axl6 = axi3 + axl3
    axl7 = axj2 + axl1
    axl8 = max(axl6, axl7)
    axl9 = axh1 + axh3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axm1, axm4, axm5, axm6, axm7, axm8, axm9.
    axm0 = axl8 + axl9
    axm1 = max(axl5, axm0)
    axm2 = kd3 + axm1
    axm3 = axl4 + axl9
    axm4 = max(axm2, axm3)
    axm5 = axg3 + axm4
    axm6 = axf6 + axm5
    axm7 = axe3 + axm6
    axm8 = axb7 + axm7
    axm9 = fp8 + axm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axn1, axn2, axn6, axn9.
    axn0 = awh7 + axm9
    axn1 = aww5 + axn0
    axn2 = aww3 + axn0
    axn3 = axe6 + axf2
    axn4 = alp3 + axf5
    axn5 = max(axn3, axn4)
    axn6 = axm5 + axn5
    axn7 = axg1 + axm4
    axn8 = axg3 + axm1
    axn9 = max(axn7, axn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axo8, axo9.
    axo0 = axf6 + axn9
    axo1 = max(axn6, axo0)
    axo2 = axe3 + axo1
    axo3 = axd7 + axd9
    axo4 = axd4 + axe2
    axo5 = max(axo3, axo4)
    axo6 = axm6 + axo5
    axo7 = max(axo2, axo6)
    axo8 = axb7 + axo7
    axo9 = awx3 + axb3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axp9.
    axp0 = awx1 + axb6
    axp1 = max(axo9, axp0)
    axp2 = axm7 + axp1
    axp3 = max(axo8, axp2)
    axp4 = fp8 + axp3
    axp5 = max(axm8, axp4)
    axp6 = awh7 + axp5
    axp7 = max(axm9, axp6)
    axp8 = aww5 + axp7
    axp9 = max(axn2, axp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axq1, axq4, axq5, axq8, axq9.
    axq0 = qr9 + axp9
    axq1 = max(axn1, axq0)
    axq2 = e8 + axq1
    axq3 = qr9 + axn1
    axq4 = max(axq2, axq3)
    axq5 = max(fj8, kl2)
    axq6 = auu2 + axq5
    axq7 = j1 + auz1
    axq8 = max(axq6, axq7)
    axq9 = d9 + axq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axr0, axr1, axr2, axr4, axr5, axr7, axr9.
    axr0 = max(y6, pc0)
    axr1 = max(i2, q4)
    axr2 = max(ac2, axr1)
    axr3 = gm9 + axr2
    axr4 = max(vq7, axr3)
    axr5 = axr0 + axr4
    axr6 = max(auv8, axq5)
    axr7 = max(auv1, axr6)
    axr8 = c9 + axr7
    axr9 = max(j1, axr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axt3, axt4, axt5, axt9.
    axt0 = max(d1, gg1)
    axt1 = aup9 + axt0
    axt2 = max(aup7, axt1)
    axt3 = axr9 + axt2
    axt4 = axr5 + axt3
    axt5 = axq9 + axt4
    axt6 = aup9 + axr9
    axt7 = axr7 + axt2
    axt8 = max(axt6, axt7)
    axt9 = axr5 + axt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axu9.
    axu0 = axr0 + axr2
    axu1 = max(axr4, axu0)
    axu2 = axt3 + axu1
    axu3 = max(axt9, axu2)
    axu4 = axq9 + axu3
    axu5 = d9 + auz1
    axu6 = axq5 + axu5
    axu7 = max(axq8, axu6)
    axu8 = axt4 + axu7
    axu9 = max(axu4, axu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axv3, axv4, axv9.
    axv0 = o6 + axu9
    axv1 = max(axt5, axv0)
    axv2 = axq4 + axv1
    axv3 = awv2 + axv2
    axv4 = awv1 + axv3
    axv5 = axq4 + axu9
    axv6 = axq1 + axv1
    axv7 = max(axv5, axv6)
    axv8 = awv2 + axv7
    axv9 = max(axv2, axv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axw2, axw5, axw6, axw7, axw8, axw9.
    axw0 = awu7 + awu9
    axw1 = axv9 + axw0
    axw2 = max(axv4, axw1)
    axw3 = bl9 + axw2
    axw4 = axv3 + axw0
    axw5 = max(axw3, axw4)
    axw6 = max(j9, gd6)
    axw7 = max(bk0, bt5)
    axw8 = max(o0, anw8)
    axw9 = axw7 + axw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axx0, axx4, axx6, axx7, axx9.
    axx0 = axw6 + axw9
    axx1 = max(axw7, axw8)
    axx2 = axw6 + axx1
    axx3 = max(axw9, axx2)
    axx4 = max(bn4, cd1)
    axx5 = axx3 + axx4
    axx6 = max(axx0, axx5)
    axx7 = max(ab9, eq4)
    axx8 = bo7 + axx7
    axx9 = max(bo2, axx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axy7, axy8, axy9.
    axy0 = axx6 + axx9
    axy1 = axx0 + axx4
    axy2 = bo7 + axy1
    axy3 = max(axy0, axy2)
    axy4 = by5 + axy3
    axy5 = axx9 + axy1
    axy6 = by3 + axy5
    axy7 = max(axy4, axy6)
    axy8 = de2 + axy7
    axy9 = by5 + axy5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: axz0, axz1, axz2, axz5, axz6, axz8, axz9.
    axz0 = max(axy8, axy9)
    axz1 = max(ki7, ud0)
    axz2 = max(xl2, alh7)
    axz3 = max(qk3, axz2)
    axz4 = ov3 + axz3
    axz5 = max(ad3, axz4)
    axz6 = axz1 + axz5
    axz7 = z0 + axz1
    axz8 = max(j1, axz7)
    axz9 = axz3 + axz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aya0, aya2, aya3, aya8, aya9.
    aya0 = max(axz6, axz9)
    aya1 = aa7 + pb1
    aya2 = ave5 + aya1
    aya3 = aya0 + aya2
    aya4 = ave2 + aya1
    aya5 = max(aa7, pb1)
    aya6 = ave5 + aya5
    aya7 = max(aya4, aya6)
    aya8 = axz5 + axz8
    aya9 = aya7 + aya8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayb0, ayb2, ayb3, ayb5, ayb7, ayb8, ayb9.
    ayb0 = max(aya3, aya9)
    ayb1 = be8 + qk4
    ayb2 = max(be8, qk4)
    ayb3 = max(dw0, uf7)
    ayb4 = ayb2 + ayb3
    ayb5 = max(ayb1, ayb4)
    ayb6 = max(fz6, xw4)
    ayb7 = max(co4, ew7)
    ayb8 = ayb6 + ayb7
    ayb9 = ayb5 + ayb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayc0, ayc1, ayc2, ayc5, ayc8, ayc9.
    ayc0 = max(aj2, og6)
    ayc1 = j9 + ayc0
    ayc2 = max(j1, ayc1)
    ayc3 = km9 + ayc2
    ayc4 = kn1 + ayc0
    ayc5 = km9 + ayc0
    ayc6 = bj3 + ayc5
    ayc7 = max(ayc4, ayc6)
    ayc8 = max(ayc3, ayc7)
    ayc9 = ayb9 + ayc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayd0, ayd5, ayd8, ayd9.
    ayd0 = ayb0 + ayc9
    ayd1 = ayb9 + ayc5
    ayd2 = ayb2 + ayb8
    ayd3 = max(aci6, ayb7)
    ayd4 = ayb5 + ayd3
    ayd5 = max(ayd2, ayd4)
    ayd6 = ayc8 + ayd5
    ayd7 = max(ayd1, ayd6)
    ayd8 = aya2 + aya8
    ayd9 = ayd7 + ayd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aye4, aye6, aye8, aye9.
    aye0 = max(ayd0, ayd9)
    aye1 = axz0 + aye0
    aye2 = ayc9 + ayd8
    aye3 = z0 + aye0
    aye4 = max(aye2, aye3)
    aye5 = axy7 + aye4
    aye6 = max(aye1, aye5)
    aye7 = max(k0, fu5)
    aye8 = max(ac5, wh7)
    aye9 = aye7 + aye8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayf0, ayf5, ayf8, ayf9.
    ayf0 = max(bq1, aye9)
    ayf1 = o0 + aye8
    ayf2 = max(bv4, ayf1)
    ayf3 = max(bq1, ayf2)
    ayf4 = aye8 + ayf3
    ayf5 = ayf0 + ayf4
    ayf6 = bq1 + ayf2
    ayf7 = ab7 + ayf4
    ayf8 = max(ayf6, ayf7)
    ayf9 = aye8 + ayf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayg0, ayg1, ayg2, ayg4, ayg5, ayg6, ayg7, ayg9.
    ayg0 = max(ayf5, ayf9)
    ayg1 = max(cv8, fb7)
    ayg2 = max(cv3, eh1)
    ayg3 = ayg1 + ayg2
    ayg4 = awd9 + ayg3
    ayg5 = avz1 + ayg4
    ayg6 = ayg0 + ayg5
    ayg7 = awd6 + ayg3
    ayg8 = max(ayg1, ayg2)
    ayg9 = awd9 + ayg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayh5, ayh7, ayh9.
    ayh0 = max(ayg7, ayg9)
    ayh1 = avz1 + ayh0
    ayh2 = max(ayg4, ayh1)
    ayh3 = bd8 + ayg0
    ayh4 = ayf0 + ayf8
    ayh5 = max(ayh3, ayh4)
    ayh6 = ayh2 + ayh5
    ayh7 = max(ayg6, ayh6)
    ayh8 = bl7 + aok8
    ayh9 = max(aoh5, ayh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayi6, ayi9.
    ayi0 = aye8 + ayh9
    ayi1 = bv4 + aok8
    ayi2 = max(ayi0, ayi1)
    ayi3 = adf5 + ayi2
    ayi4 = bv4 + ayh9
    ayi5 = max(ayi3, ayi4)
    ayi6 = bq1 + ayi5
    ayi7 = bq1 + ayi2
    ayi8 = aye8 + ayi5
    ayi9 = max(ayi7, ayi8)

    # Sums of side lengths: s1+s3+s4+s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayj1, ayj2, ayj3, ayj6, ayj9.
    ayj0 = aye8 + ayi9
    ayj1 = max(ayi6, ayj0)
    ayj2 = al2 + ml5
    ayj3 = max(i9, hm1)
    ayj4 = max(eu6, adf5)
    ayj5 = ayj3 + ayj4
    ayj6 = max(ayj2, ayj5)
    ayj7 = de2 + ayj6
    ayj8 = ayj2 + ayj4
    ayj9 = max(ayj7, ayj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayk6, ayk8, ayk9.
    ayk0 = ayj1 + ayj9
    ayk1 = ec5 + ayk0
    ayk2 = ayj1 + ayj6
    ayk3 = ayi9 + ayj9
    ayk4 = max(ayk2, ayk3)
    ayk5 = ec5 + ayk4
    ayk6 = max(ayk0, ayk5)
    ayk7 = ayj3 + ayk6
    ayk8 = max(ayk1, ayk7)
    ayk9 = ayh7 + ayk8

    # Sums of side lengths: s2+s3+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayl0, ayl2, ayl3, ayl4, ayl7, ayl8, ayl9.
    ayl0 = ayg5 + ayh5
    ayl1 = ayk6 + ayl0
    ayl2 = max(ayk9, ayl1)
    ayl3 = s9 + h8
    ayl4 = max(xc5, ayl3)
    ayl5 = max(ek5, ayl4)
    ayl6 = max(ayl5, qr6)
    ayl7 = max(du6, afu5)
    ayl8 = dw0 + ayl7
    ayl9 = ayl6 + ayl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aym1, aym6, aym7, aym8, aym9.
    aym0 = aur1 + ayl9
    aym1 = max(j5, ayl8)
    aym2 = bo2 + aym1
    aym3 = max(eq1, mz6)
    aym4 = max(au2, aym3)
    aym5 = ayl9 + aym4
    aym6 = max(aym2, aym5)
    aym7 = max(aym0, aym6)
    aym8 = p4 + aym7
    aym9 = aur1 + aym6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayn0, ayn3, ayn9.
    ayn0 = max(aym8, aym9)
    ayn1 = max(j7, wh7)
    ayn2 = axa1 + ayn1
    ayn3 = ek1 + ayn2
    ayn4 = max(dq4, ek6)
    ayn5 = ayn2 + ayn4
    ayn6 = axa7 + ayn1
    ayn7 = max(axa1, ayn6)
    ayn8 = ek1 + ayn7
    ayn9 = max(ayn5, ayn8)

    # Sums of side lengths: s2+s3+s5+s6, s2+s3+s3+s5+s6+s7+s9+s10, s0+s1+s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayo1, ayo2, ayo5, ayo6, ayo8, ayo9.
    ayo0 = ae3 + ayn9
    ayo1 = max(ayn3, ayo0)
    ayo2 = d6 + o7
    ayo3 = au3 + ayo2
    ayo4 = max(nk7, ayo3)
    ayo5 = j7 + ayo4
    ayo6 = cv8 + dw6
    ayo7 = max(aj2, ayo4)
    ayo8 = max(ayo6, ayo7)
    ayo9 = mz6 + ayo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayp0, ayp7, ayp9.
    ayp0 = max(ayo5, ayo9)
    ayp1 = ayl4 + ayp0
    ayp2 = bo2 + ayo8
    ayp3 = max(ayp1, ayp2)
    ayp4 = fc1 + ayp3
    ayp5 = fc1 + ayo8
    ayp6 = ayl4 + ayp5
    ayp7 = max(ayp3, ayp6)
    ayp8 = ak5 + ayp7
    ayp9 = max(ayp4, ayp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayq1, ayq2, ayq8, ayq9.
    ayq0 = ayo1 + ayp9
    ayq1 = ayn0 + ayq0
    ayq2 = ayl2 + ayq1
    ayq3 = aym7 + ayq0
    ayq4 = ayo1 + ayp7
    ayq5 = ayn9 + ayp9
    ayq6 = max(ayq4, ayq5)
    ayq7 = ayn0 + ayq6
    ayq8 = max(ayq3, ayq7)
    ayq9 = ayk8 + ayl0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayr4, ayr6, ayr8, ayr9.
    ayr0 = ayq8 + ayq9
    ayr1 = max(ayq2, ayr0)
    ayr2 = ad1 + ayr1
    ayr3 = ayq1 + ayq9
    ayr4 = max(ayr2, ayr3)
    ayr5 = aye6 + ayr4
    ayr6 = axz0 + aye4
    ayr7 = ayr1 + ayr6
    ayr8 = max(ayr5, ayr7)
    ayr9 = ad5 + ayr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayt1, ayt3, ayt4, ayt5, ayt6, ayt8, ayt9.
    ayt0 = ayr4 + ayr6
    ayt1 = max(ayr9, ayt0)
    ayt2 = z0 + ayc0
    ayt3 = max(ayc2, ayt2)
    ayt4 = ex3 + ayt3
    ayt5 = max(ab9, fz6)
    ayt6 = ayt4 + ayt5
    ayt7 = ano8 + anp1
    ayt8 = max(gq2, ayt7)
    ayt9 = max(q7, eq1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayu0, ayu2, ayu3, ayu8, ayu9.
    ayu0 = ayt8 + ayt9
    ayu1 = cd1 + ayu0
    ayu2 = ayt6 + ayu1
    ayu3 = max(ku3, ty2)
    ayu4 = ex3 + ayc0
    ayu5 = max(ayt3, ayu4)
    ayu6 = ayt5 + ayu5
    ayu7 = max(ayt4, ayu6)
    ayu8 = ayu1 + ayu7
    ayu9 = anp1 + ayt9

    # Sums of side lengths: s0+s1+s2+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayv4, ayv6, ayv7, ayv8, ayv9.
    ayv0 = max(ayt8, ayu9)
    ayv1 = cd1 + ayv0
    ayv2 = max(ayu0, ayv1)
    ayv3 = ayt6 + ayv2
    ayv4 = max(ayu8, ayv3)
    ayv5 = ayu3 + ayv4
    ayv6 = max(ayu2, ayv5)
    ayv7 = max(j7, cd5)
    ayv8 = fc1 + ayv7
    ayv9 = c9 + bg6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayw2, ayw4, ayw8, ayw9.
    ayw0 = og7 + ayv7
    ayw1 = max(ayv9, ayw0)
    ayw2 = max(ayv8, ayw1)
    ayw3 = fu5 + axk5
    ayw4 = max(axk2, ayw3)
    ayw5 = max(j7, bj3)
    ayw6 = ayw2 + ayw5
    ayw7 = fc1 + ayw1
    ayw8 = max(ayw6, ayw7)
    ayw9 = r6 + axc0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayx0, ayx1, ayx2, ayx7, ayx9.
    ayx0 = max(d7, k8)
    ayx1 = ayw9 + ayx0
    ayx2 = ayw8 + ayx1
    ayx3 = ayw2 + ayx1
    ayx4 = r6 + axc8
    ayx5 = max(axc0, ayx4)
    ayx6 = ayx0 + ayx5
    ayx7 = max(ayw9, ayx6)
    ayx8 = ayw8 + ayx7
    ayx9 = max(ayx3, ayx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayy4, ayy5, ayy6, ayy9.
    ayy0 = bo3 + ayx9
    ayy1 = max(ayx2, ayy0)
    ayy2 = ape7 + ayy1
    ayy3 = ayw4 + ayy2
    ayy4 = aqr6 + ayy3
    ayy5 = aqt2 + ayy3
    ayy6 = axk5 + ayy2
    ayy7 = ape7 + ayx9
    ayy8 = max(ayy1, ayy7)
    ayy9 = ayw4 + ayy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ayz5, ayz8, ayz9.
    ayz0 = max(ayy6, ayy9)
    ayz1 = aqr6 + ayz0
    ayz2 = max(ayy5, ayz1)
    ayz3 = max(h8, fb7)
    ayz4 = ayz2 + ayz3
    ayz5 = max(ayy4, ayz4)
    ayz6 = bv9 + ayz5
    ayz7 = ayy4 + ayz3
    ayz8 = max(ayz6, ayz7)
    ayz9 = ayw2 + ayz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aza0, aza7, aza8, aza9.
    aza0 = max(dg4, anu5)
    aza1 = max(w3, aza0)
    aza2 = ayw2 + aza1
    aza3 = max(ayw8, aza2)
    aza4 = ayz5 + aza3
    aza5 = max(ayz9, aza4)
    aza6 = awd5 + aza5
    aza7 = ayz8 + aza3
    aza8 = max(aza6, aza7)
    aza9 = am4 + aza8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azb1, azb2, azb4, azb5, azb8, azb9.
    azb0 = awd5 + aza7
    azb1 = max(aza9, azb0)
    azb2 = max(ko2, aof7)
    azb3 = ala1 + azb2
    azb4 = max(j1, azb3)
    azb5 = max(bx4, fl2)
    azb6 = ala2 + azb5
    azb7 = max(ala4, azb6)
    azb8 = azb4 + azb7
    azb9 = ayg1 + azb7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azc1, azc3, azc5, azc6, azc9.
    azc0 = ala4 + azb5
    azc1 = max(azb9, azc0)
    azc2 = azb2 + azc1
    azc3 = max(azb8, azc2)
    azc4 = max(eh1, fz7)
    azc5 = max(ee3, azc4)
    azc6 = ajo7 + azc5
    azc7 = max(ab1, ae3)
    azc8 = max(g9, azc7)
    azc9 = ajo7 + azc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azd0, azd1, azd4, azd5, azd6, azd8, azd9.
    azd0 = max(qj3, azc9)
    azd1 = max(azc6, azd0)
    azd2 = ad5 + azd1
    azd3 = azc5 + azd0
    azd4 = max(azd2, azd3)
    azd5 = max(ae3, aj5)
    azd6 = max(bd5, oe3)
    azd7 = azd5 + azd6
    azd8 = max(bw8, azd7)
    azd9 = ala5 + azd8

    # Sums of side lengths: s0+s1+s3+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aze0, aze2, aze3, aze5, aze7, aze8, aze9.
    aze0 = azd4 + azd9
    aze1 = max(rg9, awx9)
    aze2 = a9 + cu9
    aze3 = max(cr8, aze2)
    aze4 = aze1 + aze3
    aze5 = max(dk3, aze4)
    aze6 = bw9 + du9
    aze7 = max(bw8, aze6)
    aze8 = aze5 + aze7
    aze9 = max(rg9, azd5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azf0, azf2, azf4, azf6, azf7, azf8, azf9.
    azf0 = max(i6, aze3)
    azf1 = aze9 + azf0
    azf2 = max(dk3, azf1)
    azf3 = max(au3, ayg2)
    azf4 = max(op4, pl2)
    azf5 = azf3 + azf4
    azf6 = max(am5, azf5)
    azf7 = azf2 + azf6
    azf8 = aze8 + azf7
    azf9 = aze0 + azf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azg0, azg9.
    azg0 = azc3 + azf9
    azg1 = azf0 + azf6
    azg2 = azf2 + azf4
    azg3 = max(azg1, azg2)
    azg4 = aze8 + azg3
    azg5 = bw9 + aze5
    azg6 = aze3 + aze7
    azg7 = max(azg5, azg6)
    azg8 = azf7 + azg7
    azg9 = max(azg4, azg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azh8, azh9.
    azh0 = aze0 + azg9
    azh1 = azd1 + azd9
    azh2 = ala5 + azd6
    azh3 = ala2 + azd8
    azh4 = max(azh2, azh3)
    azh5 = azd4 + azh4
    azh6 = max(azh1, azh5)
    azh7 = azf8 + azh6
    azh8 = max(azh0, azh7)
    azh9 = azb4 + azc1

    # Sums of side lengths: s0+s1+s2+s5+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azi1, azi4, azi5, azi6, azi7, azi8, azi9.
    azi0 = azh8 + azh9
    azi1 = max(azg0, azi0)
    azi2 = ae3 + azi1
    azi3 = azf9 + azh9
    azi4 = max(azi2, azi3)
    azi5 = azb1 + azi4
    azi6 = max(fz6, hj9)
    azi7 = max(j3, azi6)
    azi8 = ae5 + bk5
    azi9 = max(og7, pb9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azj4, azj5, azj9.
    azj0 = max(ab6, bk5)
    azj1 = azi9 + azj0
    azj2 = max(azi8, azj1)
    azj3 = jd7 + azj2
    azj4 = afo5 + azj3
    azj5 = azi7 + azj4
    azj6 = jd7 + azj0
    azj7 = max(azj2, azj6)
    azj8 = afo5 + azj7
    azj9 = max(azj3, azj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azk1, azk3, azk4, azk6, azk7, azk9.
    azk0 = azi7 + azj9
    azk1 = max(azj4, azk0)
    azk2 = um0 + azk1
    azk3 = max(azj5, azk2)
    azk4 = max(eh5, jh9)
    azk5 = bo3 + azk4
    azk6 = max(ad3, azk5)
    azk7 = axe0 + azk6
    azk8 = axe0 + azk4
    azk9 = max(azk6, azk8)

    # Sums of side lengths: s0+s1+s2+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azl1, azl2, azl3, azl5, azl8, azl9.
    azl0 = ald1 + azk9
    azl1 = max(azk7, azl0)
    azl2 = d3 + am8
    azl3 = max(kn2, azl2)
    azl4 = and6 + azl3
    azl5 = max(j1, azl4)
    azl6 = pl8 + azl5
    azl7 = j1 + and6
    azl8 = max(azl6, azl7)
    azl9 = azl1 + azl8

    # Sums of side lengths: s0+s1+s2+s5+s7+s8, s1+s3+s4+s6+s9, s0+s1+s3+s4+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azm0, azm3, azm4, azm5, azm8, azm9.
    azm0 = j1 + og8
    azm1 = j1 + oh1
    azm2 = i2 + bl7
    azm3 = s9 + rw9
    azm4 = s0 + azm3
    azm5 = max(kn2, azm4)
    azm6 = max(azm2, azm5)
    azm7 = og8 + azm6
    azm8 = max(azm1, azm7)
    azm9 = aoe6 + azm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azn0, azn2, azn3, azn4, azn5, azn6, azn7, azn8, azn9.
    azn0 = max(azm0, azm9)
    azn1 = max(av8, fb7)
    azn2 = max(ac9, azn1)
    azn3 = max(b6, ahx5)
    azn4 = aiv1 + azn3
    azn5 = azn2 + azn4
    azn6 = azn0 + azn5
    azn7 = azl9 + azn6
    azn8 = azk3 + azn7
    azn9 = max(ac9, bt5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azo2, azo4, azo5, azo6, azo7, azo8, azo9.
    azo0 = j1 + azn9
    azo1 = axf9 + azn9
    azo2 = max(j1, azo1)
    azo3 = dq7 + azo2
    azo4 = max(azo0, azo3)
    azo5 = max(co4, ayx0)
    azo6 = max(og4, aox9)
    azo7 = y6 + azo6
    azo8 = azo5 + azo7
    azo9 = max(y6, azo6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azp1, azp3, azp4, azp5, azp6, azp7, azp8, azp9.
    azp0 = azo5 + azo9
    azp1 = max(azo7, azp0)
    azp2 = it1 + azp1
    azp3 = max(azo8, azp2)
    azp4 = max(h7, cd5)
    azp5 = max(aj5, azp4)
    azp6 = azp3 + azp5
    azp7 = azo4 + azp6
    azp8 = azn8 + azp7
    azp9 = azi5 + azp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azq0, azq4, azq6, azq9.
    azq0 = max(r9, bl9)
    azq1 = azb1 + azi1
    azq2 = aza8 + azi4
    azq3 = max(azq1, azq2)
    azq4 = azp8 + azq3
    azq5 = azp1 + azp5
    azq6 = max(azp3, azq5)
    azq7 = azo4 + azq6
    azq8 = azo2 + azp6
    azq9 = max(azq7, azq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azr0, azr1, azr9.
    azr0 = azn8 + azq9
    azr1 = azk1 + azn7
    azr2 = azm8 + azn5
    azr3 = aiv3 + azn3
    azr4 = max(aiv1, azr3)
    azr5 = azn2 + azr4
    azr6 = max(azn4, azr5)
    azr7 = azn0 + azr6
    azr8 = max(azr2, azr7)
    azr9 = azl9 + azr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azt9.
    azt0 = azk9 + azl8
    azt1 = azl1 + azl5
    azt2 = max(azt0, azt1)
    azt3 = azn6 + azt2
    azt4 = max(azr9, azt3)
    azt5 = azk3 + azt4
    azt6 = max(azr1, azt5)
    azt7 = azp7 + azt6
    azt8 = max(azr0, azt7)
    azt9 = azi5 + azt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azu3, azu5, azu6, azu9.
    azu0 = max(azq4, azt9)
    azu1 = azq0 + azu0
    azu2 = max(azp9, azu1)
    azu3 = ayv6 + azu2
    azu4 = ayt1 + azu3
    azu5 = axw5 + azu4
    azu6 = axw2 + azu4
    azu7 = ayv4 + azu2
    azu8 = ayv6 + azu0
    azu9 = max(azu7, azu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azv4, azv6, azv7, azv8, azv9.
    azv0 = ayt1 + azu9
    azv1 = ayr8 + azu3
    azv2 = max(azv0, azv1)
    azv3 = axw5 + azv2
    azv4 = max(azu6, azv3)
    azv5 = a8 + azv4
    azv6 = max(azu5, azv5)
    azv7 = max(ma0, ajj7)
    azv8 = max(db1, anh9)
    azv9 = max(fp8, wk1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azw0, azw1, azw2, azw5, azw9.
    azw0 = max(nf0, up8)
    azw1 = max(b6, jf8)
    azw2 = max(hj9, azw1)
    azw3 = max(bl7, azw2)
    azw4 = ahl1 + azw3
    azw5 = azn3 + azw4
    azw6 = ahl3 + azw3
    azw7 = max(ahl1, azw6)
    azw8 = azn3 + azw7
    azw9 = max(azw4, azw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azx0, azx7, azx8, azx9.
    azx0 = max(d4, bl7)
    azx1 = max(aap0, azx0)
    azx2 = azw9 + azx1
    azx3 = max(azw5, azx2)
    azx4 = be8 + azx3
    azx5 = s10 + azx4
    azx6 = azw5 + azx1
    azx7 = max(azx4, azx6)
    azx8 = max(azx5, azx7)
    azx9 = hm1 + azx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azy1, azy4, azy5, azy7, azy8, azy9.
    azy0 = xw2 + azx7
    azy1 = max(azx9, azy0)
    azy2 = dr4 + aec8
    azy3 = dv2 + aec0
    azy4 = max(azy2, azy3)
    azy5 = max(dq5, dr0)
    azy6 = jf8 + axz2
    azy7 = max(ad3, azy6)
    azy8 = du6 + azy7
    azy9 = awg5 + azy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: azz5, azz6, azz7, azz8, azz9.
    azz0 = du6 + axz2
    azz1 = max(azy7, azz0)
    azz2 = awg5 + azz1
    azz3 = max(azy8, azz2)
    azz4 = bl7 + azz3
    azz5 = max(azy9, azz4)
    azz6 = adi7 + azz5
    azz7 = azy5 + azz6
    azz8 = azy4 + azz7
    azz9 = adi7 + azz3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: baa6, baa8, baa9.
    baa0 = adi5 + azz5
    baa1 = max(azz9, baa0)
    baa2 = azy5 + baa1
    baa3 = max(azz6, baa2)
    baa4 = dr4 + aec0
    baa5 = be8 + azy4
    baa6 = max(baa4, baa5)
    baa7 = baa3 + baa6
    baa8 = max(azz8, baa7)
    baa9 = z0 + baa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bab4, bab7, bab8, bab9.
    bab0 = azz7 + baa6
    bab1 = max(baa9, bab0)
    bab2 = akw9 + bab1
    bab3 = akx1 + baa8
    bab4 = max(bab2, bab3)
    bab5 = r9 + bab4
    bab6 = akx1 + bab1
    bab7 = max(bab5, bab6)
    bab8 = azy1 + bab7
    bab9 = azw0 + bab8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bac0, bac1, bac2, bac5, bac6, bac7, bac8, bac9.
    bac0 = azv9 + bab9
    bac1 = azv8 + bac0
    bac2 = max(jl8, nf4)
    bac3 = max(z0, du7)
    bac4 = bac2 + bac3
    bac5 = max(j1, bac4)
    bac6 = max(nf0, apz5)
    bac7 = j1 + bac6
    bac8 = bac5 + bac7
    bac9 = bac1 + bac8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bad5, bad9.
    bad0 = bac2 + bac7
    bad1 = nk9 + bac6
    bad2 = max(j1, bad1)
    bad3 = bac5 + bad2
    bad4 = max(bad0, bad3)
    bad5 = bac1 + bad4
    bad6 = azx8 + bab7
    bad7 = azy1 + bab4
    bad8 = max(bad6, bad7)
    bad9 = azw0 + bad8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bae6, bae8, bae9.
    bae0 = max(bab8, bad9)
    bae1 = azv9 + bae0
    bae2 = max(bab9, bae1)
    bae3 = azv8 + bae2
    bae4 = max(bac0, bae3)
    bae5 = bac8 + bae4
    bae6 = max(bad5, bae5)
    bae7 = cd1 + bae6
    bae8 = max(bac9, bae7)
    bae9 = max(pe3, uz3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: baf1, baf3, baf4, baf6, baf7, baf9.
    baf0 = dr0 + bae9
    baf1 = max(j1, baf0)
    baf2 = dn7 + ave1
    baf3 = max(e7, cv4)
    baf4 = max(dn7, afj8)
    baf5 = baf3 + baf4
    baf6 = max(baf2, baf5)
    baf7 = baf1 + baf6
    baf8 = max(b4, er9)
    baf9 = max(aeb9, baf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bag0, bag2, bag3, bag7, bag9.
    bag0 = ali0 + baf9
    bag1 = anr2 + bag0
    bag2 = baf7 + bag1
    bag3 = mc0 + bag2
    bag4 = baf1 + baf4
    bag5 = bae9 + baf6
    bag6 = max(bag4, bag5)
    bag7 = bag1 + bag6
    bag8 = alh8 + baf9
    bag9 = max(ali0, bag8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bah5, bah7, bah8, bah9.
    bah0 = anr2 + bag9
    bah1 = max(bag0, bah0)
    bah2 = baf7 + bah1
    bah3 = max(bag7, bah2)
    bah4 = mc0 + bah3
    bah5 = max(bag2, bah4)
    bah6 = r9 + bah5
    bah7 = max(bag3, bah6)
    bah8 = max(dq8, azw2)
    bah9 = qp4 + baf4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bai7, bai8, bai9.
    bai0 = ma5 + baf4
    bai1 = max(baf6, bai0)
    bai2 = qp8 + bai1
    bai3 = max(bah9, bai2)
    bai4 = bah8 + bai3
    bai5 = qp4 + bai1
    bai6 = max(bai4, bai5)
    bai7 = max(a3, bh6)
    bai8 = bai6 + bai7
    bai9 = bah8 + bai5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: baj0, baj3, baj4, baj7, baj8, baj9.
    baj0 = max(bai8, bai9)
    baj1 = b4 + baj0
    baj2 = bai7 + bai9
    baj3 = max(baj1, baj2)
    baj4 = max(aa0, ed3)
    baj5 = max(dk4, dr6)
    baj6 = er9 + ju8
    baj7 = max(jv3, baj6)
    baj8 = baj5 + baj7
    baj9 = ju8 + baj5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bak0, bak2, bak3, bak5, bak6, bak7, bak8, bak9.
    bak0 = max(baj7, baj9)
    bak1 = fd9 + bak0
    bak2 = max(baj8, bak1)
    bak3 = ahc4 + bak2
    bak4 = fj2 + ahk8
    bak5 = max(ahl0, bak4)
    bak6 = max(c9, vk4)
    bak7 = bak5 + bak6
    bak8 = bak3 + bak7
    bak9 = baj4 + bak8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bal0, bal1, bal2, bal9.
    bal0 = baj3 + bak9
    bal1 = bah7 + bal0
    bal2 = jv6 + bal1
    bal3 = ahk8 + bak6
    bal4 = max(bak5, bal3)
    bal5 = bak3 + bal4
    bal6 = ahc4 + bak0
    bal7 = max(bak2, bal6)
    bal8 = bak7 + bal7
    bal9 = max(bal5, bal8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bam9.
    bam0 = baj4 + bal9
    bam1 = max(bak8, bam0)
    bam2 = baj3 + bam1
    bam3 = baj0 + bak9
    bam4 = max(bam2, bam3)
    bam5 = bah7 + bam4
    bam6 = bah5 + bal0
    bam7 = max(bam5, bam6)
    bam8 = jx4 + bam7
    bam9 = max(bal2, bam8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ban3, ban5, ban6, ban7, ban8, ban9.
    ban0 = bae8 + bam9
    ban1 = jx4 + bal1
    ban2 = cr2 + bam9
    ban3 = max(ban1, ban2)
    ban4 = bae6 + ban3
    ban5 = max(ban0, ban4)
    ban6 = max(dr6, fq3)
    ban7 = max(d4, hl4)
    ban8 = amr4 + ban7
    ban9 = ban6 + ban8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bao0, bao3, bao5, bao6, bao7, bao8, bao9.
    bao0 = max(amr4, ban7)
    bao1 = max(cf7, jz6)
    bao2 = ban6 + bao1
    bao3 = max(ek1, bao2)
    bao4 = bao0 + bao3
    bao5 = max(ban9, bao4)
    bao6 = max(cv2, pd6)
    bao7 = j1 + bao6
    bao8 = max(du7, ml8)
    bao9 = max(hk4, rw9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bap1, bap2, bap6, bap8, bap9.
    bap0 = my5 + bao9
    bap1 = max(gq2, bap0)
    bap2 = apz6 + bap1
    bap3 = xl3 + bap2
    bap4 = apz6 + bao9
    bap5 = apz9 + bap1
    bap6 = max(bap4, bap5)
    bap7 = j1 + bap6
    bap8 = max(bap3, bap7)
    bap9 = gd1 + bap2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: baq4, baq6, baq7, baq9.
    baq0 = max(bap8, bap9)
    baq1 = bc0 + baq0
    baq2 = bao8 + baq1
    baq3 = bao8 + bap8
    baq4 = max(baq1, baq3)
    baq5 = dq5 + baq4
    baq6 = max(baq2, baq5)
    baq7 = bao7 + baq6
    baq8 = tq1 + bao6
    baq9 = max(j1, baq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bar7, bar8, bar9.
    bar0 = baq6 + baq9
    bar1 = bao7 + baq4
    bar2 = max(bar0, bar1)
    bar3 = max(v0, du6)
    bar4 = bar2 + bar3
    bar5 = max(baq7, bar4)
    bar6 = tv3 + bar5
    bar7 = baq7 + bar3
    bar8 = max(bar6, bar7)
    bar9 = aj3 + bar8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bat5, bat8, bat9.
    bat0 = tv3 + bar7
    bat1 = max(bar9, bat0)
    bat2 = bao5 + bat1
    bat3 = ban8 + bao3
    bat4 = bar8 + bat3
    bat5 = max(bat2, bat4)
    bat6 = z0 + bat5
    bat7 = bat1 + bat3
    bat8 = max(bat6, bat7)
    bat9 = max(eq1, ti8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bau4, bau7, bau8, bau9.
    bau0 = max(dr6, du7)
    bau1 = bat9 + bau0
    bau2 = max(ek1, bau1)
    bau3 = oq3 + bau0
    bau4 = max(bau2, bau3)
    bau5 = t9 + bau4
    bau6 = oq3 + bau2
    bau7 = max(bau5, bau6)
    bau8 = max(v0, anh9)
    bau9 = max(aah6, bau8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bav0, bav2, bav3, bav4, bav8, bav9.
    bav0 = max(t9, ml3)
    bav1 = max(oq3, bav0)
    bav2 = max(dw0, abq0)
    bav3 = bav1 + bav2
    bav4 = bau9 + bav3
    bav5 = max(bav2, bav0)
    bav6 = aah6 + bau8
    bav7 = y5 + bau9
    bav8 = max(bav6, bav7)
    bav9 = bav5 + bav8

    # Sums of side lengths: s0+s1+s3+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: baw0, baw2, baw3, baw4, baw5, baw7, baw9.
    baw0 = max(bav4, bav9)
    baw1 = hz0 + baw0
    baw2 = bav3 + bav8
    baw3 = max(baw1, baw2)
    baw4 = j1 + et1
    baw5 = a0 + ef6
    baw6 = max(pe3, baw5)
    baw7 = max(vp2, baw6)
    baw8 = et1 + baw7
    baw9 = max(j1, baw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bax1, bax2, bax5, bax6, bax7, bax8, bax9.
    bax0 = oh6 + baw9
    bax1 = max(baw4, bax0)
    bax2 = max(dt1, anh9)
    bax3 = max(y5, dq4)
    bax4 = axq5 + bax3
    bax5 = max(j1, bax4)
    bax6 = max(ek5, eq1)
    bax7 = bax5 + bax6
    bax8 = bax2 + bax7
    bax9 = ty0 + bax8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bay3, bay4, bay5, bay6, bay7, bay9.
    bay0 = bax1 + bax9
    bay1 = baw3 + bay0
    bay2 = bau7 + bay1
    bay3 = bat8 + bay2
    bay4 = bat5 + bay2
    bay5 = bau4 + bay1
    bay6 = baw0 + bay0
    bay7 = baw9 + bax9
    bay8 = axq5 + bax6
    bay9 = max(bax5, bay8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: baz9.
    baz0 = bax2 + bay9
    baz1 = max(bax7, baz0)
    baz2 = ty0 + baz1
    baz3 = max(bax8, baz2)
    baz4 = bax1 + baz3
    baz5 = max(bay7, baz4)
    baz6 = baw3 + baz5
    baz7 = max(bay6, baz6)
    baz8 = bau7 + baz7
    baz9 = max(bay5, baz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bba1, bba3, bba4, bba5, bba8, bba9.
    bba0 = bat8 + baz9
    bba1 = max(bay4, bba0)
    bba2 = ac2 + bba1
    bba3 = max(bay3, bba2)
    bba4 = max(am6, bh6)
    bba5 = ci2 + anf3
    bba6 = ci9 + anf3
    bba7 = ci2 + anf1
    bba8 = max(bba6, bba7)
    bba9 = max(ab9, cj9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbb3, bbb6, bbb7, bbb8, bbb9.
    bbb0 = bba8 + bba9
    bbb1 = max(bba5, bbb0)
    bbb2 = eq5 + if9
    bbb3 = max(ig2, bbb2)
    bbb4 = bc0 + bbb3
    bbb5 = ig2 + aap9
    bbb6 = max(bbb4, bbb5)
    bbb7 = bbb1 + bbb6
    bbb8 = gt2 + bbb1
    bbb9 = bba5 + bba9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbc2, bbc5, bbc6, bbc7, bbc8, bbc9.
    bbc0 = max(bbb8, bbb9)
    bbc1 = bbb3 + bbc0
    bbc2 = max(bbb7, bbc1)
    bbc3 = bba4 + bbc2
    bbc4 = bbb6 + bbc0
    bbc5 = max(bbc3, bbc4)
    bbc6 = max(hz1, aao9)
    bbc7 = max(fc9, bbc6)
    bbc8 = max(fj6, tw1)
    bbc9 = max(t9, mw3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbd3, bbd5, bbd9.
    bbd0 = max(cj8, mi7)
    bbd1 = fj2 + bbd0
    bbd2 = acj7 + bbd1
    bbd3 = bbc9 + bbd2
    bbd4 = max(ar1, wm6)
    bbd5 = max(eo4, bbd4)
    bbd6 = mi7 + acj7
    bbd7 = max(bbd1, bbd6)
    bbd8 = bbc9 + bbd7
    bbd9 = max(bbd2, bbd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbe1, bbe2, bbe3, bbe4, bbe5, bbe7, bbe8, bbe9.
    bbe0 = bbd5 + bbd9
    bbe1 = max(bbd3, bbe0)
    bbe2 = max(cl8, aeb6)
    bbe3 = max(cl8, wn0)
    bbe4 = bbe2 + bbe3
    bbe5 = max(bc0, jf8)
    bbe6 = max(bbc6, bbe5)
    bbe7 = max(gg1, bbe6)
    bbe8 = bbe4 + bbe7
    bbe9 = bbe1 + bbe8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbf0, bbf2, bbf3, bbf4, bbf5, bbf6, bbf9.
    bbf0 = bbc8 + bbe9
    bbf1 = bbc7 + bbf0
    bbf2 = bbc5 + bbf1
    bbf3 = bba3 + bbf2
    bbf4 = ban5 + bbf3
    bbf5 = bbc2 + bbf1
    bbf6 = bbd9 + bbe8
    bbf7 = max(bbe2, bbe3)
    bbf8 = bbe7 + bbf7
    bbf9 = max(bbe4, bbf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbg8, bbg9.
    bbg0 = bbe1 + bbf9
    bbg1 = max(bbf6, bbg0)
    bbg2 = bbc8 + bbg1
    bbg3 = max(bbe9, bbg2)
    bbg4 = bbc7 + bbg3
    bbg5 = max(bbf0, bbg4)
    bbg6 = bbc5 + bbg5
    bbg7 = max(bbf5, bbg6)
    bbg8 = bba3 + bbg7
    bbg9 = bba1 + bbf2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbh5, bbh8, bbh9.
    bbh0 = max(bbg8, bbg9)
    bbh1 = e8 + ban5
    bbh2 = bae8 + ban3
    bbh3 = max(bbh1, bbh2)
    bbh4 = bbh0 + bbh3
    bbh5 = max(bbf4, bbh4)
    bbh6 = a6 + bbh5
    bbh7 = bbf3 + bbh3
    bbh8 = max(bbh6, bbh7)
    bbh9 = azv7 + bbh8

    # Sums of side lengths: s1+s4+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbi1, bbi3, bbi4, bbi5, bbi7, bbi8, bbi9.
    bbi0 = azv7 + bbh5
    bbi1 = max(bbh8, bbi0)
    bbi2 = b0 + bbi1
    bbi3 = max(bbh9, bbi2)
    bbi4 = s6 + dr0
    bbi5 = max(dv0, bbi4)
    bbi6 = iw4 + akx5
    bbi7 = max(iw7, bbi6)
    bbi8 = abg7 + bbi7
    bbi9 = vm1 + bbi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbj0, bbj5, bbj7, bbj9.
    bbj0 = bo2 + bbi9
    bbj1 = iw4 + abg7
    bbj2 = mp4 + bbi7
    bbj3 = max(bbj1, bbj2)
    bbj4 = vm1 + bbj3
    bbj5 = max(bbi8, bbj4)
    bbj6 = bo2 + bbj5
    bbj7 = max(cg7, ic4)
    bbj8 = bbi9 + bbj7
    bbj9 = max(bbj6, bbj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbk4, bbk6, bbk7, bbk8, bbk9.
    bbk0 = fj2 + bbj9
    bbk1 = max(bbj0, bbk0)
    bbk2 = abd1 + bbk1
    bbk3 = abd4 + bbj9
    bbk4 = max(bbk2, bbk3)
    bbk5 = il5 + bbk4
    bbk6 = abd4 + bbk1
    bbk7 = max(bbk5, bbk6)
    bbk8 = om9 + bbk7
    bbk9 = bbi5 + bbk8

    # Sums of side lengths: s1+s4+s6+s7+s8, s1+s4+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbl4, bbl6, bbl7, bbl8, bbl9.
    bbl0 = om9 + bbk4
    bbl1 = om7 + bbk7
    bbl2 = max(bbl0, bbl1)
    bbl3 = bbi5 + bbl2
    bbl4 = max(bbk8, bbl3)
    bbl5 = cv2 + bbl4
    bbl6 = max(bbk9, bbl5)
    bbl7 = s8 + l3
    bbl8 = p3 + r2
    bbl9 = max(bbl7, bbl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbm1, bbm3, bbm5, bbm7, bbm8, bbm9.
    bbm0 = max(fj2, bbl9)
    bbm1 = max(b6, bbm0)
    bbm2 = bbl4 + bbm1
    bbm3 = max(bbl6, bbm2)
    bbm4 = j1 + nr1
    bbm5 = max(bu2, nk7)
    bbm6 = nr4 + bbm5
    bbm7 = max(bbm4, bbm6)
    bbm8 = max(rr9, ud0)
    bbm9 = max(ad7, bbm8)

    # Sums of side lengths: s0+s1+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbn1, bbn2, bbn3, bbn4, bbn5, bbn6, bbn7, bbn9.
    bbn0 = be8 + bbm9
    bbn1 = max(j1, bbn0)
    bbn2 = xw2 + avg1
    bbn3 = j1 + bbn2
    bbn4 = max(oy1, wk4)
    bbn5 = j1 + bbn4
    bbn6 = s7 + awi8
    bbn7 = max(ad2, alh7)
    bbn8 = max(bbn6, bbn7)
    bbn9 = bbn2 + bbn8

    # Sums of side lengths: s0+s1+s3+s4+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbo0, bbo2, bbo4, bbo5, bbo6, bbo8, bbo9.
    bbo0 = max(bbn5, bbn9)
    bbo1 = r9 + bbo0
    bbo2 = max(bbn3, bbo1)
    bbo3 = abq0 + bbo0
    bbo4 = max(bbo2, bbo3)
    bbo5 = bc0 + bq2
    bbo6 = max(wu5, bbo5)
    bbo7 = auv4 + bbo6
    bbo8 = max(j1, bbo7)
    bbo9 = ml3 + bbo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbp0, bbp1, bbp3, bbp6, bbp8, bbp9.
    bbp0 = max(auv5, bbo9)
    bbp1 = max(oy1, ri8)
    bbp2 = max(dw5, bbp1)
    bbp3 = j1 + bbp2
    bbp4 = dw5 + bbp1
    bbp5 = qf3 + bbp2
    bbp6 = max(bbp4, bbp5)
    bbp7 = afu5 + bbp6
    bbp8 = max(bbp3, bbp7)
    bbp9 = bbp0 + bbp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbq1, bbq2, bbq3, bbq7, bbq9.
    bbq0 = bbo4 + bbp9
    bbq1 = bbn1 + bbq0
    bbq2 = bbm7 + bbq1
    bbq3 = bbm9 + bbq0
    bbq4 = bbo0 + bbp9
    bbq5 = bbo8 + bbp8
    bbq6 = bbp0 + bbp6
    bbq7 = max(bbq5, bbq6)
    bbq8 = bbo4 + bbq7
    bbq9 = max(bbq4, bbq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbr4, bbr7, bbr8, bbr9.
    bbr0 = bbn1 + bbq9
    bbr1 = max(bbq3, bbr0)
    bbr2 = j1 + nr4
    bbr3 = bbr1 + bbr2
    bbr4 = max(bbq2, bbr3)
    bbr5 = eo4 + bbr4
    bbr6 = bbq1 + bbr2
    bbr7 = max(bbr5, bbr6)
    bbr8 = max(mh9, abt8)
    bbr9 = j1 + bbr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbt0, bbt5, bbt8, bbt9.
    bbt0 = max(y5, ad5)
    bbt1 = bbr8 + bbt0
    bbt2 = max(ek1, bbt1)
    bbt3 = bbo6 + bbt2
    bbt4 = max(bbr9, bbt3)
    bbt5 = bbo2 + bbt4
    bbt6 = ahl7 + bbt4
    bbt7 = j1 + bbt2
    bbt8 = max(bbt6, bbt7)
    bbt9 = bbo0 + bbt8

    # Sums of side lengths: s1+s2+s3+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbu0, bbu1, bbu2, bbu4, bbu6, bbu7, bbu8, bbu9.
    bbu0 = max(bbt5, bbt9)
    bbu1 = a9 + aw8
    bbu2 = max(ad2, bbu1)
    bbu3 = max(jh3, bbu2)
    bbu4 = max(bbo6, bbu3)
    bbu5 = mw1 + bbu4
    bbu6 = max(j1, bbu5)
    bbu7 = max(r9, ec5)
    bbu8 = max(dw0, bbu7)
    bbu9 = bbu6 + bbu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbv5, bbv8, bbv9.
    bbv0 = bbu0 + bbu9
    bbv1 = bbu4 + bbu8
    bbv2 = max(bbu6, bbv1)
    bbv3 = bbo2 + bbt8
    bbv4 = bbv2 + bbv3
    bbv5 = max(bbv0, bbv4)
    bbv6 = z0 + bbv5
    bbv7 = bbu9 + bbv3
    bbv8 = max(bbv6, bbv7)
    bbv9 = bbr7 + bbv8

    # Sums of side lengths: s2+s5+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbw2, bbw4, bbw5, bbw6, bbw8, bbw9.
    bbw0 = bbr7 + bbv5
    bbw1 = bbr4 + bbv8
    bbw2 = max(bbw0, bbw1)
    bbw3 = e8 + bbw2
    bbw4 = max(bbv9, bbw3)
    bbw5 = j1 + tj0
    bbw6 = i4 + q8
    bbw7 = tj0 + bbw6
    bbw8 = max(ti7, bbw7)
    bbw9 = baw7 + bbw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbx3, bbx6, bbx7, bbx8, bbx9.
    bbx0 = max(bbw5, bbw9)
    bbx1 = np9 + tj0
    bbx2 = pc1 + bbw8
    bbx3 = max(bbx1, bbx2)
    bbx4 = aj4 + bbx3
    bbx5 = np9 + bbw8
    bbx6 = max(bbx4, bbx5)
    bbx7 = bbx0 + bbx6
    bbx8 = j1 + bbw8
    bbx9 = t9 + bbx0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bby0, bby2, bby5, bby6, bby9.
    bby0 = max(bbx8, bbx9)
    bby1 = bbx3 + bby0
    bby2 = max(bbx7, bby1)
    bby3 = abq1 + ard9
    bby4 = max(j1, bby3)
    bby5 = j1 + bby4
    bby6 = max(v0, dr1)
    bby7 = bbo6 + bby4
    bby8 = j1 + ard9
    bby9 = max(bby7, bby8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bbz5, bbz6, bbz9.
    bbz0 = bby6 + bby9
    bbz1 = max(bby5, bbz0)
    bbz2 = z0 + bbz1
    bbz3 = bby5 + bby6
    bbz4 = max(bbz2, bbz3)
    bbz5 = baw2 + bbz4
    bbz6 = bby2 + bbz5
    bbz7 = baw0 + bbz4
    bbz8 = baw2 + bbz1
    bbz9 = max(bbz7, bbz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bca4, bca7, bca8, bca9.
    bca0 = bbx6 + bby0
    bca1 = c8 + bby2
    bca2 = max(bca0, bca1)
    bca3 = bbz9 + bca2
    bca4 = max(bbz6, bca3)
    bca5 = if6 + bca4
    bca6 = bbz5 + bca2
    bca7 = max(bca5, bca6)
    bca8 = bbw4 + bca7
    bca9 = bbm3 + bca8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcb7, bcb8, bcb9.
    bcb0 = bbw2 + bca7
    bcb1 = bbw4 + bca4
    bcb2 = max(bcb0, bcb1)
    bcb3 = ar1 + bbm3
    bcb4 = bbl6 + bbm1
    bcb5 = max(bcb3, bcb4)
    bcb6 = bcb2 + bcb5
    bcb7 = max(bca9, bcb6)
    bcb8 = gq9 + bcb7
    bcb9 = bca8 + bcb5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcc0, bcc1, bcc3, bcc5, bcc8, bcc9.
    bcc0 = max(bcb8, bcb9)
    bcc1 = max(ad2, auv9)
    bcc2 = nc1 + bcc1
    bcc3 = max(j1, bcc2)
    bcc4 = e7 + bcc1
    bcc5 = max(bcc3, bcc4)
    bcc6 = awd6 + axz8
    bcc7 = awd9 + axz1
    bcc8 = max(bcc6, bcc7)
    bcc9 = km5 + bcc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcd0, bcd1, bcd3, bcd6, bcd8, bcd9.
    bcd0 = awd9 + axz8
    bcd1 = max(bcc9, bcd0)
    bcd2 = bcc5 + bcd1
    bcd3 = e7 + bcc3
    bcd4 = max(r9, pn9)
    bcd5 = bcc5 + bcd4
    bcd6 = max(bcd3, bcd5)
    bcd7 = bcc8 + bcd6
    bcd8 = max(bcd2, bcd7)
    bcd9 = cu9 + bbm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bce3, bce4, bce7, bce9.
    bce0 = max(j1, bcd9)
    bce1 = max(aw4, bbm8)
    bce2 = r9 + bce1
    bce3 = bce0 + bce2
    bce4 = max(fa5, abt8)
    bce5 = max(nc1, bce4)
    bce6 = max(bce0, bce2)
    bce7 = bbm8 + bce6
    bce8 = bce5 + bce7
    bce9 = max(bce3, bce8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcf2, bcf3, bcf6, bcf9.
    bcf0 = max(abq0, avp5)
    bcf1 = bce7 + bcf0
    bcf2 = max(bce3, bcf1)
    bcf3 = bce9 + bcf2
    bcf4 = ayo8 + bcd0
    bcf5 = ayp0 + bcc8
    bcf6 = max(bcf4, bcf5)
    bcf7 = ad5 + bcf6
    bcf8 = ayp0 + bcd0
    bcf9 = max(bcf7, bcf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcg0, bcg7, bcg9.
    bcg0 = bcf3 + bcf9
    bcg1 = bcd8 + bcg0
    bcg2 = bcf3 + bcf6
    bcg3 = max(bce9, bcf2)
    bcg4 = bce7 + bcf9
    bcg5 = bcg3 + bcg4
    bcg6 = max(bcg2, bcg5)
    bcg7 = bcd1 + bcd6
    bcg8 = bcg6 + bcg7
    bcg9 = max(bcg1, bcg8)

    # Sums of side lengths: s2+s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bch2, bch3, bch5, bch6, bch7, bch9.
    bch0 = b4 + bcg9
    bch1 = bcg0 + bcg7
    bch2 = max(bch0, bch1)
    bch3 = max(w2, qo6)
    bch4 = max(fl2, ri5)
    bch5 = max(bch3, bch4)
    bch6 = max(fq3, bch5)
    bch7 = a2 + f9
    bch8 = ud2 + abq0
    bch9 = max(ud5, bch8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bci4, bci7, bci8, bci9.
    bci0 = adx5 + bch9
    bci1 = qj4 + adx5
    bci2 = max(adv1, bci1)
    bci3 = ud2 + bci2
    bci4 = max(bci0, bci3)
    bci5 = max(w2, bbw6)
    bci6 = bci4 + bci5
    bci7 = bch9 + bci2
    bci8 = max(bci6, bci7)
    bci9 = max(cm5, dq5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcj0, bcj2, bcj3, bcj5, bcj9.
    bcj0 = v0 + bci9
    bcj1 = bci8 + bcj0
    bcj2 = bch7 + bcj1
    bcj3 = bch6 + bcj2
    bcj4 = bci4 + bcj0
    bcj5 = max(v0, bci9)
    bcj6 = bci8 + bcj5
    bcj7 = max(bcj4, bcj6)
    bcj8 = bch7 + bcj7
    bcj9 = max(bcj1, bcj8)

    # Sums of side lengths: s0+s1+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bck1, bck3, bck4, bck5, bck7, bck9.
    bck0 = bch6 + bcj9
    bck1 = max(bcj2, bck0)
    bck2 = qf0 + bck1
    bck3 = max(bcj3, bck2)
    bck4 = max(cl8, vu4)
    bck5 = k7 + cu9
    bck6 = max(auv9, bck5)
    bck7 = max(awi8, bck6)
    bck8 = jf8 + bck7
    bck9 = max(ad3, bck8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcl3, bcl5, bcl6, bcl7, bcl8, bcl9.
    bcl0 = max(t9, dr0)
    bcl1 = max(oy1, bbn7)
    bcl2 = auv4 + bcl1
    bcl3 = max(j1, bcl2)
    bcl4 = bcl0 + bcl3
    bcl5 = max(auv5, bcl4)
    bcl6 = bck9 + bcl5
    bcl7 = bck4 + bcl6
    bcl8 = pi6 + bcl7
    bcl9 = bck3 + bcl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcm6, bcm9.
    bcm0 = bck9 + bcl3
    bcm1 = bck7 + bcl5
    bcm2 = max(bcm0, bcm1)
    bcm3 = bck4 + bcm2
    bcm4 = max(bcl6, bcm3)
    bcm5 = pi6 + bcm4
    bcm6 = max(bcl7, bcm5)
    bcm7 = qf0 + bcj3
    bcm8 = fc9 + bck3
    bcm9 = max(bcm7, bcm8)

    # Sums of side lengths: s0+s1+s3+s4+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcn1, bcn4, bcn5, bcn7, bcn9.
    bcn0 = bcm6 + bcm9
    bcn1 = max(bcl9, bcn0)
    bcn2 = cf8 + bcn1
    bcn3 = bcl8 + bcm9
    bcn4 = max(bcn2, bcn3)
    bcn5 = a0 + eu6
    bcn6 = max(bbm8, bcn5)
    bcn7 = afu5 + bcn6
    bcn8 = vm0 + bbm8
    bcn9 = max(bcn7, bcn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bco0, bco3, bco4, bco5, bco7, bco9.
    bco0 = max(ab8, bo3)
    bco1 = e8 + bco0
    bco2 = aap9 + bco0
    bco3 = max(ami2, bco2)
    bco4 = max(bco1, bco3)
    bco5 = bce4 + bco4
    bco6 = max(e7, mh9)
    bco7 = bce4 + bco6
    bco8 = max(aof5, bce4)
    bco9 = ac5 + bco8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcp4, bcp6, bcp8, bcp9.
    bcp0 = max(bco7, bco9)
    bcp1 = bco0 + bcp0
    bcp2 = max(bco5, bcp1)
    bcp3 = bcn9 + bcp2
    bcp4 = bco4 + bcp0
    bcp5 = bbm8 + bcp4
    bcp6 = max(bcp3, bcp5)
    bcp7 = bce4 + bce4
    bcp8 = max(ud9, bcp7)
    bcp9 = max(bco9, bcp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcq0, bcq3, bcq5, bcq8, bcq9.
    bcq0 = bce4 + bcp9
    bcq1 = mw1 + bcq0
    bcq2 = bco9 + bcp8
    bcq3 = max(bcq1, bcq2)
    bcq4 = nh9 + avz5
    bcq5 = max(avz2, bcq4)
    bcq6 = ad5 + bcq5
    bcq7 = nh9 + avz2
    bcq8 = max(bcq6, bcq7)
    bcq9 = max(og3, qd1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcr1, bcr2, bcr4, bcr5, bcr7, bcr8, bcr9.
    bcr0 = bce4 + bcq9
    bcr1 = max(ud9, bcr0)
    bcr2 = max(be8, gl7)
    bcr3 = bbm8 + bcr2
    bcr4 = max(bcn7, bcr3)
    bcr5 = bcr1 + bcr4
    bcr6 = bcq8 + bcr5
    bcr7 = bcq3 + bcr6
    bcr8 = bcp6 + bcr7
    bcr9 = bcq0 + bcr6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bct8, bct9.
    bct0 = bcq5 + bcr5
    bct1 = bce4 + bcr4
    bct2 = bbm8 + bcr1
    bct3 = max(bct1, bct2)
    bct4 = bcq8 + bct3
    bct5 = max(bct0, bct4)
    bct6 = bcq3 + bct5
    bct7 = max(bcr9, bct6)
    bct8 = bcn9 + bcp4
    bct9 = bct7 + bct8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcu6, bcu7, bcu8, bcu9.
    bcu0 = max(bcr8, bct9)
    bcu1 = amo0 + awi5
    bcu2 = amo4 + awk9
    bcu3 = max(bcu1, bcu2)
    bcu4 = j7 + bcu3
    bcu5 = amo4 + awi5
    bcu6 = max(bcu4, bcu5)
    bcu7 = bcu0 + bcu6
    bcu8 = bcr7 + bct8
    bcu9 = bcu3 + bcu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcv7, bcv9.
    bcv0 = max(bcu7, bcu9)
    bcv1 = cr2 + bcv0
    bcv2 = bcu6 + bcu8
    bcv3 = max(bcv1, bcv2)
    bcv4 = bcn4 + bcv3
    bcv5 = bcn4 + bcv0
    bcv6 = bcn1 + bcv3
    bcv7 = max(bcv5, bcv6)
    bcv8 = eo4 + bcv7
    bcv9 = max(bcv4, bcv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcw2, bcw3, bcw9.
    bcw0 = bch2 + bcv9
    bcw1 = bcc0 + bcw0
    bcw2 = bbi3 + bcw1
    bcw3 = bbi1 + bcw1
    bcw4 = bcb7 + bcw0
    bcw5 = bcg9 + bcv9
    bcw6 = bch2 + bcv7
    bcw7 = max(bcw5, bcw6)
    bcw8 = bcc0 + bcw7
    bcw9 = max(bcw4, bcw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcx1, bcx3, bcx4, bcx5, bcx6, bcx7, bcx8, bcx9.
    bcx0 = bbi3 + bcw9
    bcx1 = max(bcw3, bcx0)
    bcx2 = ac9 + bcx1
    bcx3 = max(bcw2, bcx2)
    bcx4 = max(cz6, zr8)
    bcx5 = max(jf8, bcx4)
    bcx6 = max(ma0, bcx5)
    bcx7 = max(cq3, uz9)
    bcx8 = max(j4, cz6)
    bcx9 = max(bcx7, bcx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcy0, bcy1, bcy2, bcy3, bcy6, bcy8, bcy9.
    bcy0 = max(be5, iv3)
    bcy1 = max(zo8, bcy0)
    bcy2 = max(h7, fl1)
    bcy3 = max(eh5, uv1)
    bcy4 = l3 + bcy3
    bcy5 = max(ad3, bcy4)
    bcy6 = bw2 + bcy5
    bcy7 = bg5 + bcy3
    bcy8 = max(bcy5, bcy7)
    bcy9 = g4 + bcy8

    # Sums of side lengths: s2+s3+s5+s7+s10, s0+s4+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bcz1, bcz3, bcz4, bcz6, bcz7, bcz8, bcz9.
    bcz0 = max(bcy6, bcy9)
    bcz1 = s10 + ic4
    bcz2 = aj3 + ec3
    bcz3 = max(fj8, pr4)
    bcz4 = max(bcz2, bcz3)
    bcz5 = d4 + bcz4
    bcz6 = max(j1, bcz5)
    bcz7 = bcz1 + bcz6
    bcz8 = bcz0 + bcz7
    bcz9 = bcz1 + bcz4

    # Sums of side lengths: s2+s3+s5+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bda0, bda4, bda5, bda7, bda8, bda9.
    bda0 = max(bcz6, bcz9)
    bda1 = g4 + bcy6
    bda2 = bda0 + bda1
    bda3 = max(bcz8, bda2)
    bda4 = s3 + cd0
    bda5 = max(ax5, bda4)
    bda6 = bda3 + bda5
    bda7 = bcz7 + bda1
    bda8 = max(bda6, bda7)
    bda9 = bcy2 + bda8

    # Sums of side lengths: s1+s2+s3+s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdb1, bdb2, bdb3, bdb5, bdb6, bdb7, bdb9.
    bdb0 = bda5 + bda7
    bdb1 = max(bda9, bdb0)
    bdb2 = bcy1 + bdb1
    bdb3 = max(mi5, uv1)
    bdb4 = bv3 + bdb3
    bdb5 = max(j1, bdb4)
    bdb6 = cb3 + fj3
    bdb7 = max(iu7, bdb6)
    bdb8 = bv3 + bdb7
    bdb9 = max(j1, bdb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdc0, bdc1, bdc2, bdc3, bdc5, bdc6, bdc7, bdc8, bdc9.
    bdc0 = max(j4, qr6)
    bdc1 = bdb9 + bdc0
    bdc2 = max(eh5, yi3)
    bdc3 = max(bj7, bdc2)
    bdc4 = zo8 + bdc3
    bdc5 = max(j1, bdc4)
    bdc6 = max(w2, bl2)
    bdc7 = bw2 + bdc6
    bdc8 = max(bw2, bdc6)
    bdc9 = bbi4 + bdc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdd0, bdd2, bdd6, bdd9.
    bdd0 = max(bdc7, bdc9)
    bdd1 = bdc5 + bdd0
    bdd2 = bdc1 + bdd1
    bdd3 = bdc3 + bdd0
    bdd4 = bdc5 + bdc8
    bdd5 = max(bdd3, bdd4)
    bdd6 = bdc1 + bdd5
    bdd7 = bdb7 + bdc0
    bdd8 = max(bdb9, bdd7)
    bdd9 = bdd1 + bdd8

    # Sums of side lengths: s2+s3+s5+s6+s9, s2+s3+s5+s8+s10, s2+s3+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bde0, bde2, bde3, bde4, bde5, bde6, bde7, bde8, bde9.
    bde0 = max(bdd6, bdd9)
    bde1 = fl1 + bde0
    bde2 = max(bdd2, bde1)
    bde3 = bdb5 + bde2
    bde4 = s5 + fj2
    bde5 = max(cv2, bde4)
    bde6 = fb7 + bde5
    bde7 = s3 + ch4
    bde8 = s2 + o8
    bde9 = bdb3 + bde8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdf0, bdf1, bdf2, bdf3, bdf4, bdf5, bdf9.
    bdf0 = max(j1, bde9)
    bdf1 = hy2 + bbl8
    bdf2 = bdf0 + bdf1
    bdf3 = bde7 + bdf2
    bdf4 = bde6 + bdf3
    bdf5 = bde3 + bdf4
    bdf6 = bdb5 + bde0
    bdf7 = bdb3 + bde2
    bdf8 = max(bdf6, bdf7)
    bdf9 = bdf4 + bdf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdg0, bdg1, bdg4, bdg8, bdg9.
    bdg0 = max(aj4, bde5)
    bdg1 = bdf3 + bdg0
    bdg2 = bdb3 + bdf1
    bdg3 = hx9 + bbl8
    bdg4 = max(hy2, bdg3)
    bdg5 = bdf0 + bdg4
    bdg6 = max(bdg2, bdg5)
    bdg7 = bde7 + bdg6
    bdg8 = max(bdf2, bdg7)
    bdg9 = bde6 + bdg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdh0, bdh2, bdh4, bdh6, bdh7, bdh8, bdh9.
    bdh0 = max(bdg1, bdg9)
    bdh1 = bde3 + bdh0
    bdh2 = max(bdf9, bdh1)
    bdh3 = ml3 + bdh2
    bdh4 = max(bdf5, bdh3)
    bdh5 = iv3 + bda0
    bdh6 = max(bcz7, bdh5)
    bdh7 = max(iv3, wh6)
    bdh8 = bo1 + bdh7
    bdh9 = max(dr5, fc1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdi0, bdi2, bdi5, bdi8, bdi9.
    bdi0 = dr1 + bdh9
    bdi1 = max(d4, be5)
    bdi2 = max(fc1, bdi1)
    bdi3 = max(dr1, bdh9)
    bdi4 = bdi2 + bdi3
    bdi5 = max(bdi0, bdi4)
    bdi6 = dq7 + bdi5
    bdi7 = bdi0 + bdi2
    bdi8 = max(bdi6, bdi7)
    bdi9 = bdh8 + bdi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdj0, bdj1, bdj2, bdj4, bdj5, bdj6, bdj8, bdj9.
    bdj0 = bdh6 + bdi9
    bdj1 = max(bl2, fc1)
    bdj2 = max(ax5, bdj1)
    bdj3 = bo0 + bdh0
    bdj4 = max(bdf4, bdj3)
    bdj5 = afk8 + bdj4
    bdj6 = bdj2 + bdj5
    bdj7 = bdj0 + bdj6
    bdj8 = bdh4 + bdj7
    bdj9 = bdh2 + bdj7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdk7, bdk9.
    bdk0 = bda0 + bdi9
    bdk1 = bdh8 + bdi5
    bdk2 = max(bo1, bdh7)
    bdk3 = bdi8 + bdk2
    bdk4 = max(bdk1, bdk3)
    bdk5 = bdh6 + bdk4
    bdk6 = max(bdk0, bdk5)
    bdk7 = bdj6 + bdk6
    bdk8 = afk8 + bdh0
    bdk9 = max(bdj4, bdk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdl5, bdl7, bdl9.
    bdl0 = bdj2 + bdk9
    bdl1 = max(bdj5, bdl0)
    bdl2 = bdj0 + bdl1
    bdl3 = max(bdk7, bdl2)
    bdl4 = bdh4 + bdl3
    bdl5 = max(bdj9, bdl4)
    bdl6 = dj9 + bdl5
    bdl7 = max(bdj8, bdl6)
    bdl8 = max(bg0, bbi4)
    bdl9 = s0 + bdl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdm5, bdm7, bdm9.
    bdm0 = max(bj7, bdl9)
    bdm1 = s6 + bdm0
    bdm2 = max(ago4, bdm1)
    bdm3 = g4 + bdm2
    bdm4 = a2 + bdm0
    bdm5 = max(bdm2, bdm4)
    bdm6 = dr1 + bdm5
    bdm7 = max(bdm3, bdm6)
    bdm8 = max(k9, bda4)
    bdm9 = max(fl1, bdm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdn3, bdn5, bdn6, bdn7, bdn8, bdn9.
    bdn0 = max(oa4, bde4)
    bdn1 = bl2 + bdn0
    bdn2 = max(tw8, bdn1)
    bdn3 = np9 + bdn2
    bdn4 = bdm9 + bdn3
    bdn5 = bdm7 + bdn4
    bdn6 = bdm5 + bdn4
    bdn7 = np9 + bdn0
    bdn8 = max(b6, dq7)
    bdn9 = bdn2 + bdn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdo5, bdo7, bdo8, bdo9.
    bdo0 = max(bdn7, bdn9)
    bdo1 = bdm9 + bdo0
    bdo2 = max(bdn3, bdo1)
    bdo3 = bdm7 + bdo2
    bdo4 = max(bdn6, bdo3)
    bdo5 = max(wh6, bde8)
    bdo6 = bdo4 + bdo5
    bdo7 = max(bdn5, bdo6)
    bdo8 = max(bl2, my5)
    bdo9 = ra0 + bdo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdp3, bdp6, bdp8, bdp9.
    bdp0 = max(bde7, bdo8)
    bdp1 = nd1 + bdp0
    bdp2 = max(bdo9, bdp1)
    bdp3 = ayl3 + bdp2
    bdp4 = max(bg6, my5)
    bdp5 = hz0 + bdp0
    bdp6 = max(bdp2, bdp5)
    bdp7 = bdp4 + bdp6
    bdp8 = max(bdp3, bdp7)
    bdp9 = bdo7 + bdp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdq2, bdq5, bdq6, bdq7, bdq9.
    bdq0 = bdn5 + bdo5
    bdq1 = bdp6 + bdq0
    bdq2 = max(bdp9, bdq1)
    bdq3 = oy4 + bdq2
    bdq4 = bdp8 + bdq0
    bdq5 = max(bdq3, bdq4)
    bdq6 = bdl7 + bdq5
    bdq7 = bdb2 + bdq6
    bdq8 = bcy1 + bda8
    bdq9 = max(bdb1, bdq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdr5, bdr7, bdr8, bdr9.
    bdr0 = bdq6 + bdq9
    bdr1 = bdl7 + bdq2
    bdr2 = bdl5 + bdq5
    bdr3 = max(bdr1, bdr2)
    bdr4 = bdb2 + bdr3
    bdr5 = max(bdr0, bdr4)
    bdr6 = ac1 + bdr5
    bdr7 = max(bdq7, bdr6)
    bdr8 = max(bo6, oa4)
    bdr9 = max(cz6, aiw6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdt5, bdt7, bdt8, bdt9.
    bdt0 = j1 + bdr9
    bdt1 = max(dw4, iv3)
    bdt2 = s0 + bdt1
    bdt3 = max(aun2, bdt2)
    bdt4 = bdr9 + bdt3
    bdt5 = max(j1, bdt4)
    bdt6 = aqf7 + bdt5
    bdt7 = max(bdt0, bdt6)
    bdt8 = max(mi3, bdb6)
    bdt9 = max(mi5, bdt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdu3, bdu4, bdu9.
    bdu0 = dj9 + bdt9
    bdu1 = max(j1, bdu0)
    bdu2 = bdt7 + bdu1
    bdu3 = bdr8 + bdu2
    bdu4 = max(ax5, wm6)
    bdu5 = bdt5 + bdu1
    bdu6 = bdt7 + bdt9
    bdu7 = max(bdu5, bdu6)
    bdu8 = bdr8 + bdu7
    bdu9 = max(bdu2, bdu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdv1, bdv2, bdv3, bdv4, bdv5, bdv7, bdv8, bdv9.
    bdv0 = bdu4 + bdu9
    bdv1 = max(bdu3, bdv0)
    bdv2 = bdr7 + bdv1
    bdv3 = max(bw3, cz6)
    bdv4 = max(nz3, tx3)
    bdv5 = max(bdv3, bdv4)
    bdv6 = max(cf6, zo8)
    bdv7 = max(jh5, bdv6)
    bdv8 = max(bbl7, bdv7)
    bdv9 = max(oa4, tx3)

    # Sums of side lengths: s1+s4+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdw0, bdw3, bdw4, bdw5, bdw6, bdw9.
    bdw0 = s4 + dq8
    bdw1 = max(cq3, bdw0)
    bdw2 = bdv9 + bdw1
    bdw3 = bdv8 + bdw2
    bdw4 = bdv5 + bdw3
    bdw5 = bdv2 + bdw4
    bdw6 = bcx9 + bdw5
    bdw7 = max(bdv9, bdw1)
    bdw8 = bdv8 + bdw7
    bdw9 = max(bdw2, bdw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdx9.
    bdx0 = bdv5 + bdw9
    bdx1 = max(bdw3, bdx0)
    bdx2 = bdv2 + bdx1
    bdx3 = bdr7 + bdu9
    bdx4 = bdr5 + bdv1
    bdx5 = max(bdx3, bdx4)
    bdx6 = bdw4 + bdx5
    bdx7 = max(bdx2, bdx6)
    bdx8 = bcx9 + bdx7
    bdx9 = max(bdw5, bdx8)

    # Sums of side lengths: s1+s2+s3+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdy3, bdy6, bdy7, bdy8, bdy9.
    bdy0 = max(wh6, bbl7)
    bdy1 = max(dj9, bdy0)
    bdy2 = bdx9 + bdy1
    bdy3 = max(bdw6, bdy2)
    bdy4 = ic4 + bdy3
    bdy5 = bdw6 + bdy1
    bdy6 = max(bdy4, bdy5)
    bdy7 = max(du7, il5)
    bdy8 = s3 + y5
    bdy9 = max(bc0, bdy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bdz4, bdz5, bdz6, bdz9.
    bdz0 = max(aqi7, bcz3)
    bdz1 = d4 + bdz0
    bdz2 = max(j1, bdz1)
    bdz3 = oi7 + bcy3
    bdz4 = max(j1, bdz3)
    bdz5 = bdz2 + bdz4
    bdz6 = bf8 + bdz5
    bdz7 = bcy3 + bdz2
    bdz8 = bdz0 + bdz4
    bdz9 = max(bdz7, bdz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bea1, bea3, bea4, bea5, bea6, bea8, bea9.
    bea0 = bf8 + bdz9
    bea1 = max(bdz5, bea0)
    bea2 = h7 + bea1
    bea3 = max(bdz6, bea2)
    bea4 = bdy9 + bea3
    bea5 = max(du7, fc1)
    bea6 = max(fj4, ud0)
    bea7 = bea5 + bea6
    bea8 = max(kp8, bea7)
    bea9 = max(d4, uz9)

    # Sums of side lengths: s0+s2+s3+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: beb0, beb1, beb2, beb3, beb4, beb5, beb6, beb7, beb8, beb9.
    beb0 = max(o1, bea9)
    beb1 = bea8 + beb0
    beb2 = max(w2, db1)
    beb3 = og6 + beb2
    beb4 = apz6 + beb3
    beb5 = c2 + be8
    beb6 = max(og6, oy0)
    beb7 = max(beb5, beb6)
    beb8 = apz6 + beb7
    beb9 = apz9 + beb3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bec0, bec2, bec5, bec7, bec8, bec9.
    bec0 = max(beb8, beb9)
    bec1 = bc0 + bec0
    bec2 = max(beb4, bec1)
    bec3 = fq4 + bec2
    bec4 = fq4 + bec0
    bec5 = max(bec2, bec4)
    bec6 = ml5 + bec5
    bec7 = max(bec3, bec6)
    bec8 = max(w2, am6)
    bec9 = max(hx1, bec8)

    # Sums of side lengths: s0+s2+s3+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bed2, bed3, bed4, bed5, bed6, bed7, bed8, bed9.
    bed0 = max(uz9, aer0)
    bed1 = aqf8 + bed0
    bed2 = max(aqg9, bed1)
    bed3 = j1 + bed2
    bed4 = bec9 + bed3
    bed5 = d6 + gv8
    bed6 = j4 + aqf8
    bed7 = bed5 + bed6
    bed8 = max(bu2, fv2)
    bed9 = bed2 + bed8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bee3, bee6, bee7, bee8, bee9.
    bee0 = max(bed7, bed9)
    bee1 = hx1 + bec8
    bee2 = bee0 + bee1
    bee3 = max(bed4, bee2)
    bee4 = ml3 + bee3
    bee5 = bed3 + bee1
    bee6 = max(bee4, bee5)
    bee7 = bec7 + bee6
    bee8 = max(hm1, iv3)
    bee9 = max(o1, bl2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bef0, bef1, bef3, bef4, bef7, bef8, bef9.
    bef0 = max(bee8, bee9)
    bef1 = bee7 + bef0
    bef2 = beb1 + bef1
    bef3 = bea4 + bef2
    bef4 = bdy7 + bef3
    bef5 = bdy9 + bea1
    bef6 = max(bea3, bef5)
    bef7 = bef2 + bef6
    bef8 = bec5 + bee6
    bef9 = bec7 + bee3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: beg9.
    beg0 = max(bef8, bef9)
    beg1 = bef0 + beg0
    beg2 = max(bee7, beg1)
    beg3 = beb1 + beg2
    beg4 = bea6 + beb0
    beg5 = max(bea8, beg4)
    beg6 = bef1 + beg5
    beg7 = max(beg3, beg6)
    beg8 = bea4 + beg7
    beg9 = max(bef7, beg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: beh2, beh6, beh9.
    beh0 = bdy7 + beg9
    beh1 = max(bef3, beh0)
    beh2 = max(fb7, ml3)
    beh3 = max(cf5, beh2)
    beh4 = max(jf7, beh3)
    beh5 = beh1 + beh4
    beh6 = max(bef4, beh5)
    beh7 = h8 + beh6
    beh8 = bef4 + beh4
    beh9 = max(beh7, beh8)

    # Sums of side lengths: s0+s1+s3+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bei0, bei1, bei2, bei3, bei4, bei6, bei7, bei8, bei9.
    bei0 = max(cr2, jf7)
    bei1 = max(hv5, bei0)
    bei2 = max(w1, ew7)
    bei3 = max(du7, bei2)
    bei4 = max(og6, aze2)
    bei5 = b4 + bei4
    bei6 = max(j1, bei5)
    bei7 = max(fc1, fq3)
    bei8 = j1 + bei7
    bei9 = d3 + ac9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bej0, bej2, bej4, bej5, bej6, bej7, bej8, bej9.
    bej0 = max(hk1, bei9)
    bej1 = bei7 + bej0
    bej2 = max(j1, bej1)
    bej3 = q4 + bej2
    bej4 = max(bei8, bej3)
    bej5 = bei6 + bej4
    bej6 = bei3 + bej5
    bej7 = bei1 + bej6
    bej8 = bei4 + bej4
    bej9 = bei6 + bej2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bek6, bek8, bek9.
    bek0 = max(bej8, bej9)
    bek1 = bei3 + bek0
    bek2 = max(bej5, bek1)
    bek3 = bei1 + bek2
    bek4 = max(bej6, bek3)
    bek5 = max(wh6, bei0)
    bek6 = max(bea5, bek5)
    bek7 = bek4 + bek6
    bek8 = max(bej7, bek7)
    bek9 = max(l3, hy0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bel1, bel3, bel4, bel5, bel6, bel9.
    bel0 = jf8 + bek9
    bel1 = max(jf8, bek9)
    bel2 = co4 + bel1
    bel3 = max(bel0, bel2)
    bel4 = max(fc1, aox9)
    bel5 = bel3 + bel4
    bel6 = o1 + bel5
    bel7 = bel1 + bel4
    bel8 = max(bel3, bel7)
    bel9 = o1 + bel8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bem3, bem5, bem7, bem8, bem9.
    bem0 = max(bel5, bel9)
    bem1 = q4 + bem0
    bem2 = max(bel6, bem1)
    bem3 = ml5 + bem2
    bem4 = ml5 + bem0
    bem5 = max(bem2, bem4)
    bem6 = ajj6 + bem5
    bem7 = max(bem3, bem6)
    bem8 = bek8 + bem7
    bem9 = bej7 + bek6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ben5, ben8, ben9.
    ben0 = bem5 + bem9
    ben1 = max(bem8, ben0)
    ben2 = e8 + ben1
    ben3 = bem7 + bem9
    ben4 = max(ben2, ben3)
    ben5 = beh9 + ben4
    ben6 = beh6 + ben4
    ben7 = beh9 + ben1
    ben8 = max(ben6, ben7)
    ben9 = a6 + ben8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: beo0, beo2, beo4, beo6, beo7, beo8, beo9.
    beo0 = max(ben5, ben9)
    beo1 = w1 + bem5
    beo2 = max(bem3, beo1)
    beo3 = max(c8, w2)
    beo4 = vn1 + beo3
    beo5 = ayb7 + beo4
    beo6 = beo2 + beo5
    beo7 = max(fb7, hv9)
    beo8 = bem5 + beo5
    beo9 = vn4 + beo3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bep0, bep6, bep9.
    bep0 = max(vn1, beo9)
    bep1 = ayb7 + bep0
    bep2 = max(beo4, bep1)
    bep3 = beo2 + bep2
    bep4 = max(beo8, bep3)
    bep5 = beo7 + bep4
    bep6 = max(beo6, bep5)
    bep7 = r9 + bep6
    bep8 = beo6 + beo7
    bep9 = max(bep7, bep8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: beq1, beq2, beq4, beq6, beq7, beq8, beq9.
    beq0 = ov6 + qt1
    beq1 = max(qr7, beq0)
    beq2 = max(ad7, fj8)
    beq3 = gg1 + beq2
    beq4 = max(j1, beq3)
    beq5 = fj9 + ml5
    beq6 = max(j1, beq5)
    beq7 = yq4 + beq6
    beq8 = beq4 + beq7
    beq9 = beq1 + beq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ber3, ber6, ber8, ber9.
    ber0 = mj4 + afz5
    ber1 = max(afz3, ber0)
    ber2 = afi5 + afz5
    ber3 = max(ber1, ber2)
    ber4 = b0 + ber3
    ber5 = afi5 + ber1
    ber6 = max(ber4, ber5)
    ber7 = bw2 + yj6
    ber8 = max(yi7, ber7)
    ber9 = max(mj4, ny1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bet5, bet6, bet9.
    bet0 = yj6 + ber9
    bet1 = max(ber8, bet0)
    bet2 = b0 + bet1
    bet3 = ber8 + ber9
    bet4 = max(bet2, bet3)
    bet5 = ber6 + bet4
    bet6 = beq9 + bet5
    bet7 = ber3 + bet4
    bet8 = ber6 + bet1
    bet9 = max(bet7, bet8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: beu0, beu9.
    beu0 = beq9 + bet9
    beu1 = qt1 + beq8
    beu2 = beq2 + beq7
    beu3 = fj9 + yq4
    beu4 = max(beq6, beu3)
    beu5 = beq4 + beu4
    beu6 = max(beu2, beu5)
    beu7 = beq1 + beu6
    beu8 = max(beu1, beu7)
    beu9 = bet5 + beu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bev6, bev8, bev9.
    bev0 = max(beu0, beu9)
    bev1 = bv2 + bev0
    bev2 = max(bet6, bev1)
    bev3 = bep9 + bev2
    bev4 = bep6 + bev2
    bev5 = bep9 + bev0
    bev6 = max(bev4, bev5)
    bev7 = eo4 + bev6
    bev8 = max(bev3, bev7)
    bev9 = max(bw2, fa5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bew2, bew3, bew8, bew9.
    bew0 = ok2 + bev9
    bew1 = max(j1, bew0)
    bew2 = oy1 + bew1
    bew3 = jf8 + bew2
    bew4 = j1 + ok2
    bew5 = max(vp3, wt7)
    bew6 = max(xa7, bew5)
    bew7 = bew1 + bew6
    bew8 = max(bew4, bew7)
    bew9 = gm9 + bew8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bex6, bex8, bex9.
    bex0 = max(bew3, bew9)
    bex1 = max(bew2, bew8)
    bex2 = t9 + bex1
    bex3 = max(bew3, bex2)
    bex4 = bex0 + bex3
    bex5 = max(bew9, bex3)
    bex6 = bex1 + bex5
    bex7 = c8 + bex6
    bex8 = max(bex4, bex7)
    bex9 = axq5 + bex8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bey3, bey4, bey6, bey8, bey9.
    bey0 = bax5 + bex6
    bey1 = max(bex9, bey0)
    bey2 = acb6 + bey1
    bey3 = bax5 + bex8
    bey4 = max(bey2, bey3)
    bey5 = c8 + jq1
    bey6 = max(j1, bey5)
    bey7 = fv9 + vn0
    bey8 = max(j1, bey7)
    bey9 = bey6 + bey8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bez4, bez5, bez7, bez8, bez9.
    bez0 = fv9 + bey6
    bez1 = jq1 + bey8
    bez2 = max(bez0, bez1)
    bez3 = max(q4, y5)
    bez4 = max(bg5, bez3)
    bez5 = max(r9, bez4)
    bez6 = bez2 + bez5
    bez7 = max(bey9, bez6)
    bez8 = max(ok2, pe3)
    bez9 = aa7 + bez8

    # Sums of side lengths: s4+s5+s6+s8+s10, s4+s5+s6+s8+s9+s10, s0+s1+s3+s4+s5+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfa0, bfa1, bfa6, bfa7, bfa8, bfa9.
    bfa0 = s5 + cq8
    bfa1 = s9 + bfa0
    bfa2 = max(aa6, bfa1)
    bfa3 = v0 + aa6
    bfa4 = max(bez8, bfa3)
    bfa5 = bfa2 + bfa4
    bfa6 = max(bez9, bfa5)
    bfa7 = v0 + bfa6
    bfa8 = fj8 + bfa7
    bfa9 = j5 + bfa4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfb1, bfb3, bfb5, bfb6, bfb7, bfb9.
    bfb0 = gp2 + bfa9
    bfb1 = max(bfa8, bfb0)
    bfb2 = jz7 + qy6
    bfb3 = max(jz7, qy6)
    bfb4 = bbc9 + bfb3
    bfb5 = max(bfb2, bfb4)
    bfb6 = max(iv8, ri5)
    bfb7 = max(er9, bfb6)
    bfb8 = b4 + axr1
    bfb9 = max(vq7, bfb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfc0, bfc1, bfc3, bfc4, bfc5, bfc6, bfc8, bfc9.
    bfc0 = bfb7 + bfb9
    bfc1 = bfb5 + bfc0
    bfc2 = bfb1 + bfc1
    bfc3 = bej4 + bfc2
    bfc4 = bez7 + bfc3
    bfc5 = bej2 + bfc2
    bfc6 = bfb3 + bfc0
    bfc7 = axr1 + bfb7
    bfc8 = max(bfb9, bfc7)
    bfc9 = bfb5 + bfc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfd7, bfd9.
    bfd0 = max(bfc6, bfc9)
    bfd1 = bfb1 + bfd0
    bfd2 = gp2 + bfa6
    bfd3 = bfc1 + bfd2
    bfd4 = max(bfd1, bfd3)
    bfd5 = bej4 + bfd4
    bfd6 = max(bfc5, bfd5)
    bfd7 = bey9 + bez5
    bfd8 = bfd6 + bfd7
    bfd9 = max(bfc4, bfd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfe2, bfe3, bfe5, bfe9.
    bfe0 = hg4 + bfd9
    bfe1 = bfc3 + bfd7
    bfe2 = max(bfe0, bfe1)
    bfe3 = hy4 + bfe2
    bfe4 = max(bfa7, bfa9)
    bfe5 = hv1 + bfe4
    bfe6 = hv1 + bfa6
    bfe7 = max(bfe4, bfe6)
    bfe8 = bdj1 + bfe7
    bfe9 = max(bfe5, bfe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bff2, bff3, bff4, bff6, bff7, bff8, bff9.
    bff0 = dq4 + bfe9
    bff1 = bdj1 + bfe5
    bff2 = max(bff0, bff1)
    bff3 = max(q4, fc1)
    bff4 = max(tn8, bff3)
    bff5 = fc6 + aqa7
    bff6 = max(aqa4, bff5)
    bff7 = max(qr6, xc5)
    bff8 = bff6 + bff7
    bff9 = t9 + bfa6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfg0, bfg1, bfg2, bfg3, bfg4, bfg5, bfg6, bfg9.
    bfg0 = max(bfa9, bff9)
    bfg1 = j1 + bfg0
    bfg2 = bff8 + bfg1
    bfg3 = bff4 + bfg2
    bfg4 = bff2 + bfg3
    bfg5 = bfe3 + bfg4
    bfg6 = bey4 + bfg5
    bfg7 = hy4 + bfd9
    bfg8 = hy7 + bfe2
    bfg9 = max(bfg7, bfg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfh0, bfh9.
    bfh0 = bfg4 + bfg9
    bfh1 = ua4 + bfg0
    bfh2 = max(bfa8, bfh1)
    bfh3 = bff8 + bfh2
    bfh4 = aqa7 + bff7
    bfh5 = max(bff6, bfh4)
    bfh6 = bfg1 + bfh5
    bfh7 = max(bfh3, bfh6)
    bfh8 = bff4 + bfh7
    bfh9 = max(bfg2, bfh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfi7, bfi9.
    bfi0 = bff2 + bfh9
    bfi1 = bfe9 + bfg3
    bfi2 = max(bfi0, bfi1)
    bfi3 = bfe3 + bfi2
    bfi4 = max(bfh0, bfi3)
    bfi5 = jf7 + bey4
    bfi6 = acb6 + bey3
    bfi7 = max(bfi5, bfi6)
    bfi8 = bfi4 + bfi7
    bfi9 = max(bfg6, bfi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfj4, bfj8, bfj9.
    bfj0 = ac2 + bfi9
    bfj1 = bfg5 + bfi7
    bfj2 = max(bfj0, bfj1)
    bfj3 = bev8 + bfj2
    bfj4 = beo0 + bfj3
    bfj5 = bev6 + bfj2
    bfj6 = bev8 + bfi9
    bfj7 = max(bfj5, bfj6)
    bfj8 = beo0 + bfj7
    bfj9 = ben8 + bfj3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfk0, bfk2, bfk3, bfk5, bfk6, bfk8, bfk9.
    bfk0 = max(bfj8, bfj9)
    bfk1 = dk1 + bfk0
    bfk2 = max(bfj4, bfk1)
    bfk3 = max(e8, az4)
    bfk4 = bfc8 + bfk3
    bfk5 = max(bfc0, bfk4)
    bfk6 = max(qk3, rx0)
    bfk7 = s9 + bfk6
    bfk8 = max(fj8, mi5)
    bfk9 = max(bfk7, bfk8)

    # Sums of side lengths: s1+s3+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfl1, bfl3, bfl4, bfl5, bfl6, bfl8, bfl9.
    bfl0 = max(cj8, bfk9)
    bfl1 = ad3 + bfl0
    bfl2 = max(dq3, bch7)
    bfl3 = max(hy0, op4)
    bfl4 = bfl2 + bfl3
    bfl5 = s8 + lt1
    bfl6 = max(tn7, bfl5)
    bfl7 = oi7 + bfl6
    bfl8 = max(dq6, bfl7)
    bfl9 = bfl4 + bfl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfm0, bfm3, bfm5, bfm6, bfm7, bfm8, bfm9.
    bfm0 = max(bch7, bfl3)
    bfm1 = bfl8 + bfm0
    bfm2 = bfl4 + bfl6
    bfm3 = max(bfm1, bfm2)
    bfm4 = abt8 + bfm3
    bfm5 = max(bfl9, bfm4)
    bfm6 = max(fz6, abt8)
    bfm7 = max(abu1, bfm6)
    bfm8 = op4 + bfm7
    bfm9 = abu1 + bfm6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfn1, bfn2, bfn3, bfn4, bfn5, bfn6, bfn7, bfn9.
    bfn0 = max(bfm8, bfm9)
    bfn1 = mt3 + bfn0
    bfn2 = bfm5 + bfn1
    bfn3 = max(qj2, agk6)
    bfn4 = max(gl7, bav2)
    bfn5 = j1 + bfn4
    bfn6 = bfn3 + bfn5
    bfn7 = bfn2 + bfn6
    bfn8 = mt3 + bfm7
    bfn9 = max(bfn0, bfn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfo5, bfo9.
    bfo0 = bfm5 + bfn9
    bfo1 = bfm3 + bfn1
    bfo2 = max(bfo0, bfo1)
    bfo3 = bfn6 + bfo2
    bfo4 = pe3 + bfn4
    bfo5 = max(j1, bfo4)
    bfo6 = bfn3 + bfo5
    bfo7 = max(bfn5, bfo6)
    bfo8 = bfn2 + bfo7
    bfo9 = max(bfo3, bfo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfp4, bfp6, bfp7, bfp9.
    bfp0 = ri5 + bfo9
    bfp1 = max(bfn7, bfp0)
    bfp2 = l1 + bfp1
    bfp3 = l1 + bfo9
    bfp4 = max(bfp1, bfp3)
    bfp5 = t9 + bfp4
    bfp6 = max(bfp2, bfp5)
    bfp7 = bfl1 + bfp6
    bfp8 = max(fr2, bfk6)
    bfp9 = bfk9 + bfp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfq5, bfq8, bfq9.
    bfq0 = bfp6 + bfp9
    bfq1 = bfl1 + bfp4
    bfq2 = max(bfq0, bfq1)
    bfq3 = cv2 + bfq2
    bfq4 = max(bfp7, bfq3)
    bfq5 = bfk5 + bfq4
    bfq6 = bfc8 + bfq4
    bfq7 = bfk5 + bfq2
    bfq8 = max(bfq6, bfq7)
    bfq9 = er9 + bfq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfr0, bfr1, bfr4, bfr6, bfr7, bfr8, bfr9.
    bfr0 = max(bfq5, bfq9)
    bfr1 = max(dr5, qr6)
    bfr2 = max(d4, bbi4)
    bfr3 = fl2 + bfr2
    bfr4 = max(fl2, bfr2)
    bfr5 = dq5 + bfr4
    bfr6 = max(bfr3, bfr5)
    bfr7 = max(d4, qr6)
    bfr8 = max(hx7, bfr7)
    bfr9 = o1 + bfr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bft1, bft2, bft3, bft5, bft6, bft7, bft8, bft9.
    bft0 = hx7 + bfr7
    bft1 = max(bfr9, bft0)
    bft2 = bfr6 + bft1
    bft3 = max(ac9, dq3)
    bft4 = ajt8 + bft3
    bft5 = max(ago4, bft4)
    bft6 = max(fr2, og6)
    bft7 = max(ok1, bft6)
    bft8 = max(hh1, bft7)
    bft9 = max(bu2, bft8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfu3, bfu4, bfu7, bfu8, bfu9.
    bfu0 = ac9 + bft9
    bfu1 = max(j1, bfu0)
    bfu2 = bft5 + bfu1
    bfu3 = bft2 + bfu2
    bfu4 = bfr1 + bfu3
    bfu5 = bfr6 + bfr8
    bfu6 = bfr4 + bft1
    bfu7 = max(bfu5, bfu6)
    bfu8 = bfu2 + bfu7
    bfu9 = ajt8 + bfu1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfv5, bfv7, bfv8, bfv9.
    bfv0 = bft5 + bft9
    bfv1 = max(bfu9, bfv0)
    bfv2 = bft2 + bfv1
    bfv3 = max(bfu8, bfv2)
    bfv4 = bfr1 + bfv3
    bfv5 = max(bfu3, bfv4)
    bfv6 = ml3 + bfv5
    bfv7 = max(bfu4, bfv6)
    bfv8 = max(w2, oy4)
    bfv9 = j4 + bfl6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfw0, bfw1, bfw3, bfw4, bfw5, bfw6, bfw7, bfw8, bfw9.
    bfw0 = max(dq6, bfv9)
    bfw1 = max(og6, yd5)
    bfw2 = dq8 + bfw1
    bfw3 = max(j1, bfw2)
    bfw4 = bfw0 + bfw3
    bfw5 = agl5 + bfw4
    bfw6 = j1 + beb2
    bfw7 = bfw5 + bfw6
    bfw8 = max(hh1, oy0)
    bfw9 = max(ad2, bfw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfx3, bfx6, bfx9.
    bfx0 = max(yi3, bfw9)
    bfx1 = beb2 + bfx0
    bfx2 = max(j1, bfx1)
    bfx3 = bfw5 + bfx2
    bfx4 = bfl6 + bfw3
    bfx5 = bfw0 + bfw1
    bfx6 = max(bfx4, bfx5)
    bfx7 = agl5 + bfx6
    bfx8 = agm1 + bfw4
    bfx9 = max(bfx7, bfx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfy1, bfy3, bfy5, bfy7, bfy8, bfy9.
    bfy0 = bfw6 + bfx9
    bfy1 = max(bfx3, bfy0)
    bfy2 = bc0 + bfy1
    bfy3 = max(bfw7, bfy2)
    bfy4 = max(fj5, ic2)
    bfy5 = max(yi3, bfy4)
    bfy6 = beh2 + bfy5
    bfy7 = max(j1, bfy6)
    bfy8 = max(k9, dq3)
    bfy9 = j1 + bfy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bfz4, bfz5, bfz9.
    bfz0 = bfw9 + bfy8
    bfz1 = max(j1, bfz0)
    bfz2 = dq7 + bfz1
    bfz3 = max(bfy9, bfz2)
    bfz4 = bfy7 + bfz3
    bfz5 = bfy3 + bfz4
    bfz6 = bfy5 + bfz3
    bfz7 = bfy7 + bfz1
    bfz8 = max(bfz6, bfz7)
    bfz9 = bfy3 + bfz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bga1, bga3, bga5, bga7, bga8, bga9.
    bga0 = bfy1 + bfz4
    bga1 = max(bfz9, bga0)
    bga2 = ml5 + bga1
    bga3 = max(bfz5, bga2)
    bga4 = h7 + bcz3
    bga5 = max(j1, bga4)
    bga6 = max(ac9, il5)
    bga7 = fc1 + bga6
    bga8 = max(fc1, bga6)
    bga9 = baf9 + bga8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgb0, bgb3, bgb4, bgb5, bgb6, bgb8, bgb9.
    bgb0 = max(bga7, bga9)
    bgb1 = dk4 + bgb0
    bgb2 = baf9 + bga7
    bgb3 = max(bgb1, bgb2)
    bgb4 = bga5 + bgb3
    bgb5 = bga3 + bgb4
    bgb6 = px1 + bgb5
    bgb7 = bfv8 + bgb6
    bgb8 = bfv7 + bgb7
    bgb9 = bfv5 + bgb7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgc9.
    bgc0 = bga5 + bgb0
    bgc1 = bcz3 + bgb3
    bgc2 = max(bgc0, bgc1)
    bgc3 = bga3 + bgc2
    bgc4 = bga1 + bgb4
    bgc5 = max(bgc3, bgc4)
    bgc6 = px1 + bgc5
    bgc7 = max(bgb5, bgc6)
    bgc8 = bfv8 + bgc7
    bgc9 = max(bgb6, bgc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgd3, bgd4, bgd6, bgd7, bgd8, bgd9.
    bgd0 = bfv7 + bgc9
    bgd1 = max(bgb9, bgd0)
    bgd2 = bv2 + bgd1
    bgd3 = max(bgb8, bgd2)
    bgd4 = bfr0 + bgd3
    bgd5 = max(ac2, fl4)
    bgd6 = max(ml5, bgd5)
    bgd7 = bgd4 + bgd6
    bgd8 = max(b6, dk1)
    bgd9 = bfr0 + bgd1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bge3, bge5, bge6, bge7, bge8, bge9.
    bge0 = bfq8 + bgd3
    bge1 = max(bgd9, bge0)
    bge2 = bgd6 + bge1
    bge3 = max(bgd4, bge2)
    bge4 = bgd8 + bge3
    bge5 = max(bgd7, bge4)
    bge6 = max(dq7, eo4)
    bge7 = max(axc4, bge6)
    bge8 = max(dj5, wh6)
    bge9 = bge7 + bge8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgf0, bgf6, bgf8, bgf9.
    bgf0 = bfk3 + bge9
    bgf1 = max(ai5, zr8)
    bgf2 = ef9 + acn5
    bgf3 = max(rf3, bgf2)
    bgf4 = bgf1 + bgf3
    bgf5 = acn5 + bgf1
    bgf6 = max(bgf3, bgf5)
    bgf7 = er9 + bgf6
    bgf8 = max(bgf4, bgf7)
    bgf9 = bgf0 + bgf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgg7, bgg8, bgg9.
    bgg0 = bgf0 + bgf6
    bgg1 = max(bge7, bge8)
    bgg2 = bfk3 + bgg1
    bgg3 = max(bge9, bgg2)
    bgg4 = bgf8 + bgg3
    bgg5 = max(bgg0, bgg4)
    bgg6 = dr8 + bgg5
    bgg7 = max(bgf9, bgg6)
    bgg8 = max(d7, k9)
    bgg9 = fl4 + bgg8

    # Sums of side lengths: s0+s2+s4+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgh1, bgh2, bgh3, bgh6, bgh7, bgh8, bgh9.
    bgh0 = max(dr1, fj2)
    bgh1 = au2 + da2
    bgh2 = max(fp9, mi5)
    bgh3 = max(bgh1, bgh2)
    bgh4 = bgh0 + bgh3
    bgh5 = max(j1, bgh4)
    bgh6 = bgg9 + bgh5
    bgh7 = bgg9 + bgh3
    bgh8 = max(fl4, bgg8)
    bgh9 = bgh5 + bgh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgi2, bgi4, bgi6, bgi7, bgi8, bgi9.
    bgi0 = max(bgh7, bgh9)
    bgi1 = dq7 + bgi0
    bgi2 = max(bgh6, bgi1)
    bgi3 = bgg7 + bgi2
    bgi4 = dr8 + bgf9
    bgi5 = bgi0 + bgi4
    bgi6 = max(bgi3, bgi5)
    bgi7 = max(iu1, beh2)
    bgi8 = max(eh6, bgh2)
    bgi9 = max(uz2, bgi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgj3, bgj5, bgj6, bgj7, bgj9.
    bgj0 = j1 + bgi9
    bgj1 = bft7 + bgi9
    bgj2 = uz2 + bgi8
    bgj3 = max(bgj1, bgj2)
    bgj4 = ml3 + bgj3
    bgj5 = max(bgj0, bgj4)
    bgj6 = bgi7 + bgj5
    bgj7 = j1 + zn5
    bgj8 = zn5 + bgi8
    bgj9 = max(j1, bgj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgk1, bgk4, bgk5, bgk6, bgk7, bgk9.
    bgk0 = eo4 + bgj9
    bgk1 = max(bgj7, bgk0)
    bgk2 = max(hh1, bed5)
    bgk3 = du9 + bgk2
    bgk4 = max(j1, bgk3)
    bgk5 = j1 + bgk4
    bgk6 = beb2 + bgk5
    bgk7 = j1 + bgk2
    bgk8 = bfk8 + bgk4
    bgk9 = max(bgk7, bgk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgl3, bgl6, bgl7, bgl8, bgl9.
    bgl0 = beb2 + bgk9
    bgl1 = max(bgk5, bgl0)
    bgl2 = ai5 + bgl1
    bgl3 = max(bgk6, bgl2)
    bgl4 = max(wh6, bbl8)
    bgl5 = bgl3 + bgl4
    bgl6 = bgk1 + bgl5
    bgl7 = bgj6 + bgl6
    bgl8 = bgj9 + bgl5
    bgl9 = bgl1 + bgl4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgm7, bgm9.
    bgm0 = max(bgl3, bgl9)
    bgm1 = bgk1 + bgm0
    bgm2 = max(bgl8, bgm1)
    bgm3 = bgj6 + bgm2
    bgm4 = bgi7 + bgj3
    bgm5 = max(bgj5, bgm4)
    bgm6 = bgl6 + bgm5
    bgm7 = max(bgm3, bgm6)
    bgm8 = fj2 + bgm7
    bgm9 = max(bgl7, bgm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgn3, bgn6, bgn7, bgn9.
    bgn0 = bgi6 + bgm9
    bgn1 = bgi2 + bgi4
    bgn2 = bgm7 + bgn1
    bgn3 = max(bgn0, bgn2)
    bgn4 = b6 + bgn3
    bgn5 = bgm9 + bgn1
    bgn6 = max(bgn4, bgn5)
    bgn7 = arl1 + bgf8
    bgn8 = arl1 + bgf6
    bgn9 = max(bgf8, bgn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgo2, bgo6, bgo8, bgo9.
    bgo0 = d7 + bgn9
    bgo1 = max(bgn7, bgo0)
    bgo2 = fq5 + bgo1
    bgo3 = fq5 + bgn9
    bgo4 = fq9 + bgo1
    bgo5 = max(bgo3, bgo4)
    bgo6 = max(t9, abn4)
    bgo7 = bgo5 + bgo6
    bgo8 = max(bgo2, bgo7)
    bgo9 = max(dq3, bgi7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgp0, bgp3, bgp5, bgp6, bgp8, bgp9.
    bgp0 = max(qo6, adv2)
    bgp1 = max(eh5, og6)
    bgp2 = max(fp9, bed8)
    bgp3 = max(bgp1, bgp2)
    bgp4 = gq9 + bgp3
    bgp5 = max(kp8, bgp4)
    bgp6 = h7 + bgp5
    bgp7 = cf6 + bec0
    bgp8 = max(bec2, bgp7)
    bgp9 = ai5 + bgp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgq2, bgq3, bgq4, bgq9.
    bgq0 = cf6 + bec2
    bgq1 = max(bgp9, bgq0)
    bgq2 = bgp6 + bgq1
    bgq3 = bgp0 + bgq2
    bgq4 = bgo9 + bgq3
    bgq5 = bgp6 + bgp8
    bgq6 = h6 + bgp3
    bgq7 = max(bgp5, bgq6)
    bgq8 = bgq1 + bgq7
    bgq9 = max(bgq5, bgq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgr5, bgr7, bgr8, bgr9.
    bgr0 = bgp0 + bgq9
    bgr1 = max(bgq2, bgr0)
    bgr2 = bgo9 + bgr1
    bgr3 = max(bgq3, bgr2)
    bgr4 = gg1 + bgr3
    bgr5 = max(bgq4, bgr4)
    bgr6 = max(du7, xc5)
    bgr7 = bgr5 + bgr6
    bgr8 = bgo8 + bgr7
    bgr9 = bgr3 + bgr6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgt7, bgt9.
    bgt0 = max(bgr5, bgr9)
    bgt1 = bgo2 + bgo6
    bgt2 = bgt0 + bgt1
    bgt3 = max(bgr8, bgt2)
    bgt4 = bgn6 + bgt3
    bgt5 = am7 + bgt3
    bgt6 = bgr7 + bgt1
    bgt7 = max(bgt5, bgt6)
    bgt8 = bgn3 + bgt7
    bgt9 = max(bgt4, bgt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgu2, bgu3, bgu4, bgu5, bgu7, bgu8, bgu9.
    bgu0 = pr9 + bgt9
    bgu1 = bgn6 + bgt7
    bgu2 = max(bgu0, bgu1)
    bgu3 = bge5 + bgu2
    bgu4 = bfk2 + bgu3
    bgu5 = bdy6 + bgu4
    bgu6 = max(bv2, xw2)
    bgu7 = max(bf7, bgu6)
    bgu8 = max(z0, bg5)
    bgu9 = s7 + bgu8

    # Sums of side lengths: s1+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgv0, bgv1, bgv5, bgv8, bgv9.
    bgv0 = max(cz6, bgu9)
    bgv1 = s1 + it1
    bgv2 = h6 + my2
    bgv3 = max(bgv1, bgv2)
    bgv4 = bgv0 + bgv3
    bgv5 = bgu7 + bgv4
    bgv6 = max(bgv0, bgv3)
    bgv7 = bgu7 + bgv6
    bgv8 = max(bgv4, bgv7)
    bgv9 = max(bq2, dt1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgw4, bgw5, bgw7, bgw8, bgw9.
    bgw0 = bgv8 + bgv9
    bgw1 = max(bgv5, bgw0)
    bgw2 = oi0 + bgw1
    bgw3 = bgv5 + bgv9
    bgw4 = max(bgw2, bgw3)
    bgw5 = max(fj8, bdy8)
    bgw6 = aa8 + bgw5
    bgw7 = bgw4 + bgw6
    bgw8 = bgu5 + bgw7
    bgw9 = bgw1 + bgw6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgx3, bgx4, bgx5, bgx9.
    bgx0 = max(j5, bgw5)
    bgx1 = bgw4 + bgx0
    bgx2 = max(bgw9, bgx1)
    bgx3 = bgu5 + bgx2
    bgx4 = bdy3 + bgu4
    bgx5 = bfk0 + bgu3
    bgx6 = bge5 + bgt9
    bgx7 = bge3 + bgu2
    bgx8 = max(bgx6, bgx7)
    bgx9 = bfk2 + bgx8

    # Sums of side lengths: s1+s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgy6, bgy8, bgy9.
    bgy0 = max(bgx5, bgx9)
    bgy1 = bdy6 + bgy0
    bgy2 = max(bgx4, bgy1)
    bgy3 = bgw7 + bgy2
    bgy4 = max(bgx3, bgy3)
    bgy5 = a7 + hp0
    bgy6 = max(bn9, bgy5)
    bgy7 = bgy4 + bgy6
    bgy8 = max(bgw8, bgy7)
    bgy9 = ar1 + bgy8

    # Sums of side lengths: s1+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bgz1, bgz2, bgz4, bgz5, bgz6, bgz7, bgz8, bgz9.
    bgz0 = bgw8 + bgy6
    bgz1 = max(bgy9, bgz0)
    bgz2 = max(qo6, abw2)
    bgz3 = max(ma0, bgz2)
    bgz4 = max(bf7, bgz3)
    bgz5 = s4 + dk1
    bgz6 = max(cr4, qf0)
    bgz7 = max(bl2, hy0)
    bgz8 = max(bgz6, bgz7)
    bgz9 = bch7 + bgz8

    # Sums of side lengths: s0+s1+s3+s4+s8, s0+s2+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bha0, bha1, bha3, bha4, bha9.
    bha0 = bgz6 + bgz7
    bha1 = max(bgz9, bha0)
    bha2 = max(g2, bgz5)
    bha3 = j1 + bha2
    bha4 = k7 + cj4
    bha5 = s2 + cu9
    bha6 = max(aun2, bha5)
    bha7 = max(bha4, bha6)
    bha8 = bha2 + bha7
    bha9 = max(ad3, bha8)

    # Sums of side lengths: s1+s3+s4+s8+s9, s2+s5+s6+s8+s9+s10, s1+s3+s4+s7+s9, s2+s5+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhb0, bhb2, bhb3, bhb4, bhb5, bhb6, bhb7, bhb8, bhb9.
    bhb0 = s3 + hj9
    bhb1 = bha9 + bhb0
    bhb2 = max(bha3, bhb1)
    bhb3 = j8 + at3
    bhb4 = s1 + eq4
    bhb5 = max(bhb3, bhb4)
    bhb6 = q2 + ee3
    bhb7 = max(bo1, bhb6)
    bhb8 = bhb5 + bhb7
    bhb9 = bhb2 + bhb8

    # Sums of side lengths: s1+s3+s4+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhc0, bhc4, bhc6, bhc9.
    bhc0 = bha1 + bhb9
    bhc1 = max(bhb5, bhb7)
    bhc2 = bhb2 + bhc1
    bhc3 = bha9 + bhb8
    bhc4 = max(bhc2, bhc3)
    bhc5 = bch7 + bha0
    bhc6 = s8 + b0
    bhc7 = max(dj9, bhc6)
    bhc8 = bha1 + bhc7
    bhc9 = max(bhc5, bhc8)

    # Sums of side lengths: s1+s3+s5+s8+s9+s10, s1+s3+s6+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhd1, bhd4, bhd6, bhd7, bhd8, bhd9.
    bhd0 = bhc4 + bhc9
    bhd1 = max(bhc0, bhd0)
    bhd2 = bgz5 + bhd1
    bhd3 = bhb9 + bhc9
    bhd4 = max(bhd2, bhd3)
    bhd5 = s5 + jd7
    bhd6 = max(cz6, bhd5)
    bhd7 = d5 + hm1
    bhd8 = bhd6 + bhd7
    bhd9 = s3 + ab9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhe7, bhe8, bhe9.
    bhe0 = max(jh5, bhd9)
    bhe1 = bhd8 + bhe0
    bhe2 = max(bhd6, bhd7)
    bhe3 = bhe0 + bhe2
    bhe4 = max(bhd8, bhe3)
    bhe5 = max(dj9, qf0)
    bhe6 = bhe4 + bhe5
    bhe7 = max(bhe1, bhe6)
    bhe8 = bhd4 + bhe7
    bhe9 = bhe1 + bhe5

    # Sums of side lengths: s1+s3+s5+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhf3, bhf6, bhf7, bhf8, bhf9.
    bhf0 = hz1 + bhe7
    bhf1 = max(bhe9, bhf0)
    bhf2 = bhd1 + bhf1
    bhf3 = max(bhe8, bhf2)
    bhf4 = cf8 + bhf3
    bhf5 = bhd4 + bhf1
    bhf6 = max(bhf4, bhf5)
    bhf7 = s1 + m1
    bhf8 = max(bg6, bhf7)
    bhf9 = max(bg9, bhf8)

    # Sums of side lengths: s1+s3+s6+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhg0, bhg2, bhg3, bhg5, bhg6, bhg7, bhg8, bhg9.
    bhg0 = max(be5, bhd9)
    bhg1 = bhf9 + bhg0
    bhg2 = bg9 + bhf8
    bhg3 = max(bhg1, bhg2)
    bhg4 = max(op7, uv1)
    bhg5 = max(ob5, bhg4)
    bhg6 = j1 + bhg5
    bhg7 = s6 + ew7
    bhg8 = ob5 + bhg4
    bhg9 = max(y6, dg4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhh0, bhh5, bhh7, bhh9.
    bhh0 = c5 + bhg9
    bhh1 = max(bdb7, bhh0)
    bhh2 = bhg5 + bhh1
    bhh3 = max(bhg8, bhh2)
    bhh4 = bhg7 + bhh3
    bhh5 = max(bhg6, bhh4)
    bhh6 = bhg3 + bhh5
    bhh7 = bhg0 + bhg2
    bhh8 = bhh3 + bhh7
    bhh9 = max(bhh6, bhh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhi0, bhi1, bhi3, bhi4, bhi5, bhi7, bhi8, bhi9.
    bhi0 = max(bo0, ra0)
    bhi1 = max(uv1, ago5)
    bhi2 = bo0 + bhi1
    bhi3 = max(j1, bhi2)
    bhi4 = max(h7, am6)
    bhi5 = max(gv9, uv1)
    bhi6 = max(abt6, bhi5)
    bhi7 = iv3 + bhi6
    bhi8 = bhi4 + bhi7
    bhi9 = bhi3 + bhi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhj1, bhj6, bhj7, bhj8, bhj9.
    bhj0 = bhi4 + bhi5
    bhj1 = max(bhi7, bhj0)
    bhj2 = bhi3 + bhj1
    bhj3 = bhi1 + bhi8
    bhj4 = max(bhj2, bhj3)
    bhj5 = pd6 + bhj4
    bhj6 = max(bhi9, bhj5)
    bhj7 = bhi0 + bhj6
    bhj8 = g4 + bhj7
    bhj9 = bhi0 + bhj4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhk0, bhk2, bhk4, bhk5, bhk6, bhk7, bhk8, bhk9.
    bhk0 = max(bhj6, bhj9)
    bhk1 = g4 + bhk0
    bhk2 = max(bhj7, bhk1)
    bhk3 = bo0 + bhk2
    bhk4 = max(bhj8, bhk3)
    bhk5 = ago5 + ajo6
    bhk6 = bo5 + bhk5
    bhk7 = ajp1 + bde8
    bhk8 = ij2 + bhk7
    bhk9 = yv6 + ajo6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhl0, bhl1, bhl7, bhl9.
    bhl0 = max(bhk8, bhk9)
    bhl1 = max(bhk5, bhl0)
    bhl2 = iv3 + bhl1
    bhl3 = max(bhk6, bhl2)
    bhl4 = bhk4 + bhl3
    bhl5 = bhk2 + bhl3
    bhl6 = bhk4 + bhl1
    bhl7 = max(bhl5, bhl6)
    bhl8 = fl1 + bhl7
    bhl9 = max(bhl4, bhl8)

    # Sums of side lengths: s0+s2+s4+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhm1, bhm3, bhm4, bhm5, bhm7, bhm9.
    bhm0 = max(i5, an8)
    bhm1 = max(abt8, bhm0)
    bhm2 = max(qo6, bhm1)
    bhm3 = qf0 + bhm2
    bhm4 = ahx7 + bhg6
    bhm5 = ahy4 + bhg6
    bhm6 = d0 + e7
    bhm7 = max(oc1, abn8)
    bhm8 = max(bhm6, bhm7)
    bhm9 = bhg5 + bhm8

    # Sums of side lengths: s1+s3+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhn0, bhn2, bhn4, bhn5, bhn6, bhn8, bhn9.
    bhn0 = max(bhg8, bhm9)
    bhn1 = ahx7 + bhn0
    bhn2 = max(bhm5, bhn1)
    bhn3 = h7 + bhn2
    bhn4 = max(bhm4, bhn3)
    bhn5 = s10 + qo6
    bhn6 = max(qf0, bhn5)
    bhn7 = fc1 + ago8
    bhn8 = max(j1, bhn7)
    bhn9 = max(hl4, nd1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bho0, bho2, bho3, bho4, bho6, bho7, bho8, bho9.
    bho0 = max(ra0, bdo8)
    bho1 = bhn9 + bho0
    bho2 = max(bdo9, bho1)
    bho3 = max(hz0, pd6)
    bho4 = bho2 + bho3
    bho5 = bdb7 + bhn5
    bho6 = max(bdb9, bho5)
    bho7 = bho4 + bho6
    bho8 = bhn8 + bho7
    bho9 = bdb7 + bho4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhp1, bhp6, bhp8, bhp9.
    bhp0 = bho0 + bho3
    bhp1 = max(bho2, bhp0)
    bhp2 = bho6 + bhp1
    bhp3 = max(bho9, bhp2)
    bhp4 = bhn8 + bhp3
    bhp5 = ago7 + bho7
    bhp6 = max(bhp4, bhp5)
    bhp7 = fl1 + bhp6
    bhp8 = max(bho8, bhp7)
    bhp9 = bdg0 + bhd9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhq2, bhq3, bhq4, bhq5, bhq6, bhq9.
    bhq0 = max(bde6, bhp9)
    bhq1 = j1 + bhq0
    bhq2 = bhp8 + bhq1
    bhq3 = bhn6 + bhq2
    bhq4 = bhp6 + bhq1
    bhq5 = bd3 + bdg0
    bhq6 = ata9 + bhq5
    bhq7 = bhm7 + bhq0
    bhq8 = max(bhq6, bhq7)
    bhq9 = bhp8 + bhq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhr2, bhr4, bhr6, bhr7, bhr8, bhr9.
    bhr0 = max(bhq4, bhq9)
    bhr1 = bhn6 + bhr0
    bhr2 = max(bhq2, bhr1)
    bhr3 = cg7 + bhr2
    bhr4 = max(bhq3, bhr3)
    bhr5 = bhn4 + bhr4
    bhr6 = bhm3 + bhr5
    bhr7 = bc0 + bhr6
    bhr8 = max(bl2, bgz5)
    bhr9 = bhm1 + bhr5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bht8, bht9.
    bht0 = bhn4 + bhr2
    bht1 = bhn2 + bhr4
    bht2 = max(bht0, bht1)
    bht3 = bhm3 + bht2
    bht4 = max(bhr9, bht3)
    bht5 = bc0 + bht4
    bht6 = max(bhr6, bht5)
    bht7 = bhr8 + bht6
    bht8 = max(bhr7, bht7)
    bht9 = dj9 + bht8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhu2, bhu7, bhu9.
    bhu0 = bhr7 + bhr8
    bhu1 = max(bht9, bhu0)
    bhu2 = bhl9 + bhu1
    bhu3 = bhh9 + bhu2
    bhu4 = bhl7 + bhu1
    bhu5 = bhl9 + bht8
    bhu6 = max(bhu4, bhu5)
    bhu7 = bhh5 + bhh7
    bhu8 = bhu6 + bhu7
    bhu9 = max(bhu3, bhu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhv5, bhv8, bhv9.
    bhv0 = bhf6 + bhu9
    bhv1 = bhu2 + bhu7
    bhv2 = ac1 + bhu9
    bhv3 = max(bhv1, bhv2)
    bhv4 = bhf3 + bhv3
    bhv5 = max(bhv0, bhv4)
    bhv6 = cr4 + bhv5
    bhv7 = bhf6 + bhv3
    bhv8 = max(bhv6, bhv7)
    bhv9 = bgz4 + bhv8

    # Sums of side lengths: s2+s3+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhw0, bhw1, bhw2, bhw3, bhw7, bhw9.
    bhw0 = bgz1 + bhv9
    bhw1 = s2 + m2
    bhw2 = max(a6, h7)
    bhw3 = max(bde7, bhw2)
    bhw4 = max(bf8, il5)
    bhw5 = j1 + bhw4
    bhw6 = bdl9 + bhw4
    bhw7 = max(j1, bhw6)
    bhw8 = be9 + bhw7
    bhw9 = max(bhw5, bhw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhx0, bhx2, bhx6, bhx7, bhx8, bhx9.
    bhx0 = bhw3 + bhw9
    bhx1 = max(h7, bde8)
    bhx2 = max(be5, bhx1)
    bhx3 = bhw3 + bhw7
    bhx4 = max(bhw9, bhx3)
    bhx5 = bhx2 + bhx4
    bhx6 = max(bhx0, bhx5)
    bhx7 = max(bl2, dr1)
    bhx8 = ajo6 + bde8
    bhx9 = bhx7 + bhx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhy1, bhy3, bhy7, bhy9.
    bhy0 = max(w2, bx5)
    bhy1 = max(a6, bhy0)
    bhy2 = bhx9 + bhy1
    bhy3 = max(ajo6, bhk7)
    bhy4 = bhx7 + bhy3
    bhy5 = max(bhx8, bhy4)
    bhy6 = bhy1 + bhy5
    bhy7 = max(bhx9, bhy6)
    bhy8 = ayl3 + bhy7
    bhy9 = max(bhy2, bhy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bhz0, bhz2, bhz6, bhz8, bhz9.
    bhz0 = max(a6, db1)
    bhz1 = bdt8 + bhz0
    bhz2 = max(j1, bhz1)
    bhz3 = max(cl3, fv2)
    bhz4 = bhz2 + bhz3
    bhz5 = bda4 + bhz3
    bhz6 = max(ad3, bhz5)
    bhz7 = bdt8 + bhz6
    bhz8 = max(bhz4, bhz7)
    bhz9 = iv3 + bhz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bia2, bia7, bia9.
    bia0 = bhz2 + bhz6
    bia1 = max(bhz9, bia0)
    bia2 = bhy9 + bia1
    bia3 = bhx6 + bia2
    bia4 = bhy9 + bhz8
    bia5 = bhy7 + bia1
    bia6 = max(bia4, bia5)
    bia7 = bhx0 + bhx2
    bia8 = bia6 + bia7
    bia9 = max(bia3, bia8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bib1, bib2, bib3, bib6, bib7, bib8, bib9.
    bib0 = bhw1 + bia9
    bib1 = bia2 + bia7
    bib2 = max(bib0, bib1)
    bib3 = max(da2, bda4)
    bib4 = max(acb6, bde8)
    bib5 = aqf8 + bib4
    bib6 = max(aqg9, bib5)
    bib7 = bib3 + bib6
    bib8 = bdf1 + bib7
    bib9 = max(a6, ml3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bic1, bic4, bic6, bic7, bic8, bic9.
    bic0 = aqf8 + bib3
    bic1 = max(bib6, bic0)
    bic2 = bdf1 + bic1
    bic3 = bdg4 + bib7
    bic4 = max(bic2, bic3)
    bic5 = bib9 + bic4
    bic6 = max(bib8, bic5)
    bic7 = bib2 + bic6
    bic8 = bhw1 + bib1
    bic9 = bic4 + bic8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bid0, bid3, bid4, bid7, bid8, bid9.
    bid0 = max(bic7, bic9)
    bid1 = azi6 + bcz6
    bid2 = gq2 + bcz4
    bid3 = max(bid1, bid2)
    bid4 = gt3 + afk9
    bid5 = max(am6, bc0)
    bid6 = max(b0, db1)
    bid7 = max(bid5, bid6)
    bid8 = bid4 + bid7
    bid9 = bid3 + bid8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bie6, bie8, bie9.
    bie0 = gu1 + afk9
    bie1 = max(gt3, bie0)
    bie2 = bid7 + bie1
    bie3 = max(bid4, bie2)
    bie4 = gq2 + bcz6
    bie5 = iv3 + bid3
    bie6 = max(bie4, bie5)
    bie7 = bie3 + bie6
    bie8 = max(bid9, bie7)
    bie9 = max(am2, bda4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bif4, bif6, bif8, bif9.
    bif0 = bdg8 + bie9
    bif1 = max(bdf3, bif0)
    bif2 = ml3 + bif1
    bif3 = bdf3 + bie9
    bif4 = max(bif2, bif3)
    bif5 = bie8 + bif4
    bif6 = bid8 + bie6
    bif7 = bif1 + bif6
    bif8 = max(bif5, bif7)
    bif9 = aj3 + bif8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: big5, big8, big9.
    big0 = bif4 + bif6
    big1 = max(bif9, big0)
    big2 = bid0 + big1
    big3 = bic6 + bic8
    big4 = bif8 + big3
    big5 = max(big2, big4)
    big6 = h8 + big5
    big7 = big1 + big3
    big8 = max(big6, big7)
    big9 = fq3 + aeb1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bih1, bih5, bih6, bih7, bih9.
    bih0 = max(j1, big9)
    bih1 = bda4 + bih0
    bih2 = cz7 + aqf8
    bih3 = max(bih0, bih2)
    bih4 = bft3 + bih3
    bih5 = max(bih1, bih4)
    bih6 = max(ef9, ia9)
    bih7 = max(dr1, bih6)
    bih8 = aeb1 + bea9
    bih9 = max(j1, bih8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bii3, bii4, bii5, bii9.
    bii0 = max(nq0, bgv1)
    bii1 = be9 + bii0
    bii2 = max(tw8, bii1)
    bii3 = bih9 + bii2
    bii4 = bih7 + bii3
    bii5 = bih5 + bii4
    bii6 = aeb1 + bii2
    bii7 = bih9 + bii0
    bii8 = max(bii6, bii7)
    bii9 = bih7 + bii8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bij3, bij5, bij7, bij8, bij9.
    bij0 = max(bii3, bii9)
    bij1 = ml3 + bih5
    bij2 = bft3 + bih1
    bij3 = max(bij1, bij2)
    bij4 = bij0 + bij3
    bij5 = max(bii5, bij4)
    bij6 = jh3 + bfy8
    bij7 = zu2 + bij6
    bij8 = vj7 + bij6
    bij9 = max(fp9, jh3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bik1, bik4, bik7, bik9.
    bik0 = zu2 + bij9
    bik1 = max(bij8, bik0)
    bik2 = du7 + bik1
    bik3 = max(bij7, bik2)
    bik4 = max(w2, bib9)
    bik5 = bik3 + bik4
    bik6 = bik1 + bik4
    bik7 = max(bik3, bik6)
    bik8 = ew7 + bik7
    bik9 = max(bik5, bik8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bil5, bil8, bil9.
    bil0 = bdz5 + bhx8
    bil1 = bdz5 + bhy3
    bil2 = bdz9 + bhx8
    bil3 = max(bil1, bil2)
    bil4 = bhz0 + bil3
    bil5 = max(bil0, bil4)
    bil6 = h7 + bil5
    bil7 = bhz0 + bil0
    bil8 = max(bil6, bil7)
    bil9 = bik9 + bil8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bim4, bim6, bim7, bim9.
    bim0 = bij5 + bil9
    bim1 = bik7 + bil8
    bim2 = bik9 + bil5
    bim3 = max(bim1, bim2)
    bim4 = bii4 + bij3
    bim5 = bim3 + bim4
    bim6 = max(bim0, bim5)
    bim7 = max(v0, gg1)
    bim8 = acg0 + ber3
    bim9 = max(ber6, bim8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bin3, bin4, bin5, bin8, bin9.
    bin0 = bim7 + bim9
    bin1 = acg0 + ber6
    bin2 = max(bin0, bin1)
    bin3 = max(dq3, ew7)
    bin4 = afi7 + bin3
    bin5 = bin2 + bin4
    bin6 = afi9 + bin3
    bin7 = max(afi7, bin6)
    bin8 = bim7 + bin1
    bin9 = bin7 + bin8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bio0, bio3, bio5, bio6, bio7, bio8, bio9.
    bio0 = max(bin5, bin9)
    bio1 = ai5 + bio0
    bio2 = bin4 + bin8
    bio3 = max(bio1, bio2)
    bio4 = ny8 + beb2
    bio5 = max(ny3, bio4)
    bio6 = j1 + bfl8
    bio7 = bio5 + bio6
    bio8 = bed5 + bfv9
    bio9 = max(fp9, qk3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bip1, bip2, bip4, bip7, bip8, bip9.
    bip0 = bfl8 + bio9
    bip1 = max(bio8, bip0)
    bip2 = ny3 + beb2
    bip3 = bip1 + bip2
    bip4 = max(bio7, bip3)
    bip5 = ew7 + bip4
    bip6 = bio6 + bip2
    bip7 = max(bip5, bip6)
    bip8 = bio3 + bip7
    bip9 = bdy8 + bip8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: biq6, biq7, biq8, biq9.
    biq0 = bio3 + bip4
    biq1 = bio0 + bip7
    biq2 = max(biq0, biq1)
    biq3 = bdy8 + biq2
    biq4 = max(bip8, biq3)
    biq5 = bc0 + biq4
    biq6 = max(bip9, biq5)
    biq7 = bim6 + biq6
    biq8 = bil9 + bim4
    biq9 = biq4 + biq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bir5, bir7, bir8, bir9.
    bir0 = max(biq7, biq9)
    bir1 = bdi2 + bei8
    bir2 = wc2 + bei7
    bir3 = max(j1, bir2)
    bir4 = bdi2 + bir3
    bir5 = max(bei8, bir4)
    bir6 = ef9 + bir5
    bir7 = max(bir1, bir6)
    bir8 = bed2 + bir7
    bir9 = bir0 + bir8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bit5, bit8, bit9.
    bit0 = aqf8 + bir7
    bit1 = bed2 + bir5
    bit2 = max(bit0, bit1)
    bit3 = biq6 + biq8
    bit4 = bit2 + bit3
    bit5 = max(bir9, bit4)
    bit6 = am6 + bit5
    bit7 = bir8 + bit3
    bit8 = max(bit6, bit7)
    bit9 = big8 + bit8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: biu3, biu5, biu6, biu8, biu9.
    biu0 = big8 + bit5
    biu1 = big5 + bit8
    biu2 = max(biu0, biu1)
    biu3 = max(ac2, bin3)
    biu4 = biu2 + biu3
    biu5 = max(bit9, biu4)
    biu6 = bdc6 + bib7
    biu7 = bdc6 + bdc6
    biu8 = max(bl3, biu7)
    biu9 = bic1 + biu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: biv4, biv6, biv9.
    biv0 = max(biu6, biu9)
    biv1 = bf7 + biv0
    biv2 = bib7 + biu8
    biv3 = max(biv1, biv2)
    biv4 = my1 + biv3
    biv5 = max(fc6, yl5)
    biv6 = biv4 + biv5
    biv7 = my1 + biv0
    biv8 = max(biv3, biv7)
    biv9 = biv5 + biv8

    # Sums of side lengths: s1+s4+s5+s6+s8, s2+s3+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: biw0, biw2, biw4, biw5, biw6, biw8, biw9.
    biw0 = max(biv4, biv9)
    biw1 = bg0 + biw0
    biw2 = max(biv6, biw1)
    biw3 = s4 + i5
    biw4 = max(yl5, biw3)
    biw5 = e4 + o7
    biw6 = max(bl9, biw5)
    biw7 = biw3 + biw6
    biw8 = max(jt0, biw7)
    biw9 = max(ij2, aun2)

    # Sums of side lengths: s2+s3+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bix5, bix7, bix8, bix9.
    bix0 = oy4 + biw9
    bix1 = max(j1, bix0)
    bix2 = biw8 + bix1
    bix3 = biw6 + bix1
    bix4 = biw8 + biw9
    bix5 = max(bix3, bix4)
    bix6 = bgv0 + bix5
    bix7 = max(bix2, bix6)
    bix8 = max(d7, add7)
    bix9 = i7 + w1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: biy1, biy2, biy3, biy4, biy9.
    biy0 = bix8 + bix9
    biy1 = bix7 + biy0
    biy2 = biw4 + biy1
    biy3 = biw2 + biy2
    biy4 = biu5 + biy3
    biy5 = bix5 + biy0
    biy6 = max(bix8, bix9)
    biy7 = bix7 + biy6
    biy8 = max(biy5, biy7)
    biy9 = biw4 + biy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: biz6, biz8, biz9.
    biz0 = max(biy1, biy9)
    biz1 = biw2 + biz0
    biz2 = biw0 + biy2
    biz3 = max(biz1, biz2)
    biz4 = bit9 + biu3
    biz5 = ac1 + biu5
    biz6 = max(biz4, biz5)
    biz7 = biz3 + biz6
    biz8 = max(biy4, biz7)
    biz9 = ar1 + biz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bja1, bja4, bja8, bja9.
    bja0 = biy3 + biz6
    bja1 = max(biz9, bja0)
    bja2 = hz0 + agl8
    bja3 = max(agl4, bja2)
    bja4 = bho4 + bja3
    bja5 = max(b7, dq5)
    bja6 = agl8 + bho4
    bja7 = bhp1 + bja3
    bja8 = max(bja6, bja7)
    bja9 = bja5 + bja8

    # Sums of side lengths: s0+s2+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjb0, bjb2, bjb3, bjb6, bjb7, bjb8, bjb9.
    bjb0 = max(bja4, bja9)
    bjb1 = s5 + jc0
    bjb2 = max(bf8, hl4)
    bjb3 = max(bjb1, bjb2)
    bjb4 = bfl5 + bjb3
    bjb5 = bjb1 + bjb2
    bjb6 = max(bjb4, bjb5)
    bjb7 = g8 + bk5
    bjb8 = max(iu7, bjb7)
    bjb9 = cl8 + bjb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjc6, bjc7, bjc8, bjc9.
    bjc0 = max(kp8, bjb9)
    bjc1 = max(fj6, bhg7)
    bjc2 = max(ob5, aun2)
    bjc3 = bjc1 + bjc2
    bjc4 = max(j1, bjc3)
    bjc5 = bjc0 + bjc4
    bjc6 = bjb6 + bjc5
    bjc7 = bjb3 + bjc5
    bjc8 = bjc0 + bjc2
    bjc9 = bjb8 + bjc4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjd2, bjd4, bjd6, bjd9.
    bjd0 = max(bjc8, bjc9)
    bjd1 = bjb6 + bjd0
    bjd2 = max(bjc7, bjd1)
    bjd3 = bcx4 + bjd2
    bjd4 = max(bjc6, bjd3)
    bjd5 = max(anh9, bfl5)
    bjd6 = tw8 + bjd5
    bjd7 = max(e4, abw2)
    bjd8 = bjd5 + bjd7
    bjd9 = max(tw8, bjd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bje4, bje9.
    bje0 = tx2 + bjd9
    bje1 = max(bjd6, bje0)
    bje2 = max(dq5, aqh8)
    bje3 = bje1 + bje2
    bje4 = bjd4 + bje3
    bje5 = bjd9 + bje2
    bje6 = max(bje1, bje5)
    bje7 = bjd4 + bje6
    bje8 = bjd2 + bje3
    bje9 = max(bje7, bje8)

    # Sums of side lengths: s1+s3+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjf1, bjf3, bjf5, bjf7, bjf8, bjf9.
    bjf0 = s1 + ar8
    bjf1 = max(fj6, bjf0)
    bjf2 = bje9 + bjf1
    bjf3 = max(bje4, bjf2)
    bjf4 = bc0 + bcj5
    bjf5 = max(bcj0, bjf4)
    bjf6 = max(be5, bo5)
    bjf7 = max(bhc6, bjf6)
    bjf8 = bjf5 + bjf7
    bjf9 = max(ago5, bhm7)

    # Sums of side lengths: s1+s3+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjg0, bjg2, bjg4, bjg6, bjg8, bjg9.
    bjg0 = z1 + dk1
    bjg1 = aqf8 + bjg0
    bjg2 = max(gm8, bjg1)
    bjg3 = bjf9 + bjg2
    bjg4 = max(bed7, bjg3)
    bjg5 = max(bj7, fj5)
    bjg6 = max(lk9, bjg5)
    bjg7 = bo5 + bjg6
    bjg8 = max(j1, bjg7)
    bjg9 = bhg6 + bjg8

    # Sums of side lengths: s1+s3+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjh2, bjh4, bjh5, bjh7, bjh9.
    bjh0 = bhn0 + bjg8
    bjh1 = bhg6 + bjg6
    bjh2 = max(bjh0, bjh1)
    bjh3 = aj3 + bjh2
    bjh4 = max(bjg9, bjh3)
    bjh5 = a5 + bn9
    bjh6 = ug9 + bjh5
    bjh7 = max(ug7, bjh6)
    bjh8 = max(dd3, bdb7)
    bjh9 = max(ob5, bjh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bji3, bji4, bji5, bji9.
    bji0 = bhf7 + bjh9
    bji1 = max(j1, bji0)
    bji2 = bjh7 + bji1
    bji3 = bjh4 + bji2
    bji4 = bjg4 + bji3
    bji5 = bjh2 + bji2
    bji6 = ug9 + bji1
    bji7 = bjh7 + bjh9
    bji8 = max(bji6, bji7)
    bji9 = bjh4 + bji8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjj5, bjj8, bjj9.
    bjj0 = max(bji5, bji9)
    bjj1 = j1 + bjg2
    bjj2 = a6 + bjg4
    bjj3 = max(bjj1, bjj2)
    bjj4 = bjj0 + bjj3
    bjj5 = max(bji4, bjj4)
    bjj6 = cg7 + bjj5
    bjj7 = bji3 + bjj3
    bjj8 = max(bjj6, bjj7)
    bjj9 = max(aqv7, bcz4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjk4, bjk5, bjk7, bjk8, bjk9.
    bjk0 = d3 + bjj9
    bjk1 = max(ad3, bjk0)
    bjk2 = dr6 + bjk1
    bjk3 = au2 + bjj9
    bjk4 = max(bjk1, bjk3)
    bjk5 = max(aj3, bhc6)
    bjk6 = bjk4 + bjk5
    bjk7 = max(bjk2, bjk6)
    bjk8 = bjj8 + bjk7
    bjk9 = bjf8 + bjk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjl8, bjl9.
    bjl0 = bcj5 + bjf7
    bjl1 = max(bjf5, bjl0)
    bjl2 = bjk8 + bjl1
    bjl3 = bjj8 + bjk4
    bjl4 = bjj5 + bjk7
    bjl5 = max(bjl3, bjl4)
    bjl6 = bjf8 + bjl5
    bjl7 = max(bjl2, bjl6)
    bjl8 = max(be5, bjg0)
    bjl9 = bjl7 + bjl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjm0, bjm3, bjm4, bjm5, bjm6, bjm9.
    bjm0 = max(bjk9, bjl9)
    bjm1 = agn9 + bjm0
    bjm2 = bjk9 + bjl8
    bjm3 = max(bjm1, bjm2)
    bjm4 = max(bc0, qo6)
    bjm5 = max(abt8, bjm4)
    bjm6 = max(iv3, bjm5)
    bjm7 = go4 + bap1
    bjm8 = od2 + bao9
    bjm9 = max(bjm7, bjm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjn4, bjn5, bjn6, bjn9.
    bjn0 = hx7 + ic2
    bjn1 = max(ahv3, bjn0)
    bjn2 = ai5 + bjn1
    bjn3 = dq3 + ahv3
    bjn4 = max(bjn2, bjn3)
    bjn5 = j1 + bjn4
    bjn6 = bjm9 + bjn5
    bjn7 = j1 + bjn1
    bjn8 = arl4 + bjn4
    bjn9 = max(bjn7, bjn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjo0, bjo2, bjo3, bjo7, bjo9.
    bjo0 = od2 + bap1
    bjo1 = bjn9 + bjo0
    bjo2 = max(bjn6, bjo1)
    bjo3 = arc6 + beq6
    bjo4 = fj9 + arc6
    bjo5 = mv5 + beq6
    bjo6 = max(bjo4, bjo5)
    bjo7 = max(a6, my5)
    bjo8 = bjo6 + bjo7
    bjo9 = max(bjo3, bjo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjp2, bjp3, bjp6, bjp7, bjp8, bjp9.
    bjp0 = cg7 + bjo9
    bjp1 = bjo3 + bjo7
    bjp2 = max(bjp0, bjp1)
    bjp3 = max(aj3, go9)
    bjp4 = max(aqi8, aqv7)
    bjp5 = d4 + bjp4
    bjp6 = max(j1, bjp5)
    bjp7 = g4 + bjp6
    bjp8 = bjp3 + bjp7
    bjp9 = g4 + bjp4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjq2, bjq4, bjq7, bjq9.
    bjq0 = max(bjp6, bjp9)
    bjq1 = bjp3 + bjq0
    bjq2 = max(bjp7, bjq1)
    bjq3 = bo0 + bjq2
    bjq4 = max(bjp8, bjq3)
    bjq5 = my5 + aqf3
    bjq6 = b0 + mv5
    bjq7 = max(aqf3, bjq6)
    bjq8 = cf7 + bjq7
    bjq9 = max(bjq5, bjq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjr0, bjr1, bjr2, bjr6, bjr8, bjr9.
    bjr0 = bjq4 + bjq9
    bjr1 = bjp2 + bjr0
    bjr2 = bjo2 + bjr1
    bjr3 = bjo9 + bjr0
    bjr4 = bjq2 + bjq9
    bjr5 = bjq4 + bjq7
    bjr6 = max(bjr4, bjr5)
    bjr7 = bjp2 + bjr6
    bjr8 = max(bjr3, bjr7)
    bjr9 = bc0 + bjo2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjt3, bjt6, bjt7, bjt9.
    bjt0 = bjn5 + bjo0
    bjt1 = max(bjr9, bjt0)
    bjt2 = bjr8 + bjt1
    bjt3 = max(bjr2, bjt2)
    bjt4 = b0 + bjt3
    bjt5 = bjr1 + bjt1
    bjt6 = max(bjt4, bjt5)
    bjt7 = max(ac9, ai5)
    bjt8 = bck1 + bjt7
    bjt9 = max(bcj3, bjt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bju6, bju8, bju9.
    bju0 = bjt6 + bjt9
    bju1 = bjm6 + bju0
    bju2 = bjt3 + bjt9
    bju3 = bck1 + bjt6
    bju4 = max(bju2, bju3)
    bju5 = bjm6 + bju4
    bju6 = max(bju0, bju5)
    bju7 = am6 + bju6
    bju8 = max(bju1, bju7)
    bju9 = bjm3 + bju8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjv4, bjv6, bjv8, bjv9.
    bjv0 = bjm0 + bju8
    bjv1 = bjm3 + bju6
    bjv2 = max(bjv0, bjv1)
    bjv3 = ac1 + bjv2
    bjv4 = max(bju9, bjv3)
    bjv5 = bjf3 + bjv4
    bjv6 = bje4 + bjf1
    bjv7 = bjv2 + bjv6
    bjv8 = max(bjv5, bjv7)
    bjv9 = lt1 + bjv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjw3, bjw9.
    bjw0 = bjv4 + bjv6
    bjw1 = max(bjv9, bjw0)
    bjw2 = bjb0 + bjw1
    bjw3 = bja1 + bjw2
    bjw4 = biz8 + bjw2
    bjw5 = bja8 + bjw1
    bjw6 = bjb0 + bjv8
    bjw7 = max(bjw5, bjw6)
    bjw8 = bja1 + bjw7
    bjw9 = max(bjw4, bjw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjx1, bjx2, bjx4, bjx5, bjx6, bjx8, bjx9.
    bjx0 = hb3 + bjw9
    bjx1 = max(bjw3, bjx0)
    bjx2 = max(dq4, bjg0)
    bjx3 = bge6 + bjx2
    bjx4 = max(dq6, bjx3)
    bjx5 = max(abn4, arx0)
    bjx6 = max(og6, rr9)
    bjx7 = max(cr5, fv2)
    bjx8 = max(bjx6, bjx7)
    bjx9 = cf7 + bjx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjy0, bjy1, bjy3, bjy6, bjy7, bjy8, bjy9.
    bjy0 = max(j1, bjx9)
    bjy1 = bjx5 + bjy0
    bjy2 = bjx5 + bjx8
    bjy3 = max(bjy0, bjy2)
    bjy4 = max(fc9, go9)
    bjy5 = bjy3 + bjy4
    bjy6 = max(bjy1, bjy5)
    bjy7 = max(h8, nd1)
    bjy8 = bjy6 + bjy7
    bjy9 = bjy1 + bjy4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bjz6, bjz9.
    bjz0 = atg4 + bjy6
    bjz1 = max(bjy9, bjz0)
    bjz2 = max(bjy8, bjz1)
    bjz3 = dr6 + bjz2
    bjz4 = bjy7 + bjz1
    bjz5 = max(bjz3, bjz4)
    bjz6 = bjx4 + bjz5
    bjz7 = bjx4 + bjz2
    bjz8 = bjx2 + bjz5
    bjz9 = max(bjz7, bjz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bka1, bka2, bka5, bka7, bka9.
    bka0 = ahv7 + bjz9
    bka1 = max(bjz6, bka0)
    bka2 = max(bk0, jf8)
    bka3 = max(amb6, bka2)
    bka4 = aiw7 + bka3
    bka5 = max(bo2, bka4)
    bka6 = max(e8, bk0)
    bka7 = max(hh1, ux7)
    bka8 = bka6 + bka7
    bka9 = max(j1, bka8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkb0, bkb1, bkb2, bkb4, bkb5, bkb6, bkb7, bkb8, bkb9.
    bkb0 = bka5 + bka9
    bkb1 = arv4 + bap1
    bkb2 = xl2 + bkb1
    bkb3 = xw2 + bkb2
    bkb4 = ahv4 + bkb3
    bkb5 = od0 + bkb3
    bkb6 = max(hg5, op7)
    bkb7 = bkb1 + bkb6
    bkb8 = arv9 + bap1
    bkb9 = arv5 + bao9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkc0, bkc3, bkc5, bkc6, bkc7, bkc9.
    bkc0 = max(bkb8, bkb9)
    bkc1 = max(bkb7, bkc0)
    bkc2 = ahv4 + bkc1
    bkc3 = max(bkb5, bkc2)
    bkc4 = fc9 + bkc3
    bkc5 = max(bkb4, bkc4)
    bkc6 = max(r9, aif7)
    bkc7 = max(jf8, ml2)
    bkc8 = max(q7, oc5)
    bkc9 = max(t0, bkc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkd1, bkd2, bkd4, bkd5, bkd6, bkd7, bkd9.
    bkd0 = max(r9, uw9)
    bkd1 = bkc9 + bkd0
    bkd2 = bkc7 + bkd1
    bkd3 = bkc6 + bkd2
    bkd4 = bkc5 + bkd3
    bkd5 = bkb0 + bkd4
    bkd6 = bka1 + bkd5
    bkd7 = bkc3 + bkd3
    bkd8 = max(bkc9, bkd0)
    bkd9 = bkc7 + bkd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bke5, bke9.
    bke0 = max(bkd1, bkd9)
    bke1 = bkc6 + bke0
    bke2 = max(bkd2, bke1)
    bke3 = bkc5 + bke2
    bke4 = max(bkd7, bke3)
    bke5 = bkb0 + bke4
    bke6 = aiw7 + bka9
    bke7 = bka5 + bka7
    bke8 = max(bke6, bke7)
    bke9 = bkd4 + bke8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkf3, bkf5, bkf6, bkf8, bkf9.
    bkf0 = max(bke5, bke9)
    bkf1 = ahv7 + bjz6
    bkf2 = jf8 + bka1
    bkf3 = max(bkf1, bkf2)
    bkf4 = bkf0 + bkf3
    bkf5 = max(bkd6, bkf4)
    bkf6 = dr6 + bap2
    bkf7 = dr6 + bap6
    bkf8 = max(bap2, bkf7)
    bkf9 = ai5 + bkf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkg0, bkg1, bkg6, bkg8, bkg9.
    bkg0 = max(bkf6, bkf9)
    bkg1 = max(iu5, oc1)
    bkg2 = max(ago5, bkg1)
    bkg3 = aqz2 + bkg2
    bkg4 = max(aqz9, bkg3)
    bkg5 = max(bv2, cf7)
    bkg6 = max(cg6, bkg5)
    bkg7 = bkg4 + bkg6
    bkg8 = max(aqz3, bkg7)
    bkg9 = cg7 + bkg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkh2, bkh7, bkh9.
    bkh0 = aqz3 + bkg6
    bkh1 = max(bkg9, bkh0)
    bkh2 = bkg0 + bkh1
    bkh3 = bkg0 + bkg8
    bkh4 = bkf8 + bkh1
    bkh5 = max(bkh3, bkh4)
    bkh6 = bo0 + bkh5
    bkh7 = max(bkh2, bkh6)
    bkh8 = ga6 + aap9
    bkh9 = max(ga8, bkh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bki2, bki6, bki8, bki9.
    bki0 = e7 + bkh9
    bki1 = ga8 + aap9
    bki2 = max(bki0, bki1)
    bki3 = bkh7 + bki2
    bki4 = bo0 + bkh2
    bki5 = hl4 + bkh7
    bki6 = max(bki4, bki5)
    bki7 = bkh9 + bki6
    bki8 = max(bki3, bki7)
    bki9 = max(fd0, bkg1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkj3, bkj4, bkj9.
    bkj0 = ml2 + bki9
    bkj1 = max(j1, bkj0)
    bkj2 = arl1 + bkj1
    bkj3 = ob2 + bkj2
    bkj4 = max(bv2, ek5)
    bkj5 = arl1 + bki9
    bkj6 = max(bkj1, bkj5)
    bkj7 = ob2 + bkj6
    bkj8 = max(bkj2, bkj7)
    bkj9 = bkj4 + bkj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkk0, bkk3, bkk4, bkk5, bkk6, bkk7, bkk8, bkk9.
    bkk0 = max(bkj3, bkj9)
    bkk1 = dq5 + bkk0
    bkk2 = bkj3 + bkj4
    bkk3 = max(bkk1, bkk2)
    bkk4 = max(cf7, my5)
    bkk5 = max(ic4, bkk4)
    bkk6 = max(fc1, anh9)
    bkk7 = max(y5, bv2)
    bkk8 = max(z8, bkk7)
    bkk9 = iq6 + bkk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkl7, bkl9.
    bkl0 = z8 + bkk7
    bkl1 = max(bkk9, bkl0)
    bkl2 = j1 + bkl1
    bkl3 = max(t9, hm1)
    bkl4 = j1 + bkk8
    bkl5 = max(fv2, um1)
    bkl6 = bkl1 + bkl5
    bkl7 = max(bkl4, bkl6)
    bkl8 = bkl3 + bkl7
    bkl9 = max(bkl2, bkl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkm0, bkm2, bkm3, bkm4, bkm5, bkm7, bkm8, bkm9.
    bkm0 = max(dw6, ea4)
    bkm1 = bao8 + bkm0
    bkm2 = max(z4, bkm1)
    bkm3 = fq5 + bkm2
    bkm4 = bkl9 + bkm3
    bkm5 = bkk6 + bkm4
    bkm6 = bkk5 + bkm5
    bkm7 = bkk3 + bkm6
    bkm8 = bki8 + bkm7
    bkm9 = bkk0 + bkm6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkn9.
    bkn0 = fq5 + bkm0
    bkn1 = fq9 + bkm2
    bkn2 = max(bkn0, bkn1)
    bkn3 = bkl9 + bkn2
    bkn4 = bkl7 + bkm3
    bkn5 = max(bkn3, bkn4)
    bkn6 = bkk6 + bkn5
    bkn7 = max(bkm4, bkn6)
    bkn8 = bkk5 + bkn7
    bkn9 = max(bkm5, bkn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bko2, bko4, bko6, bko9.
    bko0 = bkk3 + bkn9
    bko1 = max(bkm9, bko0)
    bko2 = bki2 + bki6
    bko3 = bko1 + bko2
    bko4 = max(bkm8, bko3)
    bko5 = bl2 + bjr6
    bko6 = max(bjr0, bko5)
    bko7 = baq4 + bko6
    bko8 = baq6 + bjr6
    bko9 = max(bko7, bko8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkp0, bkp3, bkp4, bkp5, bkp9.
    bkp0 = max(bf8, bo0)
    bkp1 = max(bf8, bkk4)
    bkp2 = aap6 + bhc9
    bkp3 = bkp1 + bkp2
    bkp4 = bkp0 + bkp3
    bkp5 = bko9 + bkp4
    bkp6 = aap6 + bha1
    bkp7 = max(bhc9, bkp6)
    bkp8 = bkp1 + bkp7
    bkp9 = max(bkp2, bkp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkq4, bkq7, bkq8, bkq9.
    bkq0 = bkp0 + bkp9
    bkq1 = max(bkp3, bkq0)
    bkq2 = baq6 + bko6
    bkq3 = bkq1 + bkq2
    bkq4 = max(bkp5, bkq3)
    bkq5 = agn9 + bkq4
    bkq6 = bkp4 + bkq2
    bkq7 = max(bkq5, bkq6)
    bkq8 = max(agd3, bgh1)
    bkq9 = fb7 + bkq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkr4, bkr6, bkr7, bkr9.
    bkr0 = max(j1, bkq9)
    bkr1 = ago3 + bkr0
    bkr2 = agq1 + bkr0
    bkr3 = ago3 + bkq8
    bkr4 = max(bkr2, bkr3)
    bkr5 = qo6 + bkr4
    bkr6 = max(bkr1, bkr5)
    bkr7 = max(fb7, hg7)
    bkr8 = fl2 + pt0
    bkr9 = max(bo2, bkr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkt0, bkt2, bkt3, bkt9.
    bkt0 = j1 + bkr9
    bkt1 = bkr7 + bkt0
    bkt2 = bkr6 + bkt1
    bkt3 = bkr4 + bkt1
    bkt4 = j1 + pt0
    bkt5 = max(fq0, yd5)
    bkt6 = max(bkg1, bkt5)
    bkt7 = max(baw5, bkt6)
    bkt8 = bkr9 + bkt7
    bkt9 = max(bkt4, bkt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bku3, bku5, bku6, bku7, bku8, bku9.
    bku0 = bkr7 + bkt9
    bku1 = max(bkt0, bku0)
    bku2 = bkr6 + bku1
    bku3 = max(bkt3, bku2)
    bku4 = aao6 + bku3
    bku5 = max(bkt2, bku4)
    bku6 = max(t9, ahl4)
    bku7 = bku5 + bku6
    bku8 = afw2 + bkb1
    bku9 = afv4 + bkb1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkv2, bkv4, bkv7, bkv8, bkv9.
    bkv0 = max(bkb2, bkc0)
    bkv1 = afv2 + bkv0
    bkv2 = max(bku9, bkv1)
    bkv3 = bjm4 + bkv2
    bkv4 = max(bku8, bkv3)
    bkv5 = max(jf8, qf0)
    bkv6 = ahg0 + bkv5
    bkv7 = max(j1, bkv6)
    bkv8 = arv5 + bkv7
    bkv9 = yc3 + bkv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkw0, bkw8, bkw9.
    bkw0 = xr1 + bkv9
    bkw1 = yc7 + bkv8
    bkw2 = ahg0 + arv5
    bkw3 = arw2 + bkv7
    bkw4 = max(bkw2, bkw3)
    bkw5 = yc3 + bkw4
    bkw6 = max(bkw1, bkw5)
    bkw7 = xr1 + bkw6
    bkw8 = max(bkv9, bkw7)
    bkw9 = dq7 + bkw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkx2, bkx6, bkx9.
    bkx0 = max(bkw0, bkw9)
    bkx1 = bkv4 + bkx0
    bkx2 = bku7 + bkx1
    bkx3 = bkv2 + bkx0
    bkx4 = bkv4 + bkw8
    bkx5 = max(bkx3, bkx4)
    bkx6 = bku7 + bkx5
    bkx7 = bku3 + bku6
    bkx8 = max(bku5, bkx7)
    bkx9 = bkx1 + bkx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bky3, bky4, bky7, bky8, bky9.
    bky0 = max(bkx6, bkx9)
    bky1 = b6 + bky0
    bky2 = max(bkx2, bky1)
    bky3 = bkq7 + bky2
    bky4 = bko4 + bky3
    bky5 = bkq7 + bky0
    bky6 = bkq4 + bky2
    bky7 = max(bky5, bky6)
    bky8 = am6 + bko4
    bky9 = bkm7 + bko2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bkz2, bkz5, bkz6, bkz9.
    bkz0 = max(bky8, bky9)
    bkz1 = bky7 + bkz0
    bkz2 = max(bky4, bkz1)
    bkz3 = a6 + bkz2
    bkz4 = bky3 + bkz0
    bkz5 = max(bkz3, bkz4)
    bkz6 = bkf5 + bkz5
    bkz7 = cj9 + bkf5
    bkz8 = bkd5 + bkf3
    bkz9 = max(bkz7, bkz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bla1, bla2, bla3, bla4, bla8, bla9.
    bla0 = bkz2 + bkz9
    bla1 = max(bkz6, bla0)
    bla2 = max(ac9, eo4)
    bla3 = max(dr0, pn9)
    bla4 = bbp3 + bla3
    bla5 = bbp6 + bla3
    bla6 = max(bbp3, bla5)
    bla7 = ahl8 + bla6
    bla8 = max(bla4, bla7)
    bla9 = max(y5, cf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blb0, blb3, blb4, blb6, blb8, blb9.
    blb0 = max(j3, bla9)
    blb1 = v0 + blb0
    blb2 = j3 + bla9
    blb3 = max(blb1, blb2)
    blb4 = rf3 + blb3
    blb5 = rf3 + blb0
    blb6 = max(dw4, nz3)
    blb7 = blb3 + blb6
    blb8 = max(blb5, blb7)
    blb9 = nc1 + blb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blc0, blc4, blc6, blc7, blc9.
    blc0 = max(blb4, blb9)
    blc1 = bla8 + blc0
    blc2 = ahl8 + bla4
    blc3 = ahv7 + bla8
    blc4 = max(blc2, blc3)
    blc5 = blb8 + blc4
    blc6 = max(blc1, blc5)
    blc7 = max(of0, rr9)
    blc8 = t9 + blc7
    blc9 = max(j1, blc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bld6, bld8, bld9.
    bld0 = max(bbn4, blc7)
    bld1 = aj4 + bld0
    bld2 = max(j1, bld1)
    bld3 = blc9 + bld2
    bld4 = blc9 + bld0
    bld5 = blc7 + bld2
    bld6 = max(bld4, bld5)
    bld7 = cf8 + bld6
    bld8 = max(bld3, bld7)
    bld9 = ave1 + bco0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ble2, ble7, ble9.
    ble0 = max(ami2, bld9)
    ble1 = bco3 + ble0
    ble2 = bld8 + ble1
    ble3 = bld6 + ble1
    ble4 = max(bco3, ble0)
    ble5 = bco0 + ble4
    ble6 = bld8 + ble5
    ble7 = max(ble3, ble6)
    ble8 = max(w2, ae6)
    ble9 = max(c3, ble8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blf4, blf6, blf8, blf9.
    blf0 = ble7 + ble9
    blf1 = max(ble2, blf0)
    blf2 = c8 + blf1
    blf3 = ble2 + ble9
    blf4 = max(blf2, blf3)
    blf5 = blc6 + blf4
    blf6 = blc0 + blc4
    blf7 = blf1 + blf6
    blf8 = max(blf5, blf7)
    blf9 = ban8 + bcj0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blg2, blg4, blg5, blg7, blg8, blg9.
    blg0 = bao0 + bcj0
    blg1 = ban8 + bcj5
    blg2 = max(blg0, blg1)
    blg3 = fc9 + blg2
    blg4 = max(blf9, blg3)
    blg5 = max(qj3, bcn5)
    blg6 = bch3 + blg5
    blg7 = max(j1, blg6)
    blg8 = iv3 + blg7
    blg9 = max(fc9, og3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blh1, blh5, blh7, blh8, blh9.
    blh0 = iv3 + blg5
    blh1 = max(blg7, blh0)
    blh2 = blg9 + blh1
    blh3 = max(blg8, blh2)
    blh4 = max(c3, qj4)
    blh5 = max(o1, blh4)
    blh6 = aiw7 + blh5
    blh7 = max(bo2, blh6)
    blh8 = blh3 + blh7
    blh9 = aiw7 + blh3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bli1, bli3, bli4, bli5, bli7, bli8, bli9.
    bli0 = blh1 + blh7
    bli1 = max(blh9, bli0)
    bli2 = bka2 + bli1
    bli3 = max(blh8, bli2)
    bli4 = blg4 + bli3
    bli5 = max(iq6, azi7)
    bli6 = max(jf8, afu5)
    bli7 = max(iv3, bli6)
    bli8 = max(dr0, bkc9)
    bli9 = max(hj9, bbt0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blj0, blj2, blj3, blj4, blj5, blj6, blj7, blj8, blj9.
    blj0 = max(ec5, og3)
    blj1 = bli9 + blj0
    blj2 = max(ek1, blj1)
    blj3 = bli8 + blj2
    blj4 = bli7 + blj3
    blj5 = bch5 + blj4
    blj6 = bli5 + blj5
    blj7 = bli4 + blj6
    blj8 = blf8 + blj7
    blj9 = bli8 + blj0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blk7, blk8, blk9.
    blk0 = max(blj2, blj9)
    blk1 = bli7 + blk0
    blk2 = max(blj3, blk1)
    blk3 = bch5 + blk2
    blk4 = max(blj4, blk3)
    blk5 = bli5 + blk4
    blk6 = max(blj5, blk5)
    blk7 = bli4 + blk6
    blk8 = blg2 + bli3
    blk9 = blg4 + bli1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bll5, bll8, bll9.
    bll0 = max(blk8, blk9)
    bll1 = blj6 + bll0
    bll2 = max(blk7, bll1)
    bll3 = blf4 + blf6
    bll4 = bll2 + bll3
    bll5 = max(blj8, bll4)
    bll6 = bla2 + bll5
    bll7 = blj7 + bll3
    bll8 = max(bll6, bll7)
    bll9 = max(yd5, bbn6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blm2, blm6, blm8, blm9.
    blm0 = bbw6 + bll9
    blm1 = azw1 + bll9
    blm2 = max(ad3, blm1)
    blm3 = max(blm0, blm2)
    blm4 = hl4 + blm3
    blm5 = hl4 + bll9
    blm6 = max(blm3, blm5)
    blm7 = ai5 + blm6
    blm8 = max(blm4, blm7)
    blm9 = max(cg6, bhn5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bln5, bln6, bln9.
    bln0 = avn8 + blm9
    bln1 = max(avn4, bln0)
    bln2 = agn9 + bln1
    bln3 = avn4 + blm9
    bln4 = max(bln2, bln3)
    bln5 = blm8 + bln4
    bln6 = max(b6, bjm5)
    bln7 = blm6 + bln4
    bln8 = blm8 + bln1
    bln9 = max(bln7, bln8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blo5, blo6, blo9.
    blo0 = bln6 + bln9
    blo1 = max(bln5, blo0)
    blo2 = avm1 + blo1
    blo3 = bln5 + bln6
    blo4 = max(blo2, blo3)
    blo5 = bll8 + blo4
    blo6 = bla1 + blo5
    blo7 = bll8 + blo1
    blo8 = bll5 + blo4
    blo9 = max(blo7, blo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blp4, blp7, blp8, blp9.
    blp0 = b0 + bla1
    blp1 = bkz5 + bkz9
    blp2 = max(blp0, blp1)
    blp3 = blo9 + blp2
    blp4 = max(blo6, blp3)
    blp5 = fz6 + blp4
    blp6 = blo5 + blp2
    blp7 = max(blp5, blp6)
    blp8 = bjx1 + blp7
    blp9 = bhw0 + blp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blq0, blq1, blq5, blq8, blq9.
    blq0 = bcx6 + blp9
    blq1 = bcx3 + blq0
    blq2 = bjw9 + blp7
    blq3 = bjx1 + blp4
    blq4 = max(blq2, blq3)
    blq5 = bhw0 + blq4
    blq6 = bgz4 + bhv5
    blq7 = max(bhv8, blq6)
    blq8 = bgz1 + blq7
    blq9 = bgy8 + bhv9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blr7, blr9.
    blr0 = max(blq8, blq9)
    blr1 = blp8 + blr0
    blr2 = max(blq5, blr1)
    blr3 = bcx6 + blr2
    blr4 = max(blp9, blr3)
    blr5 = bcx3 + blr4
    blr6 = bcx1 + blq0
    blr7 = max(blr5, blr6)
    blr8 = e5 + blr7
    blr9 = max(blq1, blr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blt0, blt2, blt3, blt4, blt6, blt7, blt9.
    blt0 = azv6 + blr9
    blt1 = max(et5, fc2)
    blt2 = max(oc5, blt1)
    blt3 = max(fj6, bcz1)
    blt4 = max(jt1, blt3)
    blt5 = nl5 + blt4
    blt6 = max(ago4, blt5)
    blt7 = max(ec5, ml3)
    blt8 = max(zr8, blt7)
    blt9 = d4 + blt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blu1, blu6, blu7, blu9.
    blu0 = blt6 + blt9
    blu1 = blt2 + blu0
    blu2 = blt4 + blt9
    blu3 = blt6 + blt7
    blu4 = max(blu2, blu3)
    blu5 = blt2 + blu4
    blu6 = max(blu0, blu5)
    blu7 = max(fc5, iv8)
    blu8 = blu6 + blu7
    blu9 = max(blu1, blu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blv1, blv3, blv4, blv6, blv8, blv9.
    blv0 = max(iv8, ml5)
    blv1 = max(fj8, ob4)
    blv2 = blv0 + blv1
    blv3 = max(j1, blv2)
    blv4 = blu9 + blv3
    blv5 = max(e8, bh6)
    blv6 = max(baf3, blv5)
    blv7 = max(v0, vu1)
    blv8 = max(j7, adf0)
    blv9 = blv7 + blv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blw0, blw3, blw4, blw5, blw6, blw7, blw9.
    blw0 = max(akn2, blv9)
    blw1 = abq7 + blv1
    blw2 = max(j1, blw1)
    blw3 = ayv7 + blw2
    blw4 = blw0 + blw3
    blw5 = blv6 + blw4
    blw6 = blv4 + blw5
    blw7 = blv8 + blw3
    blw8 = ayv7 + blv1
    blw9 = max(blw2, blw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blx9.
    blx0 = blw0 + blw9
    blx1 = max(blw7, blx0)
    blx2 = blv6 + blx1
    blx3 = max(blw4, blx2)
    blx4 = blv4 + blx3
    blx5 = blu6 + blv3
    blx6 = blu9 + blv1
    blx7 = max(blx5, blx6)
    blx8 = blw5 + blx7
    blx9 = max(blx4, blx8)

    # Sums of side lengths: s1+s2+s3+s4+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bly1, bly4, bly5, bly6, bly7, bly8, bly9.
    bly0 = ax8 + blx9
    bly1 = max(blw6, bly0)
    bly2 = eo4 + bly1
    bly3 = ax8 + blw6
    bly4 = max(bly2, bly3)
    bly5 = max(j9, fj3)
    bly6 = bo2 + bly5
    bly7 = max(bf7, du6)
    bly8 = bg5 + fa5
    bly9 = max(h8, cd5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: blz1, blz3, blz5, blz8, blz9.
    blz0 = bly5 + bly9
    blz1 = max(bly8, blz0)
    blz2 = bly7 + blz1
    blz3 = max(bly6, blz2)
    blz4 = max(fj3, hm1)
    blz5 = bo2 + blz4
    blz6 = max(cz6, nf0)
    blz7 = aky1 + blz4
    blz8 = max(bly8, blz7)
    blz9 = blz6 + blz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bma1, bma7, bma9.
    bma0 = max(blz5, blz9)
    bma1 = blz3 + bma0
    bma2 = blz1 + bma0
    bma3 = blz3 + blz8
    bma4 = max(bma2, bma3)
    bma5 = max(g6, hl5)
    bma6 = s9 + bma5
    bma7 = max(biw5, bma6)
    bma8 = bma4 + bma7
    bma9 = max(bma1, bma8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmb2, bmb3, bmb7, bmb8, bmb9.
    bmb0 = nq0 + bma9
    bmb1 = bma1 + bma7
    bmb2 = max(bmb0, bmb1)
    bmb3 = bly4 + bmb2
    bmb4 = max(am8, nr0)
    bmb5 = max(ge9, qc4)
    bmb6 = s9 + bmb5
    bmb7 = max(bmb4, bmb6)
    bmb8 = max(cv2, dt1)
    bmb9 = max(blu7, bmb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmc0, bmc1, bmc2, bmc4, bmc5, bmc6, bmc7, bmc9.
    bmc0 = max(abq8, bmb9)
    bmc1 = s0 + bdv3
    bmc2 = max(da2, bdv3)
    bmc3 = hm1 + bmc2
    bmc4 = max(bmc1, bmc3)
    bmc5 = max(am6, aqf8)
    bmc6 = co5 + bgh3
    bmc7 = max(co5, bgh3)
    bmc8 = max(hg5, yd5)
    bmc9 = bmc7 + bmc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmd0, bmd2, bmd4, bmd8, bmd9.
    bmd0 = max(bmc6, bmc9)
    bmd1 = d4 + bmd0
    bmd2 = j1 + bmc7
    bmd3 = max(bmd1, bmd2)
    bmd4 = j1 + bmd3
    bmd5 = max(ia1, beq2)
    bmd6 = bmd3 + bmd5
    bmd7 = abn8 + bmd1
    bmd8 = max(bmd6, bmd7)
    bmd9 = aj3 + bmd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bme1, bme7, bme9.
    bme0 = max(bmd4, bmd9)
    bme1 = ber8 + bme0
    bme2 = bmc5 + bme1
    bme3 = yj6 + bme0
    bme4 = ber8 + bmd8
    bme5 = max(bme3, bme4)
    bme6 = vx0 + bmc5
    bme7 = max(gm8, bme6)
    bme8 = bme5 + bme7
    bme9 = max(bme2, bme8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmf0, bmf2, bmf5, bmf6, bmf7, bmf9.
    bmf0 = max(bl2, qr6)
    bmf1 = max(be5, ou0)
    bmf2 = max(nz3, aqf7)
    bmf3 = bmf1 + bmf2
    bmf4 = max(tw8, bmf3)
    bmf5 = my1 + bmf4
    bmf6 = bmf0 + bmf5
    bmf7 = bme9 + bmf6
    bmf8 = my1 + bmf2
    bmf9 = max(bmf4, bmf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmg4, bmg7, bmg8, bmg9.
    bmg0 = bmf0 + bmf9
    bmg1 = max(bmf5, bmg0)
    bmg2 = bme1 + bme7
    bmg3 = bmg1 + bmg2
    bmg4 = max(bmf7, bmg3)
    bmg5 = bg5 + bmg4
    bmg6 = bmf6 + bmg2
    bmg7 = max(bmg5, bmg6)
    bmg8 = max(bw3, hj9)
    bmg9 = max(r3, fc5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmh0, bmh1, bmh3, bmh4, bmh7, bmh8, bmh9.
    bmh0 = max(aa7, nf0)
    bmh1 = bmg9 + bmh0
    bmh2 = afk8 + afk8
    bmh3 = max(ut3, bmh2)
    bmh4 = max(pi7, uz9)
    bmh5 = max(d4, hj9)
    bmh6 = bmh4 + bmh5
    bmh7 = max(ade9, bmh6)
    bmh8 = bmh3 + bmh7
    bmh9 = il5 + bmh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmi0, bmi1, bmi2, bmi3, bmi4, bmi9.
    bmi0 = bmh1 + bmh9
    bmi1 = bmg8 + bmi0
    bmi2 = dj2 + bmi1
    bmi3 = max(bmg9, bmh0)
    bmi4 = bmh9 + bmi3
    bmi5 = afk8 + bmh7
    bmi6 = bmh3 + bmh4
    bmi7 = max(bmi5, bmi6)
    bmi8 = il5 + bmi7
    bmi9 = max(bmh8, bmi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmj5, bmj7, bmj8, bmj9.
    bmj0 = bmh1 + bmi9
    bmj1 = max(bmi4, bmj0)
    bmj2 = bmg8 + bmj1
    bmj3 = max(bmi0, bmj2)
    bmj4 = dj2 + bmj3
    bmj5 = max(bmi1, bmj4)
    bmj6 = am6 + bmj5
    bmj7 = max(bmi2, bmj6)
    bmj8 = max(gq9, ou0)
    bmj9 = max(fl1, bmj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmk0, bmk3, bmk5, bmk7, bmk9.
    bmk0 = max(iv8, mn1)
    bmk1 = bmh9 + bmk0
    bmk2 = bmi9 + bmk0
    bmk3 = max(bmh9, bmk2)
    bmk4 = dj9 + bmk3
    bmk5 = max(bmk1, bmk4)
    bmk6 = max(vg6, aun2)
    bmk7 = max(pg4, bmk6)
    bmk8 = nz3 + bmk7
    bmk9 = max(j1, bmk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bml6, bml8, bml9.
    bml0 = bmk5 + bmk9
    bml1 = bmj9 + bml0
    bml2 = bmk3 + bmk9
    bml3 = bmk5 + bmk7
    bml4 = max(bml2, bml3)
    bml5 = bmj9 + bml4
    bml6 = max(bml0, bml5)
    bml7 = nr0 + bml6
    bml8 = max(bml1, bml7)
    bml9 = bmj7 + bml8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmm6, bmm8, bmm9.
    bmm0 = bmg7 + bml9
    bmm1 = bmg4 + bml9
    bmm2 = bmj7 + bml6
    bmm3 = bmj5 + bml8
    bmm4 = max(bmm2, bmm3)
    bmm5 = bmg7 + bmm4
    bmm6 = max(bmm1, bmm5)
    bmm7 = ac1 + bmm6
    bmm8 = max(bmm0, bmm7)
    bmm9 = max(bg6, bdv4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmn0, bmn7, bmn9.
    bmn0 = bmm8 + bmm9
    bmn1 = bmc4 + bmn0
    bmn2 = bmm6 + bmm9
    bmn3 = max(bmm8, bmn2)
    bmn4 = pd2 + bmc1
    bmn5 = max(mj4, tf3)
    bmn6 = bmc4 + bmn5
    bmn7 = max(bmn4, bmn6)
    bmn8 = bmn3 + bmn7
    bmn9 = max(bmn1, bmn8)

    # Sums of side lengths: s0+s1+s6+s7+s8+s9+s10, s2+s3+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmo3, bmo7, bmo8, bmo9.
    bmo0 = a3 + fl1
    bmo1 = bdv3 + bmo0
    bmo2 = bk0 + bmc2
    bmo3 = max(bmc1, bmo2)
    bmo4 = s2 + c6
    bmo5 = max(nf0, bmo4)
    bmo6 = bmo3 + bmo5
    bmo7 = max(bmo1, bmo6)
    bmo8 = max(bdb3, bmo0)
    bmo9 = dj4 + bmo8

    # Sums of side lengths: s2+s3+s4+s6+s9, s2+s3+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmp0, bmp1, bmp2, bmp4, bmp6, bmp9.
    bmp0 = max(j1, bmo9)
    bmp1 = h6 + k4
    bmp2 = max(pd2, bmp1)
    bmp3 = s9 + nr0
    bmp4 = max(dj2, bmp3)
    bmp5 = max(aa7, cz6)
    bmp6 = dj3 + bmp5
    bmp7 = max(s0, nf0)
    bmp8 = bmp5 + bmp7
    bmp9 = max(dj3, bmp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmq2, bmq3, bmq4, bmq5, bmq9.
    bmq0 = bgv1 + bmp9
    bmq1 = max(bmp6, bmq0)
    bmq2 = aqg9 + bmq1
    bmq3 = bmp4 + bmq2
    bmq4 = bmp2 + bmq3
    bmq5 = bmp0 + bmq4
    bmq6 = aqf8 + bmq1
    bmq7 = aqg9 + bmp9
    bmq8 = max(bmq6, bmq7)
    bmq9 = bmp4 + bmq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmr5, bmr7, bmr8, bmr9.
    bmr0 = max(bmq2, bmq9)
    bmr1 = bmp2 + bmr0
    bmr2 = max(bmq3, bmr1)
    bmr3 = bmp0 + bmr2
    bmr4 = bmo8 + bmq4
    bmr5 = max(bmr3, bmr4)
    bmr6 = wm6 + bmr5
    bmr7 = max(bmq5, bmr6)
    bmr8 = bmo7 + bmr7
    bmr9 = bmn9 + bmr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmt5, bmt8, bmt9.
    bmt0 = bmo3 + bmr7
    bmt1 = bmo7 + bmr5
    bmt2 = max(bmt0, bmt1)
    bmt3 = bmn0 + bmn7
    bmt4 = bmt2 + bmt3
    bmt5 = max(bmr9, bmt4)
    bmt6 = fj3 + bmt5
    bmt7 = bmr8 + bmt3
    bmt8 = max(bmt6, bmt7)
    bmt9 = max(ac1, bg5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmu2, bmu3, bmu4, bmu5, bmu6, bmu9.
    bmu0 = max(mv5, bed5)
    bmu1 = j4 + bmu0
    bmu2 = max(cf6, dr5)
    bmu3 = wh6 + bmu2
    bmu4 = bmu1 + bmu3
    bmu5 = agk9 + bmu4
    bmu6 = max(wh6, bmu2)
    bmu7 = bmu1 + bmu6
    bmu8 = mv5 + bmu3
    bmu9 = max(bmu7, bmu8)

    # Sums of side lengths: s1+s2+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmv1, bmv4, bmv6, bmv7, bmv8, bmv9.
    bmv0 = agn0 + bmu9
    bmv1 = max(bmu5, bmv0)
    bmv2 = be5 + bmv1
    bmv3 = agn0 + bmu4
    bmv4 = max(bmv2, bmv3)
    bmv5 = max(am6, oc5)
    bmv6 = bf8 + bmv5
    bmv7 = bdc2 + bmv6
    bmv8 = max(bf8, bmv5)
    bmv9 = s10 + c9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmw0, bmw6, bmw8, bmw9.
    bmw0 = bmv8 + bmv9
    bmw1 = gf0 + bmw0
    bmw2 = max(bmv7, bmw1)
    bmw3 = bmv4 + bmw2
    bmw4 = j1 + bmv6
    bmw5 = bbi4 + bmw2
    bmw6 = max(bmw4, bmw5)
    bmw7 = bmv1 + bmw6
    bmw8 = max(bmw3, bmw7)
    bmw9 = max(b0, du6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmx2, bmx4, bmx5, bmx7, bmx8, bmx9.
    bmx0 = j1 + bmw9
    bmx1 = avg9 + bmw9
    bmx2 = max(j1, bmx1)
    bmx3 = bc0 + bmx2
    bmx4 = max(bmx0, bmx3)
    bmx5 = max(fr2, abn8)
    bmx6 = bjk5 + bmx5
    bmx7 = max(j1, bmx6)
    bmx8 = bmx4 + bmx7
    bmx9 = bmw8 + bmx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmy3, bmy5, bmy6, bmy7, bmy8, bmy9.
    bmy0 = bmx4 + bmx5
    bmy1 = bmx2 + bmx7
    bmy2 = max(bmy0, bmy1)
    bmy3 = bmv4 + bmw6
    bmy4 = bmy2 + bmy3
    bmy5 = max(bmx9, bmy4)
    bmy6 = max(an8, afk8)
    bmy7 = max(g4, qr6)
    bmy8 = bmy6 + bmy7
    bmy9 = max(xw2, bmf0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bmz0, bmz1, bmz2, bmz3, bmz5, bmz6, bmz8, bmz9.
    bmz0 = my1 + bmy9
    bmz1 = bdc0 + bmz0
    bmz2 = bmy8 + bmz1
    bmz3 = bmy5 + bmz2
    bmz4 = max(bmy6, bmy7)
    bmz5 = bmz1 + bmz4
    bmz6 = max(my1, bmy9)
    bmz7 = bdc0 + bmz6
    bmz8 = max(bmz0, bmz7)
    bmz9 = bmy8 + bmz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bna1, bna3, bna5, bna6, bna9.
    bna0 = max(bmz5, bmz9)
    bna1 = bmx8 + bmy3
    bna2 = bna0 + bna1
    bna3 = max(bmz3, bna2)
    bna4 = max(aqg9, bed6)
    bna5 = j1 + bna4
    bna6 = max(abn8, ada3)
    bna7 = max(mi5, bna6)
    bna8 = bna4 + bna7
    bna9 = max(bed7, bna8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnb1, bnb2, bnb4, bnb8, bnb9.
    bnb0 = a6 + bna9
    bnb1 = max(bna5, bnb0)
    bnb2 = max(yi3, bjg6)
    bnb3 = max(mi5, bnb2)
    bnb4 = j1 + bnb3
    bnb5 = mi5 + bnb2
    bnb6 = max(bed5, bna6)
    bnb7 = bnb3 + bnb6
    bnb8 = max(bnb5, bnb7)
    bnb9 = aj3 + bnb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnc6, bnc7, bnc8, bnc9.
    bnc0 = max(bnb4, bnb9)
    bnc1 = bnb1 + bnc0
    bnc2 = bna9 + bnc0
    bnc3 = bnb1 + bnb8
    bnc4 = max(bnc2, bnc3)
    bnc5 = ml2 + bnc4
    bnc6 = max(bnc1, bnc5)
    bnc7 = bna3 + bnc6
    bnc8 = bmz2 + bna1
    bnc9 = bnc4 + bnc8

    # Sums of side lengths: s2+s3+s5+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnd0, bnd3, bnd4, bnd6, bnd9.
    bnd0 = max(bnc7, bnc9)
    bnd1 = bmt9 + bnd0
    bnd2 = bnc6 + bnc8
    bnd3 = max(bnd1, bnd2)
    bnd4 = bcx8 + bib8
    bnd5 = bcx8 + bic4
    bnd6 = max(bib8, bnd5)
    bnd7 = s2 + am4
    bnd8 = max(ml3, bnd7)
    bnd9 = bnd6 + bnd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bne0, bne1, bne2, bne4, bne7, bne9.
    bne0 = max(bnd4, bnd9)
    bne1 = max(iu7, abn8)
    bne2 = max(aco7, bne1)
    bne3 = bo0 + bne2
    bne4 = max(j1, bne3)
    bne5 = max(qk3, blv1)
    bne6 = ew7 + bne5
    bne7 = max(j1, bne6)
    bne8 = uo2 + bne5
    bne9 = max(bne7, bne8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnf2, bnf3, bnf4, bnf7, bnf9.
    bnf0 = ai5 + bne9
    bnf1 = uo2 + bne7
    bnf2 = max(bnf0, bnf1)
    bnf3 = bne4 + bnf2
    bnf4 = max(aj4, ew7)
    bnf5 = fc5 + bnf4
    bnf6 = max(aa7, cv2)
    bnf7 = max(fc5, bnf4)
    bnf8 = bnf6 + bnf7
    bnf9 = max(bnf5, bnf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bng1, bng2, bng5, bng7, bng9.
    bng0 = bfl3 + bnf7
    bng1 = max(bnf9, bng0)
    bng2 = max(my5, oy4)
    bng3 = bc0 + bng2
    bng4 = max(b0, bdj1)
    bng5 = max(bc0, bng2)
    bng6 = bng4 + bng5
    bng7 = max(bng3, bng6)
    bng8 = max(c3, an8)
    bng9 = max(iv3, bng8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnh3, bnh4, bnh5, bnh9.
    bnh0 = bng7 + bng9
    bnh1 = max(fc1, nr0)
    bnh2 = bnh0 + bnh1
    bnh3 = bng1 + bnh2
    bnh4 = bnf3 + bnh3
    bnh5 = bnf7 + bnh2
    bnh6 = bng5 + bng9
    bnh7 = max(bng7, bnh6)
    bnh8 = bnh1 + bnh7
    bnh9 = max(bnh0, bnh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bni9.
    bni0 = bng1 + bnh9
    bni1 = max(bnh5, bni0)
    bni2 = bnf3 + bni1
    bni3 = bne4 + bne9
    bni4 = bne2 + bnf2
    bni5 = max(bni3, bni4)
    bni6 = bnh3 + bni5
    bni7 = max(bni2, bni6)
    bni8 = bmb9 + bni7
    bni9 = max(bnh4, bni8)

    # Sums of side lengths: s2+s4+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnj2, bnj3, bnj4, bnj6, bnj7, bnj9.
    bnj0 = am6 + bni9
    bnj1 = bmb9 + bnh4
    bnj2 = max(bnj0, bnj1)
    bnj3 = bne0 + bnj2
    bnj4 = max(bg6, bcx7)
    bnj5 = s9 + ra0
    bnj6 = max(bfl5, bnj5)
    bnj7 = max(ft3, ud0)
    bnj8 = cz6 + bnj7
    bnj9 = max(kp8, bnj8)

    # Sums of side lengths: s1+s2+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnk1, bnk2, bnk3, bnk6, bnk8, bnk9.
    bnk0 = wh8 + blb6
    bnk1 = max(dj3, bnk0)
    bnk2 = bnj9 + bnk1
    bnk3 = max(gx0, hl5)
    bnk4 = blb6 + bnj9
    bnk5 = bnj7 + bnk1
    bnk6 = max(bnk4, bnk5)
    bnk7 = bnk3 + bnk6
    bnk8 = max(bnk2, bnk7)
    bnk9 = s2 + q7

    # Sums of side lengths: s1+s2+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnl0, bnl1, bnl2, bnl4, bnl5, bnl6, bnl7, bnl8, bnl9.
    bnl0 = max(ajt7, bnk9)
    bnl1 = bnk8 + bnl0
    bnl2 = max(bf7, ark9)
    bnl3 = aqf8 + bnl2
    bnl4 = max(gm8, bnl3)
    bnl5 = k4 + qc4
    bnl6 = avn6 + bnl5
    bnl7 = bnl4 + bnl6
    bnl8 = bnl1 + bnl7
    bnl9 = max(bd5, gd7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnm7, bnm9.
    bnm0 = aqf8 + bnl6
    bnm1 = avn7 + bnl4
    bnm2 = max(bnm0, bnm1)
    bnm3 = bnl1 + bnm2
    bnm4 = bnk6 + bnl0
    bnm5 = max(bnk8, bnm4)
    bnm6 = bnl7 + bnm5
    bnm7 = max(bnm3, bnm6)
    bnm8 = bnl9 + bnm7
    bnm9 = max(bnl8, bnm8)

    # Sums of side lengths: s0+s1+s3+s5+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnn1, bnn4, bnn7, bnn8, bnn9.
    bnn0 = an8 + bgz7
    bnn1 = bn9 + du9
    bnn2 = bgz7 + bgz7
    bnn3 = max(bnn1, bnn2)
    bnn4 = max(bnn0, bnn3)
    bnn5 = vm4 + bnn4
    bnn6 = an8 + bnn3
    bnn7 = max(bnn5, bnn6)
    bnn8 = bnm9 + bnn7
    bnn9 = bnj6 + bnn8

    # Sums of side lengths: s0+s2+s3+s5+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bno4, bno6, bno7, bno8, bno9.
    bno0 = bnm9 + bnn4
    bno1 = bnm7 + bnn7
    bno2 = max(bno0, bno1)
    bno3 = bnj6 + bno2
    bno4 = max(bnn8, bno3)
    bno5 = nr0 + bno4
    bno6 = max(bnn9, bno5)
    bno7 = max(dj4, wh6)
    bno8 = s10 + ad6
    bno9 = max(abn9, bno8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnp0, bnp1, bnp3, bnp4, bnp5, bnp6, bnp7, bnp8, bnp9.
    bnp0 = j1 + bno9
    bnp1 = max(bbl8, bde4)
    bnp2 = s5 + wk1
    bnp3 = max(cz6, bnp2)
    bnp4 = max(bf8, fc5)
    bnp5 = bnp3 + bnp4
    bnp6 = bnp1 + bnp5
    bnp7 = bnp0 + bnp6
    bnp8 = ajw9 + bnp7
    bnp9 = bno7 + bnp8

    # Sums of side lengths: s0+s1+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnq3, bnq9.
    bnq0 = max(bnp3, bnp4)
    bnq1 = bnp1 + bnq0
    bnq2 = max(bnp5, bnq1)
    bnq3 = bnp0 + bnq2
    bnq4 = abn9 + bno8
    bnq5 = b3 + cx1
    bnq6 = max(ad6, gd1)
    bnq7 = max(bnq5, bnq6)
    bnq8 = bno9 + bnq7
    bnq9 = max(bnq4, bnq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnr5, bnr7, bnr8, bnr9.
    bnr0 = bnp6 + bnq9
    bnr1 = max(bnq3, bnr0)
    bnr2 = ajw9 + bnr1
    bnr3 = max(bnp7, bnr2)
    bnr4 = bno7 + bnr3
    bnr5 = max(bnp8, bnr4)
    bnr6 = bbl7 + bnr5
    bnr7 = max(bnp9, bnr6)
    bnr8 = bno6 + bnr7
    bnr9 = bnj4 + bnr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnt0, bnt1, bnt5, bnt9.
    bnt0 = bnj3 + bnr9
    bnt1 = bnd3 + bnt0
    bnt2 = bnd6 + bnj2
    bnt3 = bne0 + bni9
    bnt4 = max(bnt2, bnt3)
    bnt5 = bnr9 + bnt4
    bnt6 = bno6 + bnr5
    bnt7 = bno4 + bnr7
    bnt8 = max(bnt6, bnt7)
    bnt9 = bnj4 + bnt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnu5, bnu7, bnu8, bnu9.
    bnu0 = max(bnr8, bnt9)
    bnu1 = bnj3 + bnu0
    bnu2 = max(bnt5, bnu1)
    bnu3 = bnd3 + bnu2
    bnu4 = bnd0 + bnt0
    bnu5 = max(bnu3, bnu4)
    bnu6 = l3 + bnu5
    bnu7 = max(bnt1, bnu6)
    bnu8 = bmt8 + bnu7
    bnu9 = bmc0 + bnu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnv7, bnv8, bnv9.
    bnv0 = bmt5 + bnu7
    bnv1 = bmt8 + bnu5
    bnv2 = max(bnv0, bnv1)
    bnv3 = cu9 + bmc0
    bnv4 = abq8 + bmb9
    bnv5 = max(bnv3, bnv4)
    bnv6 = bnv2 + bnv5
    bnv7 = max(bnu9, bnv6)
    bnv8 = dw4 + bnv7
    bnv9 = bnu8 + bnv5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnw0, bnw3, bnw4, bnw5, bnw8, bnw9.
    bnw0 = max(bnv8, bnv9)
    bnw1 = avn4 + bdb3
    bnw2 = avn8 + bdb5
    bnw3 = max(bnw1, bnw2)
    bnw4 = max(bf8, bng2)
    bnw5 = bf8 + yj0
    bnw6 = bf8 + yi8
    bnw7 = max(yj0, bnw6)
    bnw8 = max(oi7, bcz1)
    bnw9 = bnw7 + bnw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnx3, bnx4, bnx6, bnx7, bnx8, bnx9.
    bnx0 = max(bnw5, bnw9)
    bnx1 = ax5 + bnx0
    bnx2 = bnw5 + bnw8
    bnx3 = max(bnx1, bnx2)
    bnx4 = max(fj3, bdj1)
    bnx5 = bng7 + bnx4
    bnx6 = bnx3 + bnx5
    bnx7 = bnw4 + bnx6
    bnx8 = bnw3 + bnx7
    bnx9 = bnx0 + bnx5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bny8, bny9.
    bny0 = bng5 + bnx4
    bny1 = max(bng7, bny0)
    bny2 = bnx3 + bny1
    bny3 = max(bnx9, bny2)
    bny4 = bnw4 + bny3
    bny5 = max(bnx6, bny4)
    bny6 = bo0 + bnw3
    bny7 = avn4 + bdb5
    bny8 = max(bny6, bny7)
    bny9 = bny5 + bny8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bnz0, bnz2, bnz3, bnz4, bnz6, bnz9.
    bnz0 = max(bnx8, bny9)
    bnz1 = max(e8, dj1)
    bnz2 = max(c8, bnz1)
    bnz3 = oj3 + ov2
    bnz4 = bnz2 + bnz3
    bnz5 = oi9 + ov2
    bnz6 = max(oj3, bnz5)
    bnz7 = bnz2 + bnz6
    bnz8 = max(bnz3, bnz7)
    bnz9 = zn3 + bnz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boa0, boa2, boa3, boa5, boa8, boa9.
    boa0 = max(bnz4, bnz9)
    boa1 = ja5 + ov2
    boa2 = max(bj7, boa1)
    boa3 = max(et5, ew7)
    boa4 = jj4 + boa3
    boa5 = max(boa2, boa4)
    boa6 = b6 + boa5
    boa7 = boa2 + boa3
    boa8 = max(boa6, boa7)
    boa9 = max(mp3, oy1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bob1, bob4, bob5, bob6, bob7, bob8, bob9.
    bob0 = et6 + boa9
    bob1 = max(j1, bob0)
    bob2 = nl7 + bob1
    bob3 = boa8 + bob2
    bob4 = aog5 + bob3
    bob5 = boa0 + bob4
    bob6 = aog3 + bob3
    bob7 = boa5 + bob2
    bob8 = nl4 + bob1
    bob9 = nl7 + boa9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boc7, boc9.
    boc0 = max(bob8, bob9)
    boc1 = boa8 + boc0
    boc2 = max(bob7, boc1)
    boc3 = aog5 + boc2
    boc4 = max(bob6, boc3)
    boc5 = c3 + boa0
    boc6 = zn3 + bnz4
    boc7 = max(boc5, boc6)
    boc8 = boc4 + boc7
    boc9 = max(bob5, boc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bod1, bod2, bod3, bod5, bod6, bod8, bod9.
    bod0 = fc2 + blt7
    bod1 = max(blt9, bod0)
    bod2 = max(c3, fc1)
    bod3 = bod1 + bod2
    bod4 = aj3 + blu6
    bod5 = max(blu1, bod4)
    bod6 = max(fc1, iv8)
    bod7 = bfw8 + bod6
    bod8 = max(ad3, bod7)
    bod9 = max(do9, arl3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boe1, boe7, boe8, boe9.
    boe0 = iw2 + bod9
    boe1 = max(j1, boe0)
    boe2 = bod8 + boe1
    boe3 = bfw8 + boe1
    boe4 = bod8 + bod9
    boe5 = max(boe3, boe4)
    boe6 = abq7 + boe5
    boe7 = max(boe2, boe6)
    boe8 = bl2 + boe7
    boe9 = abq7 + boe2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bof2, bof6, bof9.
    bof0 = max(boe8, boe9)
    bof1 = bod5 + bof0
    bof2 = bod3 + bof1
    bof3 = bod5 + boe7
    bof4 = blu6 + bof0
    bof5 = max(bof3, bof4)
    bof6 = bod3 + bof5
    bof7 = blt7 + bod2
    bof8 = max(bod1, bof7)
    bof9 = bof1 + bof8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bog2, bog6, bog8, bog9.
    bog0 = max(bof6, bof9)
    bog1 = gq9 + bog0
    bog2 = max(bof2, bog1)
    bog3 = boc9 + bog2
    bog4 = am6 + boc9
    bog5 = bob4 + boc7
    bog6 = max(bog4, bog5)
    bog7 = bog0 + bog6
    bog8 = max(bog3, bog7)
    bog9 = max(o1, bc0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boh4, boh6, boh7, boh8, boh9.
    boh0 = aad2 + bog9
    boh1 = ml5 + boh0
    boh2 = max(aad2, bog9)
    boh3 = ml5 + boh2
    boh4 = max(boh0, boh3)
    boh5 = i5 + boh4
    boh6 = max(boh1, boh5)
    boh7 = bbe5 + boe1
    boh8 = gt2 + boh7
    boh9 = boh6 + boh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boi4, boi6, boi8, boi9.
    boi0 = boh4 + boh8
    boi1 = bbe5 + bod9
    boi2 = max(boe1, boi1)
    boi3 = gt2 + boi2
    boi4 = max(boh7, boi3)
    boi5 = boh6 + boi4
    boi6 = max(boi0, boi5)
    boi7 = azx0 + boi6
    boi8 = max(boh9, boi7)
    boi9 = bog8 + boi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boj2, boj5, boj6, boj9.
    boj0 = bog2 + bog6
    boj1 = boi6 + boj0
    boj2 = max(boi9, boj1)
    boj3 = nr0 + boj2
    boj4 = boi8 + boj0
    boj5 = max(boj3, boj4)
    boj6 = bnz0 + boj5
    boj7 = bg5 + bnz0
    boj8 = bnx7 + bny8
    boj9 = max(boj7, boj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bok1, bok2, bok3, bok5, bok8, bok9.
    bok0 = boj2 + boj9
    bok1 = max(boj6, bok0)
    bok2 = max(cg7, atz1)
    bok3 = max(rr7, bmp1)
    bok4 = c1 + bok3
    bok5 = max(gq2, bok4)
    bok6 = max(a3, ai5)
    bok7 = adf0 + bok6
    bok8 = max(akn2, bok7)
    bok9 = bok5 + bok8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bol3, bol7, bol8, bol9.
    bol0 = adf0 + bok5
    bol1 = bok3 + bok8
    bol2 = max(bol0, bol1)
    bol3 = max(c8, ax6)
    bol4 = max(ac5, bol3)
    bol5 = bol2 + bol4
    bol6 = max(bok9, bol5)
    bol7 = bok2 + bol6
    bol8 = gt2 + bol6
    bol9 = bok9 + bol4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bom0, bom1, bom5, bom8, bom9.
    bom0 = max(bol8, bol9)
    bom1 = max(bol7, bom0)
    bom2 = max(b6, cd5)
    bom3 = max(b0, c6)
    bom4 = bom2 + bom3
    bom5 = max(ayj2, bom4)
    bom6 = gt2 + bom5
    bom7 = ayj2 + bom2
    bom8 = max(bom6, bom7)
    bom9 = bmh4 + bom8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bon1, bon4, bon5, bon6, bon7, bon8, bon9.
    bon0 = bmh7 + bom5
    bon1 = max(bom9, bon0)
    bon2 = l1 + bon1
    bon3 = bmh7 + bom8
    bon4 = max(bon2, bon3)
    bon5 = qo8 + bon4
    bon6 = max(cr2, ajk4)
    bon7 = max(bl9, bnz2)
    bon8 = max(bon6, bon7)
    bon9 = ej6 + bon8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boo1, boo2, boo5, boo8, boo9.
    boo0 = bon6 + bon7
    boo1 = max(bon9, boo0)
    boo2 = max(b6, bmj8)
    boo3 = uo7 + boo2
    boo4 = boo1 + boo3
    boo5 = bon5 + boo4
    boo6 = qo8 + bon1
    boo7 = max(bon4, boo6)
    boo8 = boo4 + boo7
    boo9 = bon8 + boo3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bop5, bop7, bop8, bop9.
    bop0 = up0 + boo2
    bop1 = max(uo7, bop0)
    bop2 = boo1 + bop1
    bop3 = max(boo9, bop2)
    bop4 = bon5 + bop3
    bop5 = max(boo8, bop4)
    bop6 = fj3 + bop5
    bop7 = max(boo5, bop6)
    bop8 = bom1 + bop7
    bop9 = b0 + bom1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boq1, boq3, boq6, boq7, boq9.
    boq0 = bok2 + bom0
    boq1 = max(bop9, boq0)
    boq2 = bop5 + boq1
    boq3 = max(bop8, boq2)
    boq4 = max(fi5, wh8)
    boq5 = max(v0, eq5)
    boq6 = afk8 + boq5
    boq7 = boq4 + boq6
    boq8 = max(afk8, boq5)
    boq9 = boq4 + boq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bor2, bor5, bor6, bor7, bor8, bor9.
    bor0 = max(boq6, boq9)
    bor1 = atz1 + bor0
    bor2 = max(boq7, bor1)
    bor3 = c1 + bor2
    bor4 = atz1 + boq7
    bor5 = max(bor3, bor4)
    bor6 = max(azq0, bol3)
    bor7 = bor5 + bor6
    bor8 = max(b4, bdi2)
    bor9 = max(b4, aeb5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bot2, bot6, bot8, bot9.
    bot0 = max(cr2, dt1)
    bot1 = bor9 + bot0
    bot2 = bor8 + bot1
    bot3 = max(bor9, bot0)
    bot4 = bor8 + bot3
    bot5 = max(bot1, bot4)
    bot6 = max(ax6, tx9)
    bot7 = bot5 + bot6
    bot8 = max(bot2, bot7)
    bot9 = bl9 + bot8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bou2, bou3, bou8, bou9.
    bou0 = bot2 + bot6
    bou1 = max(bot9, bou0)
    bou2 = bor7 + bou1
    bou3 = boq3 + bou2
    bou4 = bor2 + bor6
    bou5 = max(bor5, bou4)
    bou6 = bou1 + bou5
    bou7 = bor7 + bot8
    bou8 = max(bou6, bou7)
    bou9 = bop7 + boq1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bov7, bov8, bov9.
    bov0 = bou8 + bou9
    bov1 = max(bou3, bov0)
    bov2 = max(ax5, et5)
    bov3 = max(c3, mj4)
    bov4 = max(bov2, bov3)
    bov5 = bov1 + bov4
    bov6 = bou2 + bou9
    bov7 = max(bov5, bov6)
    bov8 = am6 + bov7
    bov9 = bov4 + bov6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bow4, bow7, bow8, bow9.
    bow0 = max(bov8, bov9)
    bow1 = bok1 + bow0
    bow2 = boj5 + boj9
    bow3 = bov7 + bow2
    bow4 = max(bow1, bow3)
    bow5 = a6 + bow4
    bow6 = bow0 + bow2
    bow7 = max(bow5, bow6)
    bow8 = bnw0 + bow7
    bow9 = bmb7 + bow8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: box0, box4, box9.
    box0 = bmb3 + bow9
    box1 = bly4 + bma9
    box2 = bly1 + bmb2
    box3 = max(box1, box2)
    box4 = bow9 + box3
    box5 = bnw0 + bow4
    box6 = bnv7 + bow7
    box7 = max(box5, box6)
    box8 = bmb7 + box7
    box9 = max(bow8, box8)

    # Sums of side lengths: s2+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boy1, boy3, boy4, boy5, boy6, boy8, boy9.
    boy0 = bmb3 + box9
    boy1 = max(box4, boy0)
    boy2 = ayo2 + boy1
    boy3 = max(box0, boy2)
    boy4 = s10 + q4
    boy5 = max(akm4, boy4)
    boy6 = max(dj4, akm3)
    boy7 = max(bl2, xc5)
    boy8 = biu8 + boy7
    boy9 = bdc6 + boy7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: boz2, boz5, boz6, boz7, boz8, boz9.
    boz0 = max(biu8, boy9)
    boz1 = qf0 + boz0
    boz2 = max(boy8, boz1)
    boz3 = dj4 + boz2
    boz4 = qf0 + boy8
    boz5 = max(boz3, boz4)
    boz6 = bf8 + boz5
    boz7 = boy6 + boz6
    boz8 = boy5 + boz7
    boz9 = max(azm3, bch7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpa0, bpa8, bpa9.
    bpa0 = boz8 + boz9
    bpa1 = bf8 + boz2
    bpa2 = max(boz5, bpa1)
    bpa3 = boy6 + bpa2
    bpa4 = max(boz6, bpa3)
    bpa5 = boy5 + bpa4
    bpa6 = max(boz7, bpa5)
    bpa7 = boz9 + bpa6
    bpa8 = max(boz8, bpa7)
    bpa9 = cf8 + bpa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpb0, bpb3, bpb6, bpb7, bpb9.
    bpb0 = max(bpa0, bpa9)
    bpb1 = max(g3, al3)
    bpb2 = bf8 + bpb1
    bpb3 = max(bf8, bpb1)
    bpb4 = max(bd4, eq6)
    bpb5 = bpb3 + bpb4
    bpb6 = max(bpb2, bpb5)
    bpb7 = j1 + arh5
    bpb8 = max(ft3, abn8)
    bpb9 = arh5 + bpb8

    # Sums of side lengths: s0+s1+s2+s3+s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpc3, bpc4, bpc7, bpc8, bpc9.
    bpc0 = max(ark2, bpb9)
    bpc1 = bx5 + bpc0
    bpc2 = max(bpb7, bpc1)
    bpc3 = bpb6 + bpc2
    bpc4 = bmb8 + bpc3
    bpc5 = bpb3 + bpc2
    bpc6 = bpb6 + bpc0
    bpc7 = max(bpc5, bpc6)
    bpc8 = bk5 + tx2
    bpc9 = bpc7 + bpc8

    # Sums of side lengths: s1+s2+s3+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpd4, bpd7, bpd8, bpd9.
    bpd0 = max(bpc4, bpc9)
    bpd1 = z3 + bpd0
    bpd2 = bpc3 + bpc8
    bpd3 = max(bpd1, bpd2)
    bpd4 = auf0 + bpd3
    bpd5 = auf0 + bpd0
    bpd6 = auf2 + bpd3
    bpd7 = max(bpd5, bpd6)
    bpd8 = a9 + d6
    bpd9 = max(bg6, bpd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpe6, bpe9.
    bpe0 = bpd7 + bpd9
    bpe1 = max(bpd4, bpe0)
    bpe2 = bfa1 + bpe1
    bpe3 = o3 + bpe1
    bpe4 = bpd4 + bpd9
    bpe5 = max(bpe3, bpe4)
    bpe6 = max(bpe2, bpe5)
    bpe7 = rr7 + bpe6
    bpe8 = bfa1 + bpe5
    bpe9 = max(bpe7, bpe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpf1, bpf6, bpf8, bpf9.
    bpf0 = max(abn4, akm3)
    bpf1 = max(dj9, bpf0)
    bpf2 = max(bg6, akm3)
    bpf3 = ek1 + bpf2
    bpf4 = max(ui0, bge6)
    bpf5 = bpf2 + bpf4
    bpf6 = max(ek1, bpf5)
    bpf7 = abq0 + bpf6
    bpf8 = max(bpf3, bpf7)
    bpf9 = max(dj9, bpd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpg0, bpg1, bpg2, bpg3, bpg5, bpg6, bpg8, bpg9.
    bpg0 = max(h0, bpf9)
    bpg1 = bpf8 + bpg0
    bpg2 = bpf1 + bpg1
    bpg3 = bpe9 + bpg2
    bpg4 = max(cf8, boy4)
    bpg5 = max(bjg0, bpg4)
    bpg6 = s6 + ev5
    bpg7 = bpg5 + bpg6
    bpg8 = max(tw8, bpg7)
    bpg9 = max(t9, nr0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bph1, bph2, bph3, bph4, bph9.
    bph0 = afu5 + bpg9
    bph1 = max(gm8, bph0)
    bph2 = bpg8 + bph1
    bph3 = bpg3 + bph2
    bph4 = bpe6 + bpg2
    bph5 = bpf6 + bpg0
    bph6 = max(bpf8, bph5)
    bph7 = bpf1 + bph6
    bph8 = max(bpg1, bph7)
    bph9 = bpe9 + bph8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpi6, bpi8, bpi9.
    bpi0 = max(bph4, bph9)
    bpi1 = bph2 + bpi0
    bpi2 = bpg8 + bpg9
    bpi3 = bpg5 + bph1
    bpi4 = max(bpi2, bpi3)
    bpi5 = bpg3 + bpi4
    bpi6 = max(bpi1, bpi5)
    bpi7 = ac1 + bpi6
    bpi8 = max(bph3, bpi7)
    bpi9 = bpb0 + bpi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpj2, bpj4, bpj6, bpj8, bpj9.
    bpj0 = bpa8 + bpi8
    bpj1 = bpb0 + bpi6
    bpj2 = max(bpj0, bpj1)
    bpj3 = rw9 + bpj2
    bpj4 = max(bpi9, bpj3)
    bpj5 = max(oe3, zo8)
    bpj6 = s8 + bpj5
    bpj7 = bde8 + bdp6
    bpj8 = max(bdp3, bpj7)
    bpj9 = bdj5 + bpj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpk1, bpk6, bpk7, bpk9.
    bpk0 = g4 + bhl7
    bpk1 = max(bhl9, bpk0)
    bpk2 = max(bdb7, beb5)
    bpk3 = j1 + bpk2
    bpk4 = bdb7 + beb5
    bpk5 = bdl9 + bpk2
    bpk6 = max(bpk4, bpk5)
    bpk7 = max(cf6, ml2)
    bpk8 = bpk6 + bpk7
    bpk9 = max(bpk3, bpk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpl0, bpl1, bpl2, bpl3, bpl4, bpl5, bpl6, bpl7, bpl8, bpl9.
    bpl0 = max(hg7, wh6)
    bpl1 = max(uz9, bpl0)
    bpl2 = bnx4 + bpl1
    bpl3 = yl5 + bpl2
    bpl4 = bdh7 + bpl3
    bpl5 = bpk9 + bpl4
    bpl6 = bpk1 + bpl5
    bpl7 = bpj9 + bpl6
    bpl8 = bdj5 + bdp6
    bpl9 = bdk9 + bpj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpm1, bpm9.
    bpm0 = max(bpl8, bpl9)
    bpm1 = bpl6 + bpm0
    bpm2 = bpk6 + bpl4
    bpm3 = max(bnx4, bpl1)
    bpm4 = yl5 + bpm3
    bpm5 = max(bpl2, bpm4)
    bpm6 = bdh7 + bpm5
    bpm7 = max(bpl3, bpm6)
    bpm8 = bpk9 + bpm7
    bpm9 = max(bpm2, bpm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpn4, bpn6, bpn7, bpn9.
    bpn0 = bpk1 + bpm9
    bpn1 = bhl7 + bpl5
    bpn2 = max(bpn0, bpn1)
    bpn3 = bpj9 + bpn2
    bpn4 = max(bpm1, bpn3)
    bpn5 = fl1 + bpn4
    bpn6 = max(bpl7, bpn5)
    bpn7 = max(r4, ol4)
    bpn8 = bgz8 + bpn7
    bpn9 = max(bha0, bpn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpo2, bpo3, bpo5, bpo7, bpo9.
    bpo0 = fj3 + bpn9
    bpo1 = bha0 + bpn7
    bpo2 = max(bpo0, bpo1)
    bpo3 = bcy6 + bpo2
    bpo4 = bda4 + bhm1
    bpo5 = max(bhm3, bpo4)
    bpo6 = max(cz7, iu4)
    bpo7 = max(aqi8, bpo6)
    bpo8 = d4 + bpo7
    bpo9 = max(j1, bpo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpp2, bpp6, bpp7, bpp8, bpp9.
    bpp0 = ahx7 + bpo9
    bpp1 = bpo5 + bpp0
    bpp2 = bpo3 + bpp1
    bpp3 = bcy6 + bpn9
    bpp4 = bcy8 + bpo2
    bpp5 = max(bpp3, bpp4)
    bpp6 = bpp1 + bpp5
    bpp7 = bhm1 + bpp0
    bpp8 = ahy4 + bpo9
    bpp9 = ahx7 + bpo7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpq4, bpq6, bpq7, bpq9.
    bpq0 = max(bpp8, bpp9)
    bpq1 = bpo5 + bpq0
    bpq2 = max(bpp7, bpq1)
    bpq3 = bpo3 + bpq2
    bpq4 = max(bpp6, bpq3)
    bpq5 = h7 + bpq4
    bpq6 = max(bpp2, bpq5)
    bpq7 = j1 + bcy3
    bpq8 = max(jl9, bnb2)
    bpq9 = bdz4 + bpq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpr0, bpr3, bpr6, bpr7, bpr8, bpr9.
    bpr0 = max(bpq7, bpq9)
    bpr1 = bpk7 + bpr0
    bpr2 = j1 + bdz4
    bpr3 = max(bpr1, bpr2)
    bpr4 = max(uz9, xw2)
    bpr5 = bdc3 + bpr4
    bpr6 = max(j1, bpr5)
    bpr7 = bpr3 + bpr6
    bpr8 = max(d4, ml2)
    bpr9 = bpr7 + bpr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpt0, bpt1, bpt9.
    bpt0 = bpq6 + bpr9
    bpt1 = bdy9 + bpt0
    bpt2 = bdc3 + bpr3
    bpt3 = bpr0 + bpr6
    bpt4 = max(bpt2, bpt3)
    bpt5 = bpr8 + bpt4
    bpt6 = max(bpr7, bpt5)
    bpt7 = bpq6 + bpt6
    bpt8 = bpq4 + bpr9
    bpt9 = max(bpt7, bpt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpu1, bpu3, bpu4, bpu5, bpu6, bpu7, bpu8, bpu9.
    bpu0 = bdy9 + bpt9
    bpu1 = max(bpt0, bpu0)
    bpu2 = dj9 + bpu1
    bpu3 = max(bpt1, bpu2)
    bpu4 = max(j4, bda4)
    bpu5 = j1 + bpu4
    bpu6 = bhr8 + bpu5
    bpu7 = max(abe6, ard9)
    bpu8 = max(bp8, bpu7)
    bpu9 = max(bne1, bpu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpv3, bpv5, bpv7, bpv8, bpv9.
    bpv0 = bpu4 + bpu9
    bpv1 = max(j1, bpv0)
    bpv2 = bhr8 + bpv1
    bpv3 = max(bpu5, bpv2)
    bpv4 = uz9 + bpv3
    bpv5 = max(bpu6, bpv4)
    bpv6 = max(hg7, uz9)
    bpv7 = max(bl2, bpv6)
    bpv8 = max(bg7, qr6)
    bpv9 = bpv7 + bpv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpw0, bpw1, bpw2, bpw4, bpw5, bpw9.
    bpw0 = bg8 + bpv9
    bpw1 = bdi2 + bpw0
    bpw2 = bpv5 + bpw1
    bpw3 = max(h7, dw4)
    bpw4 = j1 + bpw3
    bpw5 = max(fj3, nz3)
    bpw6 = max(bp8, pg4)
    bpw7 = max(bdb7, bpw6)
    bpw8 = bpw3 + bpw7
    bpw9 = max(ad3, bpw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpx1, bpx4, bpx6, bpx7, bpx8, bpx9.
    bpx0 = bpw5 + bpw9
    bpx1 = max(bpw4, bpx0)
    bpx2 = max(be5, cf6)
    bpx3 = bdd0 + bpx2
    bpx4 = bpx1 + bpx3
    bpx5 = bpw2 + bpx4
    bpx6 = bpu3 + bpx5
    bpx7 = bpu1 + bpx5
    bpx8 = bpw9 + bpx3
    bpx9 = bdc8 + bpx2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpy3, bpy9.
    bpy0 = max(bdd0, bpx9)
    bpy1 = bpx1 + bpy0
    bpy2 = max(bpx8, bpy1)
    bpy3 = bpw2 + bpy2
    bpy4 = max(bpv7, bpv8)
    bpy5 = bg8 + bpy4
    bpy6 = max(bpv9, bpy5)
    bpy7 = bdi2 + bpy6
    bpy8 = max(bpw0, bpy7)
    bpy9 = bpv5 + bpy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bpz5, bpz7, bpz9.
    bpz0 = bpv3 + bpw1
    bpz1 = max(bpy9, bpz0)
    bpz2 = bpx4 + bpz1
    bpz3 = max(bpy3, bpz2)
    bpz4 = bpu3 + bpz3
    bpz5 = max(bpx7, bpz4)
    bpz6 = ac1 + bpz5
    bpz7 = max(bpx6, bpz6)
    bpz8 = max(cf5, qr6)
    bpz9 = max(cz6, bpz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqa4, bqa7, bqa8, bqa9.
    bqa0 = max(bdv7, bpz9)
    bqa1 = max(dj9, bda4)
    bqa2 = bqa0 + bqa1
    bqa3 = bdv7 + bpz9
    bqa4 = max(bqa2, bqa3)
    bqa5 = bg0 + bqa4
    bqa6 = bqa1 + bqa3
    bqa7 = max(bqa5, bqa6)
    bqa8 = bpz7 + bqa7
    bqa9 = bpn6 + bqa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqb0, bqb8, bqb9.
    bqb0 = bpj6 + bqa9
    bqb1 = bpz7 + bqa4
    bqb2 = bpz5 + bqa7
    bqb3 = max(bqb1, bqb2)
    bqb4 = bpn6 + bqb3
    bqb5 = bpn4 + bqa8
    bqb6 = max(bqb4, bqb5)
    bqb7 = bpj6 + bqb6
    bqb8 = max(bqa9, bqb7)
    bqb9 = ayo2 + bqb8

    # Sums of side lengths: s1+s2+s3+s4+s9, s5+s6+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqc0, bqc1, bqc5, bqc6, bqc7, bqc9.
    bqc0 = max(bqb0, bqb9)
    bqc1 = bpj4 + bqc0
    bqc2 = max(dj4, bpd8)
    bqc3 = max(hj3, bpd8)
    bqc4 = s9 + bqc3
    bqc5 = bqc2 + bqc4
    bqc6 = max(bqc2, bqc4)
    bqc7 = s3 + aqe9
    bqc8 = s8 + eg0
    bqc9 = max(bqc7, bqc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqd1, bqd2, bqd3, bqd6, bqd7, bqd9.
    bqd0 = bqc6 + bqc9
    bqd1 = max(bqc5, bqd0)
    bqd2 = max(apz1, aqh4)
    bqd3 = max(bf7, ta6)
    bqd4 = max(r4, da2)
    bqd5 = max(bl2, bmv9)
    bqd6 = bqd4 + bqd5
    bqd7 = bdc6 + bqd6
    bqd8 = max(r4, bqd5)
    bqd9 = biu8 + bqd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqe3, bqe7, bqe8, bqe9.
    bqe0 = max(bqd7, bqd9)
    bqe1 = aur1 + bqe0
    bqe2 = biu8 + bqd6
    bqe3 = max(bqe1, bqe2)
    bqe4 = bqd3 + bqe3
    bqe5 = bf7 + bqe3
    bqe6 = aur1 + bqe2
    bqe7 = max(bqe5, bqe6)
    bqe8 = max(bqe4, bqe7)
    bqe9 = rr7 + bqe8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqf2, bqf6, bqf8, bqf9.
    bqf0 = bqd3 + bqe7
    bqf1 = max(bqe9, bqf0)
    bqf2 = bqd2 + bqf1
    bqf3 = bqd1 + bqf2
    bqf4 = bqd2 + bqe8
    bqf5 = max(bqf1, bqf4)
    bqf6 = bqc5 + bqc9
    bqf7 = bqf5 + bqf6
    bqf8 = max(bqf3, bqf7)
    bqf9 = bx7 + bqf8

    # Sums of side lengths: s1+s3+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqg1, bqg3, bqg5, bqg6, bqg7, bqg8, bqg9.
    bqg0 = bqf2 + bqf6
    bqg1 = max(bqf9, bqg0)
    bqg2 = s1 + pb9
    bqg3 = max(gi2, bqg2)
    bqg4 = boz2 + bqg3
    bqg5 = max(boz5, bqg4)
    bqg6 = max(nd1, bec8)
    bqg7 = max(bo5, pd6)
    bqg8 = max(fl1, qf0)
    bqg9 = max(iu1, bqg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqh1, bqh2, bqh3, bqh4, bqh5, bqh6, bqh7, bqh8, bqh9.
    bqh0 = adu0 + bmv8
    bqh1 = max(bmv6, bqh0)
    bqh2 = cg6 + bqh1
    bqh3 = max(bl2, iu1)
    bqh4 = bqh2 + bqh3
    bqh5 = bqg9 + bqh4
    bqh6 = bqg7 + bqh5
    bqh7 = bqg6 + bqh6
    bqh8 = agp5 + bho4
    bqh9 = bqh7 + bqh8

    # Sums of side lengths: s0+s1+s3+s4+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqi4, bqi8, bqi9.
    bqi0 = l3 + v0
    bqi1 = hz0 + bjo7
    bqi2 = max(bqi0, bqi1)
    bqi3 = b6 + bqi2
    bqi4 = bdj2 + bqi3
    bqi5 = b6 + bjo7
    bqi6 = max(bqi2, bqi5)
    bqi7 = bdj2 + bqi6
    bqi8 = max(bqi3, bqi7)
    bqi9 = bg7 + bqi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqj0, bqj1, bqj2, bqj6, bqj9.
    bqj0 = max(bqi4, bqi9)
    bqj1 = d4 + bqj0
    bqj2 = bqh9 + bqj1
    bqj3 = agp5 + bhp1
    bqj4 = agq4 + bho4
    bqj5 = max(bqj3, bqj4)
    bqj6 = bqh7 + bqj5
    bqj7 = cg6 + bmv8
    bqj8 = max(bqh1, bqj7)
    bqj9 = bqh3 + bqj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqk9.
    bqk0 = max(bqh2, bqj9)
    bqk1 = bqg9 + bqk0
    bqk2 = max(bqh4, bqk1)
    bqk3 = bqg7 + bqk2
    bqk4 = max(bqh5, bqk3)
    bqk5 = bqg6 + bqk4
    bqk6 = max(bqh6, bqk5)
    bqk7 = bqh8 + bqk6
    bqk8 = max(bqj6, bqk7)
    bqk9 = bqj1 + bqk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bql1, bql3, bql5, bql6, bql7, bql8, bql9.
    bql0 = d4 + bqi8
    bql1 = max(bqj0, bql0)
    bql2 = bqh9 + bql1
    bql3 = max(bqk9, bql2)
    bql4 = cf7 + bql3
    bql5 = max(bqj2, bql4)
    bql6 = max(uz9, wh6)
    bql7 = j1 + bql6
    bql8 = ago6 + bql6
    bql9 = gq2 + blu7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqm3, bqm4, bqm6, bqm7, bqm9.
    bqm0 = max(bql8, bql9)
    bqm1 = go9 + bqm0
    bqm2 = max(bql7, bqm1)
    bqm3 = max(a6, o9)
    bqm4 = max(bf8, bqm3)
    bqm5 = max(pd6, bqm4)
    bqm6 = bqm2 + bqm5
    bqm7 = am6 + bqm6
    bqm8 = bqm0 + bqm5
    bqm9 = max(bqm2, bqm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqn7, bqn9.
    bqn0 = am6 + bqm9
    bqn1 = max(bqm6, bqn0)
    bqn2 = agt7 + bqn1
    bqn3 = max(bqm7, bqn2)
    bqn4 = bhj7 + bqn3
    bqn5 = bhj7 + bqn1
    bqn6 = bhk0 + bqn3
    bqn7 = max(bqn5, bqn6)
    bqn8 = dj9 + bqn7
    bqn9 = max(bqn4, bqn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqo4, bqo5, bqo6, bqo7, bqo9.
    bqo0 = max(wl5, bjh5)
    bqo1 = max(ek5, bqo0)
    bqo2 = bhw2 + bqo1
    bqo3 = max(tw8, bqo2)
    bqo4 = aun2 + bqo3
    bqo5 = max(h7, cg6)
    bqo6 = bqo4 + bqo5
    bqo7 = aun2 + bqo1
    bqo8 = max(e4, hm1)
    bqo9 = bqo3 + bqo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqp5, bqp6, bqp9.
    bqp0 = max(bqo7, bqo9)
    bqp1 = bqo5 + bqp0
    bqp2 = max(bqo4, bqp1)
    bqp3 = bqg8 + bqp2
    bqp4 = max(bqo6, bqp3)
    bqp5 = bqn9 + bqp4
    bqp6 = bql5 + bqp5
    bqp7 = bqn7 + bqp4
    bqp8 = bqn9 + bqp2
    bqp9 = max(bqp7, bqp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqq4, bqq5, bqq8, bqq9.
    bqq0 = bql5 + bqp9
    bqq1 = bql3 + bqp5
    bqq2 = max(bqq0, bqq1)
    bqq3 = ac1 + bqq2
    bqq4 = max(bqp6, bqq3)
    bqq5 = bqg5 + bqq4
    bqq6 = hz1 + bqg5
    bqq7 = boz5 + bqg3
    bqq8 = max(bqq6, bqq7)
    bqq9 = bqq2 + bqq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqr0, bqr3, bqr5, bqr9.
    bqr0 = max(bqq5, bqq9)
    bqr1 = ad0 + bqr0
    bqr2 = bqq4 + bqq8
    bqr3 = max(bqr1, bqr2)
    bqr4 = bqg1 + bqr3
    bqr5 = bqc1 + bqr4
    bqr6 = bpj4 + bqb8
    bqr7 = bpj2 + bqc0
    bqr8 = max(bqr6, bqr7)
    bqr9 = bqr4 + bqr8

    # Sums of side lengths: s1+s2+s4+s5+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqt4, bqt6, bqt8, bqt9.
    bqt0 = bqf8 + bqr3
    bqt1 = bqg1 + bqr0
    bqt2 = max(bqt0, bqt1)
    bqt3 = bqc1 + bqt2
    bqt4 = max(bqr9, bqt3)
    bqt5 = oe3 + bqt4
    bqt6 = max(bqr5, bqt5)
    bqt7 = gz1 + gz9
    bqt8 = max(gx3, bqt7)
    bqt9 = s5 + aqe9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqu5, bqu9.
    bqu0 = max(m7, bqt9)
    bqu1 = auw8 + bqe3
    bqu2 = max(bqe7, bqu1)
    bqu3 = max(cl2, dj4)
    bqu4 = bqu2 + bqu3
    bqu5 = bqu0 + bqu4
    bqu6 = bqe3 + bqu3
    bqu7 = max(bqu2, bqu6)
    bqu8 = bqu0 + bqu7
    bqu9 = max(bqu4, bqu8)

    # Sums of side lengths: s1+s2+s4+s6+s9, s3+s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqv1, bqv5, bqv8, bqv9.
    bqv0 = s1 + au2
    bqv1 = g7 + r7
    bqv2 = max(bqv0, bqv1)
    bqv3 = bqu9 + bqv2
    bqv4 = max(bqu5, bqv3)
    bqv5 = bqt8 + bqv4
    bqv6 = bqu5 + bqv2
    bqv7 = o6 + bqv4
    bqv8 = max(bqv6, bqv7)
    bqv9 = gz1 + bqv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqw0, bqw1, bqw3, bqw4, bqw8, bqw9.
    bqw0 = max(bqv5, bqv9)
    bqw1 = max(g6, r7)
    bqw2 = kd4 + bqw1
    bqw3 = max(bo2, bqw2)
    bqw4 = auo8 + bqw3
    bqw5 = max(aof5, auw8)
    bqw6 = auo8 + bqw1
    bqw7 = aup4 + bqw3
    bqw8 = max(bqw6, bqw7)
    bqw9 = bqw5 + bqw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqx0, bqx3, bqx5, bqx6, bqx7, bqx8, bqx9.
    bqx0 = max(bqw4, bqw9)
    bqx1 = max(bg6, bx5)
    bqx2 = max(oa4, pc0)
    bqx3 = max(hl5, bqx2)
    bqx4 = bqx1 + bqx3
    bqx5 = max(tw8, bqx4)
    bqx6 = hg1 + bqx5
    bqx7 = bqx0 + bqx6
    bqx8 = max(o9, bw7)
    bqx9 = max(bl2, go2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqy0, bqy1, bqy4, bqy7, bqy9.
    bqy0 = ath5 + bqx9
    bqy1 = atm1 + bqy0
    bqy2 = max(gu9, abt6)
    bqy3 = max(bj7, bqy2)
    bqy4 = max(bmv6, bmw0)
    bqy5 = bqy3 + bqy4
    bqy6 = bdc6 + bqy3
    bqy7 = max(j1, bqy6)
    bqy8 = bmv8 + bqy7
    bqy9 = max(bqy5, bqy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bqz2, bqz3, bqz4, bqz6, bqz7, bqz9.
    bqz0 = bf1 + bqy9
    bqz1 = bqy4 + bqy7
    bqz2 = max(bqz0, bqz1)
    bqz3 = max(ad4, ara0)
    bqz4 = max(bj7, bqz3)
    bqz5 = dj9 + bqz4
    bqz6 = max(j1, bqz5)
    bqz7 = g4 + bqz6
    bqz8 = g4 + bqz4
    bqz9 = max(bqz6, bqz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bra1, bra2, bra3, bra4, bra5, bra9.
    bra0 = avr6 + bqz9
    bra1 = max(bqz7, bra0)
    bra2 = bqz2 + bra1
    bra3 = bqj1 + bra2
    bra4 = bqy1 + bra3
    bra5 = bqx8 + bra4
    bra6 = max(ath5, bqx9)
    bra7 = atm1 + bra6
    bra8 = bdn8 + bqy0
    bra9 = max(bra7, bra8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brb9.
    brb0 = bra3 + bra9
    brb1 = bql1 + bra2
    brb2 = bqy9 + bra1
    brb3 = bqz2 + bqz9
    brb4 = max(brb2, brb3)
    brb5 = bqj1 + brb4
    brb6 = max(brb1, brb5)
    brb7 = bqy1 + brb6
    brb8 = max(brb0, brb7)
    brb9 = bqx8 + brb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brc0, brc2, brc3, brc5, brc7, brc8, brc9.
    brc0 = max(bra4, brb9)
    brc1 = bc4 + brc0
    brc2 = max(bra5, brc1)
    brc3 = max(m2, cl2)
    brc4 = bql6 + bqz3
    brc5 = max(bql9, brc4)
    brc6 = eu7 + brc5
    brc7 = max(bql7, brc6)
    brc8 = max(am6, bd9)
    brc9 = brc7 + brc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brd3, brd6, brd7, brd9.
    brd0 = brc5 + brc8
    brd1 = max(brc7, brd0)
    brd2 = bqm4 + brd1
    brd3 = max(brc9, brd2)
    brd4 = gx0 + brd3
    brd5 = bqm4 + brc9
    brd6 = max(brd4, brd5)
    brd7 = max(at3, cv4)
    brd8 = iv3 + brd7
    brd9 = max(z4, brd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bre2, bre4, bre7, bre8, bre9.
    bre0 = aqe9 + brd9
    bre1 = aqe9 + brd7
    bre2 = max(brd9, bre1)
    bre3 = al3 + bre2
    bre4 = max(bre0, bre3)
    bre5 = max(uv1, ara0)
    bre6 = aqe9 + bre5
    bre7 = max(j1, bre6)
    bre8 = bhj1 + bre7
    bre9 = bhi8 + bre5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brf4, brf5, brf6, brf7, brf8, brf9.
    brf0 = max(bre8, bre9)
    brf1 = o9 + brf0
    brf2 = bhi8 + bre7
    brf3 = max(brf1, brf2)
    brf4 = bre4 + brf3
    brf5 = brd6 + brf4
    brf6 = brc3 + brf5
    brf7 = brd3 + brf4
    brf8 = bre2 + brf3
    brf9 = bre4 + brf0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brg0, brg6, brg7, brg8, brg9.
    brg0 = max(brf8, brf9)
    brg1 = brd6 + brg0
    brg2 = max(brf7, brg1)
    brg3 = brc3 + brg2
    brg4 = max(brf5, brg3)
    brg5 = dj9 + brg4
    brg6 = max(brf6, brg5)
    brg7 = brc2 + brg6
    brg8 = bqx7 + brg7
    brg9 = brc2 + brg4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brh9.
    brh0 = brc0 + brg6
    brh1 = max(brg9, brh0)
    brh2 = bqx7 + brh1
    brh3 = bqw8 + bqx6
    brh4 = hg1 + bqx3
    brh5 = max(bqx5, brh4)
    brh6 = bqx0 + brh5
    brh7 = max(brh3, brh6)
    brh8 = brg7 + brh7
    brh9 = max(brh2, brh8)

    # Sums of side lengths: s1+s2+s5+s6+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bri1, bri2, bri5, bri8, bri9.
    bri0 = ac1 + brh9
    bri1 = max(brg8, bri0)
    bri2 = s5 + bd2
    bri3 = max(gg4, bri2)
    bri4 = bqe3 + bri3
    bri5 = max(bqe7, bri4)
    bri6 = d1 + bri5
    bri7 = bqe7 + bri3
    bri8 = max(bri6, bri7)
    bri9 = max(bd5, bw3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brj7, brj9.
    brj0 = max(ab8, bri9)
    brj1 = a6 + brj0
    brj2 = max(ago4, brj1)
    brj3 = z4 + brj2
    brj4 = max(r4, bcy2)
    brj5 = z4 + brj0
    brj6 = brd7 + brj2
    brj7 = max(brj5, brj6)
    brj8 = brj4 + brj7
    brj9 = max(brj3, brj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brk2, brk3, brk4, brk9.
    brk0 = bri8 + brj9
    brk1 = bhy1 + brk0
    brk2 = bri1 + brk1
    brk3 = bqw0 + brk2
    brk4 = brh9 + brk1
    brk5 = bri5 + brj9
    brk6 = bri8 + brj7
    brk7 = max(brk5, brk6)
    brk8 = bhy1 + brk7
    brk9 = max(brk0, brk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brl4, brl7, brl8, brl9.
    brl0 = bri1 + brk9
    brl1 = max(brk4, brl0)
    brl2 = bqt8 + bqv8
    brl3 = brl1 + brl2
    brl4 = max(brk3, brl3)
    brl5 = bd0 + brl4
    brl6 = brk2 + brl2
    brl7 = max(brl5, brl6)
    brl8 = bqt6 + brl7
    brl9 = boy3 + brl8

    # Sums of side lengths: s1+s2+s4+s5+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brm0, brm1, brm2, brm3, brm6, brm8, brm9.
    brm0 = blt0 + brl9
    brm1 = awn8 + brm0
    brm2 = max(b6, bnk9)
    brm3 = max(fo8, brm2)
    brm4 = c5 + qc4
    brm5 = max(dk4, brm4)
    brm6 = vq7 + brm5
    brm7 = aei3 + brm5
    brm8 = max(np9, brm7)
    brm9 = bnl2 + brm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brn0, brn4, brn6, brn7, brn8, brn9.
    brn0 = max(brm6, brm9)
    brn1 = brm3 + brn0
    brn2 = dj9 + brm3
    brn3 = r4 + brm2
    brn4 = max(brn2, brn3)
    brn5 = brm8 + brn4
    brn6 = max(brn1, brn5)
    brn7 = bg6 + bnk1
    brn8 = max(g2, gq1)
    brn9 = s10 + brn8

    # Sums of side lengths: s1+s2+s4+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bro1, bro6, bro7, bro8, bro9.
    bro0 = ii4 + brn9
    bro1 = brn7 + bro0
    bro2 = s9 + aqh6
    bro3 = max(ii4, brn8)
    bro4 = brn7 + bro3
    bro5 = bg6 + blb6
    bro6 = max(bnk1, bro5)
    bro7 = bro0 + bro6
    bro8 = max(bro4, bro7)
    bro9 = bro2 + bro8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brp0, brp2, brp4, brp6, brp9.
    brp0 = max(bro1, bro9)
    brp1 = brn6 + brp0
    brp2 = brn0 + brn4
    brp3 = bro8 + brp2
    brp4 = max(brp1, brp3)
    brp5 = max(gv6, aqr4)
    brp6 = max(kd3, brp5)
    brp7 = brp5 + brp6
    brp8 = s9 + brp7
    brp9 = max(tw8, brp8)

    # Sums of side lengths: s1+s2+s5+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brq0, brq5, brq7, brq8, brq9.
    brq0 = aqi1 + brp9
    brq1 = brp4 + brq0
    brq2 = aqh9 + brp9
    brq3 = aqi1 + brp6
    brq4 = max(brq2, brq3)
    brq5 = brp0 + brp2
    brq6 = brq4 + brq5
    brq7 = max(brq1, brq6)
    brq8 = j8 + cr2
    brq9 = max(g3, ark9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brr0, brr3, brr5, brr6, brr7, brr9.
    brr0 = max(brq8, brq9)
    brr1 = max(bw7, gx8)
    brr2 = max(bh7, eu7)
    brr3 = max(fi9, brr2)
    brr4 = brr1 + brr3
    brr5 = max(tw8, brr4)
    brr6 = brp2 + brr5
    brr7 = max(g2, ol4)
    brr8 = gc9 + brr7
    brr9 = brn7 + brr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brt2, brt4, brt5, brt6, brt7, brt8, brt9.
    brt0 = max(bf1, brr7)
    brt1 = brn7 + brt0
    brt2 = max(bro7, brt1)
    brt3 = ko8 + brt2
    brt4 = max(brr9, brt3)
    brt5 = brr6 + brt4
    brt6 = brr0 + brt5
    brt7 = brr6 + brt2
    brt8 = brn6 + brr5
    brt9 = brp2 + brr3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bru4, bru6, bru7, bru9.
    bru0 = max(brt8, brt9)
    bru1 = brt4 + bru0
    bru2 = max(brt7, bru1)
    bru3 = brr0 + bru2
    bru4 = max(brt5, bru3)
    bru5 = d1 + bru4
    bru6 = max(brt6, bru5)
    bru7 = brq7 + bru6
    bru8 = max(o6, gq1)
    bru9 = brq7 + bru8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brv1, brv3, brv6, brv8, brv9.
    brv0 = brq0 + brq5
    brv1 = max(bru9, brv0)
    brv2 = bru4 + brv1
    brv3 = max(bru7, brv2)
    brv4 = g4 + brf4
    brv5 = g4 + brg0
    brv6 = max(brf4, brv5)
    brv7 = aqe9 + brv6
    brv8 = max(brv4, brv7)
    brv9 = avr1 + brv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brw1, brw3, brw6, brw9.
    brw0 = iv3 + avr1
    brw1 = max(j1, brw0)
    brw2 = brv6 + brw1
    brw3 = max(brv9, brw2)
    brw4 = avn5 + bdb7
    brw5 = max(j1, brw4)
    brw6 = bqz6 + brw5
    brw7 = bdb7 + bqz6
    brw8 = bqz4 + brw5
    brw9 = max(brw7, brw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brx1, brx5, brx8, brx9.
    brx0 = bd3 + brw9
    brx1 = max(brw6, brx0)
    brx2 = m1 + bdb7
    brx3 = an5 + bdb7
    brx4 = max(dk3, brx3)
    brx5 = max(brx2, brx4)
    brx6 = gv6 + brx5
    brx7 = bx5 + brx4
    brx8 = max(brx6, brx7)
    brx9 = aty7 + brx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bry6, bry8, bry9.
    bry0 = brx1 + brx9
    bry1 = brw9 + brx9
    bry2 = aty7 + brx5
    bry3 = am7 + brx8
    bry4 = max(bry2, bry3)
    bry5 = brx1 + bry4
    bry6 = max(bry1, bry5)
    bry7 = eq5 + bry6
    bry8 = max(bry0, bry7)
    bry9 = brw3 + bry8

    # Sums of side lengths: s1+s2+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: brz0, brz2, brz3, brz4, brz6, brz9.
    brz0 = brv8 + brw1
    brz1 = bry6 + brz0
    brz2 = max(bry9, brz1)
    brz3 = cr2 + bqm3
    brz4 = a5 + y5
    brz5 = brz3 + brz4
    brz6 = max(j1, brz5)
    brz7 = bdb7 + brz6
    brz8 = bho6 + brz3
    brz9 = max(brz7, brz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bta1, bta2, bta3, bta4, bta5, bta6, bta7, bta8, bta9.
    bta0 = lc5 + brz9
    bta1 = bho6 + brz6
    bta2 = max(bta0, bta1)
    bta3 = bnl5 + brt4
    bta4 = bta2 + bta3
    bta5 = max(bde6, bhq5)
    bta6 = j1 + bta5
    bta7 = max(r4, avn5)
    bta8 = d6 + aqh9
    bta9 = max(ara1, bta8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btb3, btb4, btb6, btb7, btb8, btb9.
    btb0 = bta5 + bta9
    btb1 = max(bhq6, btb0)
    btb2 = bta7 + btb1
    btb3 = max(bta6, btb2)
    btb4 = max(r4, aqh6)
    btb5 = max(bl2, gq1)
    btb6 = brz6 + btb5
    btb7 = j1 + btb6
    btb8 = btb4 + btb7
    btb9 = brz3 + btb5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btc8, btc9.
    btc0 = max(brz6, btb9)
    btc1 = j1 + btc0
    btc2 = max(abn8, bck5)
    btc3 = max(lk9, arr8)
    btc4 = max(btc2, btc3)
    btc5 = btb6 + btc4
    btc6 = max(btc1, btc5)
    btc7 = btb4 + btc6
    btc8 = max(btb7, btc7)
    btc9 = h7 + btc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btd8, btd9.
    btd0 = max(btb8, btc9)
    btd1 = btb3 + btd0
    btd2 = bta6 + bta7
    btd3 = eq5 + btb3
    btd4 = max(btd2, btd3)
    btd5 = btc8 + btd4
    btd6 = max(btd1, btd5)
    btd7 = bc0 + btd6
    btd8 = btd0 + btd4
    btd9 = max(btd7, btd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bte3, bte4, bte5, bte8, bte9.
    bte0 = dj9 + btd9
    bte1 = bc0 + btd8
    bte2 = max(bte0, bte1)
    bte3 = bh0 + bte2
    bte4 = bta4 + bte3
    bte5 = brz2 + bte4
    bte6 = bh0 + btd9
    bte7 = max(bte2, bte6)
    bte8 = bta4 + bte7
    bte9 = brz9 + bta3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btf8, btf9.
    btf0 = bnl5 + brt2
    btf1 = max(brt4, btf0)
    btf2 = bta2 + btf1
    btf3 = max(bte9, btf2)
    btf4 = bte3 + btf3
    btf5 = max(bte8, btf4)
    btf6 = fl1 + brz2
    btf7 = bry8 + brz0
    btf8 = max(btf6, btf7)
    btf9 = btf5 + btf8

    # Sums of side lengths: s1+s2+s3+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btg3, btg5, btg7, btg8, btg9.
    btg0 = max(bte5, btf9)
    btg1 = ac1 + btg0
    btg2 = bte4 + btf8
    btg3 = max(btg1, btg2)
    btg4 = brv3 + btg3
    btg5 = bru6 + brv1
    btg6 = btg0 + btg5
    btg7 = max(btg4, btg6)
    btg8 = max(bj5, bx7)
    btg9 = a9 + cv0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bth6, bth9.
    bth0 = max(bj5, bfa0)
    bth1 = max(cz6, wh8)
    bth2 = kp8 + bth1
    bth3 = max(hg4, uz1)
    bth4 = bth1 + bth3
    bth5 = m5 + bth4
    bth6 = max(j1, bth5)
    bth7 = bx7 + bth6
    bth8 = max(bth2, bth7)
    bth9 = bth0 + bth8

    # Sums of side lengths: s1+s2+s3+s8+s10, s1+s2+s3+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bti0, bti5, bti7, bti9.
    bti0 = btg9 + bth9
    bti1 = btg8 + bth6
    bti2 = s1 + eq1
    bti3 = bti1 + bti2
    bti4 = max(bth9, bti3)
    bti5 = max(brr0, bti2)
    bti6 = bti4 + bti5
    bti7 = max(bti0, bti6)
    bti8 = a2 + bh6
    bti9 = max(cz6, bti8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btj5, btj8, btj9.
    btj0 = ta6 + brn7
    btj1 = bti9 + btj0
    btj2 = ta6 + bro6
    btj3 = max(brn7, btj2)
    btj4 = bti9 + btj3
    btj5 = max(btj0, btj4)
    btj6 = c9 + btj5
    btj7 = s3 + btj6
    btj8 = max(btj1, btj7)
    btj9 = max(ac1, eq5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btk1, btk3, btk7, btk8, btk9.
    btk0 = s6 + btj9
    btk1 = max(bj3, btk0)
    btk2 = dj9 + btk1
    btk3 = max(atm1, btk2)
    btk4 = max(eq6, avr6)
    btk5 = ta6 + btk4
    btk6 = max(tw8, btk5)
    btk7 = vq7 + btk6
    btk8 = vq7 + btk4
    btk9 = aei3 + btk6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btl4, btl5, btl6, btl9.
    btl0 = max(btk8, btk9)
    btl1 = bnl2 + btl0
    btl2 = max(btk7, btl1)
    btl3 = btk3 + btl2
    btl4 = btj8 + btl3
    btl5 = bti7 + btl4
    btl6 = btj5 + btl3
    btl7 = btk3 + btl0
    btl8 = btk1 + btl2
    btl9 = max(btl7, btl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btm4, btm7, btm8, btm9.
    btm0 = btj8 + btl9
    btm1 = max(btl6, btm0)
    btm2 = bti0 + bti5
    btm3 = btm1 + btm2
    btm4 = max(btl5, btm3)
    btm5 = btg8 + btm4
    btm6 = btl4 + btm2
    btm7 = max(btm5, btm6)
    btm8 = btg7 + btm7
    btm9 = btg3 + btg5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btn1, btn4, btn5, btn6, btn7, btn8, btn9.
    btn0 = btm4 + btm9
    btn1 = max(btm8, btn0)
    btn2 = ol4 + btn1
    btn3 = btm7 + btm9
    btn4 = max(btn2, btn3)
    btn5 = max(a6, eq5)
    btn6 = max(bd3, bp0)
    btn7 = max(bw7, btn6)
    btn8 = max(am6, bd3)
    btn9 = btj9 + btn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bto4, bto6, bto8, bto9.
    bto0 = fc7 + btn9
    bto1 = max(bc4, btn8)
    bto2 = bo2 + bto1
    bto3 = gf7 + btn9
    bto4 = max(bto2, bto3)
    bto5 = bp0 + bto4
    bto6 = max(bto0, bto5)
    bto7 = aqf8 + brz4
    bto8 = max(aqg9, bto7)
    bto9 = j1 + bto8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btp0, btp6, btp7, btp9.
    btp0 = bto6 + bto9
    btp1 = btn7 + btp0
    btp2 = bto4 + bto9
    btp3 = bta8 + bto8
    btp4 = max(bed7, btp3)
    btp5 = bto6 + btp4
    btp6 = max(btp2, btp5)
    btp7 = bw7 + btn6
    btp8 = btp6 + btp7
    btp9 = max(btp1, btp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btq2, btq5, btq9.
    btq0 = btn5 + btp9
    btq1 = btp0 + btp7
    btq2 = max(btq0, btq1)
    btq3 = max(fu5, gf7)
    btq4 = max(pu1, btq3)
    btq5 = j1 + btq4
    btq6 = gf0 + btq3
    btq7 = max(bdb6, bly8)
    btq8 = btq4 + btq7
    btq9 = max(btq6, btq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btr1, btr4, btr6, btr7, btr8, btr9.
    btr0 = dj9 + btq9
    btr1 = max(btq5, btr0)
    btr2 = bd3 + btr1
    btr3 = bd3 + btq9
    btr4 = max(btr1, btr3)
    btr5 = fl1 + btr4
    btr6 = max(btr2, btr5)
    btr7 = max(iu7, lk9)
    btr8 = dr5 + btr7
    btr9 = avr1 + bri2

    # Sums of side lengths: s1+s2+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btt0, btt1, btt7, btt8, btt9.
    btt0 = max(b6, ef9)
    btt1 = i3 + y3
    btt2 = max(btt0, btt1)
    btt3 = btr7 + btt2
    btt4 = max(btr9, btt3)
    btt5 = max(btr8, btt4)
    btt6 = lc5 + btt5
    btt7 = btr6 + btt6
    btt8 = btr6 + btt4
    btt9 = btr4 + btt6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btu0, btu2, btu6, btu8, btu9.
    btu0 = max(btt8, btt9)
    btu1 = bp0 + btu0
    btu2 = max(btt7, btu1)
    btu3 = bta1 + btu2
    btu4 = bta1 + btu0
    btu5 = brz9 + btu2
    btu6 = max(btu4, btu5)
    btu7 = ko8 + btu6
    btu8 = max(btu3, btu7)
    btu9 = bjg6 + btp0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btv3, btv6, btv8, btv9.
    btv0 = bw7 + bjg6
    btv1 = max(bjg8, btv0)
    btv2 = btp6 + btv1
    btv3 = max(btu9, btv2)
    btv4 = eq5 + btv3
    btv5 = btp0 + btv1
    btv6 = max(btv4, btv5)
    btv7 = be4 + aap9
    btv8 = max(be2, btv7)
    btv9 = bcz6 + btv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btw5, btw6, btw9.
    btw0 = be4 + bcz6
    btw1 = bcz4 + btv8
    btw2 = max(btw0, btw1)
    btw3 = aqh6 + btw2
    btw4 = max(btv9, btw3)
    btw5 = btv6 + btw4
    btw6 = bbb6 + btw5
    btw7 = btv6 + btw2
    btw8 = btv3 + btw4
    btw9 = max(btw7, btw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btx2, btx4, btx5, btx7, btx8, btx9.
    btx0 = bbb6 + btw9
    btx1 = bbb3 + btw5
    btx2 = max(btx0, btx1)
    btx3 = aj3 + btx2
    btx4 = max(btw6, btx3)
    btx5 = btu8 + btx4
    btx6 = fo8 + btu0
    btx7 = max(btu2, btx6)
    btx8 = btx5 + btx7
    btx9 = btq2 + btx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bty1, bty2, bty3, bty4, bty6, bty9.
    bty0 = ge0 + bnk9
    bty1 = max(gg3, bty0)
    bty2 = max(be5, bl2)
    bty3 = max(gg4, bty2)
    bty4 = bty1 + bty3
    bty5 = brz4 + btn7
    bty6 = max(btp7, bty5)
    bty7 = be5 + bty6
    bty8 = brz4 + btp7
    bty9 = max(bty7, bty8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: btz0, btz1, btz2, btz3, btz4, btz5, btz9.
    btz0 = j1 + bty9
    btz1 = bty4 + btz0
    btz2 = btx9 + btz1
    btz3 = max(ac1, he9)
    btz4 = btp9 + btx8
    btz5 = btu0 + btx5
    btz6 = btu8 + btx2
    btz7 = btu6 + btx4
    btz8 = max(btz6, btz7)
    btz9 = btx7 + btz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bua3, bua6, bua7, bua9.
    bua0 = max(btz5, btz9)
    bua1 = btq2 + bua0
    bua2 = max(btz4, bua1)
    bua3 = btz1 + bua2
    bua4 = ge0 + bty3
    bua5 = max(bty1, bua4)
    bua6 = btz0 + bua5
    bua7 = j1 + bty6
    bua8 = max(bh7, go2)
    bua9 = s0 + bua8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bub6, bub8, bub9.
    bub0 = max(cl3, bua9)
    bub1 = bty9 + bub0
    bub2 = max(bua7, bub1)
    bub3 = bty4 + bub2
    bub4 = max(bua6, bub3)
    bub5 = btx9 + bub4
    bub6 = max(bua3, bub5)
    bub7 = btz3 + bub6
    bub8 = max(btz2, bub7)
    bub9 = aqg6 + arc7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buc0, buc7, buc9.
    buc0 = j1 + bub9
    buc1 = aqf5 + arc7
    buc2 = aqg6 + ard1
    buc3 = max(buc1, buc2)
    buc4 = j1 + buc3
    buc5 = ara2 + bub9
    buc6 = max(buc4, buc5)
    buc7 = max(a6, gv6)
    buc8 = buc6 + buc7
    buc9 = max(buc0, buc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bud3, bud7, bud8, bud9.
    bud0 = eq5 + buc9
    bud1 = buc0 + buc7
    bud2 = max(bud0, bud1)
    bud3 = bdy9 + bud2
    bud4 = aqj7 + bud3
    bud5 = aqj9 + buc9
    bud6 = bdy9 + bud5
    bud7 = max(bud4, bud6)
    bud8 = aqe1 + bjn4
    bud9 = aqd5 + bjn9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bue5, bue6, bue8, bue9.
    bue0 = max(bud8, bud9)
    bue1 = bc0 + bue0
    bue2 = aqd5 + bjn5
    bue3 = max(bue1, bue2)
    bue4 = max(h8, aqy8)
    bue5 = bue3 + bue4
    bue6 = bud7 + bue5
    bue7 = bue0 + bue4
    bue8 = max(bue3, bue7)
    bue9 = aqj9 + bud3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buf1, buf7, buf8, buf9.
    buf0 = bue8 + bue9
    buf1 = max(bue6, buf0)
    buf2 = max(arl3, auw9)
    buf3 = aqq1 + buf2
    buf4 = max(avg8, buf3)
    buf5 = max(m1, da2)
    buf6 = avf3 + buf5
    buf7 = max(am5, buf6)
    buf8 = buf4 + buf7
    buf9 = avg7 + buf5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bug3, bug7, bug9.
    bug0 = max(buf8, buf9)
    bug1 = ai5 + bug0
    bug2 = avg7 + buf7
    bug3 = max(bug1, bug2)
    bug4 = buf1 + bug3
    bug5 = bue5 + bue9
    bug6 = c1 + buf1
    bug7 = max(bug5, bug6)
    bug8 = bug0 + bug7
    bug9 = max(bug4, bug8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buh2, buh6, buh8, buh9.
    buh0 = max(am8, pu1)
    buh1 = max(gd7, gn3)
    buh2 = bc0 + buh1
    buh3 = buh0 + buh2
    buh4 = max(d3, buh1)
    buh5 = bnk3 + buh0
    buh6 = max(tw8, buh5)
    buh7 = buh4 + buh6
    buh8 = max(buh3, buh7)
    buh9 = max(qj6, bbu1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bui5, bui7, bui8, bui9.
    bui0 = fi9 + buh9
    bui1 = max(dk3, bui0)
    bui2 = bnk2 + bui1
    bui3 = bnk2 + buh9
    bui4 = bnk6 + bui1
    bui5 = max(bui3, bui4)
    bui6 = lc5 + bui5
    bui7 = max(bui2, bui6)
    bui8 = buh8 + bui7
    bui9 = buh2 + buh6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buj1, buj4, buj6, buj8, buj9.
    buj0 = bui5 + bui9
    buj1 = max(bui8, buj0)
    buj2 = max(g4, ajt7)
    buj3 = arh1 + buj2
    buj4 = max(atm1, buj3)
    buj5 = c9 + afj9
    buj6 = max(gu9, buj5)
    buj7 = d4 + buj6
    buj8 = buj4 + buj7
    buj9 = buj2 + buj7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buk3, buk5, buk6, buk8, buk9.
    buk0 = d3 + afj9
    buk1 = max(buj6, buk0)
    buk2 = buj4 + buk1
    buk3 = max(buj9, buk2)
    buk4 = bnl2 + buk3
    buk5 = max(buj8, buk4)
    buk6 = btr1 + bty2
    buk7 = btq9 + bty2
    buk8 = max(btr1, buk7)
    buk9 = bd4 + buk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bul3, bul4, bul9.
    bul0 = max(buk6, buk9)
    bul1 = max(avn5, brq9)
    bul2 = bul0 + bul1
    bul3 = buk5 + bul2
    bul4 = buj1 + bul3
    bul5 = buk3 + bul2
    bul6 = buk8 + bul1
    bul7 = max(bul0, bul6)
    bul8 = buk5 + bul7
    bul9 = max(bul5, bul8)

    # Sums of side lengths: s1+s2+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bum2, bum5, bum6, bum8, bum9.
    bum0 = bui7 + bui9
    bum1 = bul9 + bum0
    bum2 = max(bul4, bum1)
    bum3 = gd7 + bum2
    bum4 = bul3 + bum0
    bum5 = max(bum3, bum4)
    bum6 = b4 + i3
    bum7 = max(fu9, ia0)
    bum8 = max(avq7, bum7)
    bum9 = btt1 + bum8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bun2, bun9.
    bun0 = max(j1, bum9)
    bun1 = bpc3 + bun0
    bun2 = j1 + bun1
    bun3 = bpc7 + bun0
    bun4 = bpc3 + bum8
    bun5 = max(bun3, bun4)
    bun6 = j1 + bun5
    bun7 = max(fo1, gd1)
    bun8 = bun1 + bun7
    bun9 = max(bun6, bun8)

    # Sums of side lengths: s1+s2+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buo6, buo7, buo8, buo9.
    buo0 = b3 + cv0
    buo1 = max(ark9, buo0)
    buo2 = bun9 + buo1
    buo3 = max(bun2, buo2)
    buo4 = bum6 + buo3
    buo5 = bun2 + buo1
    buo6 = max(buo4, buo5)
    buo7 = bum5 + buo6
    buo8 = bug9 + buo7
    buo9 = bum5 + buo3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bup7, bup8, bup9.
    bup0 = bum2 + buo6
    bup1 = max(buo9, bup0)
    bup2 = bug3 + bug7
    bup3 = am6 + bug9
    bup4 = max(bup2, bup3)
    bup5 = bup1 + bup4
    bup6 = max(buo8, bup5)
    bup7 = bub8 + bup6
    bup8 = l1 + bup6
    bup9 = buo7 + bup4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buq6, buq9.
    buq0 = max(bup8, bup9)
    buq1 = bub6 + buq0
    buq2 = max(bup7, buq1)
    buq3 = bd5 + buq2
    buq4 = bub8 + buq0
    buq5 = max(buq3, buq4)
    buq6 = btn4 + buq5
    buq7 = btn1 + buq5
    buq8 = btn4 + buq2
    buq9 = max(buq7, buq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bur1, bur2, bur3, bur5, bur6, bur7, bur8, bur9.
    bur0 = pu1 + buq9
    bur1 = max(buq6, bur0)
    bur2 = max(j3, anw8)
    bur3 = max(aj4, hv5)
    bur4 = bur2 + bur3
    bur5 = max(dk2, bur4)
    bur6 = axh2 + bur5
    bur7 = h7 + bur6
    bur8 = max(m2, anw8)
    bur9 = max(axg4, bur8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: but5, but6, but7, but9.
    but0 = axh2 + bur3
    but1 = max(bur5, but0)
    but2 = h7 + but1
    but3 = max(bur6, but2)
    but4 = bur9 + but3
    but5 = max(bur7, but4)
    but6 = aa7 + bee8
    but7 = max(aa7, bee8)
    but8 = max(j3, abt5)
    but9 = but7 + but8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buu0, buu4, buu6, buu7, buu8, buu9.
    buu0 = max(but6, but9)
    buu1 = but5 + buu0
    buu2 = bur7 + bur9
    buu3 = cq0 + but5
    buu4 = max(buu2, buu3)
    buu5 = but7 + buu4
    buu6 = max(buu1, buu5)
    buu7 = max(o1, du9)
    buu8 = max(dr5, za7)
    buu9 = buu7 + buu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buv0, buv1, buv2, buv8, buv9.
    buv0 = axi7 + buu9
    buv1 = max(j3, fa5)
    buv2 = max(cv2, buv1)
    buv3 = axi2 + buu9
    buv4 = max(buu7, buu8)
    buv5 = axi7 + buv4
    buv6 = max(buv3, buv5)
    buv7 = buv2 + buv6
    buv8 = max(buv0, buv7)
    buv9 = max(dq3, abt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buw0, buw1, buw2, buw3, buw5, buw6, buw9.
    buw0 = max(o1, abt8)
    buw1 = max(buv9, buw0)
    buw2 = ac5 + buw1
    buw3 = max(ac5, buw1)
    buw4 = ew7 + buw3
    buw5 = max(buw2, buw4)
    buw6 = buv8 + buw5
    buw7 = buv0 + buv2
    buw8 = ac9 + buv8
    buw9 = max(buw7, buw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bux1, bux2, bux5, bux7, bux9.
    bux0 = buw3 + buw9
    bux1 = max(buw6, bux0)
    bux2 = max(cf8, hj9)
    bux3 = bux1 + bux2
    bux4 = buw5 + buw9
    bux5 = max(bux3, bux4)
    bux6 = max(fc9, beb2)
    bux7 = mg0 + bux6
    bux8 = mf7 + bux6
    bux9 = max(mg0, bux8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buy1, buy2, buy4, buy5, buy6, buy7, buy8, buy9.
    buy0 = abh7 + bux9
    buy1 = max(bux7, buy0)
    buy2 = max(mp3, bei9)
    buy3 = my7 + buy2
    buy4 = max(ad3, buy3)
    buy5 = max(h8, fc5)
    buy6 = max(an3, buy5)
    buy7 = buy4 + buy6
    buy8 = buy1 + buy7
    buy9 = buy2 + buy6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: buz3, buz5, buz6, buz7, buz8, buz9.
    buz0 = max(buy4, buy9)
    buz1 = abh7 + bux7
    buz2 = h8 + buy1
    buz3 = max(buz1, buz2)
    buz4 = buz0 + buz3
    buz5 = max(buy8, buz4)
    buz6 = max(ob4, og6)
    buz7 = max(ayo6, buz6)
    buz8 = j1 + buz7
    buz9 = buv9 + buz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bva1, bva4, bva8, bva9.
    bva0 = ayo6 + buz6
    bva1 = max(ad2, bbo5)
    bva2 = max(bu2, bva1)
    bva3 = buz7 + bva2
    bva4 = max(bva0, bva3)
    bva5 = buv9 + bva4
    bva6 = max(buz8, bva5)
    bva7 = xz3 + bva6
    bva8 = max(buz9, bva7)
    bva9 = j1 + bva8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvb0, bvb3, bvb5, bvb6, bvb7, bvb9.
    bvb0 = max(nk7, qj3)
    bvb1 = ml3 + bva8
    bvb2 = xz3 + buz9
    bvb3 = max(bvb1, bvb2)
    bvb4 = bvb0 + bvb3
    bvb5 = max(bva9, bvb4)
    bvb6 = dr1 + bfm6
    bvb7 = max(dr1, bfm6)
    bvb8 = bg5 + bvb7
    bvb9 = max(bvb6, bvb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvc0, bvc1, bvc2, bvc4, bvc5, bvc6, bvc7, bvc8, bvc9.
    bvc0 = j1 + bvb9
    bvc1 = max(bo0, ayo2)
    bvc2 = max(hv1, bvc1)
    bvc3 = bbw6 + bvc2
    bvc4 = max(bd1, bvc3)
    bvc5 = max(az4, dq5)
    bvc6 = j1 + bvc5
    bvc7 = xz3 + bvc6
    bvc8 = bjb2 + bvc7
    bvc9 = bvc4 + bvc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvd0, bvd6, bvd9.
    bvd0 = bvc0 + bvc9
    bvd1 = bft6 + bvc5
    bvd2 = max(j1, bvd1)
    bvd3 = xz3 + bvd2
    bvd4 = max(bvc6, bvd3)
    bvd5 = bjb2 + bvd4
    bvd6 = max(bvc7, bvd5)
    bvd7 = bvc4 + bvd6
    bvd8 = bvc2 + bvc8
    bvd9 = max(bvd7, bvd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bve2, bve6, bve8, bve9.
    bve0 = bvc0 + bvd9
    bve1 = j1 + bvb7
    bve2 = max(mi5, mp4)
    bve3 = bvb9 + bve2
    bve4 = max(bve1, bve3)
    bve5 = bvc9 + bve4
    bve6 = max(bve0, bve5)
    bve7 = mf5 + bve6
    bve8 = max(bvd0, bve7)
    bve9 = max(eq1, afu5)

    # Sums of side lengths: s0+s1+s3+s4+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvf1, bvf2, bvf3, bvf4, bvf6, bvf7, bvf8, bvf9.
    bvf0 = fc9 + bva4
    bvf1 = max(buz8, bvf0)
    bvf2 = s0 + bhb4
    bvf3 = max(rr8, bvf2)
    bvf4 = max(dv0, fc9)
    bvf5 = bvf3 + bvf4
    bvf6 = max(j1, bvf5)
    bvf7 = mw7 + bvf6
    bvf8 = bvf1 + bvf7
    bvf9 = bve9 + bvf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvg7, bvg9.
    bvg0 = mw2 + bvf6
    bvg1 = mw7 + bvf3
    bvg2 = max(bvg0, bvg1)
    bvg3 = bvf1 + bvg2
    bvg4 = bva4 + bvf7
    bvg5 = max(bvg3, bvg4)
    bvg6 = bve9 + bvg5
    bvg7 = max(bvf8, bvg6)
    bvg8 = dk4 + bvg7
    bvg9 = max(bvf9, bvg8)

    # Sums of side lengths: s0+s2+s3+s5+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvh0, bvh5, bvh7, bvh8, bvh9.
    bvh0 = bve8 + bvg9
    bvh1 = bvb5 + bvh0
    bvh2 = bve6 + bvg9
    bvh3 = bve8 + bvg7
    bvh4 = max(bvh2, bvh3)
    bvh5 = j1 + bvb3
    bvh6 = bvh4 + bvh5
    bvh7 = max(bvh1, bvh6)
    bvh8 = ru1 + btt0
    bvh9 = bm5 + iq6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvi0, bvi2, bvi4, bvi7, bvi8, bvi9.
    bvi0 = max(et5, abq0)
    bvi1 = btt0 + bvi0
    bvi2 = max(bvh9, bvi1)
    bvi3 = aa7 + btt0
    bvi4 = max(bvi2, bvi3)
    bvi5 = rt7 + bvi4
    bvi6 = max(bvh8, bvi5)
    bvi7 = j1 + bvi6
    bvi8 = max(pk3, alh7)
    bvi9 = ru1 + bvi4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvj2, bvj4, bvj7, bvj9.
    bvj0 = bvi8 + bvi9
    bvj1 = max(bvi7, bvj0)
    bvj2 = max(dv0, xz3)
    bvj3 = max(dv0, bhb3)
    bvj4 = bvj2 + bvj3
    bvj5 = bvj1 + bvj4
    bvj6 = max(bvj2, bvj3)
    bvj7 = j1 + bvi9
    bvj8 = bvj6 + bvj7
    bvj9 = max(bvj5, bvj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvk2, bvk3, bvk6, bvk8, bvk9.
    bvk0 = ef9 + bvj9
    bvk1 = bvj4 + bvj7
    bvk2 = max(bvk0, bvk1)
    bvk3 = alh7 + bdi0
    bvk4 = max(jh3, pe3)
    bvk5 = bdh9 + bvk4
    bvk6 = max(j1, bvk5)
    bvk7 = afu5 + bvk6
    bvk8 = max(bvk3, bvk7)
    bvk9 = bvk2 + bvk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvl4, bvl6, bvl8, bvl9.
    bvl0 = bvj9 + bvk8
    bvl1 = bvk2 + bvk6
    bvl2 = max(bvl0, bvl1)
    bvl3 = abq0 + bvl2
    bvl4 = max(bvk9, bvl3)
    bvl5 = bvh7 + bvl4
    bvl6 = bvh0 + bvh5
    bvl7 = bvl2 + bvl6
    bvl8 = max(bvl5, bvl7)
    bvl9 = ac9 + bvl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvm1, bvm2, bvm4, bvm7, bvm9.
    bvm0 = bvl4 + bvl6
    bvm1 = max(bvl9, bvm0)
    bvm2 = max(abw2, bgz5)
    bvm3 = fc5 + bvm2
    bvm4 = max(gq2, bvm3)
    bvm5 = bio9 + bvm4
    bvm6 = afu5 + bio9
    bvm7 = max(j1, bvm6)
    bvm8 = bvm2 + bvm7
    bvm9 = max(bvm5, bvm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvn0, bvn2, bvn3, bvn4, bvn5, bvn8, bvn9.
    bvn0 = max(ny6, vx0)
    bvn1 = agh3 + bvn0
    bvn2 = max(rf3, bvn1)
    bvn3 = max(dq3, jf8)
    bvn4 = kp8 + bvn3
    bvn5 = max(ad2, if7)
    bvn6 = max(ox9, bvn5)
    bvn7 = bvn3 + bvn6
    bvn8 = max(j1, bvn7)
    bvn9 = pr9 + bvn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvo1, bvo2, bvo3, bvo6, bvo8, bvo9.
    bvo0 = max(bvn4, bvn9)
    bvo1 = e7 + bvo0
    bvo2 = bvn2 + bvo1
    bvo3 = bvm9 + bvo2
    bvo4 = bvn0 + bvo1
    bvo5 = i2 + bvn8
    bvo6 = max(bvo0, bvo5)
    bvo7 = bvn2 + bvo6
    bvo8 = max(bvo4, bvo7)
    bvo9 = bvm4 + bvm7

    # Sums of side lengths: s1+s2+s3+s4+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvp1, bvp2, bvp3, bvp4, bvp5, bvp6, bvp8, bvp9.
    bvp0 = bvo8 + bvo9
    bvp1 = max(bvo3, bvp0)
    bvp2 = bh6 + ec3
    bvp3 = max(hh1, oi1)
    bvp4 = max(bvp2, bvp3)
    bvp5 = max(bbo5, bvp4)
    bvp6 = j1 + bvp5
    bvp7 = max(dv0, jf8)
    bvp8 = xz3 + bvp7
    bvp9 = bvp6 + bvp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvq6, bvq8, bvq9.
    bvq0 = bvj2 + bvp6
    bvq1 = bbo5 + bvp4
    bvq2 = max(pv3, bbn6)
    bvq3 = bvp5 + bvq2
    bvq4 = max(bvq1, bvq3)
    bvq5 = bvp8 + bvq4
    bvq6 = max(bvq0, bvq5)
    bvq7 = abq0 + bvq6
    bvq8 = max(bvp9, bvq7)
    bvq9 = bvp1 + bvq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvr0, bvr2, bvr3, bvr4, bvr5, bvr6, bvr7, bvr8, bvr9.
    bvr0 = bvo2 + bvo9
    bvr1 = bvq6 + bvr0
    bvr2 = max(bvq9, bvr1)
    bvr3 = max(qo6, acg0)
    bvr4 = mw2 + abn4
    bvr5 = max(dq6, bvr4)
    bvr6 = j1 + bvr5
    bvr7 = bvr3 + bvr6
    bvr8 = max(fc1, bbw6)
    bvr9 = max(dk4, bvr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvt0, bvt1, bvt3, bvt4, bvt5, bvt7, bvt8, bvt9.
    bvt0 = bvr7 + bvr9
    bvt1 = max(cv2, bln6)
    bvt2 = bvt0 + bvt1
    bvt3 = max(abw2, bbw6)
    bvt4 = bgz2 + bvt3
    bvt5 = bvt2 + bvt4
    bvt6 = max(bgz2, bvt3)
    bvt7 = bvt2 + bvt6
    bvt8 = j1 + mw2
    bvt9 = max(fj4, bbo5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvu0, bvu1, bvu9.
    bvu0 = max(ob4, bvt9)
    bvu1 = max(wo7, bvu0)
    bvu2 = max(zl4, bvu1)
    bvu3 = bvr5 + bvu2
    bvu4 = max(bvt8, bvu3)
    bvu5 = bvr3 + bvu4
    bvu6 = max(bvr6, bvu5)
    bvu7 = bvr9 + bvu6
    bvu8 = max(bvr7, bvu7)
    bvu9 = bvt1 + bvu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvv3, bvv5, bvv7, bvv9.
    bvv0 = max(bvt0, bvu9)
    bvv1 = bvt4 + bvv0
    bvv2 = max(bvt7, bvv1)
    bvv3 = max(ef9, fc9)
    bvv4 = bvv2 + bvv3
    bvv5 = max(bvt5, bvv4)
    bvv6 = bvr2 + bvv5
    bvv7 = bvq8 + bvr0
    bvv8 = bvv2 + bvv7
    bvv9 = max(bvv6, bvv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvw3, bvw4, bvw8, bvw9.
    bvw0 = pr9 + bvv9
    bvw1 = bvv5 + bvv7
    bvw2 = max(bvw0, bvw1)
    bvw3 = bvm1 + bvw2
    bvw4 = buz5 + bvw3
    bvw5 = bvl8 + bvw2
    bvw6 = bvm1 + bvv9
    bvw7 = max(bvw5, bvw6)
    bvw8 = buy7 + buz3
    bvw9 = bvw7 + bvw8

    # Sums of side lengths: s0+s1+s3+s4+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvx0, bvx3, bvx5, bvx8, bvx9.
    bvx0 = max(bvw4, bvw9)
    bvx1 = gq9 + bvx0
    bvx2 = bvw3 + bvw8
    bvx3 = max(bvx1, bvx2)
    bvx4 = m2 + ayo8
    bvx5 = max(ayp0, bvx4)
    bvx6 = l1 + bvx5
    bvx7 = m2 + ayp0
    bvx8 = max(bvx6, bvx7)
    bvx9 = s0 + rw9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvy2, bvy7, bvy8, bvy9.
    bvy0 = max(mp3, bvx9)
    bvy1 = blw3 + bvy0
    bvy2 = max(o1, iv8)
    bvy3 = bvy0 + bvy2
    bvy4 = max(ad3, bvy3)
    bvy5 = blw9 + bvy4
    bvy6 = max(bvy1, bvy5)
    bvy7 = bvx8 + bvy6
    bvy8 = blw3 + bvy4
    bvy9 = ek4 + bvy6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bvz0, bvz2, bvz4, bvz5, bvz9.
    bvz0 = max(bvy8, bvy9)
    bvz1 = bvx5 + bvz0
    bvz2 = max(bvy7, bvz1)
    bvz3 = max(dr1, vc8)
    bvz4 = vd0 + bvz3
    bvz5 = max(azm4, bbu2)
    bvz6 = qk5 + bvz5
    bvz7 = max(vd6, bvz6)
    bvz8 = bvz3 + bvz7
    bvz9 = max(vd0, bvz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwa4, bwa8, bwa9.
    bwa0 = mw1 + bvz9
    bwa1 = max(bvz4, bwa0)
    bwa2 = aci7 + bvz9
    bwa3 = max(bwa1, bwa2)
    bwa4 = max(j4, ri5)
    bwa5 = bwa3 + bwa4
    bwa6 = fj2 + bwa3
    bwa7 = aci7 + bwa1
    bwa8 = max(bwa6, bwa7)
    bwa9 = max(bwa5, bwa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwb1, bwb6, bwb9.
    bwb0 = max(ue1, bvh9)
    bwb1 = max(er9, mh9)
    bwb2 = ud6 + bwb1
    bwb3 = max(bwb0, bwb2)
    bwb4 = aox9 + bwb3
    bwb5 = bwb0 + bwb1
    bwb6 = max(bwb4, bwb5)
    bwb7 = ew7 + bwb6
    bwb8 = aox9 + bwb5
    bwb9 = max(bwb7, bwb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwc0, bwc2, bwc5, bwc6, bwc9.
    bwc0 = max(ad2, eo5)
    bwc1 = fz6 + bwc0
    bwc2 = max(j1, bwc1)
    bwc3 = max(ak5, vu4)
    bwc4 = bwc2 + bwc3
    bwc5 = bwb9 + bwc4
    bwc6 = bwb6 + bwc4
    bwc7 = bwc0 + bwc3
    bwc8 = max(bwc2, bwc7)
    bwc9 = bwb9 + bwc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwd0, bwd2, bwd4, bwd8, bwd9.
    bwd0 = max(bwc6, bwc9)
    bwd1 = p4 + bwd0
    bwd2 = max(bwc5, bwd1)
    bwd3 = max(cf6, ec5)
    bwd4 = aph5 + bwd3
    bwd5 = aph2 + bwd3
    bwd6 = max(aph5, bwd5)
    bwd7 = bwb1 + bwd6
    bwd8 = max(bwd4, bwd7)
    bwd9 = ri5 + bwd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwe2, bwe7, bwe9.
    bwe0 = bwb1 + bwd4
    bwe1 = max(bwd9, bwe0)
    bwe2 = bwd2 + bwe1
    bwe3 = bwa9 + bwe2
    bwe4 = bwd2 + bwd8
    bwe5 = bwd0 + bwe1
    bwe6 = max(bwe4, bwe5)
    bwe7 = bwa4 + bwa8
    bwe8 = bwe6 + bwe7
    bwe9 = max(bwe3, bwe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwf4, bwf5, bwf8, bwf9.
    bwf0 = l3 + bwe9
    bwf1 = bwe2 + bwe7
    bwf2 = max(bwf0, bwf1)
    bwf3 = max(iv8, aei4)
    bwf4 = bwf2 + bwf3
    bwf5 = bvz2 + bwf4
    bwf6 = bwe9 + bwf3
    bwf7 = max(bwf2, bwf6)
    bwf8 = bvx8 + bvz0
    bwf9 = bwf7 + bwf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwg0, bwg1, bwg2, bwg4, bwg6, bwg8, bwg9.
    bwg0 = max(bwf5, bwf9)
    bwg1 = max(ac5, awj6)
    bwg2 = max(fp9, qu6)
    bwg3 = nd1 + bwg2
    bwg4 = max(j1, bwg3)
    bwg5 = max(aa7, bf8)
    bwg6 = max(w3, bwg5)
    bwg7 = fc5 + bwg6
    bwg8 = w3 + bwg5
    bwg9 = max(bwg7, bwg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwh1, bwh9.
    bwh0 = bwg4 + bwg9
    bwh1 = bwg1 + bwh0
    bwh2 = aer2 + bwh1
    bwh3 = bwg2 + bwg9
    bwh4 = bwg4 + bwg6
    bwh5 = max(bwh3, bwh4)
    bwh6 = bwg1 + bwh5
    bwh7 = max(bwh0, bwh6)
    bwh8 = aer4 + bwh7
    bwh9 = max(bwh2, bwh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwi0, bwi1, bwi3, bwi7, bwi9.
    bwi0 = dd4 + wo7
    bwi1 = bf7 + ia9
    bwi2 = max(pk2, bwi1)
    bwi3 = max(dd4, wo7)
    bwi4 = bwi2 + bwi3
    bwi5 = max(bwi0, bwi4)
    bwi6 = og9 + bwi5
    bwi7 = j1 + bwi3
    bwi8 = oh3 + bwi7
    bwi9 = max(bwi6, bwi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwj2, bwj4, bwj6, bwj8, bwj9.
    bwj0 = ef9 + bwi9
    bwj1 = og9 + bwi7
    bwj2 = max(bwj0, bwj1)
    bwj3 = qc4 + ajx9
    bwj4 = max(ajx7, bwj3)
    bwj5 = e7 + bwj4
    bwj6 = abn4 + ajo8
    bwj7 = hy0 + bwj6
    bwj8 = max(bwj5, bwj7)
    bwj9 = bwj2 + bwj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwk4, bwk6, bwk9.
    bwk0 = bwh9 + bwj9
    bwk1 = bwi9 + bwj8
    bwk2 = bwj2 + bwj4
    bwk3 = max(bwk1, bwk2)
    bwk4 = aer4 + bwh1
    bwk5 = bwk3 + bwk4
    bwk6 = max(bwk0, bwk5)
    bwk7 = max(iu7, bwi1)
    bwk8 = bwi3 + bwk7
    bwk9 = max(bwi0, bwk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwl1, bwl2, bwl3, bwl5, bwl7, bwl8, bwl9.
    bwl0 = h7 + bwk9
    bwl1 = max(bwi7, bwl0)
    bwl2 = max(fj5, pk3)
    bwl3 = max(bwi1, bwl2)
    bwl4 = c9 + bwl3
    bwl5 = max(j1, bwl4)
    bwl6 = e7 + awj1
    bwl7 = max(awj3, bwl6)
    bwl8 = bwl5 + bwl7
    bwl9 = bwl1 + bwl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwm7, bwm9.
    bwm0 = bwk6 + bwl9
    bwm1 = bwk9 + bwl8
    bwm2 = awj1 + bwl5
    bwm3 = bwl3 + bwl7
    bwm4 = max(bwm2, bwm3)
    bwm5 = bwl1 + bwm4
    bwm6 = max(bwm1, bwm5)
    bwm7 = bwj9 + bwk4
    bwm8 = bwm6 + bwm7
    bwm9 = max(bwm0, bwm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwn2, bwn3, bwn4, bwn5, bwn7, bwn8, bwn9.
    bwn0 = cr2 + bwm9
    bwn1 = bwl9 + bwm7
    bwn2 = max(bwn0, bwn1)
    bwn3 = max(h8, hj9)
    bwn4 = max(bla9, bwn3)
    bwn5 = max(oe3, bff3)
    bwn6 = jq1 + avd8
    bwn7 = max(bey6, bwn6)
    bwn8 = bwn5 + bwn7
    bwn9 = bwn4 + bwn8

    # Sums of side lengths: s0+s2+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwo0, bwo1, bwo7, bwo8, bwo9.
    bwo0 = max(d7, pr9)
    bwo1 = c2 + bo3
    bwo2 = max(auv9, bwo1)
    bwo3 = cf7 + bwo2
    bwo4 = bvv3 + bwo2
    bwo5 = max(ad3, bwo4)
    bwo6 = max(bwo3, bwo5)
    bwo7 = abz0 + bwo6
    bwo8 = cf7 + bwo5
    bwo9 = abz4 + bwo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwp0, bwp3, bwp4, bwp5, bwp8, bwp9.
    bwp0 = max(bwo7, bwo9)
    bwp1 = bwo0 + bwp0
    bwp2 = abz0 + bwo8
    bwp3 = max(bwp1, bwp2)
    bwp4 = max(v6, z0)
    bwp5 = max(fj8, oh9)
    bwp6 = max(cf7, ra8)
    bwp7 = bwp5 + bwp6
    bwp8 = max(j1, bwp7)
    bwp9 = hv6 + nd1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwq7, bwq9.
    bwq0 = max(hv8, bwp9)
    bwq1 = bwp8 + bwq0
    bwq2 = bwp4 + bwq1
    bwq3 = bwp5 + bwq0
    bwq4 = hv6 + bwp8
    bwq5 = max(bwq3, bwq4)
    bwq6 = bwp4 + bwq5
    bwq7 = max(bwq1, bwq6)
    bwq8 = bez4 + bwq7
    bwq9 = max(bwq2, bwq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwr2, bwr5, bwr7, bwr9.
    bwr0 = dq3 + of2
    bwr1 = max(ad3, bwr0)
    bwr2 = y6 + bwr1
    bwr3 = fc5 + bwr2
    bwr4 = y6 + of2
    bwr5 = max(bwr1, bwr4)
    bwr6 = fc5 + bwr5
    bwr7 = max(bwr2, bwr6)
    bwr8 = hz1 + bwr7
    bwr9 = max(bwr3, bwr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwt0, bwt2, bwt3, bwt5, bwt6, bwt9.
    bwt0 = bwq9 + bwr9
    bwt1 = max(lk7, of0)
    bwt2 = max(fj7, bwt1)
    bwt3 = max(cr5, bwt2)
    bwt4 = iv5 + bwt3
    bwt5 = max(ad3, bwt4)
    bwt6 = bwt0 + bwt5
    bwt7 = bwq7 + bwr9
    bwt8 = bwq9 + bwr7
    bwt9 = max(bwt7, bwt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwu5, bwu8, bwu9.
    bwu0 = bwt5 + bwt9
    bwu1 = bwt0 + bwt3
    bwu2 = max(bwu0, bwu1)
    bwu3 = max(cf7, oe3)
    bwu4 = bwu2 + bwu3
    bwu5 = max(bwt6, bwu4)
    bwu6 = y5 + bwu5
    bwu7 = bwt6 + bwu3
    bwu8 = max(bwu6, bwu7)
    bwu9 = bwp3 + bwu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwv1, bwv4, bwv5, bwv6, bwv7, bwv8, bwv9.
    bwv0 = me2 + bwg6
    bwv1 = max(bwg9, bwv0)
    bwv2 = lt1 + aby0
    bwv3 = dk4 + aby0
    bwv4 = max(j1, bwv3)
    bwv5 = max(bwv2, bwv4)
    bwv6 = max(hv9, oe3)
    bwv7 = bwv5 + bwv6
    bwv8 = yq4 + bwv7
    bwv9 = bwv1 + bwv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bww0, bww2, bww3, bww4, bww5, bww9.
    bww0 = bwu9 + bwv9
    bww1 = bwn9 + bww0
    bww2 = bwn2 + bww1
    bww3 = bwg0 + bww2
    bww4 = bwm9 + bww1
    bww5 = bwg6 + bwv8
    bww6 = aby0 + bwv6
    bww7 = max(bwv5, bww6)
    bww8 = yq4 + bww7
    bww9 = max(bwv7, bww8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwx8, bwx9.
    bwx0 = bwv1 + bww9
    bwx1 = max(bww5, bwx0)
    bwx2 = bwu9 + bwx1
    bwx3 = bwp3 + bwu5
    bwx4 = bwp0 + bwu8
    bwx5 = max(bwx3, bwx4)
    bwx6 = bwv9 + bwx5
    bwx7 = max(bwx2, bwx6)
    bwx8 = bwn9 + bwx7
    bwx9 = jq1 + bwn5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwy6, bwy9.
    bwy0 = max(bwn7, bwx9)
    bwy1 = bwn4 + bwy0
    bwy2 = max(bwn8, bwy1)
    bwy3 = bww0 + bwy2
    bwy4 = max(bwx8, bwy3)
    bwy5 = bwn2 + bwy4
    bwy6 = max(bww4, bwy5)
    bwy7 = bwf4 + bwf8
    bwy8 = ac9 + bwg0
    bwy9 = max(bwy7, bwy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bwz4, bwz6, bwz7, bwz8, bwz9.
    bwz0 = bwy6 + bwy9
    bwz1 = max(bww3, bwz0)
    bwz2 = v6 + bwz1
    bwz3 = bww2 + bwy9
    bwz4 = max(bwz2, bwz3)
    bwz5 = bvx3 + bwz4
    bwz6 = bux5 + bwz5
    bwz7 = buu6 + bwz6
    bwz8 = bux1 + bwz5
    bwz9 = bvx3 + bwz1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxa6, bxa9.
    bxa0 = bvx0 + bwz4
    bxa1 = max(bwz9, bxa0)
    bxa2 = bux5 + bxa1
    bxa3 = max(bwz8, bxa2)
    bxa4 = buu0 + buu4
    bxa5 = bxa3 + bxa4
    bxa6 = max(bwz7, bxa5)
    bxa7 = bj3 + bxa6
    bxa8 = bwz6 + bxa4
    bxa9 = max(bxa7, bxa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxb0, bxb3, bxb6, bxb8, bxb9.
    bxb0 = max(am6, bq2)
    bxb1 = bhk6 + bxb0
    bxb2 = a0 + anw9
    bxb3 = max(kn2, bxb2)
    bxb4 = ajo6 + bxb3
    bxb5 = max(bhk8, bxb4)
    bxb6 = bq2 + abo4
    bxb7 = bxb5 + bxb6
    bxb8 = max(bxb1, bxb7)
    bxb9 = anw8 + bxb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxc8, bxc9.
    bxc0 = bhk6 + bxb6
    bxc1 = max(bxb9, bxc0)
    bxc2 = max(axc4, bur8)
    bxc3 = bxb8 + bxc2
    bxc4 = max(bxc1, bxc3)
    bxc5 = awh7 + bxc4
    bxc6 = bxc1 + bxc2
    bxc7 = max(bxc5, bxc6)
    bxc8 = awj6 + bxc7
    bxc9 = awh7 + bxc6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxd0, bxd1, bxd3, bxd5, bxd7, bxd9.
    bxd0 = max(bxc8, bxc9)
    bxd1 = j1 + axc4
    bxd2 = awj1 + axc4
    bxd3 = max(j1, bxd2)
    bxd4 = it1 + bxd3
    bxd5 = max(bxd1, bxd4)
    bxd6 = bxd0 + bxd5
    bxd7 = awj6 + bxc9
    bxd8 = bxd3 + bxd7
    bxd9 = max(bxd6, bxd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxe1, bxe5, bxe8, bxe9.
    bxe0 = et5 + but7
    bxe1 = max(but6, bxe0)
    bxe2 = bk0 + but7
    bxe3 = max(bxe1, bxe2)
    bxe4 = jq5 + bxe3
    bxe5 = ma5 + bxe4
    bxe6 = jq5 + but7
    bxe7 = ma5 + bxe6
    bxe8 = max(bxe4, bxe7)
    bxe9 = iv3 + bxe8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxf0, bxf4, bxf6, bxf7, bxf8, bxf9.
    bxf0 = max(bxe5, bxe9)
    bxf1 = bxd9 + bxf0
    bxf2 = bxd5 + bxd7
    bxf3 = j7 + bxd9
    bxf4 = max(bxf2, bxf3)
    bxf5 = bxe8 + bxf4
    bxf6 = max(bxf1, bxf5)
    bxf7 = agk6 + bch7
    bxf8 = max(agk6, bch7)
    bxf9 = max(du9, afu5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxg1, bxg3, bxg4, bxg7, bxg8, bxg9.
    bxg0 = bxf8 + bxf9
    bxg1 = max(bxf7, bxg0)
    bxg2 = cf6 + my2
    bxg3 = max(my4, bxg2)
    bxg4 = abo5 + bxg3
    bxg5 = du9 + ajt8
    bxg6 = ajt8 + aox9
    bxg7 = max(fc7, bxg6)
    bxg8 = max(bxg5, bxg7)
    bxg9 = max(ai5, abi7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxh0, bxh1, bxh2, bxh3, bxh5, bxh7, bxh9.
    bxh0 = w2 + bci9
    bxh1 = bxg9 + bxh0
    bxh2 = bxg8 + bxh1
    bxh3 = bxg4 + bxh2
    bxh4 = ajt8 + bxh1
    bxh5 = max(w2, bci9)
    bxh6 = bxg9 + bxh5
    bxh7 = max(bxh0, bxh6)
    bxh8 = bxg8 + bxh7
    bxh9 = max(bxh4, bxh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxi1, bxi3, bxi7, bxi9.
    bxi0 = bxg4 + bxh9
    bxi1 = max(mp4, bbo5)
    bxi2 = abo4 + bxi1
    bxi3 = max(j1, bxi2)
    bxi4 = bxg3 + bxi3
    bxi5 = max(afy0, bxi4)
    bxi6 = bxh2 + bxi5
    bxi7 = max(bxi0, bxi6)
    bxi8 = max(bg5, co4)
    bxi9 = max(dq3, bxi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxj6, bxj8, bxj9.
    bxj0 = max(bv2, bxi9)
    bxj1 = bxi7 + bxj0
    bxj2 = max(bxh3, bxj1)
    bxj3 = bxg1 + bxj2
    bxj4 = mf5 + bxj2
    bxj5 = bxh3 + bxj0
    bxj6 = max(bxj4, bxj5)
    bxj7 = bxf8 + bxj6
    bxj8 = max(bxj3, bxj7)
    bxj9 = max(fl4, abo4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxk0, bxk2, bxk3, bxk4, bxk7, bxk8, bxk9.
    bxk0 = max(dv0, bxj9)
    bxk1 = aox9 + bvt9
    bxk2 = max(kp8, bxk1)
    bxk3 = cf6 + bxk2
    bxk4 = max(cl8, hv1)
    bxk5 = op4 + bxk4
    bxk6 = og3 + bxk4
    bxk7 = max(fc7, bxk6)
    bxk8 = max(bxk5, bxk7)
    bxk9 = bxk3 + bxk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxl0, bxl1, bxl9.
    bxl0 = pj4 + bxk9
    bxl1 = bxk0 + bxl0
    bxl2 = pk6 + bxk9
    bxl3 = bxk3 + bxk4
    bxl4 = et5 + bvt9
    bxl5 = max(bxk2, bxl4)
    bxl6 = bxk8 + bxl5
    bxl7 = max(bxl3, bxl6)
    bxl8 = pj4 + bxl7
    bxl9 = max(bxl2, bxl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxm1, bxm3, bxm5, bxm6, bxm7, bxm8, bxm9.
    bxm0 = bxk0 + bxl9
    bxm1 = max(bxl0, bxm0)
    bxm2 = ri5 + bxm1
    bxm3 = max(bxl1, bxm2)
    bxm4 = max(pk2, bbo5)
    bxm5 = max(if7, bxm4)
    bxm6 = oy0 + bxm5
    bxm7 = abw2 + bxm6
    bxm8 = if7 + bxm4
    bxm9 = max(ad2, ob4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxn1, bxn5, bxn6, bxn7, bxn8, bxn9.
    bxn0 = bxm5 + bxm9
    bxn1 = max(bxm8, bxn0)
    bxn2 = max(bxm6, bxn1)
    bxn3 = max(aj4, ml5)
    bxn4 = bxn2 + bxn3
    bxn5 = max(bxm7, bxn4)
    bxn6 = bxm3 + bxn5
    bxn7 = max(po4, aox9)
    bxn8 = bxn6 + bxn7
    bxn9 = bxm3 + bxn2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxo4, bxo5, bxo6, bxo7, bxo9.
    bxo0 = bxm1 + bxn5
    bxo1 = max(bxn9, bxo0)
    bxo2 = bxn7 + bxo1
    bxo3 = max(bxn6, bxo2)
    bxo4 = max(dv0, ml5)
    bxo5 = max(v0, aox9)
    bxo6 = max(aj4, bxo5)
    bxo7 = max(bxo4, bxo6)
    bxo8 = bxo3 + bxo7
    bxo9 = max(bxn8, bxo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxp2, bxp3, bxp4, bxp6, bxp8, bxp9.
    bxp0 = ef9 + bxo9
    bxp1 = bxn8 + bxo7
    bxp2 = max(bxp0, bxp1)
    bxp3 = max(aa7, eq1)
    bxp4 = j1 + bxp3
    bxp5 = pe3 + bxp3
    bxp6 = max(j1, bxp5)
    bxp7 = afu5 + bxp6
    bxp8 = max(bxp4, bxp7)
    bxp9 = bxp2 + bxp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxq0, bxq7, bxq9.
    bxq0 = h7 + bxp9
    bxq1 = bxj8 + bxq0
    bxq2 = bxp2 + bxp6
    bxq3 = bxo9 + bxp8
    bxq4 = max(bxq2, bxq3)
    bxq5 = h7 + bxq4
    bxq6 = max(bxp9, bxq5)
    bxq7 = bxg1 + bxj6
    bxq8 = bxq6 + bxq7
    bxq9 = max(bxq1, bxq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxr1, bxr2, bxr3, bxr4, bxr5, bxr9.
    bxr0 = j1 + bxk8
    bxr1 = bxj9 + bxr0
    bxr2 = j1 + bxk4
    bxr3 = max(hk0, ua3)
    bxr4 = max(mi5, rr9)
    bxr5 = max(bxr3, bxr4)
    bxr6 = bxk8 + bxr5
    bxr7 = max(bxr2, bxr6)
    bxr8 = bxj9 + bxr7
    bxr9 = max(bxr0, bxr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxt1, bxt2, bxt3, bxt4, bxt5, bxt6, bxt7, bxt8, bxt9.
    bxt0 = q4 + bxr9
    bxt1 = max(bxr1, bxt0)
    bxt2 = max(w1, gg1)
    bxt3 = bxt1 + bxt2
    bxt4 = max(fj8, bbo5)
    bxt5 = v0 + bxt4
    bxt6 = bxb6 + bxt5
    bxt7 = bve2 + bxt6
    bxt8 = bxb0 + bxt5
    bxt9 = bva1 + bxb6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxu5, bxu8, bxu9.
    bxu0 = max(bxt8, bxt9)
    bxu1 = j1 + bxu0
    bxu2 = max(bxt7, bxu1)
    bxu3 = acb4 + bxu2
    bxu4 = j1 + bxt6
    bxu5 = max(bxu3, bxu4)
    bxu6 = z0 + bxu5
    bxu7 = acb4 + bxu4
    bxu8 = max(bxu6, bxu7)
    bxu9 = bxt3 + bxu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxv1, bxv8, bxv9.
    bxv0 = max(fl4, boy4)
    bxv1 = bxu9 + bxv0
    bxv2 = bxr9 + bxt2
    bxv3 = max(bxt1, bxv2)
    bxv4 = bxu8 + bxv3
    bxv5 = bxt3 + bxu5
    bxv6 = max(bxv4, bxv5)
    bxv7 = bxv0 + bxv6
    bxv8 = max(bxu9, bxv7)
    bxv9 = bg5 + bxv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxw0, bxw2, bxw3, bxw4, bxw6, bxw7, bxw8, bxw9.
    bxw0 = max(bxv1, bxv9)
    bxw1 = max(iq6, ri5)
    bxw2 = max(blg9, bxw1)
    bxw3 = max(pl2, abn4)
    bxw4 = max(yl5, bbw6)
    bxw5 = ml5 + bxw4
    bxw6 = max(np9, bxw5)
    bxw7 = j1 + bxw6
    bxw8 = bxo6 + bxw7
    bxw9 = bxw3 + bxw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxx0, bxx7, bxx9.
    bxx0 = ad3 + bxw4
    bxx1 = max(yd5, bvu1)
    bxx2 = bxw6 + bxx1
    bxx3 = max(bxx0, bxx2)
    bxx4 = bxo6 + bxx3
    bxx5 = max(bxw7, bxx4)
    bxx6 = bxw3 + bxx5
    bxx7 = max(bxw8, bxx6)
    bxx8 = ef9 + bxx7
    bxx9 = max(bxw9, bxx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxy2, bxy3, bxy4, bxy5, bxy6, bxy9.
    bxy0 = max(gg1, lt1)
    bxy1 = yc7 + bxy0
    bxy2 = max(yc3, bxy1)
    bxy3 = max(d7, cf6)
    bxy4 = j1 + bxy3
    bxy5 = max(pk4, bvx9)
    bxy6 = max(yu2, bxm9)
    bxy7 = max(bxy5, bxy6)
    bxy8 = bxy3 + bxy7
    bxy9 = max(j1, bxy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bxz1, bxz2, bxz3, bxz6, bxz7, bxz8, bxz9.
    bxz0 = ri5 + bxy9
    bxz1 = max(bxy4, bxz0)
    bxz2 = bxy2 + bxz1
    bxz3 = bxx9 + bxz2
    bxz4 = max(d7, e8)
    bxz5 = max(cg7, lt1)
    bxz6 = max(bxz4, bxz5)
    bxz7 = bxf9 + bxz6
    bxz8 = j1 + bxz7
    bxz9 = bxz3 + bxz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bya0, bya3, bya6, bya7, bya8, bya9.
    bya0 = bxw2 + bxz9
    bya1 = max(bxf9, bxz6)
    bya2 = j1 + bya1
    bya3 = max(nk7, awz4)
    bya4 = bxz7 + bya3
    bya5 = max(bya2, bya4)
    bya6 = bxz3 + bya5
    bya7 = bxx7 + bxz2
    bya8 = yc7 + bxz1
    bya9 = bxy2 + bxy9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byb6, byb8, byb9.
    byb0 = max(bya8, bya9)
    byb1 = bxx9 + byb0
    byb2 = max(bya7, byb1)
    byb3 = bxz8 + byb2
    byb4 = max(bya6, byb3)
    byb5 = bxw2 + byb4
    byb6 = max(bxz9, byb5)
    byb7 = qo6 + byb6
    byb8 = max(bya0, byb7)
    byb9 = buy6 + byb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byc0, byc2, byc3, byc9.
    byc0 = bxw0 + byb9
    byc1 = max(h8, bxw2)
    byc2 = byc0 + byc1
    byc3 = bxq9 + byc2
    byc4 = bxv8 + byb9
    byc5 = buy6 + byb6
    byc6 = max(byb8, byc5)
    byc7 = bxw0 + byc6
    byc8 = max(byc4, byc7)
    byc9 = byc1 + byc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byd5, byd8, byd9.
    byd0 = max(byc0, byc9)
    byd1 = ac9 + bxq9
    byd2 = bxq0 + bxq7
    byd3 = max(byd1, byd2)
    byd4 = byd0 + byd3
    byd5 = max(byc3, byd4)
    byd6 = iv8 + byd5
    byd7 = byc2 + byd3
    byd8 = max(byd6, byd7)
    byd9 = max(an3, fl1)

    # Sums of side lengths: s2+s5+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bye1, bye2, bye3, bye4, bye7, bye8, bye9.
    bye0 = q8 + aj5
    bye1 = byd9 + bye0
    bye2 = max(aa7, fq3)
    bye3 = bbn6 + bye2
    bye4 = bhb3 + bye3
    bye5 = aqm1 + bye2
    bye6 = rr9 + bye2
    bye7 = max(j1, bye6)
    bye8 = max(bye5, bye7)
    bye9 = et5 + bye8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byf1, byf2, byf3, byf4, byf5, byf7, byf8, byf9.
    byf0 = max(bye4, bye9)
    byf1 = oi1 + byf0
    byf2 = iq6 + byf1
    byf3 = bye1 + byf2
    byf4 = max(ml5, ot1)
    byf5 = byf3 + byf4
    byf6 = max(w1, byd9)
    byf7 = byf2 + byf6
    byf8 = j1 + bye8
    byf9 = vj7 + byf0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byg0, byg4, byg6, byg7, byg8, byg9.
    byg0 = max(byf8, byf9)
    byg1 = bye1 + byg0
    byg2 = max(byf7, byg1)
    byg3 = byf4 + byg2
    byg4 = max(byf3, byg3)
    byg5 = bnf4 + byg4
    byg6 = max(byf5, byg5)
    byg7 = mj1 + bfl4
    byg8 = j1 + byg7
    byg9 = mj1 + bfm0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byh2, byh4, byh6, byh7, byh9.
    byh0 = max(bfl4, byg9)
    byh1 = j1 + byh0
    byh2 = max(ad2, cq4)
    byh3 = byg7 + byh2
    byh4 = max(byh1, byh3)
    byh5 = iw2 + byh4
    byh6 = max(byg8, byh5)
    byh7 = max(k9, no3)
    byh8 = bhb6 + byh7
    byh9 = max(rf3, byh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byi1, byi3, byi9.
    byi0 = gl7 + aba1
    byi1 = max(aba6, byi0)
    byi2 = byh9 + byi1
    byi3 = byh6 + byi2
    byi4 = byh7 + byi1
    byi5 = aba1 + byh9
    byi6 = max(byi4, byi5)
    byi7 = byh6 + byi6
    byi8 = byh4 + byi2
    byi9 = max(byi7, byi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byj4, byj6, byj8, byj9.
    byj0 = pi6 + byi9
    byj1 = max(byi3, byj0)
    byj2 = byg6 + byj1
    byj3 = pi6 + byi3
    byj4 = max(ac9, mz6)
    byj5 = byj1 + byj4
    byj6 = max(byj3, byj5)
    byj7 = byg4 + byj6
    byj8 = max(byj2, byj7)
    byj9 = max(fc9, bch7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byk0, byk2, byk4, byk6, byk7, byk9.
    byk0 = max(b0, bbl7)
    byk1 = fc5 + byk0
    byk2 = max(gq2, byk1)
    byk3 = max(op4, bvr8)
    byk4 = j1 + byk3
    byk5 = bxr4 + byk3
    byk6 = max(j1, byk5)
    byk7 = max(ob6, pe3)
    byk8 = byk3 + byk7
    byk9 = max(byk6, byk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byl1, byl2, byl3, byl4, byl5, byl6, byl9.
    byl0 = bhb6 + byk9
    byl1 = max(byk4, byl0)
    byl2 = byk2 + byl1
    byl3 = byj9 + byl2
    byl4 = max(ad2, bha4)
    byl5 = max(ob4, of1)
    byl6 = max(pk2, rr9)
    byl7 = max(byl5, byl6)
    byl8 = max(byl4, byl7)
    byl9 = abo4 + byl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bym0, bym2, bym3, bym6, bym9.
    bym0 = max(j1, byl9)
    bym1 = gv8 + bym0
    bym2 = max(abo5, bym1)
    bym3 = max(aa7, hg7)
    bym4 = max(cf6, bym3)
    bym5 = avb7 + bym4
    bym6 = max(awa0, bym5)
    bym7 = fc9 + bym6
    bym8 = awa0 + bym4
    bym9 = max(bym7, bym8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byn0, byn2, byn3, byn9.
    byn0 = e7 + bym9
    byn1 = bym2 + byn0
    byn2 = byl3 + byn1
    byn3 = byj8 + byn2
    byn4 = byk0 + byl1
    byn5 = byk2 + byk9
    byn6 = max(byn4, byn5)
    byn7 = byj9 + byn6
    byn8 = max(byl2, byn7)
    byn9 = byn1 + byn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byo2, byo7, byo9.
    byo0 = bym0 + byn0
    byo1 = e7 + bym6
    byo2 = max(bym9, byo1)
    byo3 = bym2 + byo2
    byo4 = max(byo0, byo3)
    byo5 = byl3 + byo4
    byo6 = max(byn9, byo5)
    byo7 = byg6 + byj6
    byo8 = byo6 + byo7
    byo9 = max(byn3, byo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byp2, byp4, byp6, byp7, byp9.
    byp0 = cf8 + byo9
    byp1 = byn2 + byo7
    byp2 = max(byp0, byp1)
    byp3 = bxx0 + bye2
    byp4 = max(du7, fc5)
    byp5 = bcn5 + byp4
    byp6 = max(bye3, bye7)
    byp7 = max(byp5, byp6)
    byp8 = bxw6 + byp7
    byp9 = max(byp3, byp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byq0, byq1, byq2, byq4, byq5, byq6, byq7, byq9.
    byq0 = max(aj4, zr8)
    byq1 = max(op4, tx2)
    byq2 = s9 + bll9
    byq3 = abn4 + byq2
    byq4 = max(j1, byq3)
    byq5 = j1 + byq4
    byq6 = byq1 + byq5
    byq7 = j1 + byq2
    byq8 = bxm9 + byq4
    byq9 = max(byq7, byq8)

    # Sums of side lengths: s0+s3+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byr5, byr7, byr8, byr9.
    byr0 = byq1 + byq9
    byr1 = max(byq5, byr0)
    byr2 = s7 + ot1
    byr3 = max(abt8, byr2)
    byr4 = byr1 + byr3
    byr5 = max(byq6, byr4)
    byr6 = byq0 + byr5
    byr7 = byq6 + byr3
    byr8 = max(byr6, byr7)
    byr9 = np8 + byr5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byt1, byt6, byt9.
    byt0 = max(byr7, byr9)
    byt1 = byr8 + byt0
    byt2 = byp9 + byt1
    byt3 = max(byr8, byt0)
    byt4 = abq0 + byp9
    byt5 = bxw7 + bye2
    byt6 = max(byt4, byt5)
    byt7 = byr5 + byt6
    byt8 = byt3 + byt7
    byt9 = max(byt2, byt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byu0, byu2, byu3, byu4, byu5, byu6, byu9.
    byu0 = max(ac9, iw2)
    byu1 = max(co4, byu0)
    byu2 = j1 + byu1
    byu3 = max(v0, fc9)
    byu4 = max(abn4, byu3)
    byu5 = byu2 + byu4
    byu6 = byt9 + byu5
    byu7 = max(lk7, bya3)
    byu8 = byu1 + byu7
    byu9 = max(j1, byu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byv4, byv7, byv9.
    byv0 = byu4 + byu9
    byv1 = max(byu2, byv0)
    byv2 = byt1 + byt6
    byv3 = byv1 + byv2
    byv4 = max(byu6, byv3)
    byv5 = iv5 + byv4
    byv6 = byu5 + byv2
    byv7 = max(byv5, byv6)
    byv8 = bvu0 + byu0
    byv9 = max(j1, byv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byw0, byw1, byw3, byw4, byw5, byw6, byw8, byw9.
    byw0 = j1 + mw5
    byw1 = byv9 + byw0
    byw2 = zr8 + bxn1
    byw3 = max(bxm7, byw2)
    byw4 = byw1 + byw3
    byw5 = bcx5 + byw4
    byw6 = max(byf1, byg0)
    byw7 = afu5 + byw6
    byw8 = max(byf2, byw7)
    byw9 = zl4 + bye2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byx4, byx5, byx6, byx9.
    byx0 = max(byp7, byw9)
    byx1 = max(po4, abq0)
    byx2 = byx0 + byx1
    byx3 = max(bye4, byx2)
    byx4 = byw8 + byx3
    byx5 = byw5 + byx4
    byx6 = max(gl7, pr9)
    byx7 = byw8 + byx0
    byx8 = byw6 + byx3
    byx9 = max(byx7, byx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byy0, byy9.
    byy0 = byw5 + byx9
    byy1 = bvu0 + byw0
    byy2 = mw5 + bya3
    byy3 = max(j1, byy2)
    byy4 = byv9 + byy3
    byy5 = max(byy1, byy4)
    byy6 = byw3 + byy5
    byy7 = bxn1 + byw1
    byy8 = max(byy6, byy7)
    byy9 = bcx5 + byy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: byz2, byz4, byz6, byz7, byz8, byz9.
    byz0 = max(byw4, byy9)
    byz1 = byx4 + byz0
    byz2 = max(byy0, byz1)
    byz3 = byx6 + byz2
    byz4 = max(byx5, byz3)
    byz5 = byv7 + byz4
    byz6 = byp2 + byz5
    byz7 = byd8 + byz6
    byz8 = bxf6 + byz7
    byz9 = byo9 + byz5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bza8, bza9.
    bza0 = byv7 + byz2
    bza1 = byv4 + byz4
    bza2 = max(bza0, bza1)
    bza3 = byp2 + bza2
    bza4 = max(byz9, bza3)
    bza5 = byd8 + bza4
    bza6 = byd5 + byz6
    bza7 = max(bza5, bza6)
    bza8 = bxf0 + bxf4
    bza9 = bza7 + bza8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzb2, bzb5, bzb7, bzb9.
    bzb0 = max(byz8, bza9)
    bzb1 = bxa9 + bzb0
    bzb2 = max(r9, jf7)
    bzb3 = bzb0 + bzb2
    bzb4 = byz7 + bza8
    bzb5 = max(bzb3, bzb4)
    bzb6 = bxa6 + bzb5
    bzb7 = max(bzb1, bzb6)
    bzb8 = max(fu6, mp4)
    bzb9 = max(aiq3, bzb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzc5, bzc6, bzc7, bzc8, bzc9.
    bzc0 = z0 + bzb9
    bzc1 = max(j1, bzc0)
    bzc2 = max(dw7, mp3)
    bzc3 = aj4 + bzc2
    bzc4 = max(kp8, bzc3)
    bzc5 = bzc1 + bzc4
    bzc6 = e7 + bzc5
    bzc7 = zy7 + bzc6
    bzc8 = max(dr1, op4)
    bzc9 = no2 + bzc2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzd2, bzd4, bzd6, bzd7, bzd8, bzd9.
    bzd0 = bzc9 + bzb9
    bzd1 = e7 + bzd0
    bzd2 = max(bzc5, bzd1)
    bzd3 = zy7 + bzd2
    bzd4 = max(bzc6, bzd3)
    bzd5 = bzc8 + bzd4
    bzd6 = max(bzc7, bzd5)
    bzd7 = max(k9, dk0)
    bzd8 = bzd6 + bzd7
    bzd9 = j1 + bxk7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bze0, bze1, bze2, bze3, bze4, bze5, bze9.
    bze0 = bzd8 + bzd9
    bze1 = max(ac5, au4)
    bze2 = bze0 + bze1
    bze3 = bvi2 + bze2
    bze4 = btt0 + bze2
    bze5 = max(bbn6, bbu1)
    bze6 = max(og6, bze5)
    bze7 = bxk7 + bze6
    bze8 = max(bxr2, bze7)
    bze9 = bzd8 + bze8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzf5, bzf7, bzf9.
    bzf0 = bzd4 + bzd7
    bzf1 = max(bzd6, bzf0)
    bzf2 = bzd9 + bzf1
    bzf3 = max(bze9, bzf2)
    bzf4 = bze1 + bzf3
    bzf5 = max(bze0, bzf4)
    bzf6 = bvi2 + bzf5
    bzf7 = max(bze4, bzf6)
    bzf8 = abq0 + bzf7
    bzf9 = max(bze3, bzf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzg3, bzg5, bzg6, bzg8, bzg9.
    bzg0 = max(dr1, fc1)
    bzg1 = j1 + bzg0
    bzg2 = wu6 + bzg0
    bzg3 = max(j1, bzg2)
    bzg4 = qc5 + bzg3
    bzg5 = max(bzg1, bzg4)
    bzg6 = max(eq1, et5)
    bzg7 = pc1 + bzg6
    bzg8 = max(tb2, bzg7)
    bzg9 = ml3 + bzg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzh1, bzh5, bzh6, bzh8, bzh9.
    bzh0 = tb2 + bzg6
    bzh1 = max(bzg9, bzh0)
    bzh2 = aez1 + bvr8
    bzh3 = bvn5 + bzh2
    bzh4 = ml3 + bvn5
    bzh5 = max(j1, bzh4)
    bzh6 = max(aez1, bvr8)
    bzh7 = bzh5 + bzh6
    bzh8 = max(bzh3, bzh7)
    bzh9 = bzh1 + bzh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzi0, bzi9.
    bzi0 = bzg5 + bzh9
    bzi1 = bvn5 + bzh6
    bzi2 = bzh1 + bzi1
    bzi3 = bzg8 + bzh8
    bzi4 = max(bzi2, bzi3)
    bzi5 = bzg5 + bzi4
    bzi6 = bzg3 + bzh9
    bzi7 = max(bzi5, bzi6)
    bzi8 = bbl8 + bzi7
    bzi9 = max(bzi0, bzi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzj2, bzj4, bzj6, bzj8, bzj9.
    bzj0 = aj4 + bzi9
    bzj1 = bbl8 + bzi0
    bzj2 = max(bzj0, bzj1)
    bzj3 = max(h8, bda4)
    bzj4 = max(bo0, bzj3)
    bzj5 = dr1 + bzj4
    bzj6 = max(fc7, bzj5)
    bzj7 = mt2 + bzj4
    bzj8 = max(bzj6, bzj7)
    bzj9 = max(k9, op4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzk1, bzk2, bzk3, bzk4, bzk5, bzk6, bzk7, bzk8, bzk9.
    bzk0 = max(l3, be8)
    bzk1 = max(pi6, bzk0)
    bzk2 = max(cf6, dw0)
    bzk3 = max(be8, bbw6)
    bzk4 = bzk2 + bzk3
    bzk5 = bzk1 + bzk4
    bzk6 = bzj9 + bzk5
    bzk7 = bzj8 + bzk6
    bzk8 = td9 + bzk7
    bzk9 = abn5 + boa9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzl5, bzl6, bzl7, bzl8, bzl9.
    bzl0 = max(bob1, bzk9)
    bzl1 = zc8 + bzl0
    bzl2 = zc8 + bvy2
    bzl3 = max(gm8, bzl2)
    bzl4 = boa9 + bzl3
    bzl5 = max(bzl1, bzl4)
    bzl6 = jf8 + bzl5
    bzl7 = bzl0 + bzl3
    bzl8 = max(bzl6, bzl7)
    bzl9 = j1 + bzl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzm0, bzm1, bzm2, bzm5, bzm6, bzm9.
    bzm0 = bzk8 + bzl9
    bzm1 = oy1 + bzl6
    bzm2 = max(og6, bxi1)
    bzm3 = bzl8 + bzm2
    bzm4 = max(bzm1, bzm3)
    bzm5 = bzk8 + bzm4
    bzm6 = bzj4 + bzk6
    bzm7 = max(bzk2, bzk3)
    bzm8 = bzk1 + bzm7
    bzm9 = max(bzk4, bzm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzn7, bzn9.
    bzn0 = bzj9 + bzm9
    bzn1 = max(bzk5, bzn0)
    bzn2 = bzj8 + bzn1
    bzn3 = max(bzm6, bzn2)
    bzn4 = td9 + bzn3
    bzn5 = max(bzk7, bzn4)
    bzn6 = bzl9 + bzn5
    bzn7 = max(bzm5, bzn6)
    bzn8 = abg4 + bzn7
    bzn9 = max(bzm0, bzn8)

    # Sums of side lengths: s0+s4+s7+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzo0, bzo5, bzo6, bzo8, bzo9.
    bzo0 = bzj2 + bzn9
    bzo1 = adb8 + bye4
    bzo2 = adc0 + bye7
    bzo3 = max(bzo1, bzo2)
    bzo4 = aah6 + bzo3
    bzo5 = bye2 + byq5
    bzo6 = max(bzo4, bzo5)
    bzo7 = s10 + aah6
    bzo8 = bzo6 + bzo7
    bzo9 = bzo3 + bzo7

    # Sums of side lengths: s1+s2+s3+s5+s6+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzp0, bzp2, bzp3, bzp4, bzp5, bzp6, bzp7, bzp9.
    bzp0 = max(bzo6, bzo9)
    bzp1 = bbl8 + bzp0
    bzp2 = max(bzo8, bzp1)
    bzp3 = max(ml3, aba0)
    bzp4 = z1 + bpd8
    bzp5 = bzp3 + bzp4
    bzp6 = max(if7, og6)
    bzp7 = max(bvn5, bzp6)
    bzp8 = bzp3 + bzp7
    bzp9 = max(j1, bzp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzq2, bzq4, bzq5, bzq6, bzq9.
    bzq0 = max(bzp5, bzp9)
    bzq1 = j1 + bzq0
    bzq2 = bzp2 + bzq1
    bzq3 = bzo0 + bzq2
    bzq4 = bzf9 + bzq3
    bzq5 = bzf7 + bzq3
    bzq6 = bzp0 + bzq1
    bzq7 = max(bvb0, bzp4)
    bzq8 = bzq7 + bzp9
    bzq9 = bzp2 + bzq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzr8, bzr9.
    bzr0 = max(bzq6, bzq9)
    bzr1 = bzo0 + bzr0
    bzr2 = bzi9 + bzn9
    bzr3 = bzj2 + bzn7
    bzr4 = max(bzr2, bzr3)
    bzr5 = bzq2 + bzr4
    bzr6 = max(bzr1, bzr5)
    bzr7 = bzf9 + bzr6
    bzr8 = max(bzq5, bzr7)
    bzr9 = if6 + bzr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzt0, bzt1, bzt2, bzt8, bzt9.
    bzt0 = max(bzq4, bzr9)
    bzt1 = max(et5, xw2)
    bzt2 = j1 + bzt1
    bzt3 = bli1 + bzt2
    bzt4 = max(ri8, ux7)
    bzt5 = bzt1 + bzt4
    bzt6 = max(j1, bzt5)
    bzt7 = bli3 + bzt6
    bzt8 = max(bzt3, bzt7)
    bzt9 = aaz9 + bzt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzu2, bzu4, bzu6, bzu7, bzu8, bzu9.
    bzu0 = bk0 + bzt8
    bzu1 = bli3 + bzt2
    bzu2 = max(bzu0, bzu1)
    bzu3 = abb1 + bzu2
    bzu4 = max(bzt9, bzu3)
    bzu5 = dd7 + awt5
    bzu6 = max(awr7, bzu5)
    bzu7 = max(ck2, iv3)
    bzu8 = bzu6 + bzu7
    bzu9 = e7 + bzu6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzv2, bzv3, bzv4, bzv5, bzv9.
    bzv0 = awr4 + bzu6
    bzv1 = dd7 + awr7
    bzv2 = max(bzv0, bzv1)
    bzv3 = max(bzu9, bzv2)
    bzv4 = max(bzu8, bzv3)
    bzv5 = bzu4 + bzv4
    bzv6 = iv3 + bzv5
    bzv7 = aaz9 + bzu2
    bzv8 = bzv3 + bzv7
    bzv9 = max(bzv6, bzv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzw1, bzw3, bzw8, bzw9.
    bzw0 = gq9 + aez2
    bzw1 = max(j1, bzw0)
    bzw2 = bxd7 + bzw1
    bzw3 = ajo4 + bzw2
    bzw4 = yv6 + bxd7
    bzw5 = bxd0 + bzw1
    bzw6 = max(bzw4, bzw5)
    bzw7 = ajo4 + bzw6
    bzw8 = max(bzw2, bzw7)
    bzw9 = anw8 + bzw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzx3, bzx5, bzx8, bzx9.
    bzx0 = max(bzw3, bzw9)
    bzx1 = awj1 + bzx0
    bzx2 = cd6 + awj1
    bzx3 = max(awj3, bzx2)
    bzx4 = bzw8 + bzx3
    bzx5 = max(bzx1, bzx4)
    bzx6 = j7 + bzx5
    bzx7 = bzx0 + bzx3
    bzx8 = max(bzx6, bzx7)
    bzx9 = bzv9 + bzx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzy0, bzy1, bzy2, bzy3, bzy4, bzy5, bzy6, bzy7, bzy8, bzy9.
    bzy0 = bzt0 + bzx9
    bzy1 = max(fz6, iv8)
    bzy2 = max(jf8, aox9)
    bzy3 = nz3 + bbr8
    bzy4 = bzy2 + bzy3
    bzy5 = axi9 + bzy4
    bzy6 = w2 + bzy5
    bzy7 = bzc8 + bzy6
    bzy8 = axi2 + bzy4
    bzy9 = max(gq9, nz3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bzz1, bzz7, bzz9.
    bzz0 = bzy2 + bzy9
    bzz1 = max(bzy3, bzz0)
    bzz2 = axi9 + bzz1
    bzz3 = max(bzy8, bzz2)
    bzz4 = w2 + bzz3
    bzz5 = max(bzy5, bzz4)
    bzz6 = bzc8 + bzz5
    bzz7 = max(bzy6, bzz6)
    bzz8 = oc5 + bzz7
    bzz9 = max(bzy7, bzz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: caa2, caa3, caa4, caa5, caa6, caa7, caa8, caa9.
    caa0 = mw1 + bzz9
    caa1 = oc5 + bzy7
    caa2 = max(caa0, caa1)
    caa3 = max(pn9, abt8)
    caa4 = il5 + caa3
    caa5 = max(il5, caa3)
    caa6 = op4 + caa5
    caa7 = max(caa4, caa6)
    caa8 = j1 + caa7
    caa9 = bzy4 + caa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cab2, cab7, cab9.
    cab0 = bzz1 + caa8
    cab1 = yu1 + caa6
    cab2 = max(pk3, avg1)
    cab3 = caa7 + cab2
    cab4 = max(cab1, cab3)
    cab5 = bzy4 + cab4
    cab6 = max(cab0, cab5)
    cab7 = max(mw1, td6)
    cab8 = cab6 + cab7
    cab9 = max(caa9, cab8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cac2, cac3, cac4, cac5, cac7, cac8, cac9.
    cac0 = l3 + cab9
    cac1 = caa9 + cab7
    cac2 = max(cac0, cac1)
    cac3 = max(oi7, xw2)
    cac4 = max(op4, cac3)
    cac5 = max(abe6, bbo5)
    cac6 = pi6 + cac5
    cac7 = max(j1, cac6)
    cac8 = cac4 + cac7
    cac9 = max(op4, il5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cad0, cad4, cad5, cad6, cad7, cad9.
    cad0 = cac9 + cac3
    cad1 = cac5 + cad0
    cad2 = max(cac8, cad1)
    cad3 = max(et5, hg7)
    cad4 = j1 + cad3
    cad5 = cad2 + cad4
    cad6 = max(aux2, bha4)
    cad7 = cad3 + cad6
    cad8 = rr9 + cad3
    cad9 = max(j1, cad8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cae3, cae6, cae8, cae9.
    cae0 = max(cad7, cad9)
    cae1 = cac7 + cad0
    cae2 = cae0 + cae1
    cae3 = max(cad5, cae2)
    cae4 = uz9 + cae3
    cae5 = cad4 + cae1
    cae6 = max(cae4, cae5)
    cae7 = afu5 + cae3
    cae8 = max(cae5, cae7)
    cae9 = cae6 + cae8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: caf1, caf9.
    caf0 = cac2 + cae9
    caf1 = caa2 + caf0
    caf2 = bzz9 + caf0
    caf3 = max(cae6, cae8)
    caf4 = cac2 + cae3
    caf5 = caf3 + caf4
    caf6 = cab9 + cae9
    caf7 = max(caf5, caf6)
    caf8 = caa2 + caf7
    caf9 = max(caf2, caf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cag0, cag2, cag3, cag4, cag6, cag8, cag9.
    cag0 = max(oe3, agt4)
    cag1 = caf9 + cag0
    cag2 = max(caf1, cag1)
    cag3 = ac5 + blj0
    cag4 = bxh2 + cag3
    cag5 = bxh9 + cag3
    cag6 = max(ac5, blj0)
    cag7 = bxh2 + cag6
    cag8 = max(cag5, cag7)
    cag9 = fc5 + cag8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cah0, cah4, cah6, cah7, cah8, cah9.
    cah0 = max(cag4, cag9)
    cah1 = max(wo7, beb5)
    cah2 = bvr5 + cah1
    cah3 = max(bvt8, cah2)
    cah4 = max(mh9, abn4)
    cah5 = cah3 + cah4
    cah6 = max(bvr6, cah5)
    cah7 = bze2 + cah6
    cah8 = bvr6 + cah4
    cah9 = bzf5 + cah8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cai4, cai5, cai8, cai9.
    cai0 = max(cah7, cah9)
    cai1 = ef9 + cai0
    cai2 = bze2 + cah8
    cai3 = max(cai1, cai2)
    cai4 = cah0 + cai3
    cai5 = aim4 + cai4
    cai6 = cag8 + cai3
    cai7 = cah0 + cai0
    cai8 = max(cai6, cai7)
    cai9 = ef9 + aim4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: caj4, caj7, caj9.
    caj0 = max(j1, cai9)
    caj1 = cai8 + caj0
    caj2 = max(cai5, caj1)
    caj3 = max(vi2, xw2)
    caj4 = h7 + caj3
    caj5 = caj2 + caj4
    caj6 = max(h7, caj3)
    caj7 = cai4 + caj0
    caj8 = caj6 + caj7
    caj9 = max(caj5, caj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cak2, cak6, cak8, cak9.
    cak0 = qo6 + caj9
    cak1 = caj4 + caj7
    cak2 = max(cak0, cak1)
    cak3 = cag2 + cak2
    cak4 = caf1 + cag0
    cak5 = nc1 + cag2
    cak6 = max(cak4, cak5)
    cak7 = caj9 + cak6
    cak8 = max(cak3, cak7)
    cak9 = max(l3, bf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cal2, cal4, cal5, cal7, cal8, cal9.
    cal0 = ahd3 + cak9
    cal1 = ahd6 + cak9
    cal2 = max(ahd3, cal1)
    cal3 = h7 + cal2
    cal4 = max(cal0, cal3)
    cal5 = max(go9, op3)
    cal6 = dq5 + cal5
    cal7 = max(fc7, cal6)
    cal8 = e7 + cal7
    cal9 = cal4 + cal8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cam4, cam7, cam8, cam9.
    cam0 = bel4 + caa5
    cam1 = max(caa4, cam0)
    cam2 = l3 + cam1
    cam3 = bel4 + caa4
    cam4 = max(cam2, cam3)
    cam5 = bzz7 + cam4
    cam6 = bzy7 + cam1
    cam7 = max(cam5, cam6)
    cam8 = max(fc1, il5)
    cam9 = bvr8 + cam8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: can2, can5, can6, can7, can8, can9.
    can0 = max(bvr8, cam8)
    can1 = xw4 + can0
    can2 = max(cam9, can1)
    can3 = l3 + can2
    can4 = xw4 + cam9
    can5 = max(can3, can4)
    can6 = max(fc1, afu5)
    can7 = can5 + can6
    can8 = hg7 + can7
    can9 = cam7 + can8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cao1, cao6, cao9.
    cao0 = can2 + can6
    cao1 = max(can5, cao0)
    cao2 = hg7 + cao1
    cao3 = max(can7, cao2)
    cao4 = bzy7 + cam4
    cao5 = cao3 + cao4
    cao6 = max(can9, cao5)
    cao7 = aj4 + cao6
    cao8 = can8 + cao4
    cao9 = max(cao7, cao8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cap0, cap1, cap3, cap5, cap7, cap8, cap9.
    cap0 = max(ud8, bbo5)
    cap1 = max(cq4, cap0)
    cap2 = ec5 + cap1
    cap3 = max(j1, cap2)
    cap4 = am7 + td5
    cap5 = max(ayo6, cap4)
    cap6 = j1 + cap5
    cap7 = cap3 + cap6
    cap8 = max(a8, jf8)
    cap9 = e7 + cap8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: caq4, caq6, caq7, caq8, caq9.
    caq0 = max(ml2, bch7)
    caq1 = cap9 + caq0
    caq2 = max(i2, cap8)
    caq3 = caq0 + caq2
    caq4 = max(cap9, caq3)
    caq5 = jf8 + caq4
    caq6 = max(caq1, caq5)
    caq7 = j1 + caq6
    caq8 = cap7 + caq7
    caq9 = am7 + cap3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: car3, car6, car7, car9.
    car0 = cap1 + cap5
    car1 = max(caq9, car0)
    car2 = caq7 + car1
    car3 = j1 + car2
    car4 = j1 + caq4
    car5 = ada4 + caq6
    car6 = max(car4, car5)
    car7 = max(yu4, bfw1)
    car8 = caq6 + car7
    car9 = max(car6, car8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cat4, cat5, cat6, cat9.
    cat0 = cap7 + car9
    cat1 = max(car3, cat0)
    cat2 = ml2 + cat1
    cat3 = max(caq8, cat2)
    cat4 = cao9 + cat3
    cat5 = cal9 + cat4
    cat6 = cak8 + cat5
    cat7 = cao9 + cat1
    cat8 = cao6 + cat3
    cat9 = max(cat7, cat8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cau1, cau2, cau8, cau9.
    cau0 = cal9 + cat9
    cau1 = e7 + cal5
    cau2 = max(cal7, cau1)
    cau3 = cal4 + cau2
    cau4 = cal2 + cal8
    cau5 = max(cau3, cau4)
    cau6 = cat4 + cau5
    cau7 = max(cau0, cau6)
    cau8 = cak2 + cak6
    cau9 = cau7 + cau8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cav0, cav4, cav6, cav7, cav9.
    cav0 = max(cat6, cau9)
    cav1 = j1 + afu6
    cav2 = max(beb5, bvx9)
    cav3 = afu6 + cav2
    cav4 = max(j1, cav3)
    cav5 = abi7 + cav4
    cav6 = max(cav1, cav5)
    cav7 = max(cq4, bvx9)
    cav8 = hg7 + cav7
    cav9 = max(j1, cav8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: caw1, caw2, caw8, caw9.
    caw0 = bfl9 + cav9
    caw1 = cav6 + caw0
    caw2 = cap0 + caw1
    caw3 = cav4 + caw0
    caw4 = bfm3 + cav9
    caw5 = bfl9 + cav7
    caw6 = max(caw4, caw5)
    caw7 = cav6 + caw6
    caw8 = max(caw3, caw7)
    caw9 = pn9 + cap0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cax0, cax2, cax3, cax5, cax6, cax7, cax8, cax9.
    cax0 = max(j1, caw9)
    cax1 = caw8 + cax0
    cax2 = max(caw2, cax1)
    cax3 = max(cf6, du9)
    cax4 = fc1 + cap1
    cax5 = max(cap3, cax4)
    cax6 = bxf9 + cax5
    cax7 = cax3 + cax6
    cax8 = max(aa7, ef9)
    cax9 = bxf9 + cap1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cay0, cay5, cay7, cay8, cay9.
    cay0 = max(cax5, cax9)
    cay1 = cax3 + cay0
    cay2 = max(cax6, cay1)
    cay3 = cax8 + cay2
    cay4 = max(cax7, cay3)
    cay5 = qo6 + cay4
    cay6 = cax7 + cax8
    cay7 = max(cay5, cay6)
    cay8 = j1 + cay7
    cay9 = cax2 + cay8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: caz6, caz9.
    caz0 = co5 + cay5
    caz1 = car7 + cay7
    caz2 = max(caz0, caz1)
    caz3 = caw1 + cax0
    caz4 = caz2 + caz3
    caz5 = max(cay9, caz4)
    caz6 = bxi9 + caz5
    caz7 = cay8 + caz3
    caz8 = ri5 + caz5
    caz9 = max(caz7, caz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cba0, cba1, cba7, cba9.
    cba0 = max(caz6, caz9)
    cba1 = max(l3, p4)
    cba2 = max(oi7, pn9)
    cba3 = bfx6 + cba2
    cba4 = max(bfw4, cba3)
    cba5 = j1 + cba4
    cba6 = max(yu5, bkb6)
    cba7 = bfw4 + cba2
    cba8 = cba6 + cba7
    cba9 = max(cba5, cba8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbb2, cbb3, cbb4, cbb6, cbb7, cbb8, cbb9.
    cbb0 = cba1 + cba9
    cbb1 = j1 + cba7
    cbb2 = max(cbb0, cbb1)
    cbb3 = w2 + buw1
    cbb4 = max(w2, buw1)
    cbb5 = bg5 + cbb4
    cbb6 = max(cbb3, cbb5)
    cbb7 = max(bg5, bci9)
    cbb8 = cbb6 + cbb7
    cbb9 = cbb2 + cbb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbc6, cbc8, cbc9.
    cbc0 = cba0 + cbb9
    cbc1 = cbb4 + cbb7
    cbc2 = max(cbb6, cbc1)
    cbc3 = cbb2 + cbc2
    cbc4 = cba9 + cbb8
    cbc5 = max(cbc3, cbc4)
    cbc6 = bxi9 + caz9
    cbc7 = cbc5 + cbc6
    cbc8 = max(cbc0, cbc7)
    cbc9 = fc9 + cbc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbd5, cbd8, cbd9.
    cbd0 = cbb9 + cbc6
    cbd1 = max(cbc9, cbd0)
    cbd2 = cav0 + cbd1
    cbd3 = cat5 + cau8
    cbd4 = cbc8 + cbd3
    cbd5 = max(cbd2, cbd4)
    cbd6 = bzy1 + cbd5
    cbd7 = cbd1 + cbd3
    cbd8 = max(cbd6, cbd7)
    cbd9 = max(ac5, bym3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbe3, cbe7, cbe9.
    cbe0 = byl4 + bzt1
    cbe1 = max(j1, cbe0)
    cbe2 = nc1 + cbe1
    cbe3 = max(bzt2, cbe2)
    cbe4 = cbd9 + cbe3
    cbe5 = ac5 + bym3
    cbe6 = fc9 + cbd9
    cbe7 = max(cbe5, cbe6)
    cbe8 = cbe1 + cbe7
    cbe9 = max(cbe4, cbe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbf1, cbf3, cbf6, cbf8, cbf9.
    cbf0 = nc1 + yv6
    cbf1 = max(bzw1, cbf0)
    cbf2 = bla3 + cad9
    cbf3 = max(cad4, cbf2)
    cbf4 = no2 + cbf3
    cbf5 = bla3 + cad4
    cbf6 = max(cbf4, cbf5)
    cbf7 = bym9 + cbf6
    cbf8 = cbf1 + cbf7
    cbf9 = yv6 + cbf7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbg5, cbg7, cbg8, cbg9.
    cbg0 = bym9 + cbf3
    cbg1 = bym6 + cbf6
    cbg2 = max(cbg0, cbg1)
    cbg3 = cbf1 + cbg2
    cbg4 = max(cbf9, cbg3)
    cbg5 = max(aj4, cam8)
    cbg6 = cbg4 + cbg5
    cbg7 = max(cbf8, cbg6)
    cbg8 = fz6 + cbg7
    cbg9 = cbf8 + cbg5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbh0, cbh1, cbh5, cbh7, cbh8, cbh9.
    cbh0 = max(cbg8, cbg9)
    cbh1 = max(bfn4, boa3)
    cbh2 = j1 + boa2
    cbh3 = j1 + jj4
    cbh4 = yu3 + boa2
    cbh5 = max(cbh3, cbh4)
    cbh6 = bcr2 + cbh5
    cbh7 = max(cbh2, cbh6)
    cbh8 = cbh1 + cbh7
    cbh9 = cbh0 + cbh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbi6, cbi8, cbi9.
    cbi0 = cbe9 + cbh9
    cbi1 = cbg7 + cbh8
    cbi2 = cbh1 + cbh5
    cbi3 = max(cbh7, cbi2)
    cbi4 = cbh0 + cbi3
    cbi5 = max(cbi1, cbi4)
    cbi6 = cbe3 + cbe7
    cbi7 = cbi5 + cbi6
    cbi8 = max(cbi0, cbi7)
    cbi9 = hj9 + cbi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbj1, cbj3, cbj4, cbj5, cbj9.
    cbj0 = cbh9 + cbi6
    cbj1 = max(cbi9, cbj0)
    cbj2 = max(v0, cf6)
    cbj3 = acd4 + caq6
    cbj4 = cbj2 + cbj3
    cbj5 = max(iw2, ml2)
    cbj6 = acd6 + caq7
    cbj7 = acd3 + car6
    cbj8 = max(cbj6, cbj7)
    cbj9 = cbj2 + cbj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbk4, cbk5, cbk6, cbk9.
    cbk0 = max(cbj3, cbj9)
    cbk1 = cbj5 + cbk0
    cbk2 = max(cbj4, cbk1)
    cbk3 = max(ec5, bhb6)
    cbk4 = cbk2 + cbk3
    cbk5 = cbj1 + cbk4
    cbk6 = e7 + cbk5
    cbk7 = cbk0 + cbk3
    cbk8 = max(cbk2, cbk7)
    cbk9 = cbj1 + cbk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbl3, cbl5, cbl6, cbl7, cbl8, cbl9.
    cbl0 = cbi8 + cbk4
    cbl1 = max(cbk9, cbl0)
    cbl2 = e7 + cbl1
    cbl3 = max(cbk5, cbl2)
    cbl4 = cf8 + cbl3
    cbl5 = max(cbk6, cbl4)
    cbl6 = ny2 + xe2
    cbl7 = max(k9, hy0)
    cbl8 = cbl6 + cbl7
    cbl9 = max(c8, oe3)

    # Sums of side lengths: s0+s5+s6+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbm1, cbm5, cbm7, cbm9.
    cbm0 = wz8 + bbu2
    cbm1 = max(j1, cbm0)
    cbm2 = ny2 + cbm1
    cbm3 = max(xe2, cbm2)
    cbm4 = cbl7 + cbm3
    cbm5 = max(cbl6, cbm4)
    cbm6 = cbl9 + cbm5
    cbm7 = max(cbl8, cbm6)
    cbm8 = s0 + cr7
    cbm9 = max(dr1, cbm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbn0, cbn1, cbn3, cbn4, cbn5, cbn6, cbn7, cbn8, cbn9.
    cbn0 = max(k9, avq2)
    cbn1 = max(cq4, bha4)
    cbn2 = rt6 + cbn1
    cbn3 = max(kp8, cbn2)
    cbn4 = ac5 + cbn3
    cbn5 = j1 + cbn4
    cbn6 = acb5 + cbn5
    cbn7 = cbn0 + cbn6
    cbn8 = cbm9 + cbn7
    cbn9 = ac5 + cbn1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbo0, cbo1, cbo9.
    cbo0 = max(cbn3, cbn9)
    cbo1 = j1 + cbo0
    cbo2 = bze5 + cbn4
    cbo3 = max(cbo1, cbo2)
    cbo4 = acb5 + cbo3
    cbo5 = max(cbn5, cbo4)
    cbo6 = cbn0 + cbo5
    cbo7 = max(cbn6, cbo6)
    cbo8 = cbm9 + cbo7
    cbo9 = max(cbn7, cbo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbp2, cbp6, cbp8, cbp9.
    cbp0 = abq0 + cbo9
    cbp1 = max(cbn8, cbp0)
    cbp2 = cbm7 + cbp1
    cbp3 = cbm5 + cbp1
    cbp4 = cbm7 + cbo9
    cbp5 = max(cbp3, cbp4)
    cbp6 = max(aeg8, bzp3)
    cbp7 = cbp5 + cbp6
    cbp8 = max(cbp2, cbp7)
    cbp9 = mw1 + cbp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbq1, cbq2, cbq3, cbq4, cbq5, cbq6, cbq8, cbq9.
    cbq0 = cbp2 + cbp6
    cbq1 = max(cbp9, cbq0)
    cbq2 = max(mh9, bbw6)
    cbq3 = bvf4 + cbq2
    cbq4 = bel3 + cbq3
    cbq5 = gq2 + cbq4
    cbq6 = max(if7, kx6)
    cbq7 = bek9 + cbq6
    cbq8 = max(j1, cbq7)
    cbq9 = axi7 + cbq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbr0, cbr9.
    cbr0 = cbq5 + cbq9
    cbr1 = max(bvf4, cbq2)
    cbr2 = bel3 + cbr1
    cbr3 = bel1 + cbq3
    cbr4 = max(cbr2, cbr3)
    cbr5 = gq2 + cbr4
    cbr6 = max(fj2, bzy1)
    cbr7 = cbq4 + cbr6
    cbr8 = max(cbr5, cbr7)
    cbr9 = cbq9 + cbr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbt2, cbt7, cbt8, cbt9.
    cbt0 = axi7 + cbq6
    cbt1 = axi2 + cbq8
    cbt2 = max(cbt0, cbt1)
    cbt3 = cbq5 + cbt2
    cbt4 = max(cbr9, cbt3)
    cbt5 = iw2 + cbt4
    cbt6 = max(cbr0, cbt5)
    cbt7 = bcn7 + cbt6
    cbt8 = bbm8 + cbt6
    cbt9 = bcn7 + cbt4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbu0, cbu2, cbu3, cbu4, cbu7, cbu8, cbu9.
    cbu0 = max(cbt8, cbt9)
    cbu1 = be8 + cbu0
    cbu2 = max(cbt7, cbu1)
    cbu3 = cbq1 + cbu2
    cbu4 = max(il5, afu5)
    cbu5 = ayd5 + cbu4
    cbu6 = l3 + ayd5
    cbu7 = max(ayb9, cbu6)
    cbu8 = max(cbu5, cbu7)
    cbu9 = wn0 + cbu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbv1, cbv2, cbv5, cbv6, cbv8, cbv9.
    cbv0 = cbu4 + cbu7
    cbv1 = max(cbu9, cbv0)
    cbv2 = max(ew7, abt8)
    cbv3 = max(mh9, cbv2)
    cbv4 = bbq7 + cbv3
    cbv5 = max(bbp9, cbv4)
    cbv6 = cbv1 + cbv5
    cbv7 = ml3 + cbo0
    cbv8 = max(cbn4, cbv7)
    cbv9 = j1 + cbv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbw1, cbw2, cbw6, cbw9.
    cbw0 = cbv6 + cbv9
    cbw1 = cbu3 + cbw0
    cbw2 = max(gl7, gq9)
    cbw3 = cbq1 + cbu0
    cbw4 = cbp8 + cbu2
    cbw5 = max(cbw3, cbw4)
    cbw6 = cbw0 + cbw5
    cbw7 = bbq7 + cbv1
    cbw8 = cbu8 + cbv5
    cbw9 = max(cbw7, cbw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbx6, cbx8, cbx9.
    cbx0 = cbv9 + cbw9
    cbx1 = bbm5 + cbv8
    cbx2 = max(cbo1, cbx1)
    cbx3 = cbv6 + cbx2
    cbx4 = max(cbx0, cbx3)
    cbx5 = cbu3 + cbx4
    cbx6 = max(cbw6, cbx5)
    cbx7 = cbw2 + cbx6
    cbx8 = max(cbw1, cbx7)
    cbx9 = cbl5 + cbx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cby1, cby8, cby9.
    cby0 = cbd8 + cbx9
    cby1 = bzy0 + cby0
    cby2 = bzr8 + bzx9
    cby3 = bzv5 + bzx8
    cby4 = bzv9 + bzx5
    cby5 = max(cby3, cby4)
    cby6 = bzt0 + cby5
    cby7 = max(cby2, cby6)
    cby8 = cby0 + cby7
    cby9 = cbl5 + cbx6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cbz6, cbz8, cbz9.
    cbz0 = cbl3 + cbx8
    cbz1 = max(cby9, cbz0)
    cbz2 = cbd8 + cbz1
    cbz3 = cbd5 + cbx9
    cbz4 = max(cbz2, cbz3)
    cbz5 = bzy0 + cbz4
    cbz6 = max(cby8, cbz5)
    cbz7 = cd6 + cbz6
    cbz8 = max(cby1, cbz7)
    cbz9 = max(r9, aa7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cca1, cca2, cca4, cca7, cca8, cca9.
    cca0 = bbm8 + cbz9
    cca1 = max(j1, cca0)
    cca2 = max(jh9, ava5)
    cca3 = max(mi5, ada3)
    cca4 = max(yu3, cca3)
    cca5 = max(cca2, cca4)
    cca6 = ml2 + cca5
    cca7 = max(j1, cca6)
    cca8 = r9 + cca7
    cca9 = r9 + cca5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccb0, ccb2, ccb3, ccb5, ccb8, ccb9.
    ccb0 = max(cca7, cca9)
    ccb1 = fc5 + ccb0
    ccb2 = max(cca8, ccb1)
    ccb3 = j1 + abi9
    ccb4 = max(ft4, aux2)
    ccb5 = max(bcc1, ccb4)
    ccb6 = max(oy1, ccb5)
    ccb7 = abi9 + ccb6
    ccb8 = max(j1, ccb7)
    ccb9 = nc1 + ccb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccc0, ccc2, ccc4, ccc5, ccc7, ccc8, ccc9.
    ccc0 = max(ccb3, ccb9)
    ccc1 = bwc0 + bxp3
    ccc2 = max(j1, ccc1)
    ccc3 = aj4 + ccc2
    ccc4 = max(bxp4, ccc3)
    ccc5 = byn0 + ccc4
    ccc6 = ccc0 + ccc5
    ccc7 = ccb2 + ccc6
    ccc8 = cca1 + ccc7
    ccc9 = ccb0 + ccc6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccd2, ccd7, ccd8, ccd9.
    ccd0 = byn0 + ccc2
    ccd1 = byo2 + ccc4
    ccd2 = max(ccd0, ccd1)
    ccd3 = ccc0 + ccd2
    ccd4 = ccb8 + ccc5
    ccd5 = max(ccd3, ccd4)
    ccd6 = ccb2 + ccd5
    ccd7 = max(ccc9, ccd6)
    ccd8 = j1 + cbz9
    ccd9 = gx0 + cca1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cce5, cce6, cce8, cce9.
    cce0 = max(ccd8, ccd9)
    cce1 = ccd7 + cce0
    cce2 = max(ccc8, cce1)
    cce3 = max(fc5, bkc7)
    cce4 = max(bpk7, cce3)
    cce5 = bhd9 + cce4
    cce6 = cce2 + cce5
    cce7 = max(bhd9, cce4)
    cce8 = ccc7 + cce0
    cce9 = cce7 + cce8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccf0, ccf3, ccf4, ccf5, ccf7, ccf9.
    ccf0 = max(cce6, cce9)
    ccf1 = am8 + ccf0
    ccf2 = cce5 + cce8
    ccf3 = max(ccf1, ccf2)
    ccf4 = max(jf8, bee8)
    ccf5 = max(dq5, ccf4)
    ccf6 = h7 + ani0
    ccf7 = max(j5, ccf6)
    ccf8 = ec4 + ani0
    ccf9 = max(ccf7, ccf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccg2, ccg6, ccg7, ccg8, ccg9.
    ccg0 = gq2 + ccf9
    ccg1 = max(bc4, bd5)
    ccg2 = ec4 + ccf7
    ccg3 = ccg1 + ccg2
    ccg4 = max(ccg0, ccg3)
    ccg5 = aa7 + jt2
    ccg6 = max(jt0, ccg5)
    ccg7 = bhk6 + ccg6
    ccg8 = ccg4 + ccg7
    ccg9 = bhl0 + ccg6

    # Sums of side lengths: s0+s1+s2+s5+s6+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cch2, cch4, cch6, cch7, cch9.
    cch0 = jt2 + bhk6
    cch1 = max(ccg9, cch0)
    cch2 = gq2 + ccg2
    cch3 = cch1 + cch2
    cch4 = max(ccg8, cch3)
    cch5 = al5 + mp2
    cch6 = max(aj7, cch5)
    cch7 = max(ae3, bc7)
    cch8 = cch6 + cch7
    cch9 = max(j1, cch8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cci0, cci2, cci4, cci5, cci7, cci8, cci9.
    cci0 = a0 + axc1
    cci1 = do9 + cch7
    cci2 = max(aiv5, ajp1)
    cci3 = ec4 + cci2
    cci4 = max(j1, cci3)
    cci5 = max(cci1, cci4)
    cci6 = cb3 + cci5
    cci7 = max(cci0, cci6)
    cci8 = cch9 + cci7
    cci9 = cch4 + cci8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccj7, ccj8, ccj9.
    ccj0 = cch6 + cci7
    ccj1 = cch9 + cci5
    ccj2 = max(ccj0, ccj1)
    ccj3 = ccg7 + cch2
    ccj4 = anw8 + cch4
    ccj5 = max(ccj3, ccj4)
    ccj6 = ccj2 + ccj5
    ccj7 = max(cci9, ccj6)
    ccj8 = j7 + ccj7
    ccj9 = cci8 + ccj5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cck0, cck1, cck2, cck3, cck4, cck5, cck6, cck7, cck8, cck9.
    cck0 = max(ccj8, ccj9)
    cck1 = max(bee8, cbz9)
    cck2 = bzu7 + bzv3
    cck3 = cck1 + cck2
    cck4 = cck0 + cck3
    cck5 = ccf5 + cck4
    cck6 = ccf3 + cck5
    cck7 = max(be8, fc5)
    cck8 = max(bg5, cck7)
    cck9 = j1 + cck8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccl2, ccl6, ccl8, ccl9.
    ccl0 = abw8 + cck9
    ccl1 = abw6 + cck9
    ccl2 = zh3 + cck7
    ccl3 = ccb5 + cck8
    ccl4 = max(ccl2, ccl3)
    ccl5 = abw8 + ccl4
    ccl6 = max(ccl1, ccl5)
    ccl7 = abx1 + ccl6
    ccl8 = max(ccl0, ccl7)
    ccl9 = h7 + ow0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccm0, ccm1, ccm2, ccm4, ccm5, ccm6, ccm9.
    ccm0 = max(j1, ccl9)
    ccm1 = cal8 + ccm0
    ccm2 = ccl8 + ccm1
    ccm3 = mw1 + abg9
    ccm4 = max(abh1, ccm3)
    ccm5 = abw8 + aco5
    ccm6 = j1 + ccm5
    ccm7 = abw6 + aco5
    ccm8 = max(abw8, ccm7)
    ccm9 = j1 + ccm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccn1, ccn3, ccn5, ccn9.
    ccn0 = cca4 + ccm5
    ccn1 = max(ccm9, ccn0)
    ccn2 = ml2 + ccn1
    ccn3 = max(ccm6, ccn2)
    ccn4 = max(jf8, bdw0)
    ccn5 = abv7 + ccn4
    ccn6 = abv6 + car7
    ccn7 = max(j1, ccn6)
    ccn8 = ccn4 + ccn7
    ccn9 = max(abv7, ccn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cco1, cco2, cco3, cco5, cco6, cco7, cco8, cco9.
    cco0 = qr6 + ccn9
    cco1 = max(ccn5, cco0)
    cco2 = ccn3 + cco1
    cco3 = ccm4 + cco2
    cco4 = uz9 + bym6
    cco5 = max(bym9, cco4)
    cco6 = bmz0 + cco5
    cco7 = cco3 + cco6
    cco8 = ccm2 + cco7
    cco9 = bmz0 + bym6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccp1, ccp2, ccp9.
    ccp0 = bmz6 + cco5
    ccp1 = max(cco9, ccp0)
    ccp2 = cco3 + ccp1
    ccp3 = ccn3 + ccn9
    ccp4 = ccn1 + cco1
    ccp5 = max(ccp3, ccp4)
    ccp6 = ccm4 + ccp5
    ccp7 = abg9 + cco2
    ccp8 = max(ccp6, ccp7)
    ccp9 = cco6 + ccp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccq9.
    ccq0 = max(ccp2, ccp9)
    ccq1 = ccm2 + ccq0
    ccq2 = cau2 + ccm0
    ccq3 = ow0 + cal8
    ccq4 = max(ccq2, ccq3)
    ccq5 = ccl8 + ccq4
    ccq6 = ccl6 + ccm1
    ccq7 = max(ccq5, ccq6)
    ccq8 = cco7 + ccq7
    ccq9 = max(ccq1, ccq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccr1, ccr4, ccr7, ccr8, ccr9.
    ccr0 = cbg5 + ccq9
    ccr1 = max(cco8, ccr0)
    ccr2 = fz6 + ccr1
    ccr3 = cbg5 + cco8
    ccr4 = max(ccr2, ccr3)
    ccr5 = bzd2 + cbg5
    ccr6 = max(bzc6, ccr5)
    ccr7 = ccr4 + ccr6
    ccr8 = bzc6 + cbg5
    ccr9 = r9 + ccr6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cct2, cct5, cct7, cct8, cct9.
    cct0 = max(ccr8, ccr9)
    cct1 = ccr1 + cct0
    cct2 = max(ccr7, cct1)
    cct3 = bg5 + cct2
    cct4 = ccr4 + cct0
    cct5 = max(cct3, cct4)
    cct6 = wh6 + wn3
    cct7 = max(ccg6, cct6)
    cct8 = j1 + cct7
    cct9 = jl9 + jt3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccu2, ccu4, ccu6, ccu9.
    ccu0 = max(fu6, bbp1)
    ccu1 = cct7 + ccu0
    ccu2 = max(cct9, ccu1)
    ccu3 = ew7 + ccu2
    ccu4 = max(cct8, ccu3)
    ccu5 = mj1 + oi9
    ccu6 = max(oj3, ccu5)
    ccu7 = mw1 + ccu6
    ccu8 = mj1 + oj3
    ccu9 = max(ccu7, ccu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccv0, ccv5, ccv8, ccv9.
    ccv0 = ccu4 + ccu9
    ccv1 = vu4 + bbj7
    ccv2 = max(bo2, ccv1)
    ccv3 = aba1 + ccv2
    ccv4 = bbj7 + byi1
    ccv5 = max(ccv3, ccv4)
    ccv6 = fc5 + ccv5
    ccv7 = byi1 + ccv2
    ccv8 = max(ccv6, ccv7)
    ccv9 = max(j1, ccl2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccw0, ccw1, ccw3, ccw7, ccw9.
    ccw0 = e7 + zu2
    ccw1 = ccv9 + ccw0
    ccw2 = ccv8 + ccw1
    ccw3 = ccv0 + ccw2
    ccw4 = ccu4 + ccu6
    ccw5 = ccu2 + ccu9
    ccw6 = max(ccw4, ccw5)
    ccw7 = ccw2 + ccw6
    ccw8 = e7 + vj7
    ccw9 = max(zu2, ccw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccx7, ccx9.
    ccx0 = ccv9 + ccw9
    ccx1 = zh3 + ccw0
    ccx2 = max(ccx0, ccx1)
    ccx3 = ccv8 + ccx2
    ccx4 = ccv5 + ccw1
    ccx5 = max(ccx3, ccx4)
    ccx6 = ccv0 + ccx5
    ccx7 = max(ccw7, ccx6)
    ccx8 = gl7 + ccx7
    ccx9 = max(ccw3, ccx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccy0, ccy1, ccy2, ccy3, ccy6, ccy7, ccy8, ccy9.
    ccy0 = cct5 + ccx9
    ccy1 = max(q9, aox9)
    ccy2 = max(p4, ri5)
    ccy3 = max(ec5, aap5)
    ccy4 = max(bkb6, bvx9)
    ccy5 = max(og6, bkb6)
    ccy6 = ccy4 + ccy5
    ccy7 = j1 + ccy6
    ccy8 = ace1 + ccy7
    ccy9 = ccy3 + ccy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ccz8, ccz9.
    ccz0 = bkb6 + bxy5
    ccz1 = bkb6 + ccz0
    ccz2 = max(yu2, cca2)
    ccz3 = ccy6 + ccz2
    ccz4 = max(ccz1, ccz3)
    ccz5 = ace1 + ccz4
    ccz6 = max(ccy7, ccz5)
    ccz7 = ccy3 + ccz6
    ccz8 = max(ccy8, ccz7)
    ccz9 = fc9 + ccz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cda5, cda8, cda9.
    cda0 = max(ccy9, ccz9)
    cda1 = bwc0 + cda0
    cda2 = bj3 + bwc0
    cda3 = max(bwc2, cda2)
    cda4 = ccz8 + cda3
    cda5 = max(cda1, cda4)
    cda6 = ccy2 + cda5
    cda7 = cda0 + cda3
    cda8 = max(cda6, cda7)
    cda9 = nc1 + ye6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdb2, cdb3, cdb9.
    cdb0 = max(ye8, cda9)
    cdb1 = caq6 + cdb0
    cdb2 = aab7 + cdb1
    cdb3 = cda8 + cdb2
    cdb4 = ye6 + caq6
    cdb5 = caq4 + cdb0
    cdb6 = max(cdb4, cdb5)
    cdb7 = aab7 + cdb6
    cdb8 = max(cdb1, cdb7)
    cdb9 = cda8 + cdb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdc6, cdc9.
    cdc0 = cda5 + cdb2
    cdc1 = max(cdb9, cdc0)
    cdc2 = fz6 + cdc1
    cdc3 = max(cdb3, cdc2)
    cdc4 = max(bj3, ue0)
    cdc5 = cdc1 + cdc4
    cdc6 = max(cdc3, cdc5)
    cdc7 = ccy1 + cdc6
    cdc8 = cdc3 + cdc4
    cdc9 = max(cdc7, cdc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdd5, cdd6, cdd9.
    cdd0 = fc7 + awj3
    cdd1 = fc7 + awj1
    cdd2 = acu9 + awj3
    cdd3 = max(cdd1, cdd2)
    cdd4 = aur1 + cdd3
    cdd5 = max(cdd0, cdd4)
    cdd6 = r6 + cdd5
    cdd7 = t9 + cdd5
    cdd8 = aur1 + cdd0
    cdd9 = max(cdd7, cdd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cde0, cde1, cde3, cde5, cde6, cde7, cde8, cde9.
    cde0 = max(cdd6, cdd9)
    cde1 = max(yu5, cab2)
    cde2 = nc1 + cde1
    cde3 = max(j1, cde2)
    cde4 = w2 + cal5
    cde5 = max(cal7, cde4)
    cde6 = bwn7 + cde5
    cde7 = bwg1 + cde6
    cde8 = cde3 + cde7
    cde9 = max(cm5, hl4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdf1, cdf2, cdf3, cdf5, cdf6, cdf7, cdf8, cdf9.
    cdf0 = aj4 + acd6
    cdf1 = max(acd3, cdf0)
    cdf2 = ccf4 + cdf1
    cdf3 = cde9 + cdf2
    cdf4 = h7 + aan8
    cdf5 = max(aan2, cdf4)
    cdf6 = avc2 + cdf5
    cdf7 = cdf3 + cdf6
    cdf8 = cde8 + cdf7
    cdf9 = cde0 + cdf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdg4, cdg8, cdg9.
    cdg0 = jq1 + cde5
    cdg1 = bwn7 + cal5
    cdg2 = max(cdg0, cdg1)
    cdg3 = bwg1 + cdg2
    cdg4 = max(cde6, cdg3)
    cdg5 = cde3 + cdg4
    cdg6 = cde1 + cde7
    cdg7 = max(cdg5, cdg6)
    cdg8 = cdf7 + cdg7
    cdg9 = aan8 + avc2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdh9.
    cdh0 = avj9 + cdf5
    cdh1 = max(cdg9, cdh0)
    cdh2 = cdf3 + cdh1
    cdh3 = acd6 + ccf4
    cdh4 = max(cdf1, cdh3)
    cdh5 = cde9 + cdh4
    cdh6 = max(cdf2, cdh5)
    cdh7 = cdf6 + cdh6
    cdh8 = max(cdh2, cdh7)
    cdh9 = cde8 + cdh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdi5, cdi8, cdi9.
    cdi0 = max(cdg8, cdh9)
    cdi1 = r6 + cdd9
    cdi2 = e7 + cde0
    cdi3 = max(cdi1, cdi2)
    cdi4 = cdi0 + cdi3
    cdi5 = max(cdf9, cdi4)
    cdi6 = fz6 + cdi5
    cdi7 = cdf8 + cdi3
    cdi8 = max(cdi6, cdi7)
    cdi9 = cdc9 + cdi8

    # Sums of side lengths: s0+s1+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdj0, cdj2, cdj3, cdj4, cdj5, cdj6, cdj8, cdj9.
    cdj0 = max(if6, azv9)
    cdj1 = gl7 + ayb2
    cdj2 = max(ayb5, cdj1)
    cdj3 = max(ye5, ape7)
    cdj4 = max(ad4, dk6)
    cdj5 = max(bd5, cr4)
    cdj6 = s9 + r6
    cdj7 = cdj5 + cdj6
    cdj8 = max(abn8, cdj7)
    cdj9 = da1 + cdj5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdk1, cdk4, cdk6, cdk8, cdk9.
    cdk0 = max(abn8, cdj9)
    cdk1 = cdj8 + cdk0
    cdk2 = cdj4 + cdk1
    cdk3 = ab1 + cdj4
    cdk4 = max(dk3, cdk3)
    cdk5 = max(cdj8, cdk0)
    cdk6 = cdj5 + cdk5
    cdk7 = cdk4 + cdk6
    cdk8 = max(cdk2, cdk7)
    cdk9 = cv8 + cdk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdl0, cdl1, cdl2, cdl3, cdl5, cdl7, cdl8, cdl9.
    cdl0 = cdk1 + cdk4
    cdl1 = max(cdk9, cdl0)
    cdl2 = og6 + aur1
    cdl3 = bfa0 + cdl2
    cdl4 = awg3 + bfa0
    cdl5 = max(cdl2, cdl4)
    cdl6 = amn6 + cdl5
    cdl7 = max(cdl3, cdl6)
    cdl8 = cdl1 + cdl7
    cdl9 = cdj3 + cdl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdm0, cdm3, cdm4, cdm6, cdm7, cdm9.
    cdm0 = max(o6, pl2)
    cdm1 = it1 + cdm0
    cdm2 = dw0 + cdm0
    cdm3 = max(atm1, cdm2)
    cdm4 = max(cdm1, cdm3)
    cdm5 = azd5 + cdj5
    cdm6 = max(fd0, cdm5)
    cdm7 = cdm4 + cdm6
    cdm8 = ld8 + axe4
    cdm9 = max(lb6, cdm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdn1, cdn7, cdn8, cdn9.
    cdn0 = cdm7 + cdm9
    cdn1 = cdl9 + cdn0
    cdn2 = cdl1 + cdl5
    cdn3 = cdk8 + cdl7
    cdn4 = max(cdn2, cdn3)
    cdn5 = cdj3 + cdn4
    cdn6 = max(cdl8, cdn5)
    cdn7 = cdn0 + cdn6
    cdn8 = ld8 + cdm7
    cdn9 = cdj5 + cdm4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdo5, cdo7, cdo8, cdo9.
    cdo0 = cdm0 + cdm6
    cdo1 = max(cdn9, cdo0)
    cdo2 = cdm9 + cdo1
    cdo3 = max(cdn8, cdo2)
    cdo4 = cdl9 + cdo3
    cdo5 = max(cdn7, cdo4)
    cdo6 = j7 + cdo5
    cdo7 = max(cdn1, cdo6)
    cdo8 = cdj2 + cdo7
    cdo9 = cdj0 + cdo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdp0, cdp6, cdp9.
    cdp0 = cdi9 + cdo9
    cdp1 = ayb2 + cdo7
    cdp2 = cdj2 + cdo5
    cdp3 = max(cdp1, cdp2)
    cdp4 = cdj0 + cdp3
    cdp5 = max(cdo8, cdp4)
    cdp6 = cdi9 + cdp5
    cdp7 = cdc9 + cdi5
    cdp8 = cdc6 + cdi8
    cdp9 = max(cdp7, cdp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdq1, cdq3, cdq6, cdq8, cdq9.
    cdq0 = cdo9 + cdp9
    cdq1 = max(cdp6, cdq0)
    cdq2 = a8 + cdq1
    cdq3 = max(cdp0, cdq2)
    cdq4 = max(oy1, auv1)
    cdq5 = wz8 + cdq4
    cdq6 = max(cbm1, cdq5)
    cdq7 = c9 + cdq6
    cdq8 = max(xe2, cdq7)
    cdq9 = max(dw0, wh6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdr0, cdr5, cdr7, cdr8, cdr9.
    cdr0 = j1 + cdq9
    cdr1 = ajr5 + cdr0
    cdr2 = ajr5 + bzb9
    cdr3 = cdq9 + cdr2
    cdr4 = max(cdr0, cdr3)
    cdr5 = max(ajr6, cdr4)
    cdr6 = mf5 + cdr5
    cdr7 = max(cdr1, cdr6)
    cdr8 = cdq8 + cdr7
    cdr9 = bzo8 + cdr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdt8, cdt9.
    cdt0 = ccd2 + cdr9
    cdt1 = cdq8 + cdr5
    cdt2 = cdq6 + cdr7
    cdt3 = max(cdt1, cdt2)
    cdt4 = bzo8 + cdt3
    cdt5 = bzp0 + cdr8
    cdt6 = max(cdt4, cdt5)
    cdt7 = ccc5 + cdt6
    cdt8 = max(cdt0, cdt7)
    cdt9 = if6 + cdt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdu1, cdu3, cdu4, cdu6, cdu7, cdu9.
    cdu0 = ccc5 + cdr9
    cdu1 = max(cdt9, cdu0)
    cdu2 = max(aa7, oi7)
    cdu3 = max(abj1, cdu2)
    cdu4 = max(ach7, bwo1)
    cdu5 = y3 + cdu4
    cdu6 = max(j1, cdu5)
    cdu7 = j1 + cdu2
    cdu8 = yu7 + cdu2
    cdu9 = max(j1, cdu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdv4, cdv5, cdv6, cdv7, cdv9.
    cdv0 = ef9 + cdu9
    cdv1 = max(cdu7, cdv0)
    cdv2 = e7 + cde5
    cdv3 = cdv1 + cdv2
    cdv4 = cdu6 + cdv3
    cdv5 = cdu3 + cdv4
    cdv6 = cdu4 + cdv3
    cdv7 = cdu9 + cdv2
    cdv8 = max(cau1, cde5)
    cdv9 = cdv1 + cdv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdw4, cdw6, cdw7, cdw8, cdw9.
    cdw0 = max(cdv7, cdv9)
    cdw1 = cdu6 + cdw0
    cdw2 = max(cdv6, cdw1)
    cdw3 = cdu3 + cdw2
    cdw4 = max(cdv4, cdw3)
    cdw5 = qo6 + cdw4
    cdw6 = max(cdv5, cdw5)
    cdw7 = cdu1 + cdw6
    cdw8 = cdq3 + cdw7
    cdw9 = ccy0 + cdw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdx0, cdx8, cdx9.
    cdx0 = cck6 + cdw9
    cdx1 = bzv4 + cck1
    cdx2 = max(cck2, cdx1)
    cdx3 = cck0 + cdx2
    cdx4 = ccj7 + cck3
    cdx5 = max(cdx3, cdx4)
    cdx6 = ccf5 + cdx5
    cdx7 = max(cck4, cdx6)
    cdx8 = ccf3 + cdx7
    cdx9 = ccf0 + cck5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdy1, cdy8, cdy9.
    cdy0 = max(cdx8, cdx9)
    cdy1 = cdw9 + cdy0
    cdy2 = cdu1 + cdw4
    cdy3 = cdt8 + cdw6
    cdy4 = max(cdy2, cdy3)
    cdy5 = cdq3 + cdy4
    cdy6 = cdq1 + cdw7
    cdy7 = max(cdy5, cdy6)
    cdy8 = ccy0 + cdy7
    cdy9 = cct5 + ccx7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cdz5, cdz8, cdz9.
    cdz0 = cct2 + ccx9
    cdz1 = max(cdy9, cdz0)
    cdz2 = cdw8 + cdz1
    cdz3 = max(cdy8, cdz2)
    cdz4 = cck6 + cdz3
    cdz5 = max(cdy1, cdz4)
    cdz6 = b4 + cdz5
    cdz7 = max(cdx0, cdz6)
    cdz8 = cbz8 + cdz7
    cdz9 = cbz6 + cdz7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cea1, cea3, cea5, cea6, cea9.
    cea0 = cbz8 + cdz5
    cea1 = max(cdz9, cea0)
    cea2 = ac9 + cea1
    cea3 = max(cdz8, cea2)
    cea4 = max(vd3, ada5)
    cea5 = max(dw7, ob4)
    cea6 = max(cea4, cea5)
    cea7 = max(azl3, cea6)
    cea8 = aur1 + cea7
    cea9 = max(j1, cea8)

    # Sums of side lengths: s1+s2+s4+s5+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ceb0, ceb2, ceb3, ceb5, ceb7, ceb9.
    ceb0 = max(aox9, axc4)
    ceb1 = cea9 + ceb0
    ceb2 = max(awv3, ceb1)
    ceb3 = max(cg7, bch7)
    ceb4 = max(axc4, ceb3)
    ceb5 = j1 + ceb4
    ceb6 = max(oc1, avb2)
    ceb7 = s10 + of1
    ceb8 = max(ceb6, ceb7)
    ceb9 = ceb4 + ceb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cec0, cec2, cec5, cec8, cec9.
    cec0 = max(j1, ceb9)
    cec1 = mw3 + cec0
    cec2 = max(ceb5, cec1)
    cec3 = max(cm5, fa5)
    cec4 = bep0 + cec3
    cec5 = max(beo4, cec4)
    cec6 = fc5 + cec5
    cec7 = beo4 + cec3
    cec8 = max(cec6, cec7)
    cec9 = cec2 + cec8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ced7, ced9.
    ced0 = ceb2 + cec9
    ced1 = cec2 + cec5
    ced2 = cec0 + cec8
    ced3 = max(ced1, ced2)
    ced4 = awv3 + ceb0
    ced5 = max(e7, pb9)
    ced6 = ceb2 + ced5
    ced7 = max(ced4, ced6)
    ced8 = ced3 + ced7
    ced9 = max(ced0, ced8)

    # Sums of side lengths: s0+s1+s2+s3+s4+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cee2, cee5, cee6, cee8, cee9.
    cee0 = max(mw3, bch7)
    cee1 = iq6 + cee0
    cee2 = max(iq6, cee0)
    cee3 = max(h8, iv8)
    cee4 = cee2 + cee3
    cee5 = max(cee1, cee4)
    cee6 = e6 + awi8
    cee7 = max(azl2, cee6)
    cee8 = max(ad2, cee7)
    cee9 = bf8 + cee8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cef6, cef8, cef9.
    cef0 = bxe1 + cee9
    cef1 = but7 + cee9
    cef2 = max(bo0, gq9)
    cef3 = bf7 + cef2
    cef4 = max(cee8, cef3)
    cef5 = bxe1 + cef4
    cef6 = max(cef1, cef5)
    cef7 = h7 + cef6
    cef8 = max(cef0, cef7)
    cef9 = max(bxy6, byh2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ceg2, ceg6, ceg8, ceg9.
    ceg0 = max(mm0, bch7)
    ceg1 = cef9 + ceg0
    ceg2 = max(j1, ceg1)
    ceg3 = max(iw2, ri5)
    ceg4 = ceg2 + ceg3
    ceg5 = j1 + ceg0
    ceg6 = max(ceg4, ceg5)
    ceg7 = cef8 + ceg6
    ceg8 = cee5 + ceg7
    ceg9 = cee2 + ceg7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ceh4, ceh6, ceh8, ceh9.
    ceh0 = cef6 + ceg6
    ceh1 = cef8 + ceg2
    ceh2 = max(ceh0, ceh1)
    ceh3 = cee5 + ceh2
    ceh4 = max(ceg9, ceh3)
    ceh5 = gg1 + ceh4
    ceh6 = max(ceg8, ceh5)
    ceh7 = ced9 + ceh6
    ceh8 = afb8 + ceh7
    ceh9 = cec9 + ced7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cei0, cei2, cei3, cei4, cei5, cei9.
    cei0 = afb8 + ceh9
    cei1 = ceh4 + cei0
    cei2 = max(ceh8, cei1)
    cei3 = max(k9, mh9)
    cei4 = ov5 + cei3
    cei5 = max(cq4, aim4)
    cei6 = ov4 + cei5
    cei7 = max(j1, cei6)
    cei8 = cei3 + cei7
    cei9 = max(ov5, cei8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cej1, cej2, cej4, cej6, cej7, cej8, cej9.
    cej0 = gv8 + cei9
    cej1 = max(cei4, cej0)
    cej2 = max(oi1, yu1)
    cej3 = max(aut3, bxm9)
    cej4 = max(cej2, cej3)
    cej5 = cg7 + cej4
    cej6 = max(j1, cej5)
    cej7 = cej1 + cej6
    cej8 = of0 + azo7
    cej9 = max(ad2, of0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cek2, cek4, cek5, cek7, cek8, cek9.
    cek0 = max(cea6, cej9)
    cek1 = azo6 + cek0
    cek2 = max(j1, cek1)
    cek3 = aj4 + cek2
    cek4 = max(cej8, cek3)
    cek5 = max(vd3, avb7)
    cek6 = bd2 + cek5
    cek7 = max(j1, cek6)
    cek8 = bwl7 + cek7
    cek9 = cek4 + cek8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cel0, cel1, cel2, cel9.
    cel0 = cej7 + cek9
    cel1 = ae3 + cel0
    cel2 = cei2 + cel1
    cel3 = awj1 + cek7
    cel4 = bwl7 + cek5
    cel5 = max(cel3, cel4)
    cel6 = cek4 + cel5
    cel7 = cek2 + cek8
    cel8 = max(cel6, cel7)
    cel9 = cej7 + cel8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cem7, cem9.
    cem0 = cej1 + cej4
    cem1 = cei9 + cej6
    cem2 = max(cem0, cem1)
    cem3 = cek9 + cem2
    cem4 = max(cel9, cem3)
    cem5 = ae3 + cem4
    cem6 = max(cel0, cem5)
    cem7 = ceh6 + cei0
    cem8 = cem6 + cem7
    cem9 = max(cel2, cem8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cen2, cen3, cen4, cen5, cen7, cen9.
    cen0 = av8 + cem9
    cen1 = cel1 + cem7
    cen2 = max(cen0, cen1)
    cen3 = iq7 + aur1
    cen4 = mw3 + cen3
    cen5 = max(am4, bo3)
    cen6 = ir1 + aur1
    cen7 = max(iq7, cen6)
    cen8 = mw3 + cen7
    cen9 = max(cen3, cen8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ceo1, ceo4, ceo7, ceo9.
    ceo0 = cen5 + cen9
    ceo1 = max(cen4, ceo0)
    ceo2 = ld8 + ceo1
    ceo3 = cdm9 + cen9
    ceo4 = max(ceo2, ceo3)
    ceo5 = og4 + byh7
    ceo6 = max(rf3, ceo5)
    ceo7 = iq6 + ceo6
    ceo8 = iq6 + byh7
    ceo9 = max(ceo6, ceo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cep1, cep2, cep3, cep4, cep5, cep6, cep9.
    cep0 = it1 + ceo9
    cep1 = max(ceo7, cep0)
    cep2 = max(it1, nz9)
    cep3 = max(op4, cep2)
    cep4 = cep1 + cep3
    cep5 = aqr5 + azd8
    cep6 = awd5 + cep5
    cep7 = lg2 + cdl0
    cep8 = lg7 + cdk8
    cep9 = max(cep7, cep8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ceq0, ceq3, ceq4, ceq8, ceq9.
    ceq0 = max(aj5, ij1)
    ceq1 = bx4 + ceq0
    ceq2 = max(dj3, ceq1)
    ceq3 = j5 + ceq2
    ceq4 = cep9 + ceq3
    ceq5 = j5 + ceq0
    ceq6 = azd6 + ceq2
    ceq7 = max(ceq5, ceq6)
    ceq8 = lg7 + cdl0
    ceq9 = ceq7 + ceq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cer0, cer3, cer4, cer5, cer6, cer7, cer9.
    cer0 = max(ceq4, ceq9)
    cer1 = cv8 + cer0
    cer2 = ceq3 + ceq8
    cer3 = max(cer1, cer2)
    cer4 = awj3 + cer3
    cer5 = cep6 + cer4
    cer6 = cep4 + cer5
    cer7 = ceo4 + cer6
    cer8 = aqr5 + azd6
    cer9 = max(azd8, cer8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cet5, cet8, cet9.
    cet0 = awd5 + cer9
    cet1 = max(cep5, cet0)
    cet2 = cer4 + cet1
    cet3 = awj3 + cer0
    cet4 = awj1 + cer3
    cet5 = max(cet3, cet4)
    cet6 = cep6 + cet5
    cet7 = max(cet2, cet6)
    cet8 = cep4 + cet7
    cet9 = ceo9 + cep3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ceu5, ceu8, ceu9.
    ceu0 = max(cep1, cet9)
    ceu1 = cer5 + ceu0
    ceu2 = max(cet8, ceu1)
    ceu3 = cdm9 + ceo1
    ceu4 = ceu2 + ceu3
    ceu5 = max(cer7, ceu4)
    ceu6 = j7 + ceu5
    ceu7 = cer6 + ceu3
    ceu8 = max(ceu6, ceu7)
    ceu9 = cen2 + ceu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cev5, cev8, cev9.
    cev0 = cem9 + ceu8
    cev1 = cen2 + ceu5
    cev2 = max(cev0, cev1)
    cev3 = max(gl7, mw3)
    cev4 = cev2 + cev3
    cev5 = max(ceu9, cev4)
    cev6 = amd9 + cev5
    cev7 = ceu9 + cev3
    cev8 = max(cev6, cev7)
    cev9 = cea3 + cev8

    # Sums of side lengths: s0+s1+s3+s5+s7+s8+s9, s3+s5+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cew0, cew1, cew2, cew3, cew5, cew6, cew7, cew8, cew9.
    cew0 = aj3 + pr9
    cew1 = max(ol8, rx0)
    cew2 = max(cew0, cew1)
    cew3 = max(kl2, awj0)
    cew4 = e7 + cew3
    cew5 = max(j1, cew4)
    cew6 = max(abt8, ayx0)
    cew7 = j1 + cew6
    cew8 = s7 + dg1
    cew9 = max(ac5, cew8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cex1, cex6, cex8, cex9.
    cex0 = cew7 + cew9
    cex1 = max(ox7, byl5)
    cex2 = max(oi1, cex1)
    cex3 = cew6 + cex2
    cex4 = max(j1, cex3)
    cex5 = cew9 + cex4
    cex6 = max(cew7, cex5)
    cex7 = au2 + cex6
    cex8 = max(cex0, cex7)
    cex9 = cew5 + cex8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cey5, cey7, cey9.
    cey0 = cew2 + cex9
    cey1 = cew5 + cex6
    cey2 = cew3 + cex8
    cey3 = max(cey1, cey2)
    cey4 = no3 + cew2
    cey5 = max(j1, cey4)
    cey6 = cey3 + cey5
    cey7 = max(cey0, cey6)
    cey8 = max(k8, adf5)
    cey9 = max(h9, cey8)

    # Sums of side lengths: s0+s1+s3+s4+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cez0, cez1, cez3, cez4, cez6, cez8, cez9.
    cez0 = max(hh1, pk3)
    cez1 = max(cex1, cez0)
    cez2 = gv8 + cez1
    cez3 = max(j1, cez2)
    cez4 = max(fu6, bvp3)
    cez5 = cf7 + cez4
    cez6 = max(j1, cez5)
    cez7 = d3 + cr4
    cez8 = max(ajo5, cez7)
    cez9 = max(awz4, cez8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfa0, cfa1, cfa2, cfa4, cfa5, cfa6, cfa7, cfa8, cfa9.
    cfa0 = fc5 + cez9
    cfa1 = cez6 + cfa0
    cfa2 = cez3 + cfa1
    cfa3 = bvb0 + bze1
    cfa4 = max(j1, cfa3)
    cfa5 = buu0 + cfa4
    cfa6 = cfa2 + cfa5
    cfa7 = cey9 + cfa6
    cfa8 = max(o0, w2)
    cfa9 = max(er9, bbw6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfb0, cfb1, cfb6, cfb7, cfb9.
    cfb0 = cfa8 + cfa9
    cfb1 = j1 + cfb0
    cfb2 = ad7 + cfb0
    cfb3 = max(cfa8, cfa9)
    cfb4 = j1 + cfb3
    cfb5 = vj8 + cfb0
    cfb6 = max(cfb4, cfb5)
    cfb7 = max(cfb2, cfb6)
    cfb8 = bwn3 + cfb7
    cfb9 = max(cfb1, cfb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfc0, cfc1, cfc2, cfc3, cfc9.
    cfc0 = cef8 + cfb9
    cfc1 = max(og4, bbw6)
    cfc2 = j1 + cfc1
    cfc3 = bze1 + cfc2
    cfc4 = max(oh1, xd6)
    cfc5 = max(buz6, cfc4)
    cfc6 = cfc1 + cfc5
    cfc7 = max(j1, cfc6)
    cfc8 = bze1 + cfc7
    cfc9 = max(cfc2, cfc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfd1, cfd2, cfd3, cfd4, cfd5, cfd6, cfd8, cfd9.
    cfd0 = dk4 + cfc9
    cfd1 = max(cfc3, cfd0)
    cfd2 = max(y3, go9)
    cfd3 = max(mz7, ri5)
    cfd4 = max(abq0, cfd3)
    cfd5 = max(e7, w2)
    cfd6 = max(ac5, cd6)
    cfd7 = cfd5 + cfd6
    cfd8 = max(cv1, cfd7)
    cfd9 = cfd4 + cfd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfe0, cfe1, cfe2, cfe3, cfe4, cfe5, cfe6, cfe9.
    cfe0 = cfd2 + cfd9
    cfe1 = max(mb0, abj2)
    cfe2 = cew5 + cfe1
    cfe3 = cfe0 + cfe2
    cfe4 = cfd1 + cfe3
    cfe5 = cfc0 + cfe4
    cfe6 = cfa7 + cfe5
    cfe7 = buu0 + bvb0
    cfe8 = but7 + cfa4
    cfe9 = max(cfe7, cfe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cff9.
    cff0 = cfa2 + cfe9
    cff1 = cez1 + cfa1
    cff2 = cez6 + cez8
    cff3 = cez4 + cfa0
    cff4 = max(cff2, cff3)
    cff5 = cez3 + cff4
    cff6 = max(cff1, cff5)
    cff7 = cfa5 + cff6
    cff8 = max(cff0, cff7)
    cff9 = cey9 + cff8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfg1, cfg5, cfg6, cfg9.
    cfg0 = max(cfa6, cff9)
    cfg1 = cfe5 + cfg0
    cfg2 = cef8 + cfb7
    cfg3 = cef6 + cfb9
    cfg4 = max(cfg2, cfg3)
    cfg5 = cfe4 + cfg4
    cfg6 = cfc9 + cfe3
    cfg7 = cfd4 + cfd6
    cfg8 = max(cfd8, cfg7)
    cfg9 = cfd2 + cfg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfh9.
    cfh0 = max(cfd9, cfg9)
    cfh1 = cfe2 + cfh0
    cfh2 = cew3 + cfe1
    cfh3 = max(cew5, cfh2)
    cfh4 = cfe0 + cfh3
    cfh5 = max(cfh1, cfh4)
    cfh6 = cfd1 + cfh5
    cfh7 = max(cfg6, cfh6)
    cfh8 = cfc0 + cfh7
    cfh9 = max(cfg5, cfh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfi3, cfi7, cfi9.
    cfi0 = cfa7 + cfh9
    cfi1 = max(cfg1, cfi0)
    cfi2 = ay0 + cfi1
    cfi3 = max(cfe6, cfi2)
    cfi4 = cey7 + cfi3
    cfi5 = cex9 + cey5
    cfi6 = cv2 + cey7
    cfi7 = max(cfi5, cfi6)
    cfi8 = cfi1 + cfi7
    cfi9 = max(cfi4, cfi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfj1, cfj3, cfj6, cfj8, cfj9.
    cfj0 = max(d7, abu0)
    cfj1 = cew8 + cfj0
    cfj2 = cen3 + cfj1
    cfj3 = max(cew8, cfj0)
    cfj4 = cen3 + cfj3
    cfj5 = cen7 + cfj1
    cfj6 = max(cfj4, cfj5)
    cfj7 = la7 + cfj6
    cfj8 = max(cfj2, cfj7)
    cfj9 = cep2 + cfj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfk0, cfk5, cfk7, cfk8, cfk9.
    cfk0 = cer4 + cfj9
    cfk1 = ab9 + ayc0
    cfk2 = max(j1, cfk1)
    cfk3 = hj3 + cfk2
    cfk4 = hj3 + ayc0
    cfk5 = max(cfk2, cfk4)
    cfk6 = aeq9 + cfk5
    cfk7 = max(cfk3, cfk6)
    cfk8 = hk4 + cfk7
    cfk9 = ly0 + awg3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfl0, cfl1, cfl4, cfl6, cfl8, cfl9.
    cfl0 = max(j1, cfk9)
    cfl1 = cfk8 + cfl0
    cfl2 = awg3 + cfk8
    cfl3 = hk4 + cfk5
    cfl4 = max(cfk7, cfl3)
    cfl5 = cfl0 + cfl4
    cfl6 = max(cfl2, cfl5)
    cfl7 = aeq9 + cfl6
    cfl8 = max(cfl1, cfl7)
    cfl9 = max(ac5, bm5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfm2, cfm4, cfm7, cfm8, cfm9.
    cfm0 = at8 + cfl9
    cfm1 = max(bvh9, cfm0)
    cfm2 = avx7 + cfm1
    cfm3 = avx7 + cfl9
    cfm4 = max(cfm1, cfm3)
    cfm5 = max(dk4, and6)
    cfm6 = cfm4 + cfm5
    cfm7 = max(cfm2, cfm6)
    cfm8 = it1 + cfm7
    cfm9 = cfm2 + cfm5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfn0, cfn1, cfn2, cfn4, cfn5, cfn6, cfn8, cfn9.
    cfn0 = max(cfm8, cfm9)
    cfn1 = max(dg4, azp4)
    cfn2 = max(dw4, gl7)
    cfn3 = h7 + cfn2
    cfn4 = max(dj3, cfn3)
    cfn5 = cfn1 + cfn4
    cfn6 = max(dd4, aqv7)
    cfn7 = ae3 + cfn6
    cfn8 = max(wc1, cfn7)
    cfn9 = cfn5 + cfn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfo2, cfo4, cfo5, cfo7, cfo8, cfo9.
    cfo0 = cfn5 + cfn6
    cfo1 = cfn1 + cfn2
    cfo2 = max(cfn4, cfo1)
    cfo3 = cfn8 + cfo2
    cfo4 = max(cfo0, cfo3)
    cfo5 = max(ab0, ae3)
    cfo6 = cfo4 + cfo5
    cfo7 = max(cfn9, cfo6)
    cfo8 = aj5 + cfo7
    cfo9 = cfn9 + cfo5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfp0, cfp1, cfp2, cfp5, cfp7, cfp8, cfp9.
    cfp0 = max(cfo8, cfo9)
    cfp1 = cfn0 + cfp0
    cfp2 = cfl8 + cfp1
    cfp3 = cdk1 + ceq0
    cfp4 = bt6 + ceq0
    cfp5 = max(dj3, cfp4)
    cfp6 = cdk6 + cfp5
    cfp7 = max(cfp3, cfp6)
    cfp8 = ar2 + bhg9
    cfp9 = cdk4 + cfp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfq3, cfq5, cfq7, cfq8, cfq9.
    cfq0 = cdj4 + cfp8
    cfq1 = max(ar2, bhg9)
    cfq2 = cdk4 + cfq1
    cfq3 = max(cfq0, cfq2)
    cfq4 = ab1 + cfq3
    cfq5 = max(cfp9, cfq4)
    cfq6 = ee3 + cfq1
    cfq7 = max(cfp8, cfq6)
    cfq8 = bt6 + cfq7
    cfq9 = bt6 + cfq1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfr3, cfr4, cfr8, cfr9.
    cfr0 = max(cfq7, cfq9)
    cfr1 = ayg2 + cfr0
    cfr2 = max(cfq8, cfr1)
    cfr3 = cfq5 + cfr2
    cfr4 = cfp7 + cfr3
    cfr5 = cfq5 + cfr0
    cfr6 = cfq3 + cfr2
    cfr7 = max(cfr5, cfr6)
    cfr8 = cdk1 + cfp5
    cfr9 = cfr7 + cfr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cft0, cft3, cft4, cft5, cft6, cft7, cft9.
    cft0 = max(cfr4, cfr9)
    cft1 = cv8 + cft0
    cft2 = cfr3 + cfr8
    cft3 = max(cft1, cft2)
    cft4 = ajj3 + cft3
    cft5 = cfp2 + cft4
    cft6 = cfk0 + cft5
    cft7 = axh2 + cft6
    cft8 = cep2 + cfj6
    cft9 = max(cfj8, cft8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfu3, cfu6, cfu7, cfu8, cfu9.
    cfu0 = cer4 + cft9
    cfu1 = cet5 + cfj9
    cfu2 = max(cfu0, cfu1)
    cfu3 = cft5 + cfu2
    cfu4 = ajj1 + cft3
    cfu5 = ajj3 + cft0
    cfu6 = max(cfu4, cfu5)
    cfu7 = cfp2 + cfu6
    cfu8 = cfl6 + cfp1
    cfu9 = cfn0 + cfo7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfv9.
    cfv0 = cfm7 + cfp0
    cfv1 = max(cfu9, cfv0)
    cfv2 = cfl8 + cfv1
    cfv3 = max(cfu8, cfv2)
    cfv4 = cft4 + cfv3
    cfv5 = max(cfu7, cfv4)
    cfv6 = cfk0 + cfv5
    cfv7 = max(cfu3, cfv6)
    cfv8 = axh2 + cfv7
    cfv9 = max(cft6, cfv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfw6, cfw8, cfw9.
    cfw0 = j7 + cfv9
    cfw1 = max(cft7, cfw0)
    cfw2 = cfi9 + cfw1
    cfw3 = cfi3 + cfi7
    cfw4 = cfv9 + cfw3
    cfw5 = max(cfw2, cfw4)
    cfw6 = max(am8, dr6)
    cfw7 = cfw5 + cfw6
    cfw8 = cfw1 + cfw3
    cfw9 = max(cfw7, cfw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfx2, cfx4, cfx6, cfx7, cfx9.
    cfx0 = b4 + cfw9
    cfx1 = cfw6 + cfw8
    cfx2 = max(cfx0, cfx1)
    cfx3 = g0 + af3
    cfx4 = max(ae4, cfx3)
    cfx5 = max(ab9, akk2)
    cfx6 = wc1 + cfx5
    cfx7 = max(fj4, qk3)
    cfx8 = max(cee6, cfx7)
    cfx9 = cfx5 + cfx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfy0, cfy2, cfy3, cfy4, cfy6, cfy8, cfy9.
    cfy0 = max(wc1, cfx9)
    cfy1 = cv8 + cfy0
    cfy2 = max(cfx6, cfy1)
    cfy3 = cfx4 + cfy2
    cfy4 = max(e7, h6)
    cfy5 = hj9 + cfy4
    cfy6 = max(bl3, cfy5)
    cfy7 = w8 + oh1
    cfy8 = max(og8, cfy7)
    cfy9 = cfy6 + cfy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cfz0, cfz9.
    cfz0 = cfy3 + cfy9
    cfz1 = af3 + cfy2
    cfz2 = cfx4 + cfy0
    cfz3 = max(cfz1, cfz2)
    cfz4 = cfy9 + cfz3
    cfz5 = oh1 + cfy6
    cfz6 = cfy4 + cfy8
    cfz7 = max(cfz5, cfz6)
    cfz8 = cfy3 + cfz7
    cfz9 = max(cfz4, cfz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cga1, cga4, cga7, cga8, cga9.
    cga0 = aa0 + cfz9
    cga1 = max(cfz0, cga0)
    cga2 = j7 + cga1
    cga3 = aa0 + cfz0
    cga4 = max(cga2, cga3)
    cga5 = max(cd1, byj4)
    cga6 = max(ab8, akr4)
    cga7 = max(cga5, cga6)
    cga8 = bk0 + cga7
    cga9 = cga5 + cga6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgb0, cgb1, cgb2, cgb3, cgb4, cgb5, cgb7, cgb8, cgb9.
    cgb0 = max(cga8, cga9)
    cgb1 = ab4 + al9
    cgb2 = cdj6 + cgb1
    cgb3 = ahp2 + cgb2
    cgb4 = cgb0 + cgb3
    cgb5 = lq7 + cgb4
    cgb6 = af5 + cgb5
    cgb7 = cga4 + cgb6
    cgb8 = max(ac5, ad1)
    cgb9 = cga1 + cgb6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgc0, cgc1, cgc9.
    cgc0 = af3 + cgb5
    cgc1 = cga7 + cgb3
    cgc2 = ahp5 + cgb2
    cgc3 = ab4 + al4
    cgc4 = ab2 + al9
    cgc5 = max(cgc3, cgc4)
    cgc6 = cdj6 + cgc5
    cgc7 = max(cgb1, cgc6)
    cgc8 = ahp2 + cgc7
    cgc9 = max(cgc2, cgc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgd7, cgd9.
    cgd0 = cgb0 + cgc9
    cgd1 = max(cgc1, cgd0)
    cgd2 = lq7 + cgd1
    cgd3 = max(cgb4, cgd2)
    cgd4 = af5 + cgd3
    cgd5 = max(cgc0, cgd4)
    cgd6 = cga4 + cgd5
    cgd7 = max(cgb9, cgd6)
    cgd8 = cgb8 + cgd7
    cgd9 = max(cgb7, cgd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cge0, cge1, cge3, cge4, cge5, cge7, cge8, cge9.
    cge0 = max(w1, it1)
    cge1 = max(j3, it1)
    cge2 = ga2 + cge1
    cge3 = max(ga0, cge2)
    cge4 = aym6 + cge3
    cge5 = max(ay0, buv1)
    cge6 = max(k8, it1)
    cge7 = max(an3, cge6)
    cge8 = max(ale7, cge6)
    cge9 = max(du9, it1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgf0, cgf1, cgf2, cgf3, cgf4, cgf5, cgf6, cgf7, cgf8, cgf9.
    cgf0 = max(ay0, dw0)
    cgf1 = cge9 + cgf0
    cgf2 = cge8 + cgf1
    cgf3 = cge7 + cgf2
    cgf4 = ef9 + cgf3
    cgf5 = cge5 + cgf4
    cgf6 = cge4 + cgf5
    cgf7 = cge0 + cgf6
    cgf8 = ga2 + aym6
    cgf9 = ayl9 + cge3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgg1, cgg9.
    cgg0 = max(cgf8, cgf9)
    cgg1 = cgf5 + cgg0
    cgg2 = max(cge9, cgf0)
    cgg3 = cge8 + cgg2
    cgg4 = max(cgf1, cgg3)
    cgg5 = cge7 + cgg4
    cgg6 = max(cgf2, cgg5)
    cgg7 = ef9 + cgg6
    cgg8 = max(cgf3, cgg7)
    cgg9 = cge5 + cgg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgh4, cgh6, cgh8, cgh9.
    cgh0 = max(cgf4, cgg9)
    cgh1 = cge4 + cgh0
    cgh2 = max(cgg1, cgh1)
    cgh3 = cge0 + cgh2
    cgh4 = max(cgf6, cgh3)
    cgh5 = mz6 + cgh4
    cgh6 = max(cgf7, cgh5)
    cgh7 = r9 + av1
    cgh8 = max(au8, cgh7)
    cgh9 = azd0 + cgh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgi1, cgi2, cgi5, cgi9.
    cgi0 = cgh6 + cgh9
    cgi1 = cgd9 + cgi0
    cgi2 = cgd7 + cgi0
    cgi3 = av1 + azd0
    cgi4 = ajo7 + cgh8
    cgi5 = max(cgi3, cgi4)
    cgi6 = cgh6 + cgi5
    cgi7 = cgh4 + cgh9
    cgi8 = max(cgi6, cgi7)
    cgi9 = cgd9 + cgi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgj6, cgj9.
    cgj0 = max(cgi2, cgi9)
    cgj1 = azp4 + cgj0
    cgj2 = max(cgi1, cgj1)
    cgj3 = l1 + cgj2
    cgj4 = azp4 + cgi1
    cgj5 = max(cgj3, cgj4)
    cgj6 = cfx2 + cgj5
    cgj7 = cfw9 + cgj5
    cgj8 = cfx2 + cgj2
    cgj9 = max(cgj7, cgj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgk1, cgk2, cgk3, cgk5, cgk6, cgk7, cgk8, cgk9.
    cgk0 = bj3 + cgj9
    cgk1 = max(cgj6, cgk0)
    cgk2 = max(ar7, lf1)
    cgk3 = max(bx7, bhb0)
    cgk4 = cv8 + cgk3
    cgk5 = max(o4, cgk4)
    cgk6 = cgk2 + cgk5
    cgk7 = j1 + cgk6
    cgk8 = max(r9, bc3)
    cgk9 = max(aj7, aof6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgl2, cgl4, cgl6, cgl7, cgl9.
    cgl0 = cgk6 + cgk9
    cgl1 = cgk2 + cgk3
    cgl2 = max(cgk5, cgl1)
    cgl3 = j1 + cgl2
    cgl4 = max(cgl0, cgl3)
    cgl5 = cgk8 + cgl4
    cgl6 = max(cgk7, cgl5)
    cgl7 = max(aj7, wu5)
    cgl8 = amm0 + awx9
    cgl9 = max(amj5, cgl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgm2, cgm4, cgm5, cgm7, cgm8, cgm9.
    cgm0 = cgl7 + cgl9
    cgm1 = bp7 + cgl7
    cgm2 = max(j1, cgm1)
    cgm3 = amm0 + cgm2
    cgm4 = max(cgm0, cgm3)
    cgm5 = max(cv2, eg0)
    cgm6 = lo4 + cgm5
    cgm7 = max(cv1, cgm6)
    cgm8 = max(aj7, awx4)
    cgm9 = bc7 + cgm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgn1, cgn6, cgn9.
    cgn0 = max(j1, cgm9)
    cgn1 = cgm7 + cgn0
    cgn2 = cgm4 + cgn1
    cgn3 = cgm5 + cgn0
    cgn4 = cgm7 + cgm8
    cgn5 = max(cgn3, cgn4)
    cgn6 = cgl9 + cgm2
    cgn7 = cgn5 + cgn6
    cgn8 = max(cgn2, cgn7)
    cgn9 = ln8 + cgn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgo7, cgo8, cgo9.
    cgo0 = cgn1 + cgn6
    cgo1 = max(cgn9, cgo0)
    cgo2 = cgl6 + cgo1
    cgo3 = e8 + cgo1
    cgo4 = ln8 + cgo0
    cgo5 = max(cgo3, cgo4)
    cgo6 = cgl4 + cgo5
    cgo7 = max(cgo2, cgo6)
    cgo8 = ae3 + cgo7
    cgo9 = cgl6 + cgo5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgp0, cgp5, cgp6, cgp8, cgp9.
    cgp0 = max(cgo8, cgo9)
    cgp1 = max(d1, bo1)
    cgp2 = i2 + cgp1
    cgp3 = max(aw4, cgp2)
    cgp4 = awh7 + cgp3
    cgp5 = max(j1, cgp4)
    cgp6 = max(pu1, aln6)
    cgp7 = cgp3 + cgp6
    cgp8 = max(cgp5, cgp7)
    cgp9 = k8 + cdl3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgq3, cgq5, cgq7, cgq8, cgq9.
    cgq0 = k8 + cdl5
    cgq1 = max(cdl3, cgq0)
    cgq2 = be8 + cgq1
    cgq3 = max(cgp9, cgq2)
    cgq4 = cgp8 + cgq3
    cgq5 = cgp5 + cgp6
    cgq6 = cgq1 + cgq5
    cgq7 = max(cgq4, cgq6)
    cgq8 = max(bt5, ew7)
    cgq9 = max(av8, fa5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgr0, cgr2, cgr3, cgr4, cgr5, cgr7, cgr8, cgr9.
    cgr0 = max(bx7, afj9)
    cgr1 = cgq9 + cgr0
    cgr2 = max(o4, cgr1)
    cgr3 = awc3 + cgr2
    cgr4 = cgq8 + cgr3
    cgr5 = max(bp9, axz1)
    cgr6 = z0 + cgr5
    cgr7 = max(j1, cgr6)
    cgr8 = max(jj8, kn2)
    cgr9 = max(jq2, cgr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgt2, cgt4, cgt5, cgt6, cgt9.
    cgt0 = max(oj1, cgr9)
    cgt1 = aur1 + cgt0
    cgt2 = max(j1, cgt1)
    cgt3 = ja5 + cgt2
    cgt4 = max(awv3, cgt3)
    cgt5 = cgr7 + cgt4
    cgt6 = cgr4 + cgt5
    cgt7 = awc3 + cgr0
    cgt8 = awc5 + cgr2
    cgt9 = max(cgt7, cgt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgu7, cgu9.
    cgu0 = cgq8 + cgt9
    cgu1 = max(cgr3, cgu0)
    cgu2 = cgt5 + cgu1
    cgu3 = cgr7 + cgt2
    cgu4 = cgr5 + cgt4
    cgu5 = max(cgu3, cgu4)
    cgu6 = cgr4 + cgu5
    cgu7 = max(cgu2, cgu6)
    cgu8 = r9 + cgu7
    cgu9 = max(cgt6, cgu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgv0, cgv1, cgv2, cgv3, cgv5, cgv6, cgv7, cgv8, cgv9.
    cgv0 = max(l3, cm5)
    cgv1 = max(kd3, ajo4)
    cgv2 = at3 + azq0
    cgv3 = max(bu3, cgv2)
    cgv4 = dw0 + cgv3
    cgv5 = max(j1, cgv4)
    cgv6 = j1 + cgv5
    cgv7 = cgv1 + cgv6
    cgv8 = cgv0 + cgv7
    cgv9 = ajo6 + axc1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgw1, cgw2, cgw9.
    cgw0 = cgv8 + cgv9
    cgw1 = cgu9 + cgw0
    cgw2 = cgu7 + cgw0
    cgw3 = cej2 + cgv5
    cgw4 = j1 + cgv3
    cgw5 = max(cgw3, cgw4)
    cgw6 = cgv1 + cgw5
    cgw7 = max(cgv6, cgw6)
    cgw8 = cgv0 + cgw7
    cgw9 = max(cgv7, cgw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgx3, cgx7, cgx9.
    cgx0 = cgv9 + cgw9
    cgx1 = ajo6 + axc6
    cgx2 = ajp1 + axc1
    cgx3 = max(cgx1, cgx2)
    cgx4 = cgv8 + cgx3
    cgx5 = max(cgx0, cgx4)
    cgx6 = cgu9 + cgx5
    cgx7 = max(cgw2, cgx6)
    cgx8 = bu7 + cgx7
    cgx9 = max(cgw1, cgx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgy0, cgy1, cgy4, cgy5, cgy6, cgy7, cgy8, cgy9.
    cgy0 = max(cm5, ahy7)
    cgy1 = max(aw4, awh4)
    cgy2 = max(mz6, op4)
    cgy3 = cgy1 + cgy2
    cgy4 = max(j1, cgy3)
    cgy5 = j1 + cdm3
    cgy6 = cgy4 + cgy5
    cgy7 = cgy0 + cgy6
    cgy8 = max(aa7, ajo1)
    cgy9 = max(agk4, cgv1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cgz1, cgz2, cgz7, cgz8, cgz9.
    cgz0 = awe3 + cgy9
    cgz1 = cgy8 + cgz0
    cgz2 = cgy7 + cgz1
    cgz3 = awe0 + cgy9
    cgz4 = max(awe3, cgz3)
    cgz5 = cgy8 + cgz4
    cgz6 = max(cgz0, cgz5)
    cgz7 = cgy7 + cgz6
    cgz8 = cgy1 + cgy5
    cgz9 = awj1 + cdm3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cha1, cha7, cha9.
    cha0 = j1 + cdm0
    cha1 = max(cgz9, cha0)
    cha2 = cgy4 + cha1
    cha3 = max(cgz8, cha2)
    cha4 = cgy0 + cha3
    cha5 = max(cgy6, cha4)
    cha6 = cgz1 + cha5
    cha7 = max(cgz7, cha6)
    cha8 = it1 + cha7
    cha9 = max(cgz2, cha8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chb2, chb3, chb4, chb6, chb9.
    chb0 = xa4 + bbu7
    chb1 = ln7 + cci0
    chb2 = chb0 + chb1
    chb3 = ajo1 + chb2
    chb4 = cha1 + chb3
    chb5 = max(xa4, bbu8)
    chb6 = chb1 + chb5
    chb7 = ln7 + cci4
    chb8 = max(cci0, chb7)
    chb9 = chb0 + chb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chc6, chc9.
    chc0 = max(chb6, chb9)
    chc1 = ajo1 + chc0
    chc2 = max(chb2, chc1)
    chc3 = ck8 + cha1
    chc4 = max(cgy5, chc3)
    chc5 = chc2 + chc4
    chc6 = max(chb4, chc5)
    chc7 = cb3 + chc6
    chc8 = chb3 + chc4
    chc9 = max(chc7, chc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chd1, chd2, chd8, chd9.
    chd0 = cha9 + chc9
    chd1 = cgx9 + chd0
    chd2 = cgq7 + chd1
    chd3 = cgx7 + chd0
    chd4 = cha9 + chc6
    chd5 = cha7 + chc9
    chd6 = max(chd4, chd5)
    chd7 = cgx9 + chd6
    chd8 = max(chd3, chd7)
    chd9 = cgq3 + cgq5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: che5, che7, che8, che9.
    che0 = chd8 + chd9
    che1 = max(chd2, che0)
    che2 = cgp0 + che1
    che3 = e8 + che1
    che4 = chd1 + chd9
    che5 = max(che3, che4)
    che6 = cgo7 + che5
    che7 = max(che2, che6)
    che8 = iv3 + ank0
    che9 = iv3 + anh7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chf3, chf9.
    chf0 = max(ank0, che9)
    chf1 = w3 + chf0
    chf2 = max(che8, chf1)
    chf3 = cdd9 + chf2
    chf4 = avi4 + chf3
    chf5 = cdd9 + chf0
    chf6 = cdd5 + chf2
    chf7 = max(chf5, chf6)
    chf8 = avh5 + chf7
    chf9 = max(chf4, chf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chg1, chg3, chg4, chg5, chg6, chg8, chg9.
    chg0 = max(kp5, cee6)
    chg1 = max(aj8, chg0)
    chg2 = h7 + chg1
    chg3 = max(j1, chg2)
    chg4 = avd8 + chg3
    chg5 = ty0 + agf3
    chg6 = atm1 + chg5
    chg7 = chg4 + chg6
    chg8 = cbe7 + chg7
    chg9 = chf9 + chg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chh8, chh9.
    chh0 = avd8 + chg1
    chh1 = max(chg3, chh0)
    chh2 = chg6 + chh1
    chh3 = max(ty0, agf3)
    chh4 = atm1 + chh3
    chh5 = ahx2 + chg5
    chh6 = max(chh4, chh5)
    chh7 = chg4 + chh6
    chh8 = max(chh2, chh7)
    chh9 = avh5 + chf3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chi2, chi5, chi8, chi9.
    chi0 = chh8 + chh9
    chi1 = cbe7 + chi0
    chi2 = max(chg9, chi1)
    chi3 = v0 + chi2
    chi4 = chg8 + chh9
    chi5 = max(chi3, chi4)
    chi6 = avb5 + bxh7
    chi7 = avb9 + bxh1
    chi8 = max(chi6, chi7)
    chi9 = fc9 + chi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chj3, chj8, chj9.
    chj0 = avb5 + bxh1
    chj1 = max(chi9, chj0)
    chj2 = chi5 + chj1
    chj3 = bkc7 + chj2
    chj4 = chi5 + chi8
    chj5 = chi2 + chj1
    chj6 = max(chj4, chj5)
    chj7 = bkc7 + chj6
    chj8 = max(chj2, chj7)
    chj9 = fz6 + chj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chk0, chk1, chk2, chk6, chk7, chk8, chk9.
    chk0 = max(chj3, chj9)
    chk1 = max(gl7, mw1)
    chk2 = max(eq1, op4)
    chk3 = if6 + chk2
    chk4 = max(ud9, chk3)
    chk5 = bp7 + cgl2
    chk6 = max(cgk6, chk5)
    chk7 = chk4 + chk6
    chk8 = chk1 + chk7
    chk9 = cgl2 + chk4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chl5, chl8, chl9.
    chl0 = chk2 + chk6
    chl1 = max(chk9, chl0)
    chl2 = chk1 + chl1
    chl3 = max(chk7, chl2)
    chl4 = bcr2 + chl3
    chl5 = max(chk8, chl4)
    chl6 = v0 + chl5
    chl7 = bcr2 + chk8
    chl8 = max(chl6, chl7)
    chl9 = chk0 + chl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chm6, chm9.
    chm0 = che7 + chl9
    chm1 = chk0 + chl5
    chm2 = chj8 + chl8
    chm3 = max(chm1, chm2)
    chm4 = cgp0 + che5
    chm5 = chm3 + chm4
    chm6 = max(chm0, chm5)
    chm7 = l1 + chm6
    chm8 = chl9 + chm4
    chm9 = max(chm7, chm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chn1, chn5, chn9.
    chn0 = cgk1 + chm9
    chn1 = cev9 + chn0
    chn2 = cea3 + cev5
    chn3 = cea1 + cev8
    chn4 = max(chn2, chn3)
    chn5 = chn0 + chn4
    chn6 = cgj9 + chm9
    chn7 = cgk1 + chm6
    chn8 = max(chn6, chn7)
    chn9 = cev9 + chn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cho0, cho2, cho3, cho5, cho6, cho7, cho8, cho9.
    cho0 = max(chn5, chn9)
    cho1 = eo4 + cho0
    cho2 = max(chn1, cho1)
    cho3 = max(fl4, ic4)
    cho4 = max(du9, jf8)
    cho5 = hv5 + cho4
    cho6 = bvy2 + cho5
    cho7 = cho3 + cho6
    cho8 = max(hv5, cho4)
    cho9 = bvy2 + cho8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chp2, chp4, chp5, chp6, chp8, chp9.
    chp0 = max(cho5, cho9)
    chp1 = cho3 + chp0
    chp2 = max(cho6, chp1)
    chp3 = buy5 + chp2
    chp4 = max(cho7, chp3)
    chp5 = max(fa5, qr6)
    chp6 = max(v0, boy4)
    chp7 = max(og3, chp6)
    chp8 = j1 + chp7
    chp9 = bxr3 + chp7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chq0, chq2, chq3, chq6, chq8, chq9.
    chq0 = max(j1, chp9)
    chq1 = dq4 + chq0
    chq2 = max(chp8, chq1)
    chq3 = max(tn8, boy4)
    chq4 = j1 + bzg6
    chq5 = pe3 + bzg6
    chq6 = max(j1, chq5)
    chq7 = t9 + chq6
    chq8 = max(chq4, chq7)
    chq9 = chq3 + chq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chr5, chr6, chr7, chr8, chr9.
    chr0 = chq3 + chq6
    chr1 = max(chq8, chr0)
    chr2 = afu5 + chr1
    chr3 = max(chq9, chr2)
    chr4 = bxu8 + chr3
    chr5 = chq2 + chr4
    chr6 = chp5 + chr5
    chr7 = chq0 + chr4
    chr8 = bxu5 + chr3
    chr9 = bxu8 + chr1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cht4, cht6, cht7, cht8, cht9.
    cht0 = max(chr8, chr9)
    cht1 = chq2 + cht0
    cht2 = max(chr7, cht1)
    cht3 = chp5 + cht2
    cht4 = max(chr5, cht3)
    cht5 = bg5 + cht4
    cht6 = max(chr6, cht5)
    cht7 = chp4 + cht6
    cht8 = max(ml3, pi6)
    cht9 = max(og3, cht8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chu2, chu3, chu5, chu6, chu9.
    chu0 = max(eq1, bev9)
    chu1 = nc1 + chu0
    chu2 = eq1 + bev9
    chu3 = max(chu1, chu2)
    chu4 = bcc3 + chq8
    chu5 = chu3 + chu4
    chu6 = chu0 + chu4
    chu7 = bcc1 + chq8
    chu8 = bcc3 + chq6
    chu9 = max(chu7, chu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chv1, chv3, chv6, chv9.
    chv0 = chu3 + chu9
    chv1 = max(chu6, chv0)
    chv2 = me2 + chv1
    chv3 = max(chu5, chv2)
    chv4 = boa9 + cag3
    chv5 = bob1 + cag6
    chv6 = max(chv4, chv5)
    chv7 = abq0 + chv6
    chv8 = bob1 + cag3
    chv9 = max(chv7, chv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chw2, chw5, chw8, chw9.
    chw0 = bzl5 + chv9
    chw1 = bzl7 + chv6
    chw2 = max(chw0, chw1)
    chw3 = ai5 + chw2
    chw4 = bzl7 + chv9
    chw5 = max(chw3, chw4)
    chw6 = max(bbn6, beb5)
    chw7 = ml5 + chw6
    chw8 = max(ad3, chw7)
    chw9 = ml3 + chw6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chx0, chx5, chx7, chx8, chx9.
    chx0 = max(chw8, chw9)
    chx1 = mf6 + chx0
    chx2 = iv8 + chx0
    chx3 = ml3 + chw8
    chx4 = bye2 + chx0
    chx5 = max(chx3, chx4)
    chx6 = max(chx2, chx5)
    chx7 = max(chx1, chx6)
    chx8 = chw5 + chx7
    chx9 = mf6 + chx6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chy1, chy2, chy3, chy4, chy7, chy9.
    chy0 = chw2 + chx9
    chy1 = max(chx8, chy0)
    chy2 = max(oi0, ui0)
    chy3 = bxt5 + bzj6
    chy4 = chy2 + chy3
    chy5 = bxt5 + bzj4
    chy6 = bva1 + bzj6
    chy7 = max(chy5, chy6)
    chy8 = aa7 + chy2
    chy9 = max(tw8, chy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: chz6, chz7, chz9.
    chz0 = chy7 + chy9
    chz1 = max(chy4, chz0)
    chz2 = iw2 + chz1
    chz3 = chy3 + chy9
    chz4 = max(chz2, chz3)
    chz5 = max(bg5, jz6)
    chz6 = chz4 + chz5
    chz7 = chy1 + chz6
    chz8 = chz1 + chz5
    chz9 = max(chz4, chz8)

    # Sums of side lengths: s0+s5+s6+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cia2, cia5, cia7, cia8, cia9.
    cia0 = chw5 + chx9
    cia1 = chz9 + cia0
    cia2 = max(chz7, cia1)
    cia3 = z0 + cia2
    cia4 = chz6 + cia0
    cia5 = max(cia3, cia4)
    cia6 = a5 + bl2
    cia7 = max(il5, aeg8)
    cia8 = max(cia6, cia7)
    cia9 = chv1 + cia8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cib3, cib6, cib7, cib8, cib9.
    cib0 = max(chu5, cia9)
    cib1 = cbn0 + cib0
    cib2 = chu5 + cia8
    cib3 = max(cib1, cib2)
    cib4 = afu5 + cib3
    cib5 = cbn0 + cib2
    cib6 = max(cib4, cib5)
    cib7 = cia5 + cib6
    cib8 = chv3 + cib7
    cib9 = max(pi6, qr6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cic3, cic4, cic5, cic6, cic9.
    cic0 = max(y5, cib9)
    cic1 = max(bw2, oh6)
    cic2 = cic0 + cic1
    cic3 = acl8 + cic2
    cic4 = bzp3 + cic3
    cic5 = cib8 + cic4
    cic6 = cht9 + cic5
    cic7 = max(cic0, cic1)
    cic8 = acl8 + cic7
    cic9 = max(cic2, cic8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cid2, cid9.
    cid0 = bzp3 + cic9
    cid1 = max(cic3, cid0)
    cid2 = cib8 + cid1
    cid3 = chv1 + cib7
    cid4 = cia5 + cib3
    cid5 = cia2 + cib6
    cid6 = max(cid4, cid5)
    cid7 = chv3 + cid6
    cid8 = max(cid3, cid7)
    cid9 = cic4 + cid8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cie2, cie4, cie5, cie6, cie9.
    cie0 = max(cid2, cid9)
    cie1 = cht9 + cie0
    cie2 = max(cic5, cie1)
    cie3 = ac9 + cie2
    cie4 = max(cic6, cie3)
    cie5 = max(am8, ty1)
    cie6 = abp9 + cie5
    cie7 = max(t9, abq0)
    cie8 = byp6 + cie7
    cie9 = max(bye4, cie8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cif1, cif2, cif8, cif9.
    cif0 = mf9 + cie9
    cif1 = byu4 + cif0
    cif2 = cie6 + cif1
    cif3 = mf9 + byp6
    cif4 = mf7 + cie9
    cif5 = max(cif3, cif4)
    cif6 = byu4 + cif5
    cif7 = max(cif0, cif6)
    cif8 = cie6 + cif7
    cif9 = abp6 + cie5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cig2, cig4, cig5, cig6, cig9.
    cig0 = max(abp9, cif9)
    cig1 = cif1 + cig0
    cig2 = max(cif8, cig1)
    cig3 = pr9 + cig2
    cig4 = max(cif2, cig3)
    cig5 = cie4 + cig4
    cig6 = cht7 + cig5
    cig7 = chp4 + cht4
    cig8 = chp2 + cht6
    cig9 = max(cig7, cig8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cih5, cih7, cih8, cih9.
    cih0 = cig5 + cig9
    cih1 = cie4 + cig2
    cih2 = cie2 + cig4
    cih3 = max(cih1, cih2)
    cih4 = cht7 + cih3
    cih5 = max(cih0, cih4)
    cih6 = gq9 + cih5
    cih7 = max(cig6, cih6)
    cih8 = j1 + axg4
    cih9 = max(ad2, aze2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cii1, cii3, cii7, cii8, cii9.
    cii0 = axg4 + cih9
    cii1 = max(j1, cii0)
    cii2 = a8 + cii1
    cii3 = max(cih8, cii2)
    cii4 = max(ml5, bhb3)
    cii5 = byk0 + cii4
    cii6 = max(byk2, cii5)
    cii7 = cii3 + cii6
    cii8 = cf8 + cii6
    cii9 = byk2 + cii4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cij2, cij5, cij7, cij8, cij9.
    cij0 = max(cii8, cii9)
    cij1 = cii1 + cij0
    cij2 = max(cii7, cij1)
    cij3 = e8 + cij2
    cij4 = cii3 + cij0
    cij5 = max(cij3, cij4)
    cij6 = mf5 + cca2
    cij7 = max(j1, cij6)
    cij8 = cgv2 + cij7
    cij9 = avq2 + cgv2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cik6, cik7, cik8, cik9.
    cik0 = max(j1, cij9)
    cik1 = cca2 + cik0
    cik2 = max(cij8, cik1)
    cik3 = max(mi6, ayo6)
    cik4 = max(e8, fc5)
    cik5 = cik3 + cik4
    cik6 = max(j1, cik5)
    cik7 = cik2 + cik6
    cik8 = cij7 + cik0
    cik9 = cik3 + cik8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cil3, cil6, cil7, cil8, cil9.
    cil0 = max(cik7, cik9)
    cil1 = max(a8, z0)
    cil2 = pb7 + ri4
    cil3 = max(pb2, cil2)
    cil4 = cil1 + cil3
    cil5 = pb2 + ri4
    cil6 = max(cil4, cil5)
    cil7 = max(l1, wk9)
    cil8 = cil6 + cil7
    cil9 = cil0 + cil8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cim2, cim6, cim7, cim8, cim9.
    cim0 = cil3 + cil7
    cim1 = max(cil6, cim0)
    cim2 = cik6 + cik8
    cim3 = cim1 + cim2
    cim4 = max(cil9, cim3)
    cim5 = ml5 + bbn4
    cim6 = max(bbn2, cim5)
    cim7 = bcd3 + cim6
    cim8 = cim4 + cim7
    cim9 = bbn4 + bcd3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cin4, cin7, cin8, cin9.
    cin0 = bcc5 + cim6
    cin1 = max(cim9, cin0)
    cin2 = cil8 + cim2
    cin3 = cin1 + cin2
    cin4 = max(cim8, cin3)
    cin5 = cr2 + cin4
    cin6 = cim7 + cin2
    cin7 = max(cin5, cin6)
    cin8 = max(o1, abg4)
    cin9 = s8 + bce4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cio5, cio8, cio9.
    cio0 = cbf6 + cin9
    cio1 = max(e8, aba0)
    cio2 = cbf3 + cin9
    cio3 = max(cbf6, cio2)
    cio4 = cio1 + cio3
    cio5 = max(cio0, cio4)
    cio6 = dr0 + cio5
    cio7 = cio0 + cio1
    cio8 = max(cio6, cio7)
    cio9 = avq2 + cio8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cip1, cip5, cip8, cip9.
    cip0 = cin8 + cio9
    cip1 = max(j3, cf8)
    cip2 = avq2 + cio5
    cip3 = max(cio8, cip2)
    cip4 = cin8 + cip3
    cip5 = max(cio9, cip4)
    cip6 = cip1 + cip5
    cip7 = max(cip0, cip6)
    cip8 = cin7 + cip7
    cip9 = cin4 + cip7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ciq4, ciq6, ciq7, ciq8, ciq9.
    ciq0 = cin7 + cip5
    ciq1 = max(cip9, ciq0)
    ciq2 = bjt7 + ciq1
    ciq3 = max(cip8, ciq2)
    ciq4 = cij5 + ciq3
    ciq5 = j7 + ciq4
    ciq6 = cih7 + ciq5
    ciq7 = cih5 + ciq5
    ciq8 = cij2 + ciq3
    ciq9 = cij5 + ciq1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cir4, cir6, cir8, cir9.
    cir0 = max(ciq8, ciq9)
    cir1 = j7 + cir0
    cir2 = max(ciq4, cir1)
    cir3 = cih7 + cir2
    cir4 = max(ciq7, cir3)
    cir5 = cu9 + cir4
    cir6 = max(ciq6, cir5)
    cir7 = iv3 + abn9
    cir8 = max(abo1, cir7)
    cir9 = bmk0 + cir8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cit3, cit5, cit7, cit9.
    cit0 = abn9 + bmk0
    cit1 = max(cir8, cit0)
    cit2 = ayv7 + cit1
    cit3 = max(cir9, cit2)
    cit4 = ac5 + rp3
    cit5 = max(avm8, cit4)
    cit6 = iw2 + mq4
    cit7 = max(mq1, cit6)
    cit8 = bc0 + lr8
    cit9 = max(lr0, cit8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ciu1, ciu3, ciu4, ciu8, ciu9.
    ciu0 = iw2 + lr8
    ciu1 = max(cit9, ciu0)
    ciu2 = jq7 + bmh0
    ciu3 = mc0 + ciu2
    ciu4 = ciu1 + ciu3
    ciu5 = jq3 + bmh0
    ciu6 = max(jq7, ciu5)
    ciu7 = mc0 + ciu6
    ciu8 = max(ciu2, ciu7)
    ciu9 = iw2 + cit9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: civ3, civ6, civ8, civ9.
    civ0 = ri4 + ciu1
    civ1 = max(ciu9, civ0)
    civ2 = ciu8 + civ1
    civ3 = max(ciu4, civ2)
    civ4 = ac9 + civ3
    civ5 = ciu3 + civ1
    civ6 = max(civ4, civ5)
    civ7 = g4 + iy7
    civ8 = max(iy3, civ7)
    civ9 = chy9 + civ8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ciw2, ciw4, ciw5, ciw7, ciw8, ciw9.
    ciw0 = iy7 + chy9
    ciw1 = chy2 + civ8
    ciw2 = max(ciw0, ciw1)
    ciw3 = byu0 + ciw2
    ciw4 = max(civ9, ciw3)
    ciw5 = civ6 + ciw4
    ciw6 = cit7 + ciw5
    ciw7 = cit5 + ciw6
    ciw8 = cit3 + ciw7
    ciw9 = rp3 + ciw6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cix8, cix9.
    cix0 = mq4 + ciw5
    cix1 = civ3 + ciw4
    cix2 = civ6 + ciw2
    cix3 = max(cix1, cix2)
    cix4 = cit7 + cix3
    cix5 = max(cix0, cix4)
    cix6 = cit5 + cix5
    cix7 = max(ciw9, cix6)
    cix8 = ayv7 + cir9
    cix9 = cix7 + cix8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ciy4, ciy6, ciy7, ciy8, ciy9.
    ciy0 = max(ciw8, cix9)
    ciy1 = cir6 + ciy0
    ciy2 = ciw7 + cix8
    ciy3 = ax5 + ciy0
    ciy4 = max(ciy2, ciy3)
    ciy5 = cir4 + ciy4
    ciy6 = max(ciy1, ciy5)
    ciy7 = max(v0, iv3)
    ciy8 = max(e8, ml8)
    ciy9 = bnf7 + ciy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ciz0, ciz1, ciz3, ciz5, ciz9.
    ciz0 = max(bnf9, ciy9)
    ciz1 = j1 + bzc8
    ciz2 = fl9 + xz3
    ciz3 = ciz1 + ciz2
    ciz4 = max(fl9, xz3)
    ciz5 = ciz1 + ciz4
    ciz6 = max(mi5, oh9)
    ciz7 = bzc8 + ciz6
    ciz8 = max(j1, ciz7)
    ciz9 = ciz2 + ciz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cja3, cja7, cja9.
    cja0 = max(ciz5, ciz9)
    cja1 = dq7 + cja0
    cja2 = max(ciz3, cja1)
    cja3 = max(dt1, ml2)
    cja4 = max(xz3, cja3)
    cja5 = cja2 + cja4
    cja6 = cja0 + cja4
    cja7 = max(cja2, cja6)
    cja8 = bg5 + cja7
    cja9 = max(cja5, cja8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjb7, cjb8, cjb9.
    cjb0 = ciz0 + cja9
    cjb1 = bnf9 + ciy8
    cjb2 = qo6 + ciz0
    cjb3 = max(cjb1, cjb2)
    cjb4 = cja7 + cjb3
    cjb5 = max(cjb0, cjb4)
    cjb6 = ciy7 + cjb5
    cjb7 = cja9 + cjb3
    cjb8 = max(cjb6, cjb7)
    cjb9 = ic4 + cjb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjc1, cjc3, cjc4, cjc5, cjc6, cjc8, cjc9.
    cjc0 = ciy7 + cjb7
    cjc1 = max(cjb9, cjc0)
    cjc2 = max(abt8, t9)
    cjc3 = max(iq6, aox9)
    cjc4 = cjc2 + cjc3
    cjc5 = max(aj4, xc5)
    cjc6 = max(ob6, ard9)
    cjc7 = bhg7 + cjc6
    cjc8 = max(j1, cjc7)
    cjc9 = bnf9 + cjc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjd1, cjd2, cjd3, cjd9.
    cjd0 = cjc5 + cjc9
    cjd1 = cjc4 + cjd0
    cjd2 = max(abt8, cjc3)
    cjd3 = cjd2 + cjd0
    cjd4 = bnf7 + cjc8
    cjd5 = bnf9 + cjc6
    cjd6 = max(cjd4, cjd5)
    cjd7 = cjc5 + cjd6
    cjd8 = max(cjc9, cjd7)
    cjd9 = cjc4 + cjd8

    # Sums of side lengths: s0+s2+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cje5, cje8, cje9.
    cje0 = max(cjd3, cjd9)
    cje1 = bxo6 + cje0
    cje2 = max(cjd1, cje1)
    cje3 = cv2 + cje2
    cje4 = bxo6 + cjd1
    cje5 = max(cje3, cje4)
    cje6 = abn9 + cje5
    cje7 = cir8 + cje2
    cje8 = max(cje6, cje7)
    cje9 = c0 + c2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjf0, cjf1, cjf3, cjf5, cjf8, cjf9.
    cjf0 = max(fj5, blv1)
    cjf1 = max(cje9, cjf0)
    cjf2 = max(hh2, bjb7)
    cjf3 = max(blv1, cjf2)
    cjf4 = ef9 + cjf3
    cjf5 = max(j1, cjf4)
    cjf6 = max(hh1, mp3)
    cjf7 = cdq9 + cjf6
    cjf8 = max(j1, cjf7)
    cjf9 = mf5 + cjf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjg2, cjg3, cjg4, cjg5, cjg6, cjg9.
    cjg0 = max(cdr0, cjf9)
    cjg1 = max(du9, cck7)
    cjg2 = cjg0 + cjg1
    cjg3 = t9 + cjg2
    cjg4 = cjf5 + cjg3
    cjg5 = cjf1 + cjg4
    cjg6 = cjf3 + cjg3
    cjg7 = cjf8 + cjg1
    cjg8 = max(cjg0, cjg7)
    cjg9 = t9 + cjg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjh0, cjh6, cjh9.
    cjh0 = max(cjg2, cjg9)
    cjh1 = cjf5 + cjh0
    cjh2 = max(cjg6, cjh1)
    cjh3 = aqh8 + cjf1
    cjh4 = max(j1, cjh3)
    cjh5 = cjh2 + cjh4
    cjh6 = max(cjg5, cjh5)
    cjh7 = bfl5 + cjh6
    cjh8 = cjg4 + cjh4
    cjh9 = max(cjh7, cjh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cji1, cji3, cji4, cji8, cji9.
    cji0 = cje8 + cjh9
    cji1 = cir8 + cje5
    cji2 = cjh6 + cji1
    cji3 = max(cji0, cji2)
    cji4 = dr9 + bmv4
    cji5 = dr9 + bmv1
    cji6 = max(bmv4, cji5)
    cji7 = h7 + cji6
    cji8 = max(cji4, cji7)
    cji9 = max(t9, co4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjj2, cjj5, cjj6, cjj7, cjj9.
    cjj0 = cji8 + cji9
    cjj1 = h7 + cji4
    cjj2 = max(cjj0, cjj1)
    cjj3 = bg5 + cjj2
    cjj4 = cji9 + cjj1
    cjj5 = max(cjj3, cjj4)
    cjj6 = max(of1, bbn6)
    cjj7 = iv0 + cjj6
    cjj8 = aoi7 + ceb7
    cjj9 = iv4 + cjj8

    # Sums of side lengths: s0+s1+s3+s4+s7+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjk0, cjk4, cjk6, cjk8, cjk9.
    cjk0 = max(cjj7, cjj9)
    cjk1 = cih9 + cjk0
    cjk2 = iv4 + cjj6
    cjk3 = bd5 + cih9
    cjk4 = max(j1, cjk3)
    cjk5 = cjk2 + cjk4
    cjk6 = max(cjk1, cjk5)
    cjk7 = d4 + dk1
    cjk8 = max(yu2, cjk7)
    cjk9 = max(hh1, cjk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjl0, cjl1, cjl6, cjl7, cjl8, cjl9.
    cjl0 = j1 + cjk9
    cjl1 = hh1 + cjk8
    cjl2 = max(bvx9, byk7)
    cjl3 = cjk9 + cjl2
    cjl4 = max(cjl1, cjl3)
    cjl5 = ri5 + cjl4
    cjl6 = max(cjl0, cjl5)
    cjl7 = cjk6 + cjl6
    cjl8 = cjk0 + cjk4
    cjl9 = cjl4 + cjl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjm5, cjm7, cjm8, cjm9.
    cjm0 = max(cjl7, cjl9)
    cjm1 = e7 + cjm0
    cjm2 = cjl6 + cjl8
    cjm3 = max(cjm1, cjm2)
    cjm4 = max(dr5, gv8)
    cjm5 = max(xc5, cjm4)
    cjm6 = cjm3 + cjm5
    cjm7 = e7 + cjm2
    cjm8 = max(cjm6, cjm7)
    cjm9 = e8 + cjm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjn2, cjn7, cjn9.
    cjn0 = cjm5 + cjm7
    cjn1 = max(cjm9, cjn0)
    cjn2 = cjj5 + cjn1
    cjn3 = cji3 + cjn2
    cjn4 = cjj2 + cjn1
    cjn5 = cjj5 + cjm8
    cjn6 = max(cjn4, cjn5)
    cjn7 = cjh9 + cji1
    cjn8 = cjn6 + cjn7
    cjn9 = max(cjn3, cjn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjo2, cjo3, cjo6, cjo9.
    cjo0 = lt1 + cjn9
    cjo1 = cjn2 + cjn7
    cjo2 = max(cjo0, cjo1)
    cjo3 = cjc1 + cjo2
    cjo4 = j4 + ob6
    cjo5 = max(ob8, cjo4)
    cjo6 = bvi4 + cjo5
    cjo7 = btt0 + cjo5
    cjo8 = ob6 + bvi4
    cjo9 = max(cjo7, cjo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjp8, cjp9.
    cjp0 = bwa4 + cjo9
    cjp1 = max(cjo6, cjp0)
    cjp2 = j5 + cjp1
    cjp3 = max(l2, w1)
    cjp4 = max(h0, cjp3)
    cjp5 = bwa4 + cjo6
    cjp6 = cjp4 + cjp5
    cjp7 = max(cjp2, cjp6)
    cjp8 = bwf8 + cjp7
    cjp9 = j5 + cjp5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjq1, cjq4, cjq5, cjq7, cjq8, cjq9.
    cjq0 = bvz2 + cjp9
    cjq1 = max(cjp8, cjq0)
    cjq2 = oc5 + cjq1
    cjq3 = bwf8 + cjp9
    cjq4 = max(cjq2, cjq3)
    cjq5 = max(ec5, bbw6)
    cjq6 = bxh5 + cjq5
    cjq7 = max(bxh0, cjq6)
    cjq8 = fc5 + cjq7
    cjq9 = bxh0 + cjq5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjr0, cjr1, cjr3, cjr5, cjr7, cjr8, cjr9.
    cjr0 = max(cjq8, cjq9)
    cjr1 = og6 + bxh0
    cjr2 = bci9 + cez0
    cjr3 = max(j1, cjr2)
    cjr4 = l1 + cjr3
    cjr5 = max(cjr1, cjr4)
    cjr6 = cr2 + aeh2
    cjr7 = max(aeg9, cjr6)
    cjr8 = max(gf0, hh1)
    cjr9 = max(ud0, aim4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjt0, cjt2, cjt3, cjt4, cjt5, cjt6, cjt9.
    cjt0 = max(cjr8, cjr9)
    cjt1 = c9 + cjt0
    cjt2 = max(j1, cjt1)
    cjt3 = cjr7 + cjt2
    cjt4 = cjr5 + cjt3
    cjt5 = cjr0 + cjt4
    cjt6 = bmu2 + cjl0
    cjt7 = cjk9 + cjr9
    cjt8 = max(cjl1, cjt7)
    cjt9 = bmu2 + cjt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cju0, cju2, cju3, cju4, cju5, cju6, cju7, cju8, cju9.
    cju0 = max(cjl0, cjt9)
    cju1 = ri5 + cju0
    cju2 = max(cjt6, cju1)
    cju3 = max(co4, nc1)
    cju4 = cju2 + cju3
    cju5 = max(bd5, ri4)
    cju6 = cju4 + cju5
    cju7 = h7 + cju6
    cju8 = cjt5 + cju7
    cju9 = cjq4 + cju8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjv0, cjv9.
    cjv0 = cjq1 + cju8
    cjv1 = cjq7 + cjt4
    cjv2 = cjr3 + cjt3
    cjv3 = aeh2 + cjt2
    cjv4 = cjr7 + cjt0
    cjv5 = max(cjv3, cjv4)
    cjv6 = cjr5 + cjv5
    cjv7 = max(cjv2, cjv6)
    cjv8 = cjr0 + cjv7
    cjv9 = max(cjv1, cjv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjw9.
    cjw0 = cju7 + cjv9
    cjw1 = cju0 + cju3
    cjw2 = max(cju2, cjw1)
    cjw3 = cju5 + cjw2
    cjw4 = max(cju4, cjw3)
    cjw5 = h7 + cjw4
    cjw6 = max(cju6, cjw5)
    cjw7 = cjt5 + cjw6
    cjw8 = max(cjw0, cjw7)
    cjw9 = cjq4 + cjw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjx0, cjx2, cjx5, cjx9.
    cjx0 = max(cjv0, cjw9)
    cjx1 = ai5 + cjx0
    cjx2 = max(cju9, cjx1)
    cjx3 = max(y5, aj4)
    cjx4 = adc7 + bhg7
    cjx5 = cjx3 + cjx4
    cjx6 = adc2 + bhg7
    cjx7 = max(adc7, cjx6)
    cjx8 = cjx3 + cjx7
    cjx9 = max(cjx4, cjx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjy1, cjy5, cjy7, cjy8, cjy9.
    cjy0 = cv2 + cjx9
    cjy1 = max(cjx5, cjy0)
    cjy2 = max(be5, agn9)
    cjy3 = max(bea6, cje9)
    cjy4 = bfl5 + cjy3
    cjy5 = max(ad3, cjy4)
    cjy6 = cjy2 + cjy5
    cjy7 = cjy1 + cjy6
    cjy8 = cjx9 + cjy6
    cjy9 = cjy2 + cjy3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cjz7, cjz8, cjz9.
    cjz0 = max(cjy5, cjy9)
    cjz1 = cjy1 + cjz0
    cjz2 = max(cjy8, cjz1)
    cjz3 = bvt1 + cjz2
    cjz4 = max(cjy7, cjz3)
    cjz5 = d4 + cjz4
    cjz6 = bvt1 + cjy7
    cjz7 = max(cjz5, cjz6)
    cjz8 = cjx2 + cjz7
    cjz9 = cjx2 + cjz4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cka1, cka3, cka4, cka5, cka6, cka7, cka9.
    cka0 = cjx0 + cjz7
    cka1 = max(cjz9, cka0)
    cka2 = lt1 + cka1
    cka3 = max(cjz8, cka2)
    cka4 = max(bg5, fz6)
    cka5 = max(og6, bed5)
    cka6 = max(yi3, cka5)
    cka7 = max(dr5, oi7)
    cka8 = agn9 + bmu6
    cka9 = max(bmu3, cka8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckb1, ckb2, ckb3, ckb9.
    ckb0 = dt3 + cka9
    ckb1 = cka7 + ckb0
    ckb2 = bpl0 + ckb1
    ckb3 = cka6 + ckb2
    ckb4 = dt3 + bmu6
    ckb5 = dt7 + cka9
    ckb6 = max(ckb4, ckb5)
    ckb7 = cka7 + ckb6
    ckb8 = max(ckb0, ckb7)
    ckb9 = bpl0 + ckb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckc6, ckc7, ckc8, ckc9.
    ckc0 = max(ckb1, ckb9)
    ckc1 = j1 + ckc0
    ckc2 = max(ckb3, ckc1)
    ckc3 = bhk6 + ckc2
    ckc4 = j1 + ckb2
    ckc5 = bhl1 + ckc4
    ckc6 = max(ckc3, ckc5)
    ckc7 = are3 + ckc6
    ckc8 = bhk6 + ckc4
    ckc9 = max(be5, hl4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckd1, ckd3, ckd4, ckd6, ckd7, ckd9.
    ckd0 = ckc6 + ckc9
    ckd1 = max(ckc8, ckd0)
    ckd2 = are6 + ckd1
    ckd3 = max(ckc7, ckd2)
    ckd4 = max(fj5, yi4)
    ckd5 = bbi4 + ckd4
    ckd6 = max(j1, ckd5)
    ckd7 = max(cv2, ml3)
    ckd8 = il5 + ckd7
    ckd9 = max(rf3, ckd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cke3, cke5, cke8, cke9.
    cke0 = gh1 + ckd9
    cke1 = gh1 + ckd7
    cke2 = max(ckd9, cke1)
    cke3 = max(dq5, fq4)
    cke4 = cke2 + cke3
    cke5 = max(cke0, cke4)
    cke6 = bv2 + cke5
    cke7 = cke0 + cke3
    cke8 = max(cke6, cke7)
    cke9 = max(jh9, bed5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckf5, ckf8, ckf9.
    ckf0 = max(bpu7, cke9)
    ckf1 = cck8 + ckf0
    ckf2 = max(ccl2, ckf1)
    ckf3 = uz9 + ckf2
    ckf4 = max(cck9, ckf3)
    ckf5 = cke8 + ckf4
    ckf6 = cke5 + ckf4
    ckf7 = cke8 + ckf2
    ckf8 = max(ckf6, ckf7)
    ckf9 = bfr1 + ckf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckg1, ckg6, ckg8, ckg9.
    ckg0 = max(ckf5, ckf9)
    ckg1 = ckd6 + ckg0
    ckg2 = ckd3 + ckg1
    ckg3 = ckd6 + ckf8
    ckg4 = ckd4 + ckg0
    ckg5 = max(ckg3, ckg4)
    ckg6 = are3 + ckd1
    ckg7 = ckg5 + ckg6
    ckg8 = max(ckg2, ckg7)
    ckg9 = max(dq5, cja3)

    # Sums of side lengths: s0+s2+s4+s6+s7+s8+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckh0, ckh2, ckh3, ckh9.
    ckh0 = max(dq5, bmy7)
    ckh1 = ml2 + bmu9
    ckh2 = max(bmu4, ckh1)
    ckh3 = agn0 + bci9
    ckh4 = av8 + bg6
    ckh5 = max(bzp7, ckh4)
    ckh6 = agk6 + ckh5
    ckh7 = bci9 + ckh6
    ckh8 = max(cjr1, ckh7)
    ckh9 = max(agn0, ckh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cki1, cki5, cki7, cki8, cki9.
    cki0 = t9 + ckh9
    cki1 = max(ckh3, cki0)
    cki2 = bip2 + cad0
    cki3 = bip2 + cac4
    cki4 = bio5 + cad0
    cki5 = max(cki3, cki4)
    cki6 = qr6 + cki5
    cki7 = max(cki2, cki6)
    cki8 = bmz1 + cki7
    cki9 = cki1 + cki8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckj0, ckj1, ckj2, ckj3, ckj5, ckj7, ckj9.
    ckj0 = ckh2 + cki9
    ckj1 = ckh0 + ckj0
    ckj2 = ckg9 + ckj1
    ckj3 = max(dr5, oy4)
    ckj4 = max(ov8, bgh1)
    ckj5 = max(yi8, ckj4)
    ckj6 = h7 + ckj5
    ckj7 = max(j1, ckj6)
    ckj8 = bga8 + ckf5
    ckj9 = bv3 + ckj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckk4, ckk7, ckk8, ckk9.
    ckk0 = bv3 + ckf8
    ckk1 = max(ckf5, ckk0)
    ckk2 = aab7 + ckk1
    ckk3 = bga8 + ckk2
    ckk4 = max(ckj9, ckk3)
    ckk5 = dk4 + ckk4
    ckk6 = aab7 + ckj9
    ckk7 = max(ckk5, ckk6)
    ckk8 = ckj7 + ckk7
    ckk9 = ckj3 + ckk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckl0, ckl1, ckl7, ckl8, ckl9.
    ckl0 = ckj2 + ckk9
    ckl1 = ckg8 + ckl0
    ckl2 = ckj7 + ckk4
    ckl3 = ckj5 + ckk7
    ckl4 = max(ckl2, ckl3)
    ckl5 = ckj3 + ckl4
    ckl6 = max(ckk8, ckl5)
    ckl7 = ckj2 + ckl6
    ckl8 = ckh9 + cki8
    ckl9 = bmz8 + cki7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckm9.
    ckm0 = bmz1 + cki5
    ckm1 = max(ckl9, ckm0)
    ckm2 = cki1 + ckm1
    ckm3 = max(ckl8, ckm2)
    ckm4 = ckh2 + ckm3
    ckm5 = bmu9 + cki9
    ckm6 = max(ckm4, ckm5)
    ckm7 = ckh0 + ckm6
    ckm8 = max(ckj0, ckm7)
    ckm9 = ckg9 + ckm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckn5, ckn8, ckn9.
    ckn0 = max(ckj1, ckm9)
    ckn1 = ckk9 + ckn0
    ckn2 = max(ckl7, ckn1)
    ckn3 = ckg1 + ckg6
    ckn4 = ckn2 + ckn3
    ckn5 = max(ckl1, ckn4)
    ckn6 = cka4 + ckn5
    ckn7 = ckl0 + ckn3
    ckn8 = max(ckn6, ckn7)
    ckn9 = cka3 + ckn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cko4, cko5, cko7, cko8, cko9.
    cko0 = max(j4, bzp3)
    cko1 = bfn9 + cko0
    cko2 = max(bfn1, cko1)
    cko3 = v0 + cko2
    cko4 = bfn1 + cko0
    cko5 = max(cko3, cko4)
    cko6 = up0 + cko0
    cko7 = max(up2, cko6)
    cko8 = gl7 + cko7
    cko9 = up2 + cko0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckp0, ckp2, ckp4, ckp6, ckp7, ckp8, ckp9.
    ckp0 = max(cko8, cko9)
    ckp1 = max(aa7, zo8)
    ckp2 = ahb1 + ckp1
    ckp3 = max(yu1, beb5)
    ckp4 = max(mi5, ckp3)
    ckp5 = il5 + ckp4
    ckp6 = max(j1, ckp5)
    ckp7 = ckp2 + ckp6
    ckp8 = bxo5 + ckp7
    ckp9 = max(ahb1, ckp1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckq4, ckq6, ckq8, ckq9.
    ckq0 = ckp6 + ckp9
    ckq1 = ckp2 + ckp4
    ckq2 = max(ckq0, ckq1)
    ckq3 = bxo5 + ckq2
    ckq4 = max(ckp7, ckq3)
    ckq5 = ace9 + ckq4
    ckq6 = max(ckp8, ckq5)
    ckq7 = fc5 + are0
    ckq8 = max(are2, ckq7)
    ckq9 = bdw0 + ckq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckr1, ckr2, ckr5, ckr6, ckr7, ckr9.
    ckr0 = ckq6 + ckq9
    ckr1 = ckp0 + ckr0
    ckr2 = cko5 + ckr1
    ckr3 = uz9 + cko5
    ckr4 = v0 + cko4
    ckr5 = max(ckr3, ckr4)
    ckr6 = cko7 + ckr0
    ckr7 = ckq4 + ckq9
    ckr8 = are0 + bdw0
    ckr9 = max(ckq8, ckr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckt5, ckt6, ckt8, ckt9.
    ckt0 = ckq6 + ckr9
    ckt1 = max(ckr7, ckt0)
    ckt2 = ckp0 + ckt1
    ckt3 = max(ckr6, ckt2)
    ckt4 = ckr5 + ckt3
    ckt5 = max(ckr2, ckt4)
    ckt6 = max(qk3, vm5)
    ckt7 = bxo6 + ckt6
    ckt8 = max(ad3, ckt7)
    ckt9 = max(ml3, bbw6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cku4, cku7, cku8, cku9.
    cku0 = ew7 + ckt9
    cku1 = bzk3 + cku0
    cku2 = max(ew7, ckt9)
    cku3 = bzk3 + cku2
    cku4 = max(cku0, cku3)
    cku5 = gl7 + cku4
    cku6 = max(cku1, cku5)
    cku7 = ckt8 + cku6
    cku8 = max(v0, abt8)
    cku9 = ckt6 + cku6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckv1, ckv3, ckv5, ckv9.
    ckv0 = ckt8 + cku4
    ckv1 = max(cku9, ckv0)
    ckv2 = cku8 + ckv1
    ckv3 = max(cku7, ckv2)
    ckv4 = max(fz6, il5)
    ckv5 = ckp2 + ckv4
    ckv6 = ckp9 + ckv4
    ckv7 = max(ckp2, ckv6)
    ckv8 = bym3 + ckv7
    ckv9 = max(ckv5, ckv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckw3, ckw4, ckw8, ckw9.
    ckw0 = aj4 + ckv9
    ckw1 = bym3 + ckv5
    ckw2 = max(ckw0, ckw1)
    ckw3 = ckv3 + ckw2
    ckw4 = ckt5 + ckw3
    ckw5 = ckv3 + ckv9
    ckw6 = ckv1 + ckw2
    ckw7 = max(ckw5, ckw6)
    ckw8 = ckr1 + ckr5
    ckw9 = ckw7 + ckw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckx4, ckx7, ckx9.
    ckx0 = max(ckw4, ckw9)
    ckx1 = bfp6 + ckx0
    ckx2 = ckw3 + ckw8
    ckx3 = bfp4 + ckx2
    ckx4 = max(ckx1, ckx3)
    ckx5 = cv2 + ckx4
    ckx6 = bfp6 + ckx2
    ckx7 = max(ckx5, ckx6)
    ckx8 = max(fb7, xe0)
    ckx9 = xe2 + ckx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cky0, cky2, cky5, cky8, cky9.
    cky0 = dk0 + xe0
    cky1 = xe5 + cky0
    cky2 = max(ckx9, cky1)
    cky3 = cbv2 + cjj6
    cky4 = max(kp8, cky3)
    cky5 = max(dr1, abq0)
    cky6 = cjj6 + cky5
    cky7 = max(cky4, cky6)
    cky8 = bav2 + cky7
    cky9 = cky4 + cky5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ckz3, ckz7, ckz9.
    ckz0 = max(cky8, cky9)
    ckz1 = aj4 + ckz0
    ckz2 = bav2 + cky9
    ckz3 = max(ckz1, ckz2)
    ckz4 = cky2 + ckz3
    ckz5 = xe2 + cky0
    ckz6 = bnf4 + cky2
    ckz7 = max(ckz5, ckz6)
    ckz8 = ckz0 + ckz7
    ckz9 = max(ckz4, ckz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cla0, cla2, cla7, cla8, cla9.
    cla0 = max(px1, bfl3)
    cla1 = dr5 + bxf8
    cla2 = max(bxf7, cla1)
    cla3 = et6 + cla2
    cla4 = et6 + op4
    cla5 = max(bj7, cla4)
    cla6 = bxf8 + cla5
    cla7 = max(cla3, cla6)
    cla8 = bbw6 + cla7
    cla9 = cla2 + cla5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clb2, clb3, clb8, clb9.
    clb0 = max(cla8, cla9)
    clb1 = mt3 + clb0
    clb2 = cla0 + clb1
    clb3 = ccb3 + clb2
    clb4 = mt3 + cla7
    clb5 = max(clb0, clb4)
    clb6 = cla0 + clb5
    clb7 = max(clb1, clb6)
    clb8 = ccb3 + clb7
    clb9 = max(ot0, byh2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clc5, clc7, clc9.
    clc0 = abi9 + clb9
    clc1 = max(j1, clc0)
    clc2 = clb2 + clc1
    clc3 = max(clb8, clc2)
    clc4 = ri5 + clc3
    clc5 = max(clb3, clc4)
    clc6 = ckz9 + clc5
    clc7 = ckz3 + ckz7
    clc8 = clc3 + clc7
    clc9 = max(clc6, clc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cld1, cld3, cld4, cld6, cld7, cld9.
    cld0 = dr5 + ajt8
    cld1 = max(bxg8, cld0)
    cld2 = max(op4, vu4)
    cld3 = bav2 + bzk3
    cld4 = cld2 + cld3
    cld5 = cjr1 + cld4
    cld6 = cld1 + cld5
    cld7 = ajt8 + cld5
    cld8 = max(bav2, bzk3)
    cld9 = cld2 + cld8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cle0, cle2, cle9.
    cle0 = max(cld3, cld9)
    cle1 = cjr1 + cle0
    cle2 = max(mi5, zh3)
    cle3 = max(og6, cle2)
    cle4 = bci9 + cle3
    cle5 = max(j1, cle4)
    cle6 = cld4 + cle5
    cle7 = max(cle1, cle6)
    cle8 = cld1 + cle7
    cle9 = max(cld7, cle8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clf1, clf2, clf4, clf8, clf9.
    clf0 = cck7 + cle9
    clf1 = max(cld6, clf0)
    clf2 = xe2 + cla2
    clf3 = xe2 + bxf8
    clf4 = max(pe3, cka5)
    clf5 = wz8 + clf4
    clf6 = max(j1, clf5)
    clf7 = cla2 + clf6
    clf8 = max(clf3, clf7)
    clf9 = abq0 + clf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clg0, clg1, clg5, clg7, clg9.
    clg0 = max(clf2, clf9)
    clg1 = clf1 + clg0
    clg2 = j1 + xa3
    clg3 = max(cez0, cih9)
    clg4 = xa3 + clg3
    clg5 = max(j1, clg4)
    clg6 = l1 + clg5
    clg7 = max(clg2, clg6)
    clg8 = gv8 + cjd2
    clg9 = max(cjc4, clg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clh1, clh2, clh3, clh4, clh9.
    clh0 = j1 + clg9
    clh1 = clg7 + clh0
    clh2 = clg1 + clh1
    clh3 = clc9 + clh2
    clh4 = clg5 + clh0
    clh5 = j1 + cjd2
    clh6 = max(bbn6, bvb0)
    clh7 = clg9 + clh6
    clh8 = max(clh5, clh7)
    clh9 = clg7 + clh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cli6, cli9.
    cli0 = max(clh4, clh9)
    cli1 = clg1 + cli0
    cli2 = cle9 + clg0
    cli3 = clf1 + clf8
    cli4 = max(cli2, cli3)
    cli5 = clh1 + cli4
    cli6 = max(cli1, cli5)
    cli7 = dk4 + clc9
    cli8 = clc5 + clc7
    cli9 = max(cli7, cli8)

    # Sums of side lengths: s0+s2+s3+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clj1, clj4, clj5, clj6, clj9.
    clj0 = cli6 + cli9
    clj1 = max(clh3, clj0)
    clj2 = e8 + clj1
    clj3 = clh2 + cli9
    clj4 = max(clj2, clj3)
    clj5 = max(dk4, eq1)
    clj6 = wz8 + bvk3
    clj7 = f7 + ad5
    clj8 = max(wc2, clj7)
    clj9 = bdh9 + clj8

    # Sums of side lengths: s1+s4+s6+s7+s8+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clk2, clk4, clk5, clk8, clk9.
    clk0 = wz8 + clj9
    clk1 = max(xe2, clk0)
    clk2 = max(bvk3, clk1)
    clk3 = ef9 + clk2
    clk4 = max(clj6, clk3)
    clk5 = max(ad6, cjf0)
    clk6 = s6 + ml3
    clk7 = clk5 + clk6
    clk8 = max(j1, clk7)
    clk9 = clk4 + clk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cll2, cll3, cll9.
    cll0 = bzj2 + clk9
    cll1 = clj5 + cll0
    cll2 = cjg3 + cll1
    cll3 = cjh0 + cll1
    cll4 = clk4 + clk5
    cll5 = clk2 + clk8
    cll6 = max(cll4, cll5)
    cll7 = clj5 + cll6
    cll8 = max(clk9, cll7)
    cll9 = cjg3 + cll8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clm1, clm3, clm4, clm5, clm9.
    clm0 = bzj2 + cll9
    clm1 = max(cll3, clm0)
    clm2 = bbl7 + clm1
    clm3 = max(cll2, clm2)
    clm4 = bmh1 + bnn1
    clm5 = abi9 + clm4
    clm6 = bmi3 + bnn1
    clm7 = max(ac9, bf7)
    clm8 = bmh1 + clm7
    clm9 = max(clm6, clm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cln3, cln4, cln6, cln7, cln8, cln9.
    cln0 = abi9 + clm9
    cln1 = max(clm4, cln0)
    cln2 = iv3 + cln1
    cln3 = max(clm5, cln2)
    cln4 = clm3 + cln3
    cln5 = clj4 + cln4
    cln6 = ckx7 + cln5
    cln7 = ckn9 + cln6
    cln8 = ckx4 + cln5
    cln9 = clm3 + cln1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clo7, clo8, clo9.
    clo0 = clm1 + cln3
    clo1 = max(cln9, clo0)
    clo2 = clj4 + clo1
    clo3 = clj1 + cln4
    clo4 = max(clo2, clo3)
    clo5 = ckx7 + clo4
    clo6 = max(cln8, clo5)
    clo7 = ckn9 + clo6
    clo8 = cka3 + ckn5
    clo9 = cka1 + ckn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clp2, clp4, clp5, clp6, clp8, clp9.
    clp0 = max(clo8, clo9)
    clp1 = cln6 + clp0
    clp2 = max(clo7, clp1)
    clp3 = ac9 + clp2
    clp4 = max(cln7, clp3)
    clp5 = max(fz6, uz9)
    clp6 = max(g4, h8)
    clp7 = chx7 + clp6
    clp8 = max(chx9, clp7)
    clp9 = max(bpu8, cab2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clq1, clq2, clq4, clq5, clq6, clq9.
    clq0 = max(aqm1, clp9)
    clq1 = ac9 + clq0
    clq2 = cco6 + cki7
    clq3 = clq1 + clq2
    clq4 = clp8 + clq3
    clq5 = ajt8 + clq4
    clq6 = chx7 + clq3
    clq7 = cco6 + cki5
    clq8 = ccp1 + cki7
    clq9 = max(clq7, clq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clr6, clr8, clr9.
    clr0 = clq1 + clq9
    clr1 = clp9 + clq2
    clr2 = max(clr0, clr1)
    clr3 = clp8 + clr2
    clr4 = max(clq6, clr3)
    clr5 = bft5 + clr4
    clr6 = max(clq5, clr5)
    clr7 = jf8 + bfu7
    clr8 = max(bft2, clr7)
    clr9 = max(am2, dq5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clt6, clt9.
    clt0 = clr8 + clr9
    clt1 = clr6 + clt0
    clt2 = bfu7 + clr9
    clt3 = max(clr8, clt2)
    clt4 = bft5 + clq4
    clt5 = clt3 + clt4
    clt6 = max(clt1, clt5)
    clt7 = clp5 + clt6
    clt8 = clt0 + clt4
    clt9 = max(clt7, clt8)

    # Sums of side lengths: s1+s4+s5+s7+s9.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clu3, clu5, clu6, clu7, clu8, clu9.
    clu0 = agk6 + bxr5
    clu1 = max(j1, clu0)
    clu2 = chp6 + clu1
    clu3 = max(agn0, clu2)
    clu4 = s9 + oe3
    clu5 = max(fl4, clu4)
    clu6 = ny3 + clu5
    clu7 = j1 + aaf6
    clu8 = clu6 + clu7
    clu9 = j1 + aaf4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clv0, clv1, clv9.
    clv0 = max(hk0, jl8)
    clv1 = max(mi4, clv0)
    clv2 = max(oy2, clv1)
    clv3 = aaf6 + clv2
    clv4 = max(clu9, clv3)
    clv5 = clu6 + clv4
    clv6 = ny8 + clu5
    clv7 = max(ny3, clv6)
    clv8 = clu7 + clv7
    clv9 = max(clv5, clv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clw1, clw5, clw7, clw8, clw9.
    clw0 = qr6 + clv9
    clw1 = max(clu8, clw0)
    clw2 = clu3 + clw1
    clw3 = agn0 + chp6
    clw4 = dq4 + clu3
    clw5 = max(clw3, clw4)
    clw6 = clv9 + clw5
    clw7 = max(clw2, clw6)
    clw8 = fl9 + ckd9
    clw9 = bvn3 + clw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clx3, clx5, clx7, clx9.
    clx0 = fl9 + ckd7
    clx1 = max(ckd9, clx0)
    clx2 = bvn3 + clx1
    clx3 = max(clw8, clx2)
    clx4 = gg1 + clx3
    clx5 = max(clw9, clx4)
    clx6 = dq3 + bxy3
    clx7 = max(dq3, bxy3)
    clx8 = fc9 + clx7
    clx9 = max(clx6, clx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cly1, cly2, cly8, cly9.
    cly0 = acb4 + clx9
    cly1 = clx5 + cly0
    cly2 = clw7 + cly1
    cly3 = clx3 + cly0
    cly4 = acb4 + clx7
    cly5 = max(clx9, cly4)
    cly6 = clx5 + cly5
    cly7 = max(cly3, cly6)
    cly8 = clw1 + clw5
    cly9 = cly7 + cly8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: clz0, clz1, clz4, clz7, clz9.
    clz0 = max(cly2, cly9)
    clz1 = max(abo3, bbw6)
    clz2 = v0 + clz1
    clz3 = abo3 + bbw6
    clz4 = max(clz2, clz3)
    clz5 = wh6 + clz4
    clz6 = wh6 + clz1
    clz7 = max(clz4, clz6)
    clz8 = bcr2 + clz7
    clz9 = max(clz5, clz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cma5, cma8, cma9.
    cma0 = max(ek4, ml3)
    cma1 = il5 + cma0
    cma2 = max(bo2, cma1)
    cma3 = hv5 + byp4
    cma4 = max(rf3, cma3)
    cma5 = cma2 + cma4
    cma6 = cma0 + cma4
    cma7 = byp4 + cma2
    cma8 = max(cma6, cma7)
    cma9 = ew7 + cma8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmb0, cmb1, cmb4, cmb5, cmb9.
    cmb0 = max(cma5, cma9)
    cmb1 = clz9 + cmb0
    cmb2 = max(bw2, ml5)
    cmb3 = cdj2 + cmb2
    cmb4 = jg0 + cmb3
    cmb5 = cmb1 + cmb4
    cmb6 = ayb2 + cmb2
    cmb7 = max(cdj2, cmb6)
    cmb8 = jg0 + cmb7
    cmb9 = max(cmb3, cmb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmc6, cmc8, cmc9.
    cmc0 = cmb1 + cmb9
    cmc1 = clz7 + cmb0
    cmc2 = clz9 + cma8
    cmc3 = max(cmc1, cmc2)
    cmc4 = cmb4 + cmc3
    cmc5 = max(cmc0, cmc4)
    cmc6 = max(bei2, cku8)
    cmc7 = cmc5 + cmc6
    cmc8 = max(cmb5, cmc7)
    cmc9 = aj4 + cmc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmd1, cmd5, cmd6, cmd7, cmd8, cmd9.
    cmd0 = cmb5 + cmc6
    cmd1 = max(cmc9, cmd0)
    cmd2 = max(bfl3, boy4)
    cmd3 = cc4 + cmd2
    cmd4 = w1 + bfl3
    cmd5 = max(cmd3, cmd4)
    cmd6 = j1 + cmd5
    cmd7 = bfo5 + cmd6
    cmd8 = if7 + cmd3
    cmd9 = max(oy2, yi3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cme3, cme6, cme8, cme9.
    cme0 = cmd5 + cmd9
    cme1 = max(cmd8, cme0)
    cme2 = bfn5 + cme1
    cme3 = max(cmd7, cme2)
    cme4 = q4 + cme3
    cme5 = bfn5 + cmd6
    cme6 = max(cme4, cme5)
    cme7 = oh6 + vp2
    cme8 = max(j1, cme7)
    cme9 = cbm5 + cme8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmf6, cmf8, cmf9.
    cmf0 = vp2 + cbm7
    cmf1 = max(cme9, cmf0)
    cmf2 = cme6 + cmf1
    cmf3 = max(ac9, gl7)
    cmf4 = cmf1 + cmf3
    cmf5 = cbm7 + cme8
    cmf6 = max(cmf4, cmf5)
    cmf7 = cme3 + cmf6
    cmf8 = max(cmf2, cmf7)
    cmf9 = max(tn9, bff3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmg5, cmg8, cmg9.
    cmg0 = cmf8 + cmf9
    cmg1 = cme6 + cmf6
    cmg2 = max(cmg0, cmg1)
    cmg3 = a8 + cmg2
    cmg4 = cmf9 + cmg1
    cmg5 = max(cmg3, cmg4)
    cmg6 = t9 + cmg5
    cmg7 = a8 + cmg4
    cmg8 = max(cmg6, cmg7)
    cmg9 = cmd1 + cmg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmh7, cmh8, cmh9.
    cmh0 = clz0 + cmg9
    cmh1 = cmc8 + cmg8
    cmh2 = cmd1 + cmg5
    cmh3 = max(cmh1, cmh2)
    cmh4 = cly1 + cly8
    cmh5 = cmh3 + cmh4
    cmh6 = max(cmh0, cmh5)
    cmh7 = clt9 + cmh6
    cmh8 = ac2 + cmh6
    cmh9 = cmg9 + cmh4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmi0, cmi2, cmi3, cmi5, cmi6, cmi8, cmi9.
    cmi0 = max(cmh8, cmh9)
    cmi1 = clt6 + cmi0
    cmi2 = max(cmh7, cmi1)
    cmi3 = max(hv5, bfl3)
    cmi4 = byk6 + cmi3
    cmi5 = max(byk4, cmi4)
    cmi6 = max(bei2, bur3)
    cmi7 = max(abq0, boy4)
    cmi8 = max(fq3, cmi7)
    cmi9 = cmi6 + cmi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmj1, cmj2, cmj8, cmj9.
    cmj0 = ckz7 + cmi9
    cmj1 = cgy9 + cmj0
    cmj2 = cmi5 + cmj1
    cmj3 = max(cmi6, cmi8)
    cmj4 = ckz7 + cmj3
    cmj5 = cky2 + cmi9
    cmj6 = max(cmj4, cmj5)
    cmj7 = cgy9 + cmj6
    cmj8 = max(cmj0, cmj7)
    cmj9 = byk4 + cmi3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmk2, cmk4, cmk7, cmk9.
    cmk0 = max(q4, du7)
    cmk1 = cmi5 + cmk0
    cmk2 = max(cmj9, cmk1)
    cmk3 = cmj8 + cmk2
    cmk4 = max(cmj2, cmk3)
    cmk5 = qd2 + bzg3
    cmk6 = aj4 + bzg3
    cmk7 = max(bzg5, cmk6)
    cmk8 = qd5 + cmk7
    cmk9 = max(cmk5, cmk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cml3, cml4, cml8, cml9.
    cml0 = ac9 + cmk9
    cml1 = qd2 + cmk7
    cml2 = max(cml0, cml1)
    cml3 = cld4 + cml2
    cml4 = cmk4 + cml3
    cml5 = cld4 + cmk9
    cml6 = cle0 + cml2
    cml7 = max(cml5, cml6)
    cml8 = cmj1 + cmk2
    cml9 = cml7 + cml8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmm0, cmm3, cmm7, cmm9.
    cmm0 = max(cml4, cml9)
    cmm1 = e8 + cmm0
    cmm2 = cml3 + cml8
    cmm3 = max(cmm1, cmm2)
    cmm4 = oh6 + adb8
    cmm5 = max(adc0, cmm4)
    cmm6 = max(h7, dq8)
    cmm7 = cmm5 + cmm6
    cmm8 = adb8 + cmm6
    cmm9 = max(cmm5, cmm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmn1, cmn4, cmn5, cmn9.
    cmn0 = bpk7 + cmm9
    cmn1 = max(cmm7, cmn0)
    cmn2 = ac9 + cmn1
    cmn3 = bpk7 + cmm7
    cmn4 = max(cmn2, cmn3)
    cmn5 = ciz1 + cke3
    cmn6 = max(cq4, wc2)
    cmn7 = bzc8 + cmn6
    cmn8 = max(j1, cmn7)
    cmn9 = cke3 + cmn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmo0, cmo2, cmo3, cmo4, cmo5, cmo9.
    cmo0 = max(ciz1, cmn9)
    cmo1 = bih6 + cmo0
    cmo2 = max(cmn5, cmo1)
    cmo3 = cmn4 + cmo2
    cmo4 = j1 + bpr8
    cmo5 = cja3 + cmo4
    cmo6 = max(ar3, abt6)
    cmo7 = bpr8 + cmo6
    cmo8 = max(j1, cmo7)
    cmo9 = cja3 + cmo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmp0, cmp2, cmp4, cmp6, cmp7, cmp8, cmp9.
    cmp0 = max(cmo4, cmo9)
    cmp1 = jf8 + cmp0
    cmp2 = max(cmo5, cmp1)
    cmp3 = max(og6, ada3)
    cmp4 = max(bfk8, cmp3)
    cmp5 = ml2 + cmp4
    cmp6 = max(j1, cmp5)
    cmp7 = cmp2 + cmp6
    cmp8 = agk4 + cmp7
    cmp9 = cmo3 + cmp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmq6, cmq8, cmq9.
    cmq0 = max(eq5, ol4)
    cmq1 = bo6 + axb8
    cmq2 = cmq0 + cmq1
    cmq3 = max(cg7, cr4)
    cmq4 = max(h7, cmq3)
    cmq5 = cmq0 + cmq4
    cmq6 = max(cmq1, cmq5)
    cmq7 = bch3 + cmq6
    cmq8 = max(cmq2, cmq7)
    cmq9 = max(hb3, hl4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmr3, cmr6, cmr7, cmr8, cmr9.
    cmr0 = qo6 + cmq9
    cmr1 = max(qo6, cmq9)
    cmr2 = aab7 + cmr1
    cmr3 = max(cmr0, cmr2)
    cmr4 = du9 + cmr3
    cmr5 = aab7 + cmr0
    cmr6 = max(cmr4, cmr5)
    cmr7 = cho5 + ckp6
    cmr8 = cho5 + ckp4
    cmr9 = cho8 + ckp6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmt6, cmt8, cmt9.
    cmt0 = max(cmr8, cmr9)
    cmt1 = fl9 + cmt0
    cmt2 = max(cmr7, cmt1)
    cmt3 = cmr6 + cmt2
    cmt4 = fl9 + cmr7
    cmt5 = h8 + cmt2
    cmt6 = max(cmt4, cmt5)
    cmt7 = cmr3 + cmt6
    cmt8 = max(cmt3, cmt7)
    cmt9 = dq3 + arx4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmu7, cmu9.
    cmu0 = dq3 + arx1
    cmu1 = max(arx4, cmu0)
    cmu2 = oi7 + cmu1
    cmu3 = max(cmt9, cmu2)
    cmu4 = bmd2 + cmu3
    cmu5 = bmd2 + cmu1
    cmu6 = bmd0 + cmu3
    cmu7 = max(cmu5, cmu6)
    cmu8 = cf6 + cmu7
    cmu9 = max(cmu4, cmu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmv0, cmv6, cmv7, cmv9.
    cmv0 = agn0 + cmu9
    cmv1 = cmt8 + cmv0
    cmv2 = agn0 + cmu7
    cmv3 = agk9 + cmu9
    cmv4 = max(cmv2, cmv3)
    cmv5 = fq4 + cmt8
    cmv6 = cmr6 + cmt6
    cmv7 = max(cmv5, cmv6)
    cmv8 = cmv4 + cmv7
    cmv9 = max(cmv1, cmv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmw2, cmw6, cmw8, cmw9.
    cmw0 = be5 + cmv9
    cmw1 = cmv0 + cmv7
    cmw2 = max(cmw0, cmw1)
    cmw3 = bo2 + bfw5
    cmw4 = bo2 + bfx9
    cmw5 = bfw5 + cck7
    cmw6 = max(cmw4, cmw5)
    cmw7 = bc0 + cmw6
    cmw8 = max(cmw3, cmw7)
    cmw9 = cmw2 + cmw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmx1, cmx9.
    cmx0 = cmq8 + cmw9
    cmx1 = bxg9 + cmx0
    cmx2 = cmq6 + cmw9
    cmx3 = cmw2 + cmw6
    cmx4 = cmv9 + cmw8
    cmx5 = max(cmx3, cmx4)
    cmx6 = cmq8 + cmx5
    cmx7 = max(cmx2, cmx6)
    cmx8 = bxg9 + cmx7
    cmx9 = max(cmx0, cmx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmy1, cmy3, cmy8, cmy9.
    cmy0 = fc9 + cmx9
    cmy1 = max(cmx1, cmy0)
    cmy2 = cku8 + clz4
    cmy3 = rf3 + cmy2
    cmy4 = rf3 + clz1
    cmy5 = cku8 + cmy4
    cmy6 = max(du7, gq9)
    cmy7 = cmy2 + cmy6
    cmy8 = max(cmy5, cmy7)
    cmy9 = aj4 + cmy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cmz4, cmz6, cmz7, cmz8, cmz9.
    cmz0 = max(cmy3, cmy9)
    cmz1 = cmv6 + cmz0
    cmz2 = cmt8 + cmz0
    cmz3 = cmv6 + cmy8
    cmz4 = max(cmz2, cmz3)
    cmz5 = du7 + cmz4
    cmz6 = max(cmz1, cmz5)
    cmz7 = cmy1 + cmz6
    cmz8 = cki1 + cmz7
    cmz9 = cmp9 + cmz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cna3, cna9.
    cna0 = cmn1 + cmo2
    cna1 = cmn4 + cmo0
    cna2 = max(cna0, cna1)
    cna3 = cmp8 + cna2
    cna4 = cmp0 + cmp6
    cna5 = cmp2 + cmp4
    cna6 = max(cna4, cna5)
    cna7 = agk4 + cna6
    cna8 = max(cmp7, cna7)
    cna9 = cmo3 + cna8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnb9.
    cnb0 = max(cna3, cna9)
    cnb1 = cmz8 + cnb0
    cnb2 = ckh9 + cmz7
    cnb3 = cmy1 + cmz4
    cnb4 = cmx9 + cmz6
    cnb5 = max(cnb3, cnb4)
    cnb6 = cki1 + cnb5
    cnb7 = max(cnb2, cnb6)
    cnb8 = cmp9 + cnb7
    cnb9 = max(cnb1, cnb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnc2, cnc7, cnc9.
    cnc0 = fz6 + cnb9
    cnc1 = max(cmz9, cnc0)
    cnc2 = cmm3 + cnc1
    cnc3 = cmi2 + cnc2
    cnc4 = cmm0 + cnc1
    cnc5 = cmm3 + cnb9
    cnc6 = max(cnc4, cnc5)
    cnc7 = clt9 + cmi0
    cnc8 = cnc6 + cnc7
    cnc9 = max(cnc3, cnc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnd2, cnd4, cnd8, cnd9.
    cnd0 = oe3 + cnc9
    cnd1 = cnc2 + cnc7
    cnd2 = max(cnd0, cnd1)
    cnd3 = clp4 + cnd2
    cnd4 = cjo3 + cnd3
    cnd5 = cjb8 + cjo2
    cnd6 = cjc1 + cjn9
    cnd7 = max(cnd5, cnd6)
    cnd8 = cnd3 + cnd7
    cnd9 = clp4 + cnc9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cne5, cne7, cne9.
    cne0 = clp2 + cnd2
    cne1 = max(cnd9, cne0)
    cne2 = cjo3 + cne1
    cne3 = max(cnd8, cne2)
    cne4 = l3 + cne3
    cne5 = max(cnd4, cne4)
    cne6 = ciy6 + cne5
    cne7 = cir6 + ciy4
    cne8 = cne3 + cne7
    cne9 = max(cne6, cne8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnf3, cnf4, cnf7, cnf8, cnf9.
    cnf0 = jf7 + cne9
    cnf1 = cne5 + cne7
    cnf2 = max(cnf0, cnf1)
    cnf3 = cho2 + cnf2
    cnf4 = bzb7 + cnf3
    cnf5 = cho0 + cnf2
    cnf6 = cho2 + cne9
    cnf7 = max(cnf5, cnf6)
    cnf8 = cd6 + bzb7
    cnf9 = bxa9 + bzb5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cng0, cng2, cng3, cng6, cng7, cng8, cng9.
    cng0 = max(cnf8, cnf9)
    cng1 = cnf7 + cng0
    cng2 = max(cnf4, cng1)
    cng3 = max(w2, abt8)
    cng4 = mz6 + cng3
    cng5 = k5 + cng3
    cng6 = max(z4, cng5)
    cng7 = max(cng4, cng6)
    cng8 = kx5 + cng7
    cng9 = ig7 + cng8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnh3, cnh5, cnh7, cnh8, cnh9.
    cnh0 = kx5 + cng3
    cnh1 = max(cng7, cnh0)
    cnh2 = lh3 + cnh1
    cnh3 = max(cng9, cnh2)
    cnh4 = max(ad4, iu4)
    cnh5 = max(w8, ae5)
    cnh6 = cnh4 + cnh5
    cnh7 = max(ad3, cnh6)
    cnh8 = max(p4, og7)
    cnh9 = cnh7 + cnh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cni1, cni4, cni7, cni8, cni9.
    cni0 = ad3 + cnh5
    cni1 = max(g0, l1)
    cni2 = cnh7 + cni1
    cni3 = max(cni0, cni2)
    cni4 = max(cnh9, cni3)
    cni5 = ab9 + cni4
    cni6 = cnh8 + cni3
    cni7 = max(cni5, cni6)
    cni8 = lf1 + cni7
    cni9 = cnh3 + cni8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnj4, cnj7, cnj8, cnj9.
    cnj0 = lf1 + cni4
    cnj1 = max(cni7, cnj0)
    cnj2 = lh3 + cng8
    cnj3 = cnj1 + cnj2
    cnj4 = max(cni9, cnj3)
    cnj5 = bj3 + cnj4
    cnj6 = cni8 + cnj2
    cnj7 = max(cnj5, cnj6)
    cnj8 = max(j0, ij1)
    cnj9 = da1 + cnj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnk1, cnk4, cnk6, cnk7, cnk9.
    cnk0 = max(iu2, cnj9)
    cnk1 = j1 + cnk0
    cnk2 = j1 + cnj8
    cnk3 = aj7 + cnk0
    cnk4 = max(cnk2, cnk3)
    cnk5 = ae3 + cnk4
    cnk6 = max(cnk1, cnk5)
    cnk7 = akm7 + cnk6
    cnk8 = a8 + bcc8
    cnk9 = max(bcd1, cnk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnl1, cnl2, cnl6, cnl9.
    cnl0 = adc7 + cnk9
    cnl1 = cnk7 + cnl0
    cnl2 = cnj7 + cnl1
    cnl3 = akm5 + cnk6
    cnl4 = akm7 + cnk4
    cnl5 = max(cnl3, cnl4)
    cnl6 = cnl0 + cnl5
    cnl7 = adc2 + cnk9
    cnl8 = adc7 + bcc8
    cnl9 = max(cnl7, cnl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnm6, cnm7, cnm8, cnm9.
    cnm0 = cnk7 + cnl9
    cnm1 = max(cnl6, cnm0)
    cnm2 = cnj7 + cnm1
    cnm3 = cnj4 + cnl1
    cnm4 = max(cnm2, cnm3)
    cnm5 = awv6 + cnm4
    cnm6 = max(cnl2, cnm5)
    cnm7 = max(aj7, og6)
    cnm8 = max(ae3, bp7)
    cnm9 = cnm7 + cnm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnn0, cnn3, cnn4, cnn7, cnn8, cnn9.
    cnn0 = max(j1, cnm9)
    cnn1 = max(a8, anu5)
    cnn2 = cgx3 + cnn1
    cnn3 = max(cgv9, cnn2)
    cnn4 = cnn0 + cnn3
    cnn5 = yu1 + agk6
    cnn6 = eq5 + cej2
    cnn7 = max(cnn5, cnn6)
    cnn8 = cc4 + cnn7
    cnn9 = eq5 + cnn5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cno0, cno1, cno5, cno7, cno8, cno9.
    cno0 = max(cnn8, cnn9)
    cno1 = max(ac9, ec5)
    cno2 = cno0 + cno1
    cno3 = cnn7 + cno1
    cno4 = max(cno0, cno3)
    cno5 = max(bj3, og4)
    cno6 = cno4 + cno5
    cno7 = max(cno2, cno6)
    cno8 = it1 + cno7
    cno9 = cno2 + cno5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnp0, cnp4, cnp6, cnp9.
    cnp0 = max(cno8, cno9)
    cnp1 = max(iu7, abt6)
    cnp2 = max(dd5, cnp1)
    cnp3 = max(aj7, cnp2)
    cnp4 = max(a3, h7)
    cnp5 = cnp3 + cnp4
    cnp6 = max(j1, cnp5)
    cnp7 = ld8 + cnp6
    cnp8 = cdm9 + cnp3
    cnp9 = max(cnp7, cnp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnq2, cnq3, cnq6, cnq7, cnq8, cnq9.
    cnq0 = max(cm6, cej2)
    cnq1 = fc1 + cnq0
    cnq2 = max(j1, cnq1)
    cnq3 = max(cew8, cno5)
    cnq4 = cnq0 + cnq3
    cnq5 = max(cnq2, cnq4)
    cnq6 = awv3 + cnq5
    cnq7 = a0 + xk2
    cnq8 = max(kn2, cnq7)
    cnq9 = aur1 + cnq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnr6, cnr7, cnr8, cnr9.
    cnr0 = max(j1, cnq9)
    cnr1 = cnq2 + cnq3
    cnr2 = cnr0 + cnr1
    cnr3 = max(cnq6, cnr2)
    cnr4 = gd6 + cnr3
    cnr5 = awv3 + cnr1
    cnr6 = max(cnr4, cnr5)
    cnr7 = cnp9 + cnr6
    cnr8 = cdm9 + cnp6
    cnr9 = cnr3 + cnr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnt0, cnt3, cnt6, cnt7, cnt8, cnt9.
    cnt0 = max(cnr7, cnr9)
    cnt1 = aer0 + azp5
    cnt2 = axe0 + azp5
    cnt3 = max(cnt1, cnt2)
    cnt4 = bj3 + cnt3
    cnt5 = aer0 + cnt2
    cnt6 = max(cnt4, cnt5)
    cnt7 = max(au4, cno5)
    cnt8 = max(ahm0, cnt7)
    cnt9 = awv3 + cnt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnu1, cnu6, cnu8, cnu9.
    cnu0 = max(i6, kn2)
    cnu1 = max(bvf2, cnu0)
    cnu2 = max(dw7, cnu1)
    cnu3 = aur1 + cnu2
    cnu4 = max(j1, cnu3)
    cnu5 = cnt8 + cnu4
    cnu6 = max(awv3, cnu5)
    cnu7 = anx0 + cnu6
    cnu8 = max(cnt9, cnu7)
    cnu9 = cnt6 + cnu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnv6, cnv9.
    cnv0 = cnt0 + cnu9
    cnv1 = cnt6 + cnu6
    cnv2 = cnt3 + cnu8
    cnv3 = max(cnv1, cnv2)
    cnv4 = cnr6 + cnr8
    cnv5 = cnv3 + cnv4
    cnv6 = max(cnv0, cnv5)
    cnv7 = k5 + cnv6
    cnv8 = cnu9 + cnv4
    cnv9 = max(cnv7, cnv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnw0, cnw1, cnw4, cnw6, cnw7, cnw8, cnw9.
    cnw0 = max(cc4, pl2)
    cnw1 = max(ln6, ye5)
    cnw2 = ac9 + cnw1
    cnw3 = ln6 + ye5
    cnw4 = max(cnw2, cnw3)
    cnw5 = ck8 + bxd3
    cnw6 = max(bxd1, cnw5)
    cnw7 = cnw4 + cnw6
    cnw8 = j1 + cfo5
    cnw9 = cno1 + cnw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnx0, cnx1, cnx4, cnx5, cnx9.
    cnx0 = cnw7 + cnw9
    cnx1 = cnw0 + cnx0
    cnx2 = cnw1 + cnw6
    cnx3 = bxd3 + cnw4
    cnx4 = max(cnx2, cnx3)
    cnx5 = cnw9 + cnx4
    cnx6 = cci2 + cfo5
    cnx7 = max(j1, cnx6)
    cnx8 = cno1 + cnx7
    cnx9 = max(cnw8, cnx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cny3, cny5, cny6, cny7, cny8, cny9.
    cny0 = cnw7 + cnx9
    cny1 = max(cnx5, cny0)
    cny2 = cnw0 + cny1
    cny3 = max(cnx0, cny2)
    cny4 = cb3 + cny3
    cny5 = max(cnx1, cny4)
    cny6 = cnv9 + cny5
    cny7 = max(bj3, cv0)
    cny8 = cfo5 + cny7
    cny9 = ck8 + cny8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cnz3, cnz6, cnz9.
    cnz0 = cnw1 + cny9
    cnz1 = max(cfo5, cny7)
    cnz2 = ck8 + cnz1
    cnz3 = max(cny8, cnz2)
    cnz4 = cnw4 + cnz3
    cnz5 = max(cnz0, cnz4)
    cnz6 = ar8 + cnz5
    cnz7 = cnw4 + cny9
    cnz8 = aj5 + cnz5
    cnz9 = max(cnz7, cnz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coa0, coa3, coa5, coa6, coa7, coa8, coa9.
    coa0 = max(cnz6, cnz9)
    coa1 = ae3 + coa0
    coa2 = ar8 + cnz9
    coa3 = max(coa1, coa2)
    coa4 = cny6 + coa3
    coa5 = cnp0 + coa4
    coa6 = cnn4 + coa5
    coa7 = cno7 + coa4
    coa8 = cny6 + coa0
    coa9 = cnv9 + cny3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cob6, cob9.
    cob0 = cnv6 + cny5
    cob1 = max(coa9, cob0)
    cob2 = coa3 + cob1
    cob3 = max(coa8, cob2)
    cob4 = cnp0 + cob3
    cob5 = max(coa7, cob4)
    cob6 = cnn4 + cob5
    cob7 = cgx3 + cnn0
    cob8 = cnm7 + cnn3
    cob9 = max(cob7, cob8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coc3, coc4, coc8, coc9.
    coc0 = coa5 + cob9
    coc1 = max(cob6, coc0)
    coc2 = jf7 + coc1
    coc3 = max(coa6, coc2)
    coc4 = cnm6 + coc3
    coc5 = awv6 + cnl2
    coc6 = max(ac9, bc3)
    coc7 = cnm6 + coc6
    coc8 = max(coc5, coc7)
    coc9 = coc1 + coc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cod0, cod1, cod3, cod4, cod5, cod7, cod8, cod9.
    cod0 = max(coc4, coc9)
    cod1 = max(cv8, jf7)
    cod2 = an2 + ku1
    cod3 = max(ku4, cod2)
    cod4 = max(au3, de2)
    cod5 = max(dd8, dw7)
    cod6 = iq6 + cod5
    cod7 = max(j1, cod6)
    cod8 = max(ec3, acq8)
    cod9 = ac9 + cod8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coe2, coe4, coe5, coe7, coe8, coe9.
    coe0 = ec3 + acq8
    coe1 = max(cod9, coe0)
    coe2 = cod7 + coe1
    coe3 = cod4 + coe2
    coe4 = z4 + coe3
    coe5 = cod3 + coe4
    coe6 = max(hz0, oy4)
    coe7 = coe3 + coe6
    coe8 = cod7 + cod8
    coe9 = cod5 + coe1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cof0, cof6, cof8, cof9.
    cof0 = max(coe8, coe9)
    cof1 = z4 + cof0
    cof2 = cod4 + cof1
    cof3 = max(coe7, cof2)
    cof4 = an2 + ku4
    cof5 = bj3 + cod3
    cof6 = max(cof4, cof5)
    cof7 = cof3 + cof6
    cof8 = max(coe5, cof7)
    cof9 = z2 + cnx4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cog6, cog9.
    cog0 = max(cnw7, cof9)
    cog1 = gm0 + cog0
    cog2 = z2 + cnw7
    cog3 = max(cog1, cog2)
    cog4 = ad1 + ku9
    cog5 = max(ku6, cog4)
    cog6 = cog3 + cog5
    cog7 = ku9 + cog3
    cog8 = cog0 + cog5
    cog9 = max(cog7, cog8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coh4, coh5, coh9.
    coh0 = eh0 + cog9
    coh1 = max(cog6, coh0)
    coh2 = bx4 + cnk4
    coh3 = max(cnk1, coh2)
    coh4 = chk6 + coh3
    coh5 = coh1 + coh4
    coh6 = cgl2 + coh3
    coh7 = chk6 + cnk4
    coh8 = max(coh6, coh7)
    coh9 = coh1 + coh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coi1, coi3, coi6, coi8, coi9.
    coi0 = cog9 + coh4
    coi1 = max(coh9, coi0)
    coi2 = cv3 + coi1
    coi3 = max(coh5, coi2)
    coi4 = al2 + coe2
    coi5 = al2 + cof0
    coi6 = max(coe2, coi5)
    coi7 = ab1 + coi6
    coi8 = max(coi4, coi7)
    coi9 = max(ab1, ar7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coj1, coj2, coj4, coj5, coj6, coj7, coj9.
    coj0 = max(ab1, cny7)
    coj1 = coi9 + coj0
    coj2 = ar8 + coj1
    coj3 = coi8 + coj2
    coj4 = coi3 + coj3
    coj5 = cof8 + coj4
    coj6 = coi1 + coj3
    coj7 = coi6 + coj2
    coj8 = max(coi9, coj0)
    coj9 = ar8 + coj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cok0, cok7, cok9.
    cok0 = max(coj1, coj9)
    cok1 = coi8 + cok0
    cok2 = max(coj7, cok1)
    cok3 = coi3 + cok2
    cok4 = max(coj6, cok3)
    cok5 = coe4 + cof6
    cok6 = azc5 + cof8
    cok7 = max(cok5, cok6)
    cok8 = cok4 + cok7
    cok9 = max(coj5, cok8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: col0, col4, col7, col8, col9.
    col0 = max(cq8, awx9)
    col1 = max(ac9, col0)
    col2 = cok9 + col1
    col3 = coj4 + cok7
    col4 = max(col2, col3)
    col5 = cod1 + col4
    col6 = col1 + col3
    col7 = max(col5, col6)
    col8 = cod0 + col7
    col9 = coc3 + coc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: com1, com4, com7, com9.
    com0 = col4 + col9
    com1 = max(col8, com0)
    com2 = dg4 + com1
    com3 = col7 + col9
    com4 = max(com2, com3)
    com5 = max(cv2, ij1)
    com6 = max(eg0, com5)
    com7 = dj3 + com6
    com8 = max(dk5, eg0)
    com9 = com8 + com5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: con7, con8, con9.
    con0 = ad1 + com9
    con1 = max(com7, con0)
    con2 = ajo7 + con1
    con3 = azd0 + com9
    con4 = max(con2, con3)
    con5 = apj3 + con4
    con6 = azd0 + con1
    con7 = max(con5, con6)
    con8 = ac9 + con7
    con9 = apj3 + con6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coo0, coo1, coo5, coo7, coo8, coo9.
    coo0 = max(con8, con9)
    coo1 = er9 + com7
    coo2 = ed4 + coo1
    coo3 = axa3 + com7
    coo4 = j1 + com9
    coo5 = max(coo3, coo4)
    coo6 = ef6 + coo5
    coo7 = max(coo2, coo6)
    coo8 = azf8 + coo7
    coo9 = coo0 + coo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cop5, cop7, cop9.
    cop0 = con7 + coo8
    cop1 = azf8 + coo5
    cop2 = azg9 + coo7
    cop3 = max(cop1, cop2)
    cop4 = coo0 + cop3
    cop5 = max(cop0, cop4)
    cop6 = ae3 + cop5
    cop7 = max(coo9, cop6)
    cop8 = abn4 + ajp3
    cop9 = max(ajo8, cop8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coq1, coq6, coq8, coq9.
    coq0 = aoi0 + cop9
    coq1 = max(bwj6, coq0)
    coq2 = hz6 + hz6
    coq3 = max(ayj2, coq2)
    coq4 = cb3 + coq3
    coq5 = cb3 + hz6
    coq6 = max(coq3, coq5)
    coq7 = cni1 + coq6
    coq8 = max(coq4, coq7)
    coq9 = cga9 + coq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cor0, cor2, cor4, cor5, cor6, cor8, cor9.
    cor0 = coq1 + coq9
    cor1 = azk4 + cnh8
    cor2 = max(azk6, cor1)
    cor3 = aoh6 + cen7
    cor4 = max(cen3, cor3)
    cor5 = cor2 + cor4
    cor6 = cor0 + cor5
    cor7 = awv6 + azm5
    cor8 = max(j1, cor7)
    cor9 = aoe6 + cor8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cot0, cot2, cot4, cot5, cot6, cot7, cot8, cot9.
    cot0 = max(awv3, cor9)
    cot1 = bx8 + ef9
    cot2 = max(o4, cot1)
    cot3 = cd1 + cfx7
    cot4 = max(wc1, cot3)
    cot5 = uw9 + cot4
    cot6 = cot2 + cot5
    cot7 = cot0 + cot6
    cot8 = ape7 + cot7
    cot9 = adw9 + cot8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cou1, cou2, cou5, cou8, cou9.
    cou0 = cor6 + cot9
    cou1 = cop7 + cou0
    cou2 = cop5 + cou0
    cou3 = bx8 + cot5
    cou4 = uw9 + cfx7
    cou5 = max(cot4, cou4)
    cou6 = cot2 + cou5
    cou7 = max(cou3, cou6)
    cou8 = cot0 + cou7
    cou9 = cor8 + cot6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cov5, cov9.
    cov0 = max(cou8, cou9)
    cov1 = ape7 + cov0
    cov2 = max(cot7, cov1)
    cov3 = adw9 + cov2
    cov4 = max(cot8, cov3)
    cov5 = cor6 + cov4
    cov6 = azk4 + cor4
    cov7 = cen7 + cor2
    cov8 = max(cov6, cov7)
    cov9 = cor0 + cov8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cow9.
    cow0 = cop9 + coq9
    cow1 = cga9 + coq6
    cow2 = cga7 + coq8
    cow3 = max(cow1, cow2)
    cow4 = coq1 + cow3
    cow5 = max(cow0, cow4)
    cow6 = cor5 + cow5
    cow7 = max(cov9, cow6)
    cow8 = cot9 + cow7
    cow9 = max(cov5, cow8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cox4, cox5, cox8, cox9.
    cox0 = cop7 + cow9
    cox1 = max(cou2, cox0)
    cox2 = de2 + cox1
    cox3 = max(cou1, cox2)
    cox4 = com4 + cox3
    cox5 = cng2 + cox4
    cox6 = com4 + cox1
    cox7 = com1 + cox3
    cox8 = max(cox6, cox7)
    cox9 = cnf3 + cng0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coy1, coy2, coy5, coy7, coy8, coy9.
    coy0 = cox8 + cox9
    coy1 = max(cox5, coy0)
    coy2 = j1 + uf7
    coy3 = uf7 + byh2
    coy4 = max(j1, coy3)
    coy5 = max(il5, pn9)
    coy6 = coy4 + coy5
    coy7 = max(coy2, coy6)
    coy8 = max(cv2, aat4)
    coy9 = max(ml5, pn9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: coz2, coz5, coz7, coz9.
    coz0 = r9 + bwc0
    coz1 = max(j1, coz0)
    coz2 = coy9 + coz1
    coz3 = anm0 + coz2
    coz4 = bwc0 + coy9
    coz5 = max(coz1, coz4)
    coz6 = anm0 + coz5
    coz7 = max(coz2, coz6)
    coz8 = hx1 + coz7
    coz9 = max(coz3, coz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpa3, cpa4, cpa5, cpa6, cpa7, cpa9.
    cpa0 = aiu9 + coz9
    cpa1 = max(p4, bvi0)
    cpa2 = bcj5 + cpa1
    cpa3 = max(bcj0, cpa2)
    cpa4 = cpa0 + cpa3
    cpa5 = j1 + cpa4
    cpa6 = coy8 + cpa5
    cpa7 = bcj5 + cpa0
    cpa8 = aiu9 + coz7
    cpa9 = max(coz9, cpa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpb8, cpb9.
    cpb0 = cpa3 + cpa9
    cpb1 = max(cpa7, cpb0)
    cpb2 = j1 + cpb1
    cpb3 = max(yu4, cad6)
    cpb4 = max(vj7, cpb3)
    cpb5 = cpa4 + cpb4
    cpb6 = max(cpb2, cpb5)
    cpb7 = coy8 + cpb6
    cpb8 = max(cpa5, cpb7)
    cpb9 = ew7 + cpb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpc0, cpc1, cpc3, cpc5, cpc6, cpc9.
    cpc0 = max(cpa6, cpb9)
    cpc1 = max(o1, bbw6)
    cpc2 = axi2 + cpc1
    cpc3 = max(axi9, cpc2)
    cpc4 = auv4 + cpc3
    cpc5 = axi9 + cpc1
    cpc6 = max(cpc4, cpc5)
    cpc7 = nc1 + cpc6
    cpc8 = auv4 + cpc5
    cpc9 = max(cpc7, cpc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpd0, cpd1, cpd5, cpd8, cpd9.
    cpd0 = cpc0 + cpc9
    cpd1 = coy7 + cpd0
    cpd2 = cpc0 + cpc6
    cpd3 = cpb8 + cpc9
    cpd4 = max(cpd2, cpd3)
    cpd5 = max(t9, iw2)
    cpd6 = coy7 + cpd5
    cpd7 = coy2 + coy5
    cpd8 = max(cpd6, cpd7)
    cpd9 = cpd4 + cpd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpe2, cpe5, cpe6, cpe7, cpe8, cpe9.
    cpe0 = max(cpd1, cpd9)
    cpe1 = max(bv2, dk4)
    cpe2 = max(ov2, cpe1)
    cpe3 = max(cv2, fj2)
    cpe4 = bnz6 + cpe3
    cpe5 = max(bnz3, cpe4)
    cpe6 = max(ok0, bch7)
    cpe7 = cpe5 + cpe6
    cpe8 = cpe2 + cpe7
    cpe9 = cpe0 + cpe8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpf4, cpf6, cpf7, cpf9.
    cpf0 = bnz6 + cpe6
    cpf1 = max(cpe5, cpf0)
    cpf2 = cpe2 + cpf1
    cpf3 = max(cpe7, cpf2)
    cpf4 = cpd0 + cpd8
    cpf5 = cpf3 + cpf4
    cpf6 = max(cpe9, cpf5)
    cpf7 = max(byq2, clf4)
    cpf8 = max(ar3, cpf7)
    cpf9 = t9 + cpf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpg1, cpg3, cpg7, cpg8, cpg9.
    cpg0 = max(cf6, pi7)
    cpg1 = max(eq1, cpg0)
    cpg2 = cpf7 + cpg1
    cpg3 = max(cpf9, cpg2)
    cpg4 = max(k9, v0)
    cpg5 = max(bvi0, cpg4)
    cpg6 = max(pi6, afu5)
    cpg7 = cpg5 + cpg6
    cpg8 = cpg3 + cpg7
    cpg9 = max(cpg5, cpg6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cph6, cph7, cph8, cph9.
    cph0 = cpf9 + cpg1
    cph1 = max(iw2, bav0)
    cph2 = cpg3 + cph1
    cph3 = max(cph0, cph2)
    cph4 = cpg9 + cph3
    cph5 = max(cpg8, cph4)
    cph6 = max(fc1, bpg6)
    cph7 = bve9 + cph6
    cph8 = cph5 + cph7
    cph9 = cpg7 + cph3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpi1, cpi4, cpi5, cpi6, cpi7, cpi8, cpi9.
    cpi0 = cph6 + cph9
    cpi1 = max(cph8, cpi0)
    cpi2 = if6 + cpi1
    cpi3 = cph7 + cph9
    cpi4 = max(cpi2, cpi3)
    cpi5 = max(et5, iq6)
    cpi6 = j1 + ali8
    cpi7 = cpi5 + cpi6
    cpi8 = pr5 + ali8
    cpi9 = j1 + alj2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpj2, cpj4, cpj7, cpj8, cpj9.
    cpj0 = max(cpi8, cpi9)
    cpj1 = cpi5 + cpj0
    cpj2 = max(cpi6, cpj1)
    cpj3 = abt5 + cpj2
    cpj4 = max(cpi7, cpj3)
    cpj5 = h7 + ml4
    cpj6 = ml4 + bur2
    cpj7 = max(gq2, cpj6)
    cpj8 = max(cpj5, cpj7)
    cpj9 = max(o1, it2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpk2, cpk5, cpk7, cpk8, cpk9.
    cpk0 = cpj8 + cpj9
    cpk1 = h7 + cpj7
    cpk2 = max(cpk0, cpk1)
    cpk3 = cq0 + cpk2
    cpk4 = cpj9 + cpk1
    cpk5 = max(cpk3, cpk4)
    cpk6 = aiw7 + can6
    cpk7 = max(blh7, cpk6)
    cpk8 = iv3 + cpk7
    cpk9 = blh7 + can6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpl1, cpl3, cpl4, cpl5, cpl9.
    cpl0 = max(cpk8, cpk9)
    cpl1 = cpk5 + cpl0
    cpl2 = cpj4 + cpl1
    cpl3 = cpi4 + cpl2
    cpl4 = cpf6 + cpl3
    cpl5 = cpi1 + cpl2
    cpl6 = cpk5 + cpk7
    cpl7 = cpk2 + cpl0
    cpl8 = max(cpl6, cpl7)
    cpl9 = cpj4 + cpl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpm6, cpm8, cpm9.
    cpm0 = cpj2 + cpl1
    cpm1 = max(cpl9, cpm0)
    cpm2 = cpi4 + cpm1
    cpm3 = max(cpl5, cpm2)
    cpm4 = cpe8 + cpf4
    cpm5 = cf8 + cpf6
    cpm6 = max(cpm4, cpm5)
    cpm7 = cpm3 + cpm6
    cpm8 = max(cpl4, cpm7)
    cpm9 = oy5 + bwd0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpn3, cpn7, cpn8, cpn9.
    cpn0 = max(bwd2, cpm9)
    cpn1 = ml3 + cpn0
    cpn2 = oy5 + bwd2
    cpn3 = max(cpn1, cpn2)
    cpn4 = aci7 + cpn3
    cpn5 = ml3 + cpn2
    cpn6 = r0 + cpn3
    cpn7 = max(cpn5, cpn6)
    cpn8 = max(cpn4, cpn7)
    cpn9 = max(l3, r9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpo2, cpo3, cpo4, cpo5, cpo6, cpo7, cpo8, cpo9.
    cpo0 = cpn8 + cpn9
    cpo1 = aci7 + cpn7
    cpo2 = max(cpo0, cpo1)
    cpo3 = max(dq3, et5)
    cpo4 = max(bvt3, cpo3)
    cpo5 = max(dq3, bhb3)
    cpo6 = cax0 + cbn3
    cpo7 = bfy9 + cpo6
    cpo8 = cpo5 + cpo7
    cpo9 = cax0 + cbn1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpp8, cpp9.
    cpp0 = cap0 + cbn3
    cpp1 = max(cpo9, cpp0)
    cpp2 = bfy9 + cpp1
    cpp3 = aim5 + bfy8
    cpp4 = max(j1, cpp3)
    cpp5 = cpo6 + cpp4
    cpp6 = max(cpp2, cpp5)
    cpp7 = cpo5 + cpp6
    cpp8 = max(cpo7, cpp7)
    cpp9 = max(bv3, dr1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpq4, cpq5, cpq7, cpq8, cpq9.
    cpq0 = cpp8 + cpp9
    cpq1 = max(cpo8, cpq0)
    cpq2 = abq0 + cpq1
    cpq3 = cpo8 + cpp9
    cpq4 = max(cpq2, cpq3)
    cpq5 = cpo4 + cpq4
    cpq6 = ml3 + cpo4
    cpq7 = bvt3 + cpo3
    cpq8 = max(cpq6, cpq7)
    cpq9 = cpq1 + cpq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpr0, cpr4, cpr6, cpr9.
    cpr0 = max(cpq5, cpq9)
    cpr1 = max(wk4, bed5)
    cpr2 = bfy8 + cpr1
    cpr3 = max(j1, cpr2)
    cpr4 = j1 + cpr3
    cpr5 = j1 + cpr1
    cpr6 = max(jh9, pv3)
    cpr7 = max(hh1, cpr6)
    cpr8 = cpr3 + cpr7
    cpr9 = max(cpr5, cpr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpt2, cpt7, cpt9.
    cpt0 = cba1 + cpr9
    cpt1 = max(cpr4, cpt0)
    cpt2 = cbb6 + cpt1
    cpt3 = cpr0 + cpt2
    cpt4 = cbb4 + cpt1
    cpt5 = cbb6 + cpr9
    cpt6 = max(cpt4, cpt5)
    cpt7 = cpq4 + cpq8
    cpt8 = cpt6 + cpt7
    cpt9 = max(cpt3, cpt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpu2, cpu3, cpu4, cpu7, cpu8, cpu9.
    cpu0 = ml5 + cpt9
    cpu1 = cpt2 + cpt7
    cpu2 = max(cpu0, cpu1)
    cpu3 = max(qj6, ud8)
    cpu4 = max(jh3, cpu3)
    cpu5 = max(co4, pn9)
    cpu6 = cpu4 + cpu5
    cpu7 = max(j1, cpu6)
    cpu8 = j1 + cpc5
    cpu9 = cpu7 + cpu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpv1, cpv7, cpv9.
    cpv0 = cpu4 + cpu8
    cpv1 = j1 + cpc3
    cpv2 = max(rr8, cei5)
    cpv3 = cpc5 + cpv2
    cpv4 = max(cpv1, cpv3)
    cpv5 = cpu7 + cpv4
    cpv6 = max(cpv0, cpv5)
    cpv7 = max(oc5, ok0)
    cpv8 = cpv6 + cpv7
    cpv9 = max(cpu9, cpv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpw6, cpw8, cpw9.
    cpw0 = iw2 + cpv9
    cpw1 = cpu9 + cpv7
    cpw2 = max(cpw0, cpw1)
    cpw3 = can7 + cpw2
    cpw4 = cao1 + cpw2
    cpw5 = can7 + cpv9
    cpw6 = max(cpw4, cpw5)
    cpw7 = dk4 + cpw6
    cpw8 = max(cpw3, cpw7)
    cpw9 = bav0 + buw3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpx0, cpx6, cpx8, cpx9.
    cpx0 = max(buw2, cpw9)
    cpx1 = max(e8, db1)
    cpx2 = fb7 + my7
    cpx3 = cpx1 + cpx2
    cpx4 = max(fb7, my7)
    cpx5 = cpx1 + cpx4
    cpx6 = max(cpx2, cpx5)
    cpx7 = h7 + cpx6
    cpx8 = max(cpx3, cpx7)
    cpx9 = cpx0 + cpx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpy0, cpy2, cpy5, cpy8, cpy9.
    cpy0 = max(dr5, cpc1)
    cpy1 = cia7 + cpy0
    cpy2 = dr5 + cpc1
    cpy3 = cju3 + cpy0
    cpy4 = max(cpy2, cpy3)
    cpy5 = max(cpy1, cpy4)
    cpy6 = l3 + cpy5
    cpy7 = cia7 + cpy4
    cpy8 = max(cpy6, cpy7)
    cpy9 = max(nc1, bik4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cpz0, cpz1, cpz2, cpz3, cpz4, cpz5, cpz7, cpz8, cpz9.
    cpz0 = max(pi6, bbl8)
    cpz1 = cal8 + cpz0
    cpz2 = cpy9 + cpz1
    cpz3 = cbp6 + cpz2
    cpz4 = cpy8 + cpz3
    cpz5 = cpx9 + cpz4
    cpz6 = cpw8 + cpz5
    cpz7 = cpu2 + cpz6
    cpz8 = cpo2 + cpz7
    cpz9 = cpt9 + cpz6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqa0, cqa4, cqa5, cqa9.
    cqa0 = cpw6 + cpz5
    cqa1 = buw3 + cpx8
    cqa2 = cpx0 + cpx6
    cqa3 = max(cqa1, cqa2)
    cqa4 = cpz4 + cqa3
    cqa5 = cpy5 + cpz3
    cqa6 = cau2 + cpz0
    cqa7 = max(cal8, cqa6)
    cqa8 = cpy9 + cqa7
    cqa9 = max(cpz1, cqa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqb9.
    cqb0 = cbp6 + cqa9
    cqb1 = max(cpz2, cqb0)
    cqb2 = cpy8 + cqb1
    cqb3 = max(cqa5, cqb2)
    cqb4 = cpx9 + cqb3
    cqb5 = max(cqa4, cqb4)
    cqb6 = cpw8 + cqb5
    cqb7 = max(cqa0, cqb6)
    cqb8 = cpu2 + cqb7
    cqb9 = max(cpz9, cqb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqc2, cqc4, cqc6, cqc8, cqc9.
    cqc0 = cpo2 + cqb9
    cqc1 = cpn8 + cpz7
    cqc2 = max(cqc0, cqc1)
    cqc3 = aav8 + cqc2
    cqc4 = max(cpz8, cqc3)
    cqc5 = dr1 + pj2
    cqc6 = max(ajq9, cqc5)
    cqc7 = pj2 + ajj7
    cqc8 = max(cqc6, cqc7)
    cqc9 = eh4 + cqc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqd1, cqd2, cqd5, cqd6, cqd7, cqd8, cqd9.
    cqd0 = ajj7 + cqc6
    cqd1 = max(cqc9, cqd0)
    cqd2 = max(bcn5, cpu3)
    cqd3 = max(ec5, aox9)
    cqd4 = cqd2 + cqd3
    cqd5 = max(j1, cqd4)
    cqd6 = cbb3 + cqd5
    cqd7 = bby6 + cbq9
    cqd8 = cqd6 + cqd7
    cqd9 = mn0 + cqd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqe9.
    cqe0 = cbb3 + cqd2
    cqe1 = cbb4 + cqd5
    cqe2 = max(cqe0, cqe1)
    cqe3 = cqd7 + cqe2
    cqe4 = bby6 + cbt2
    cqe5 = max(cbq9, cqe4)
    cqe6 = cqd6 + cqe5
    cqe7 = max(cqe3, cqe6)
    cqe8 = mn0 + cqe7
    cqe9 = max(cqd8, cqe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqf3, cqf9.
    cqf0 = fj2 + cqe9
    cqf1 = max(cqd9, cqf0)
    cqf2 = abd5 + cqf1
    cqf3 = cqd1 + cqf2
    cqf4 = abe9 + cqf1
    cqf5 = abd5 + cqe9
    cqf6 = max(cqf4, cqf5)
    cqf7 = cqd1 + cqf6
    cqf8 = cqc8 + cqf2
    cqf9 = max(cqf7, cqf8)

    # Sums of side lengths: s0+s2+s3+s6+s8+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqg1, cqg2, cqg3, cqg4, cqg6, cqg7, cqg8, cqg9.
    cqg0 = beb0 + cqf9
    cqg1 = max(cqf3, cqg0)
    cqg2 = max(ok0, ri5)
    cqg3 = max(cf6, qj2)
    cqg4 = max(bek9, cqg3)
    cqg5 = bf7 + er9
    cqg6 = max(qu1, bbo5)
    cqg7 = max(cqg5, cqg6)
    cqg8 = max(jj8, cqg7)
    cqg9 = j1 + cqg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqh1, cqh5, cqh7, cqh9.
    cqh0 = cqg4 + cqg9
    cqh1 = jj8 + cqg7
    cqh2 = max(ol7, bvx9)
    cqh3 = cqg8 + cqh2
    cqh4 = max(cqh1, cqh3)
    cqh5 = bek9 + cqg3
    cqh6 = cqh4 + cqh5
    cqh7 = max(cqh0, cqh6)
    cqh8 = oi7 + rt2
    cqh9 = max(rr4, cqh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqi5, cqi8, cqi9.
    cqi0 = cap1 + cqh9
    cqi1 = rt2 + cax5
    cqi2 = max(cqi0, cqi1)
    cqi3 = cpg1 + cqi2
    cqi4 = cax5 + cqh9
    cqi5 = max(cqi3, cqi4)
    cqi6 = eh4 + cqi5
    cqi7 = cpg1 + cqi4
    cqi8 = max(cqi6, cqi7)
    cqi9 = oi8 + cqi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqj5, cqj8, cqj9.
    cqj0 = cqh7 + cqi9
    cqj1 = oi8 + cqi5
    cqj2 = max(cqi8, cqj1)
    cqj3 = cqg9 + cqh5
    cqj4 = cqj2 + cqj3
    cqj5 = max(cqj0, cqj4)
    cqj6 = cqg2 + cqj5
    cqj7 = cqi9 + cqj3
    cqj8 = max(cqj6, cqj7)
    cqj9 = nt1 + ccy2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqk0, cqk5, cqk7, cqk8, cqk9.
    cqk0 = max(nq9, cqj9)
    cqk1 = max(dw0, aox9)
    cqk2 = j1 + cqk1
    cqk3 = max(jj8, wo7)
    cqk4 = cqk1 + cqk3
    cqk5 = max(j1, cqk4)
    cqk6 = c8 + cqk5
    cqk7 = max(cqk2, cqk6)
    cqk8 = ra7 + wc8
    cqk9 = cqk7 + cqk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cql0, cql1, cql8, cql9.
    cql0 = max(be8, ri5)
    cql1 = cqk9 + cql0
    cql2 = cqk5 + cqk8
    cql3 = ra5 + wc8
    cql4 = max(wc7, cql3)
    cql5 = cqk7 + cql4
    cql6 = max(cql2, cql5)
    cql7 = cql0 + cql6
    cql8 = max(cqk9, cql7)
    cql9 = ak5 + cql8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqm4, cqm8, cqm9.
    cqm0 = max(cql1, cql9)
    cqm1 = cqk0 + cqm0
    cqm2 = nq9 + ccy2
    cqm3 = nx9 + cqk0
    cqm4 = max(cqm2, cqm3)
    cqm5 = cql8 + cqm4
    cqm6 = max(cqm1, cqm5)
    cqm7 = we8 + cqm6
    cqm8 = cqm0 + cqm4
    cqm9 = max(cqm7, cqm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqn5, cqn9.
    cqn0 = y5 + cqm9
    cqn1 = we8 + cqm8
    cqn2 = max(cqn0, cqn1)
    cqn3 = max(dv0, bwa4)
    cqn4 = cqn2 + cqn3
    cqn5 = ayb7 + cqn4
    cqn6 = cqm9 + cqn3
    cqn7 = max(cqn2, cqn6)
    cqn8 = ayb7 + cqn7
    cqn9 = max(cqn4, cqn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqo2, cqo7, cqo9.
    cqo0 = lk6 + cqn9
    cqo1 = max(cqn5, cqo0)
    cqo2 = cqj8 + cqo1
    cqo3 = cqg1 + cqo2
    cqo4 = cqj5 + cqo1
    cqo5 = cqj8 + cqn9
    cqo6 = max(cqo4, cqo5)
    cqo7 = beb0 + cqf3
    cqo8 = cqo6 + cqo7
    cqo9 = max(cqo3, cqo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqp6, cqp9.
    cqp0 = ue8 + xc5
    cqp1 = ue4 + xc5
    cqp2 = max(ue8, cqp1)
    cqp3 = l3 + cqp2
    cqp4 = max(cqp0, cqp3)
    cqp5 = mt3 + cqp2
    cqp6 = max(cqp4, cqp5)
    cqp7 = dk4 + cqp6
    cqp8 = mt3 + cqp4
    cqp9 = max(cqp7, cqp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqq1, cqq2, cqq3, cqq5, cqq6, cqq7, cqq9.
    cqq0 = max(pi7, aox9)
    cqq1 = buw5 + cqq0
    cqq2 = abd3 + cqq1
    cqq3 = abu1 + cqq2
    cqq4 = aad0 + cqq3
    cqq5 = cqp9 + cqq4
    cqq6 = px1 + cqq5
    cqq7 = cqp6 + cqq4
    cqq8 = buw3 + cqq0
    cqq9 = max(buw5, cqq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqr2, cqr9.
    cqr0 = abd3 + cqq9
    cqr1 = abd1 + cqq1
    cqr2 = max(cqr0, cqr1)
    cqr3 = abu1 + cqr2
    cqr4 = max(cqq2, cqr3)
    cqr5 = aad0 + cqr4
    cqr6 = max(cqq3, cqr5)
    cqr7 = cqp9 + cqr6
    cqr8 = max(cqq7, cqr7)
    cqr9 = px1 + cqr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqt0, cqt2, cqt4, cqt5, cqt6, cqt8, cqt9.
    cqt0 = max(cqq5, cqr9)
    cqt1 = l3 + cqt0
    cqt2 = max(cqq6, cqt1)
    cqt3 = afu5 + cqr2
    cqt4 = max(cqq2, cqt3)
    cqt5 = bxo4 + cqt4
    cqt6 = ny6 + cqq1
    cqt7 = er9 + ny6
    cqt8 = max(rf3, cqt7)
    cqt9 = cqq9 + cqt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqu0, cqu3, cqu4, cqu5, cqu6, cqu7, cqu8, cqu9.
    cqu0 = max(cqt6, cqt9)
    cqu1 = ml5 + cqu0
    cqu2 = cqq1 + cqt8
    cqu3 = max(cqu1, cqu2)
    cqu4 = max(ml3, xc5)
    cqu5 = max(og3, cqu4)
    cqu6 = max(uz9, cqu5)
    cqu7 = bmh4 + cqu6
    cqu8 = cqu3 + cqu7
    cqu9 = cqt5 + cqu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqv0, cqv9.
    cqv0 = cqt2 + cqu9
    cqv1 = bxo4 + cqr2
    cqv2 = max(cqt4, cqv1)
    cqv3 = cqu8 + cqv2
    cqv4 = cqu0 + cqu7
    cqv5 = max(bmh4, cqu6)
    cqv6 = cqu3 + cqv5
    cqv7 = max(cqv4, cqv6)
    cqv8 = cqt5 + cqv7
    cqv9 = max(cqv3, cqv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqw4, cqw6, cqw8, cqw9.
    cqw0 = cqt2 + cqv9
    cqw1 = cqt0 + cqu9
    cqw2 = max(cqw0, cqw1)
    cqw3 = ew7 + cqw2
    cqw4 = max(cqv0, cqw3)
    cqw5 = cqo9 + cqw4
    cqw6 = cqo2 + cqo7
    cqw7 = cqw2 + cqw6
    cqw8 = max(cqw5, cqw7)
    cqw9 = max(jh9, pr6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqx3, cqx4, cqx8, cqx9.
    cqx0 = max(do9, if7)
    cqx1 = cei3 + cqx0
    cqx2 = max(j1, cqx1)
    cqx3 = beb3 + cqx2
    cqx4 = j1 + cqx3
    cqx5 = beb3 + cqx0
    cqx6 = beb7 + cqx2
    cqx7 = max(cqx5, cqx6)
    cqx8 = j1 + cqx7
    cqx9 = max(qj6, cac5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqy5, cqy6, cqy8, cqy9.
    cqy0 = max(ot0, cpr6)
    cqy1 = max(cqx9, cqy0)
    cqy2 = cqx3 + cqy1
    cqy3 = max(cqx8, cqy2)
    cqy4 = ml5 + cqy3
    cqy5 = max(cqx4, cqy4)
    cqy6 = cqw9 + cqy5
    cqy7 = h7 + cqw9
    cqy8 = max(j1, cqy7)
    cqy9 = cqy3 + cqy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cqz0, cqz3, cqz6, cqz8, cqz9.
    cqz0 = max(cqy6, cqy9)
    cqz1 = p4 + cqz0
    cqz2 = cqy5 + cqy8
    cqz3 = max(cqz1, cqz2)
    cqz4 = oi7 + aph5
    cqz5 = oi7 + aph2
    cqz6 = max(aph5, cqz5)
    cqz7 = afu5 + cqz6
    cqz8 = max(cqz4, cqz7)
    cqz9 = cqz3 + cqz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cra6, cra8, cra9.
    cra0 = max(mh9, bbl8)
    cra1 = ov5 + cra0
    cra2 = max(clf4, cqx9)
    cra3 = ov4 + cra2
    cra4 = max(j1, cra3)
    cra5 = cra0 + cra4
    cra6 = max(ov5, cra5)
    cra7 = uz9 + cra6
    cra8 = max(cra1, cra7)
    cra9 = max(k9, mt2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crb1, crb2, crb9.
    crb0 = max(cf6, ot1)
    crb1 = ov5 + crb0
    crb2 = cra9 + crb1
    crb3 = max(ol5, beb5)
    crb4 = max(bzm2, crb3)
    crb5 = ov4 + crb4
    crb6 = max(j1, crb5)
    crb7 = crb0 + crb6
    crb8 = max(ov5, crb7)
    crb9 = cra9 + crb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crc0, crc1, crc3, crc4, crc5, crc6, crc9.
    crc0 = max(crb1, crb9)
    crc1 = max(z0, ok0)
    crc2 = crc0 + crc1
    crc3 = max(crb2, crc2)
    crc4 = cra8 + crc3
    crc5 = cqz9 + crc4
    crc6 = cei9 + crc5
    crc7 = cqz3 + cqz6
    crc8 = cqz0 + cqz8
    crc9 = max(crc7, crc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crd7, crd8, crd9.
    crd0 = crc4 + crc9
    crd1 = cra8 + crc0
    crd2 = cra6 + crc3
    crd3 = max(crd1, crd2)
    crd4 = cqz9 + crd3
    crd5 = max(crd0, crd4)
    crd6 = cej1 + crd5
    crd7 = max(crc6, crd6)
    crd8 = max(ec5, cbu4)
    crd9 = mw1 + bvn5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cre1, cre2, cre3, cre4, cre6, cre9.
    cre0 = max(bzh5, crd9)
    cre1 = j1 + cre0
    cre2 = crd8 + cre1
    cre3 = xc7 + cre2
    cre4 = crd7 + cre3
    cre5 = j1 + bvn5
    cre6 = max(nk7, of1)
    cre7 = cre0 + cre6
    cre8 = max(cre5, cre7)
    cre9 = crd8 + cre8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crf5, crf8, crf9.
    crf0 = max(cre1, cre9)
    crf1 = xc7 + crf0
    crf2 = max(cre2, crf1)
    crf3 = cej1 + crc5
    crf4 = crf2 + crf3
    crf5 = max(cre4, crf4)
    crf6 = e8 + crf5
    crf7 = cre3 + crf3
    crf8 = max(crf6, crf7)
    crf9 = max(k9, caa3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crg0, crg5, crg7, crg8, crg9.
    crg0 = j1 + crf9
    crg1 = max(jh9, bvf2)
    crg2 = max(vj8, crg1)
    crg3 = crf9 + crg2
    crg4 = max(j1, crg3)
    crg5 = max(dw0, pi7)
    crg6 = crg4 + crg5
    crg7 = max(crg0, crg6)
    crg8 = max(vu4, xw5)
    crg9 = max(cht8, crg5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crh0, crh1, crh2, crh3, crh4, crh5, crh7, crh8, crh9.
    crh0 = max(ok0, bzk3)
    crh1 = max(xw4, abq0)
    crh2 = crh0 + crh1
    crh3 = crg9 + crh2
    crh4 = max(ec5, cky5)
    crh5 = crh3 + crh4
    crh6 = max(nc1, zg1)
    crh7 = max(cqu4, crh6)
    crh8 = crh5 + crh7
    crh9 = crg8 + crh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cri0, cri9.
    cri0 = crg7 + crh9
    cri1 = max(crh0, crh1)
    cri2 = crg9 + cri1
    cri3 = max(crh2, cri2)
    cri4 = crh4 + cri3
    cri5 = max(crh3, cri4)
    cri6 = crh7 + cri5
    cri7 = max(crh5, cri6)
    cri8 = crg8 + cri7
    cri9 = max(crh8, cri8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crj6, crj8, crj9.
    crj0 = qk4 + crg7
    crj1 = crg0 + crg5
    crj2 = max(crj0, crj1)
    crj3 = cri9 + crj2
    crj4 = max(cri0, crj3)
    crj5 = ue7 + crj4
    crj6 = crh9 + crj2
    crj7 = ue4 + crj6
    crj8 = max(crj5, crj7)
    crj9 = cpn9 + crj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crk2, crk3, crk6, crk9.
    crk0 = ue7 + crj6
    crk1 = max(crj9, crk0)
    crk2 = crf8 + crk1
    crk3 = cqw8 + crk2
    crk4 = crf5 + crk1
    crk5 = crf8 + crj8
    crk6 = max(crk4, crk5)
    crk7 = cqw4 + cqw6
    crk8 = cv2 + cqw8
    crk9 = max(crk7, crk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crl1, crl4, crl5, crl6, crl7, crl8, crl9.
    crl0 = crk6 + crk9
    crl1 = max(crk3, crl0)
    crl2 = iv8 + crl1
    crl3 = crk2 + crk9
    crl4 = max(crl2, crl3)
    crl5 = max(bfw9, bvp2)
    crl6 = j1 + crl5
    crl7 = max(ef9, er9)
    crl8 = max(acf2, crl7)
    crl9 = max(k9, aa7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crm5, crm6, crm9.
    crm0 = crl8 + crl9
    crm1 = acf2 + crl7
    crm2 = max(crm0, crm1)
    crm3 = max(gn3, ace9)
    crm4 = max(blt7, crm3)
    crm5 = crm2 + crm4
    crm6 = crl6 + crm5
    crm7 = crl8 + crm4
    crm8 = max(crm2, crm7)
    crm9 = crl6 + crm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crn5, crn7, crn8, crn9.
    crn0 = max(fj4, nk7)
    crn1 = crl5 + crn0
    crn2 = bfw9 + bvp2
    crn3 = max(crn1, crn2)
    crn4 = crm5 + crn3
    crn5 = max(crm9, crn4)
    crn6 = pr9 + crn5
    crn7 = max(crm6, crn6)
    crn8 = cpo4 + crn7
    crn9 = cpq7 + crn5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cro2, cro9.
    cro0 = max(crn8, crn9)
    cro1 = bxt5 + cqt8
    cro2 = cro0 + cro1
    cro3 = ny6 + bxt5
    cro4 = bva1 + cqt8
    cro5 = max(cro3, cro4)
    cro6 = cro0 + cro5
    cro7 = cpo4 + cro1
    cro8 = crn5 + cro7
    cro9 = max(cro6, cro8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crp1, crp2, crp3, crp5, crp6, crp8, crp9.
    crp0 = abq0 + cro9
    crp1 = max(cro2, crp0)
    crp2 = max(jh9, bbo5)
    crp3 = max(jh3, crp2)
    crp4 = er9 + crp3
    crp5 = max(j1, crp4)
    crp6 = j1 + crp5
    crp7 = mw2 + acb5
    crp8 = max(rf3, crp7)
    crp9 = dr5 + crp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crq1, crq2, crq5, crq6, crq7, crq8, crq9.
    crq0 = max(rf3, bvr4)
    crq1 = crq0 + acb5
    crq2 = max(crp9, crq1)
    crq3 = abw2 + bzj4
    crq4 = max(fc7, crq3)
    crq5 = crq2 + crq4
    crq6 = cqp9 + crq5
    crq7 = crp6 + crq6
    crq8 = bvr9 + crq7
    crq9 = crp8 + crq4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crr5, crr7, crr9.
    crr0 = bzj4 + crq2
    crr1 = max(crq9, crr0)
    crr2 = cqp9 + crr1
    crr3 = cqp6 + crq5
    crr4 = max(crr2, crr3)
    crr5 = crp6 + crr4
    crr6 = j1 + crp3
    crr7 = max(og6, wo7)
    crr8 = crp5 + crr7
    crr9 = max(crr6, crr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crt6, crt9.
    crt0 = crq6 + crr9
    crt1 = max(crr5, crt0)
    crt2 = bvr9 + crt1
    crt3 = max(crq7, crt2)
    crt4 = iw2 + crt3
    crt5 = max(crq8, crt4)
    crt6 = crp1 + crt5
    crt7 = cro9 + crt5
    crt8 = crp1 + crt3
    crt9 = max(crt7, crt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cru1, cru3, cru4, cru6, cru7, cru8, cru9.
    cru0 = ef9 + crt9
    cru1 = max(crt6, cru0)
    cru2 = afu7 + cay0
    cru3 = max(cax6, cru2)
    cru4 = max(k9, zo8)
    cru5 = max(ach7, bbn7)
    cru6 = j1 + cru5
    cru7 = max(dr5, et5)
    cru8 = cru6 + cru7
    cru9 = cru4 + cru8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crv6, crv8, crv9.
    crv0 = cru3 + cru9
    crv1 = ach7 + bbn7
    crv2 = cru7 + crv1
    crv3 = max(cru6, crv2)
    crv4 = cru4 + crv3
    crv5 = max(cru8, crv4)
    crv6 = afu7 + cax6
    crv7 = crv5 + crv6
    crv8 = max(crv0, crv7)
    crv9 = abq0 + crv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crw1, crw3, crw5, crw6, crw9.
    crw0 = cru9 + crv6
    crw1 = max(crv9, crw0)
    crw2 = du9 + cpy0
    crw3 = max(cpy2, crw2)
    crw4 = bvc8 + cag3
    crw5 = crw3 + crw4
    crw6 = cpy0 + crw4
    crw7 = bvc8 + cag6
    crw8 = bvd6 + cag3
    crw9 = max(crw7, crw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crx4, crx9.
    crx0 = crw3 + crw9
    crx1 = max(crw6, crx0)
    crx2 = fc5 + crx1
    crx3 = max(crw5, crx2)
    crx4 = crw1 + crx3
    crx5 = crw1 + crx1
    crx6 = crv8 + crx3
    crx7 = max(crx5, crx6)
    crx8 = h7 + crx7
    crx9 = max(crx4, crx8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cry6, cry8, cry9.
    cry0 = max(dr1, ec5)
    cry1 = bgk5 + cry0
    cry2 = max(fr3, jh9)
    cry3 = bgk4 + cry2
    cry4 = max(bgk7, cry3)
    cry5 = cry0 + cry4
    cry6 = max(bgk5, cry5)
    cry7 = vi2 + cry6
    cry8 = max(cry1, cry7)
    cry9 = max(du9, et5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: crz2, crz3, crz9.
    crz0 = max(iu1, abt8)
    crz1 = cjq5 + crz0
    crz2 = j1 + crz1
    crz3 = cry9 + crz2
    crz4 = max(cjq5, crz0)
    crz5 = j1 + crz4
    crz6 = max(fr3, pk3)
    crz7 = crz1 + crz6
    crz8 = max(crz5, crz7)
    crz9 = cry9 + crz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cta3, cta4, cta8, cta9.
    cta0 = max(crz2, crz9)
    cta1 = ml3 + cta0
    cta2 = max(crz3, cta1)
    cta3 = cry8 + cta2
    cta4 = crx9 + cta3
    cta5 = cry8 + cta0
    cta6 = cry6 + cta2
    cta7 = max(cta5, cta6)
    cta8 = h7 + crx4
    cta9 = cta7 + cta8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctb0, ctb3, ctb8, ctb9.
    ctb0 = max(cta4, cta9)
    ctb1 = fj2 + ctb0
    ctb2 = cta3 + cta8
    ctb3 = max(ctb1, ctb2)
    ctb4 = max(cq4, pe3)
    ctb5 = max(crp2, ctb4)
    ctb6 = beb2 + ctb5
    ctb7 = max(j1, ctb6)
    ctb8 = max(dr1, cbq2)
    ctb9 = ctb7 + ctb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctc0, ctc6, ctc7, ctc8, ctc9.
    ctc0 = max(bfw6, ctb9)
    ctc1 = max(qz5, uh1)
    ctc2 = afu5 + ctc1
    ctc3 = max(j1, ctc2)
    ctc4 = hz0 + bxt4
    ctc5 = max(j1, ctc4)
    ctc6 = ctc3 + ctc5
    ctc7 = ctc0 + ctc6
    ctc8 = bxt4 + ctc3
    ctc9 = ctc1 + ctc5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctd5, ctd8, ctd9.
    ctd0 = max(ctc8, ctc9)
    ctd1 = bfw6 + ctb8
    ctd2 = cpd5 + ctc0
    ctd3 = max(ctd1, ctd2)
    ctd4 = ctd0 + ctd3
    ctd5 = max(ctc7, ctd4)
    ctd6 = ak5 + ctd5
    ctd7 = ctc6 + ctd3
    ctd8 = max(ctd6, ctd7)
    ctd9 = ctb3 + ctd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cte0, cte2, cte4, cte7, cte8, cte9.
    cte0 = cfa8 + cpo3
    cte1 = max(er9, bbl8)
    cte2 = max(cfa8, cpo3)
    cte3 = cte1 + cte2
    cte4 = max(cte0, cte3)
    cte5 = zr8 + cte4
    cte6 = cte0 + cte1
    cte7 = max(cte5, cte6)
    cte8 = bvo1 + cte7
    cte9 = ctd9 + cte8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctf0, ctf9.
    ctf0 = cru1 + cte9
    ctf1 = ctb3 + ctd5
    ctf2 = ctb0 + ctd8
    ctf3 = max(ctf1, ctf2)
    ctf4 = cte8 + ctf3
    ctf5 = bvo1 + cte4
    ctf6 = bvo6 + cte7
    ctf7 = max(ctf5, ctf6)
    ctf8 = ctd9 + ctf7
    ctf9 = max(ctf4, ctf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctg4, ctg6, ctg7, ctg8, ctg9.
    ctg0 = cru1 + ctf9
    ctg1 = crt9 + cte9
    ctg2 = max(ctg0, ctg1)
    ctg3 = pr9 + ctg2
    ctg4 = max(ctf0, ctg3)
    ctg5 = crl4 + ctg4
    ctg6 = cqc4 + ctg5
    ctg7 = cpm8 + ctg6
    ctg8 = cqc2 + ctg5
    ctg9 = crl4 + ctg2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cth4, cth6, cth7, cth8, cth9.
    cth0 = crl1 + ctg4
    cth1 = max(ctg9, cth0)
    cth2 = cqc4 + cth1
    cth3 = max(ctg8, cth2)
    cth4 = cpl3 + cpm6
    cth5 = cth3 + cth4
    cth6 = max(ctg7, cth5)
    cth7 = max(et5, bli5)
    cth8 = max(of0, qu2)
    cth9 = oj5 + cth8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cti0, cti1, cti2, cti3, cti4, cti5, cti8, cti9.
    cti0 = max(j1, cth9)
    cti1 = max(iw2, pn9)
    cti2 = cti0 + cti1
    cti3 = cth7 + cti2
    cti4 = qq0 + cti3
    cti5 = j1 + po0
    cti6 = max(ad7, qu2)
    cti7 = po0 + cti6
    cti8 = max(j1, cti7)
    cti9 = ahv7 + cti8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctj0, ctj1, ctj2, ctj3, ctj4, ctj9.
    ctj0 = max(cti5, cti9)
    ctj1 = cti4 + ctj0
    ctj2 = max(ql0, cfd5)
    ctj3 = cti4 + cti8
    ctj4 = qo7 + cti3
    ctj5 = cth8 + cti1
    ctj6 = max(cti0, ctj5)
    ctj7 = cth7 + ctj6
    ctj8 = max(cti2, ctj7)
    ctj9 = qq0 + ctj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctk4, ctk5, ctk6, ctk7, ctk8, ctk9.
    ctk0 = max(ctj4, ctj9)
    ctk1 = ctj0 + ctk0
    ctk2 = max(ctj3, ctk1)
    ctk3 = ctj2 + ctk2
    ctk4 = max(ctj1, ctk3)
    ctk5 = max(wk9, bla9)
    ctk6 = beq6 + ctk5
    ctk7 = max(hm1, blh5)
    ctk8 = ctk6 + ctk7
    ctk9 = ctk4 + ctk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctl6, ctl8, ctl9.
    ctl0 = fj9 + ctk5
    ctl1 = max(beq6, ctl0)
    ctl2 = ctk7 + ctl1
    ctl3 = max(ctk6, ctl2)
    ctl4 = ctj1 + ctj2
    ctl5 = t9 + ctk4
    ctl6 = max(ctl4, ctl5)
    ctl7 = ctl3 + ctl6
    ctl8 = max(ctk9, ctl7)
    ctl9 = max(et5, wk9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctm2, ctm5, ctm6, ctm7, ctm9.
    ctm0 = ctl8 + ctl9
    ctm1 = ctk8 + ctl6
    ctm2 = max(ctm0, ctm1)
    ctm3 = bv2 + ctm2
    ctm4 = ctl9 + ctm1
    ctm5 = max(ctm3, ctm4)
    ctm6 = max(y6, gi0)
    ctm7 = max(er9, og3)
    ctm8 = max(c8, ef9)
    ctm9 = max(ctm7, ctm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctn2, ctn4, ctn5, ctn6, ctn7, ctn9.
    ctn0 = max(ctm6, ctm9)
    ctn1 = cme8 + ctn0
    ctn2 = ctm6 + ctm9
    ctn3 = vp2 + ctn2
    ctn4 = max(ctn1, ctn3)
    ctn5 = max(w2, am2)
    ctn6 = ek1 + ctn5
    ctn7 = blj0 + ctn6
    ctn8 = bge6 + ctn5
    ctn9 = max(ek1, ctn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cto4, cto5, cto8, cto9.
    cto0 = blj0 + ctn9
    cto1 = max(ctn6, cto0)
    cto2 = abq0 + cto1
    cto3 = max(ctn7, cto2)
    cto4 = cpa3 + cto3
    cto5 = ctn4 + cto4
    cto6 = bcj5 + cto3
    cto7 = cpa3 + cto1
    cto8 = max(cto6, cto7)
    cto9 = cme8 + ctn2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctp1, ctp2, ctp3, ctp5, ctp6, ctp8, ctp9.
    ctp0 = cto8 + cto9
    ctp1 = max(cto5, ctp0)
    ctp2 = max(iw2, crl7)
    ctp3 = max(fj2, abq0)
    ctp4 = fp9 + ctp3
    ctp5 = max(j1, ctp4)
    ctp6 = max(fr2, bbn6)
    ctp7 = cpd5 + ctp6
    ctp8 = max(kp8, ctp7)
    ctp9 = ctp5 + ctp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctq0, ctq7, ctq9.
    ctq0 = ctp2 + ctp9
    ctq1 = ctp1 + ctq0
    ctq2 = fq0 + ctp8
    ctq3 = ctp5 + ctp6
    ctq4 = max(ctq2, ctq3)
    ctq5 = ctp2 + ctq4
    ctq6 = max(ctp9, ctq5)
    ctq7 = cto4 + cto9
    ctq8 = ctq6 + ctq7
    ctq9 = max(ctq1, ctq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctr7, ctr9.
    ctr0 = max(er9, zr8)
    ctr1 = ctq9 + ctr0
    ctr2 = ctq0 + ctq7
    ctr3 = max(ctr1, ctr2)
    ctr4 = ctm5 + ctr3
    ctr5 = pr9 + ctr3
    ctr6 = ctr0 + ctr2
    ctr7 = max(ctr5, ctr6)
    ctr8 = ctm2 + ctr7
    ctr9 = max(ctr4, ctr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctt2, ctt4, ctt5, ctt7, ctt8, ctt9.
    ctt0 = max(co4, fa5)
    ctt1 = ac5 + ctt0
    ctt2 = max(ac5, ctt0)
    ctt3 = ok0 + ctt2
    ctt4 = max(ctt1, ctt3)
    ctt5 = max(gf0, oy0)
    ctt6 = ctm7 + ctt5
    ctt7 = max(ad3, ctt6)
    ctt8 = max(dw7, rx0)
    ctt9 = pi7 + ctt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctu0, ctu1, ctu2, ctu3, ctu4, ctu5, ctu7, ctu8, ctu9.
    ctu0 = max(ad3, ctt9)
    ctu1 = ctt7 + ctu0
    ctu2 = ctt4 + ctu1
    ctu3 = max(qu2, ud0)
    ctu4 = fj2 + ctu3
    ctu5 = max(j1, ctu4)
    ctu6 = afu5 + ctu3
    ctu7 = max(ctu5, ctu6)
    ctu8 = bxo4 + ctu7
    ctu9 = ctu2 + ctu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctv6, ctv9.
    ctv0 = ctt2 + ctu1
    ctv1 = ctt7 + ctt8
    ctv2 = ctt5 + ctu0
    ctv3 = max(ctv1, ctv2)
    ctv4 = ctt4 + ctv3
    ctv5 = max(ctv0, ctv4)
    ctv6 = ctu8 + ctv5
    ctv7 = bxo4 + ctu3
    ctv8 = max(ctu7, ctv7)
    ctv9 = ctu2 + ctv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctw0, ctw2, ctw5, ctw6, ctw7, ctw8, ctw9.
    ctw0 = max(ctv6, ctv9)
    ctw1 = cv2 + ctw0
    ctw2 = max(ctu9, ctw1)
    ctw3 = cl9 + mz6
    ctw4 = max(hn4, ctw3)
    ctw5 = cfl0 + ctw4
    ctw6 = z4 + ctw5
    ctw7 = axi2 + ctw6
    ctw8 = cl9 + cfl0
    ctw9 = awg3 + ctw4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctx0, ctx5, ctx8, ctx9.
    ctx0 = max(ctw8, ctw9)
    ctx1 = z4 + ctx0
    ctx2 = dl9 + ctw5
    ctx3 = max(ctx1, ctx2)
    ctx4 = axi9 + ctx3
    ctx5 = max(ctw7, ctx4)
    ctx6 = dl9 + ctx5
    ctx7 = axi9 + ctw6
    ctx8 = max(ctx6, ctx7)
    ctx9 = max(cnp4, aj5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cty1, cty6, cty8, cty9.
    cty0 = ctx9 + hp5
    cty1 = ctx8 + cty0
    cty2 = hp7 + cnp4
    cty3 = max(hp5, cty2)
    cty4 = ctx8 + cty3
    cty5 = ctx5 + cty0
    cty6 = max(cty4, cty5)
    cty7 = j7 + cty6
    cty8 = max(cty1, cty7)
    cty9 = ctw2 + cty8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ctz2, ctz4, ctz6, ctz7, ctz8, ctz9.
    ctz0 = ctw2 + cty6
    ctz1 = ctw0 + cty8
    ctz2 = max(ctz0, ctz1)
    ctz3 = cr2 + ctz2
    ctz4 = max(cty9, ctz3)
    ctz5 = ml5 + ud6
    ctz6 = max(ud9, ctz5)
    ctz7 = ctu5 + ctz6
    ctz8 = max(er9, crc1)
    ctz9 = bbk7 + ctz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cua0, cua8, cua9.
    cua0 = ctz7 + ctz9
    cua1 = ud6 + ctu5
    cua2 = ctu3 + ctz6
    cua3 = max(cua1, cua2)
    cua4 = ctz9 + cua3
    cua5 = bbk4 + ctz8
    cua6 = max(bbk7, cua5)
    cua7 = ctz7 + cua6
    cua8 = max(cua4, cua7)
    cua9 = iv8 + cua8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cub0, cub2, cub3, cub9.
    cub0 = max(cua0, cua9)
    cub1 = qv1 + blh7
    cub2 = ctu9 + cub1
    cub3 = xc6 + cub2
    cub4 = qv1 + aiw7
    cub5 = qv9 + blh7
    cub6 = max(cub4, cub5)
    cub7 = ctu9 + cub6
    cub8 = ctw0 + cub1
    cub9 = max(cub7, cub8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuc7, cuc9.
    cuc0 = xc6 + cub9
    cuc1 = max(cub2, cuc0)
    cuc2 = cr2 + cuc1
    cuc3 = max(cub3, cuc2)
    cuc4 = cub0 + cuc3
    cuc5 = cua8 + cuc3
    cuc6 = cub0 + cuc1
    cuc7 = max(cuc5, cuc6)
    cuc8 = e8 + cuc7
    cuc9 = max(cuc4, cuc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cud7, cud8, cud9.
    cud0 = max(eq1, aox9)
    cud1 = rc2 + cud0
    cud2 = max(rc5, cud1)
    cud3 = j1 + cud2
    cud4 = max(pe3, rr8)
    cud5 = rc5 + cud0
    cud6 = cud4 + cud5
    cud7 = max(cud3, cud6)
    cud8 = rj7 + cud7
    cud9 = j1 + cud5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cue3, cue6, cue7, cue8, cue9.
    cue0 = c8 + cud7
    cue1 = max(cud9, cue0)
    cue2 = rj4 + cue1
    cue3 = max(cud8, cue2)
    cue4 = eh4 + cue3
    cue5 = rj7 + cue1
    cue6 = max(cue4, cue5)
    cue7 = cuc9 + cue6
    cue8 = ctz4 + cue7
    cue9 = ctr9 + cue8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuf6, cuf8, cuf9.
    cuf0 = ctz2 + cue7
    cuf1 = cuc9 + cue3
    cuf2 = cuc7 + cue6
    cuf3 = max(cuf1, cuf2)
    cuf4 = ctz4 + cuf3
    cuf5 = max(cuf0, cuf4)
    cuf6 = ctm5 + ctr7
    cuf7 = cuf5 + cuf6
    cuf8 = max(cue9, cuf7)
    cuf9 = ek4 + cuf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cug7, cug8, cug9.
    cug0 = cue8 + cuf6
    cug1 = max(cuf9, cug0)
    cug2 = cth6 + cug1
    cug3 = ctg6 + cth4
    cug4 = cd6 + cth6
    cug5 = max(cug3, cug4)
    cug6 = cuf8 + cug5
    cug7 = max(cug2, cug6)
    cug8 = ac9 + cug7
    cug9 = cug1 + cug5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuh0, cuh1, cuh8, cuh9.
    cuh0 = max(cug8, cug9)
    cuh1 = max(d7, jf7)
    cuh2 = max(un9, byl6)
    cuh3 = qh6 + cuh2
    cuh4 = bwn3 + cuh2
    cuh5 = max(j1, cuh4)
    cuh6 = max(cuh3, cuh5)
    cuh7 = bgu8 + cuh6
    cuh8 = qh6 + cuh5
    cuh9 = max(cuh7, cuh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cui2, cui6, cui8, cui9.
    cui0 = aza0 + cop9
    cui1 = max(coq1, cui0)
    cui2 = cfk8 + cui1
    cui3 = cfl4 + cui1
    cui4 = cfk8 + cop9
    cui5 = max(cui3, cui4)
    cui6 = max(bo3, ape7)
    cui7 = cui5 + cui6
    cui8 = max(cui2, cui7)
    cui9 = j7 + cui8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuj1, cuj6, cuj8, cuj9.
    cuj0 = cui2 + cui6
    cuj1 = max(cui9, cuj0)
    cuj2 = max(eh5, auv9)
    cuj3 = max(oc1, cuj2)
    cuj4 = cuj1 + cuj3
    cuj5 = max(bwo1, cuj3)
    cuj6 = qo6 + cuj5
    cuj7 = cui8 + cuj6
    cuj8 = max(cuj4, cuj7)
    cuj9 = np8 + aja6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuk3, cuk5, cuk6, cuk7, cuk8, cuk9.
    cuk0 = cuj8 + cuj9
    cuk1 = np8 + aja1
    cuk2 = max(aja6, cuk1)
    cuk3 = cuj1 + cuj6
    cuk4 = cuk2 + cuk3
    cuk5 = max(cuk0, cuk4)
    cuk6 = max(lt1, ri5)
    cuk7 = bgu8 + cuh8
    cuk8 = max(gg1, iv5)
    cuk9 = cuk7 + cuk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cul0, cul6, cul8, cul9.
    cul0 = cuk6 + cuk9
    cul1 = cuk5 + cul0
    cul2 = cuh9 + cuk8
    cul3 = max(cuk7, cul2)
    cul4 = cuk6 + cul3
    cul5 = max(cuk9, cul4)
    cul6 = cuj9 + cuk3
    cul7 = cul5 + cul6
    cul8 = max(cul1, cul7)
    cul9 = v6 + cul8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cum1, cum6, cum8, cum9.
    cum0 = cul0 + cul6
    cum1 = max(cul9, cum0)
    cum2 = j1 + aln6
    cum3 = max(a3, gg1)
    cum4 = max(aj8, ic2)
    cum5 = aln6 + cum4
    cum6 = max(j1, cum5)
    cum7 = cum3 + cum6
    cum8 = max(cum2, cum7)
    cum9 = au5 + cum8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cun4, cun7, cun9.
    cun0 = au5 + gd6
    cun1 = max(au7, cun0)
    cun2 = cum6 + cun1
    cun3 = max(cum9, cun2)
    cun4 = cb3 + cnm8
    cun5 = cun3 + cun4
    cun6 = max(cb3, cnm8)
    cun7 = cum8 + cun1
    cun8 = cun6 + cun7
    cun9 = max(cun5, cun8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuo2, cuo7, cuo9.
    cuo0 = dg4 + cun9
    cuo1 = cun4 + cun7
    cuo2 = max(cuo0, cuo1)
    cuo3 = max(dq5, mq0)
    cuo4 = e7 + cuo3
    cuo5 = max(o4, cuo4)
    cuo6 = max(ri5, aam8)
    cuo7 = cuo5 + cuo6
    cuo8 = cuo3 + cuo6
    cuo9 = max(cuo5, cuo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cup1, cup5, cup7, cup9.
    cup0 = cfd3 + cuo9
    cup1 = max(cuo7, cup0)
    cup2 = max(av8, aox9)
    cup3 = cup1 + cup2
    cup4 = cfd3 + cuo7
    cup5 = max(cup3, cup4)
    cup6 = max(w2, aa1)
    cup7 = j1 + cup6
    cup8 = bvz5 + cup6
    cup9 = max(j1, cup8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuq1, cuq2, cuq3, cuq4, cuq6, cuq7, cuq8, cuq9.
    cuq0 = bwn3 + cup9
    cuq1 = max(cup7, cuq0)
    cuq2 = cfe1 + cuq1
    cuq3 = max(fc2, cey9)
    cuq4 = cuq2 + cuq3
    cuq5 = ceb3 + cuq4
    cuq6 = cup5 + cuq5
    cuq7 = cui8 + cuq6
    cuq8 = cup1 + cuq5
    cuq9 = cfe1 + cup9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cur8, cur9.
    cur0 = max(cuq1, cuq9)
    cur1 = cuq3 + cur0
    cur2 = max(cuq2, cur1)
    cur3 = ceb3 + cur2
    cur4 = max(cuq4, cur3)
    cur5 = cup5 + cur4
    cur6 = max(cuq8, cur5)
    cur7 = cuj1 + cur6
    cur8 = max(cuq7, cur7)
    cur9 = a8 + cur8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cut3, cut9.
    cut0 = cuj1 + cuq6
    cut1 = max(cur9, cut0)
    cut2 = cuo2 + cut1
    cut3 = cum1 + cut2
    cut4 = cun9 + cut1
    cut5 = cuo2 + cur8
    cut6 = max(cut4, cut5)
    cut7 = cum1 + cut6
    cut8 = cul8 + cut2
    cut9 = max(cut7, cut8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuu1, cuu5, cuu7, cuu8, cuu9.
    cuu0 = r9 + cut9
    cuu1 = max(cut3, cuu0)
    cuu2 = cuh9 + cuu1
    cuu3 = max(aa7, lt1)
    cuu4 = cuh9 + cuu3
    cuu5 = max(cuk7, cuu4)
    cuu6 = cut9 + cuu5
    cuu7 = max(cuu2, cuu6)
    cuu8 = max(ax7, ea4)
    cuu9 = max(fc5, gq9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuv1, cuv3, cuv5, cuv6, cuv7, cuv9.
    cuv0 = boi4 + cuu9
    cuv1 = max(boh8, cuv0)
    cuv2 = max(aa7, ml3)
    cuv3 = mf6 + cuv2
    cuv4 = ayv7 + cuv3
    cuv5 = cuv1 + cuv4
    cuv6 = cuu8 + cuv5
    cuv7 = boi4 + cuv4
    cuv8 = max(mf6, cuv2)
    cuv9 = ayv7 + cuv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuw6, cuw7, cuw8, cuw9.
    cuw0 = max(cuv3, cuv9)
    cuw1 = cuv1 + cuw0
    cuw2 = max(cuv7, cuw1)
    cuw3 = cuu8 + cuw2
    cuw4 = max(cuv5, cuw3)
    cuw5 = ic4 + cuw4
    cuw6 = max(cuv6, cuw5)
    cuw7 = cuu7 + cuw6
    cuw8 = cuu1 + cuu5
    cuw9 = cuw4 + cuw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cux0, cux7, cux8, cux9.
    cux0 = max(cuw7, cuw9)
    cux1 = max(fz6, oe3)
    cux2 = ahg6 + beq4
    cux3 = ahg6 + beq2
    cux4 = ahi6 + beq4
    cux5 = max(cux3, cux4)
    cux6 = qr6 + cux5
    cux7 = max(cux2, cux6)
    cux8 = cux1 + cux7
    cux9 = qr6 + cux2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuy7, cuy8, cuy9.
    cuy0 = max(cux8, cux9)
    cuy1 = bxz6 + cuy0
    cuy2 = cux0 + cuy1
    cuy3 = bxz6 + cux7
    cuy4 = max(cuy0, cuy3)
    cuy5 = cuw6 + cuw8
    cuy6 = cuy4 + cuy5
    cuy7 = max(cuy2, cuy6)
    cuy8 = cuh1 + cuy7
    cuy9 = cuy1 + cuy5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cuz0, cuz1, cuz4, cuz5, cuz7, cuz8, cuz9.
    cuz0 = max(cuy8, cuy9)
    cuz1 = cuh0 + cuz0
    cuz2 = max(of0, ajl6)
    cuz3 = crc1 + cuz2
    cuz4 = max(ad3, cuz3)
    cuz5 = max(fj4, qj6)
    cuz6 = bvi0 + cuz5
    cuz7 = max(j1, cuz6)
    cuz8 = cuz4 + cuz7
    cuz9 = ad3 + crc1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cva2, cva4, cva5, cva6, cva7, cva8, cva9.
    cva0 = max(y5, if6)
    cva1 = cuz4 + cva0
    cva2 = max(cuz9, cva1)
    cva3 = cuz5 + cva2
    cva4 = max(cuz8, cva3)
    cva5 = max(bbw6, bby6)
    cva6 = afb8 + crq1
    cva7 = cva5 + cva6
    cva8 = max(bjh5, bvc1)
    cva9 = bod6 + cva8

    # Sums of side lengths: s0+s1+s3+s4+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvb0, cvb3, cvb4, cvb5, cvb6, cvb9.
    cvb0 = max(bd1, cva9)
    cvb1 = r9 + iv8
    cvb2 = bzb2 + cah4
    cvb3 = max(cvb1, cvb2)
    cvb4 = j1 + cvb3
    cvb5 = cvb0 + cvb4
    cvb6 = cva7 + cvb5
    cvb7 = afb8 + crp8
    cvb8 = max(crq1, cvb7)
    cvb9 = cva5 + cvb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvc9.
    cvc0 = max(cva6, cvb9)
    cvc1 = cvb5 + cvc0
    cvc2 = cva8 + cvb4
    cvc3 = j1 + bzb2
    cvc4 = crr7 + cvb3
    cvc5 = max(cvc3, cvc4)
    cvc6 = cvb0 + cvc5
    cvc7 = max(cvc2, cvc6)
    cvc8 = cva7 + cvc7
    cvc9 = max(cvc1, cvc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvd7, cvd8, cvd9.
    cvd0 = iw2 + cvc9
    cvd1 = max(cvb6, cvd0)
    cvd2 = cva4 + cvd1
    cvd3 = cuz7 + cva2
    cvd4 = cvc9 + cvd3
    cvd5 = max(cvd2, cvd4)
    cvd6 = cph6 + cvd5
    cvd7 = cvd1 + cvd3
    cvd8 = max(cvd6, cvd7)
    cvd9 = ef9 + cvd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cve1, cve3, cve5, cve6, cve7, cve8, cve9.
    cve0 = cph6 + cvd7
    cve1 = max(cvd9, cve0)
    cve2 = bfl8 + cpr6
    cve3 = max(bip1, cve2)
    cve4 = afu5 + bik1
    cve5 = max(bij7, cve4)
    cve6 = max(uz9, zg1)
    cve7 = cqu5 + cve6
    cve8 = max(bde8, cbu4)
    cve9 = cve7 + cve8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvf0, cvf1, cvf7, cvf9.
    cvf0 = cve5 + cve9
    cvf1 = cve3 + cvf0
    cvf2 = max(cqu6, cve6)
    cvf3 = cve8 + cvf2
    cvf4 = max(cve7, cvf3)
    cvf5 = cve5 + cvf4
    cvf6 = bik1 + cve9
    cvf7 = max(cvf5, cvf6)
    cvf8 = max(p4, iv8)
    cvf9 = cve3 + cvf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvg2, cvg7, cvg8, cvg9.
    cvg0 = max(bio6, cvf9)
    cvg1 = cvf7 + cvg0
    cvg2 = max(cvf1, cvg1)
    cvg3 = ew7 + cvg2
    cvg4 = cvf0 + cvg0
    cvg5 = max(cvg3, cvg4)
    cvg6 = cve1 + cvg5
    cvg7 = cpn7 + cvg6
    cvg8 = cpn3 + cvg6
    cvg9 = cvd8 + cvg5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvh5, cvh6, cvh7, cvh9.
    cvh0 = cve1 + cvg2
    cvh1 = max(cvg9, cvh0)
    cvh2 = cpn7 + cvh1
    cvh3 = max(cvg8, cvh2)
    cvh4 = gq9 + cvh3
    cvh5 = max(cvg7, cvh4)
    cvh6 = max(eg0, bin3)
    cvh7 = max(cip1, cvh6)
    cvh8 = cvh3 + cvh7
    cvh9 = max(cvh5, cvh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvi6, cvi9.
    cvi0 = blb3 + cte2
    cvi1 = blb0 + cte0
    cvi2 = max(cvi0, cvi1)
    cvi3 = ac5 + cvi2
    cvi4 = blb3 + cte0
    cvi5 = max(cvi3, cvi4)
    cvi6 = qk2 + cvi5
    cvi7 = ac5 + cvi4
    cvi8 = ew7 + cvi5
    cvi9 = max(cvi7, cvi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvj1, cvj2, cvj3, cvj4, cvj5, cvj6, cvj7, cvj9.
    cvj0 = qj9 + cvi9
    cvj1 = max(cvi6, cvj0)
    cvj2 = max(h7, hy0)
    cvj3 = max(adf5, cvj2)
    cvj4 = max(iv3, adz4)
    cvj5 = max(bl7, cvj4)
    cvj6 = max(ac5, awr6)
    cvj7 = max(qj4, cry9)
    cvj8 = e7 + ael9
    cvj9 = max(cm6, cvj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvk0, cvk1, cvk3, cvk4, cvk5, cvk6, cvk9.
    cvk0 = cvj7 + cvj9
    cvk1 = cvj6 + cvk0
    cvk2 = cvj5 + cvk1
    cvk3 = ok8 + cvk2
    cvk4 = cvj3 + cvk3
    cvk5 = cvj1 + cvk4
    cvk6 = oj9 + cvk2
    cvk7 = ael9 + cvj7
    cvk8 = max(cvj9, cvk7)
    cvk9 = cvj6 + cvk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvl7, cvl9.
    cvl0 = max(cvk0, cvk9)
    cvl1 = cvj5 + cvl0
    cvl2 = max(cvk1, cvl1)
    cvl3 = ok8 + cvl2
    cvl4 = max(cvk6, cvl3)
    cvl5 = cvj3 + cvl4
    cvl6 = max(cvk3, cvl5)
    cvl7 = qk2 + cvi9
    cvl8 = cvl6 + cvl7
    cvl9 = max(cvk5, cvl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvm2, cvm4, cvm5, cvm6, cvm8, cvm9.
    cvm0 = ak5 + cvl9
    cvm1 = cvk4 + cvl7
    cvm2 = max(cvm0, cvm1)
    cvm3 = max(cf8, ef9)
    cvm4 = max(za7, cvm3)
    cvm5 = cvm2 + cvm4
    cvm6 = max(qk3, bwl2)
    cvm7 = ew7 + cvm6
    cvm8 = max(j1, cvm7)
    cvm9 = max(r2, w2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvn2, cvn5, cvn6, cvn7, cvn8, cvn9.
    cvn0 = max(c6, cvm9)
    cvn1 = ih4 + cvn0
    cvn2 = max(ih3, cvn1)
    cvn3 = t9 + cvn2
    cvn4 = ih3 + cvn0
    cvn5 = max(cvn3, cvn4)
    cvn6 = cvm8 + cvn5
    cvn7 = max(y6, bx5)
    cvn8 = max(dq5, hw0)
    cvn9 = ur9 + cvn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvo0, cvo1, cvo4, cvo5, cvo6, cvo9.
    cvo0 = cvn7 + cvn9
    cvo1 = ann2 + cvo0
    cvo2 = cvn6 + cvo1
    cvo3 = e8 + x1
    cvo4 = max(x3, cvo3)
    cvo5 = cvo2 + cvo4
    cvo6 = x1 + cvo2
    cvo7 = cvm8 + cvn2
    cvo8 = cvm6 + cvn5
    cvo9 = max(cvo7, cvo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvp9.
    cvp0 = cvo1 + cvo9
    cvp1 = ut2 + cvn8
    cvp2 = max(ur9, cvp1)
    cvp3 = cvn7 + cvp2
    cvp4 = max(cvn9, cvp3)
    cvp5 = ann2 + cvp4
    cvp6 = max(cvo0, cvp5)
    cvp7 = cvn6 + cvp6
    cvp8 = max(cvp0, cvp7)
    cvp9 = cvo4 + cvp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvq0, cvq2, cvq4, cvq6, cvq8, cvq9.
    cvq0 = max(cvo6, cvp9)
    cvq1 = l1 + cvq0
    cvq2 = max(cvo5, cvq1)
    cvq3 = e8 + bwc0
    cvq4 = max(j1, cvq3)
    cvq5 = fj5 + bwg2
    cvq6 = max(fj5, bwg2)
    cvq7 = vj7 + cvq6
    cvq8 = max(cvq5, cvq7)
    cvq9 = cvq4 + cvq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvr4, cvr5, cvr8, cvr9.
    cvr0 = j1 + cvq6
    cvr1 = ew7 + cvq8
    cvr2 = max(cvr0, cvr1)
    cvr3 = bwc0 + cvr2
    cvr4 = max(cvq9, cvr3)
    cvr5 = abu8 + cvr4
    cvr6 = cvq4 + cvr2
    cvr7 = afu5 + cvr4
    cvr8 = max(cvr6, cvr7)
    cvr9 = abu6 + cvr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvt0, cvt3, cvt6, cvt9.
    cvt0 = max(cvr5, cvr9)
    cvt1 = p4 + cvt0
    cvt2 = abu8 + cvr8
    cvt3 = max(cvt1, cvt2)
    cvt4 = max(ij3, avb7)
    cvt5 = aej9 + cvt4
    cvt6 = max(aek2, cvt5)
    cvt7 = c9 + cvt6
    cvt8 = j1 + aej9
    cvt9 = max(cvt7, cvt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvu0, cvu1, cvu2, cvu3, cvu6, cvu8, cvu9.
    cvu0 = cvj9 + cvt9
    cvu1 = cvt3 + cvu0
    cvu2 = max(fc1, aej7)
    cvu3 = j1 + cvu2
    cvu4 = max(yt0, cej9)
    cvu5 = cvu2 + cvu4
    cvu6 = max(j1, cvu5)
    cvu7 = ef9 + cvu6
    cvu8 = max(cvu3, cvu7)
    cvu9 = aer7 + cvu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvv0, cvv7, cvv8, cvv9.
    cvv0 = cvu1 + cvu9
    cvv1 = cvj9 + cvt6
    cvv2 = ael9 + cvt9
    cvv3 = max(cvv1, cvv2)
    cvv4 = cvt3 + cvv3
    cvv5 = cvt0 + cvu0
    cvv6 = max(cvv4, cvv5)
    cvv7 = cvu9 + cvv6
    cvv8 = aet3 + cvu8
    cvv9 = aer7 + cvu6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvw2, cvw4, cvw5, cvw6, cvw7, cvw9.
    cvw0 = max(cvv8, cvv9)
    cvw1 = cvu1 + cvw0
    cvw2 = max(cvv7, cvw1)
    cvw3 = cr2 + cvw2
    cvw4 = max(cvv0, cvw3)
    cvw5 = cvq2 + cvw4
    cvw6 = cvm5 + cvw5
    cvw7 = cvh9 + cvw6
    cvw8 = cvl9 + cvm4
    cvw9 = max(cvm2, cvw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvx6, cvx8, cvx9.
    cvx0 = cvw5 + cvw9
    cvx1 = cvq0 + cvw4
    cvx2 = cvq2 + cvw2
    cvx3 = max(cvx1, cvx2)
    cvx4 = cvm5 + cvx3
    cvx5 = max(cvx0, cvx4)
    cvx6 = cvh5 + cvh7
    cvx7 = cvx5 + cvx6
    cvx8 = max(cvw7, cvx7)
    cvx9 = ia9 + cvx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvy1, cvy2, cvy4, cvy7, cvy9.
    cvy0 = cvw6 + cvx6
    cvy1 = max(cvx9, cvy0)
    cvy2 = max(uf7, abt8)
    cvy3 = ud1 + cvy2
    cvy4 = max(j1, cvy3)
    cvy5 = j1 + xw4
    cvy6 = xw4 + cew1
    cvy7 = max(j1, cvy6)
    cvy8 = no3 + cvy7
    cvy9 = max(cvy5, cvy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cvz3, cvz5, cvz6, cvz8, cvz9.
    cvz0 = cvy4 + cvy9
    cvz1 = j1 + cvy2
    cvz2 = fj2 + cvy4
    cvz3 = max(cvz1, cvz2)
    cvz4 = cvy7 + cvz3
    cvz5 = max(cvz0, cvz4)
    cvz6 = max(gl9, rt0)
    cvz7 = c9 + cvz6
    cvz8 = max(j1, cvz7)
    cvz9 = max(ak5, px1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwa1, cwa2, cwa3, cwa9.
    cwa0 = kp8 + abt9
    cwa1 = aiu9 + cwa0
    cwa2 = cvz9 + cwa1
    cwa3 = ajm8 + cwa2
    cwa4 = max(rx0, ago5)
    cwa5 = max(ol5, cwa4)
    cwa6 = abt9 + cwa5
    cwa7 = max(kp8, cwa6)
    cwa8 = aiu9 + cwa7
    cwa9 = max(cwa0, cwa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwb5, cwb7, cwb9.
    cwb0 = cvz9 + cwa9
    cwb1 = max(cwa1, cwb0)
    cwb2 = ajm8 + cwb1
    cwb3 = max(pk3, qk3)
    cwb4 = ajk8 + cwb3
    cwb5 = max(ajk6, cwb4)
    cwb6 = cwa2 + cwb5
    cwb7 = max(cwb2, cwb6)
    cwb8 = p4 + cwb7
    cwb9 = max(cwa3, cwb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwc0, cwc6, cwc9.
    cwc0 = cvz8 + cwb9
    cwc1 = qu2 + cwc0
    cwc2 = cvz6 + cwb9
    cwc3 = cvz8 + cwb7
    cwc4 = max(cwc2, cwc3)
    cwc5 = a8 + qu2
    cwc6 = max(j1, cwc5)
    cwc7 = cwc4 + cwc6
    cwc8 = max(cwc1, cwc7)
    cwc9 = ajl2 + cwc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwd4, cwd6, cwd8, cwd9.
    cwd0 = cwc0 + cwc6
    cwd1 = max(cwc9, cwd0)
    cwd2 = ew7 + cwd1
    cwd3 = ajl2 + cwd0
    cwd4 = max(cwd2, cwd3)
    cwd5 = cvz5 + cwd4
    cwd6 = cvy9 + cvz3
    cwd7 = cwd1 + cwd6
    cwd8 = max(cwd5, cwd7)
    cwd9 = ok0 + aba1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwe0, cwe5, cwe6, cwe9.
    cwe0 = max(aba3, cwd9)
    cwe1 = max(dd8, qj6)
    cwe2 = max(awj0, cwe1)
    cwe3 = e7 + cwe2
    cwe4 = max(j1, cwe3)
    cwe5 = cwe0 + cwe4
    cwe6 = cwd8 + cwe5
    cwe7 = aba1 + cwe4
    cwe8 = cwe0 + cwe2
    cwe9 = max(cwe7, cwe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwf0, cwf2, cwf3, cwf6, cwf9.
    cwf0 = cwd4 + cwd6
    cwf1 = cwe9 + cwf0
    cwf2 = max(cwe6, cwf1)
    cwf3 = max(r9, cvj5)
    cwf4 = nc1 + re0
    cwf5 = max(dk2, cwf4)
    cwf6 = acn7 + cwf5
    cwf7 = re0 + acn7
    cwf8 = acn5 + cwf5
    cwf9 = max(cwf7, cwf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwg1, cwg4, cwg5, cwg6, cwg7, cwg9.
    cwg0 = bbw6 + cwf9
    cwg1 = max(cwf6, cwg0)
    cwg2 = bvr9 + cfd8
    cwg3 = cwg1 + cwg2
    cwg4 = cde7 + cwg3
    cwg5 = cwf3 + cwg4
    cwg6 = cdg4 + cwg3
    cwg7 = cwf9 + cwg2
    cwg8 = bvr9 + cfd6
    cwg9 = max(cfd8, cwg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwh7, cwh8, cwh9.
    cwh0 = cwg1 + cwg9
    cwh1 = max(cwg7, cwh0)
    cwh2 = cde7 + cwh1
    cwh3 = max(cwg6, cwh2)
    cwh4 = cwf3 + cwh3
    cwh5 = max(cwg4, cwh4)
    cwh6 = bef0 + cwh5
    cwh7 = max(cwg5, cwh6)
    cwh8 = q9 + cwh7
    cwh9 = bef0 + cwg5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwi0, cwi6, cwi7, cwi8, cwi9.
    cwi0 = max(cwh8, cwh9)
    cwi1 = max(g6, dq3)
    cwi2 = j1 + cwi1
    cwi3 = bfw9 + cwi1
    cwi4 = max(j1, cwi3)
    cwi5 = ml5 + cwi4
    cwi6 = max(cwi2, cwi5)
    cwi7 = coz2 + cwi6
    cwi8 = max(p4, abq0)
    cwi9 = coz2 + cwi4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwj1, cwj3, cwj4, cwj5, cwj7, cwj9.
    cwj0 = coz5 + cwi6
    cwj1 = max(cwi9, cwj0)
    cwj2 = cwi8 + cwj1
    cwj3 = max(cwi7, cwj2)
    cwj4 = cwi0 + cwj3
    cwj5 = max(bcc1, bft8)
    cwj6 = nc1 + cwj5
    cwj7 = max(j1, cwj6)
    cwj8 = dk4 + ava6
    cwj9 = max(j1, cwj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwk3, cwk4, cwk5, cwk6, cwk9.
    cwk0 = max(aco7, avb7)
    cwk1 = y3 + cwk0
    cwk2 = max(j1, cwk1)
    cwk3 = acv3 + cwk2
    cwk4 = cwj9 + cwk3
    cwk5 = cwj7 + cwk4
    cwk6 = cwj4 + cwk5
    cwk7 = acv3 + cwk0
    cwk8 = acv9 + cwk2
    cwk9 = max(cwk7, cwk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwl6, cwl9.
    cwl0 = cwj9 + cwk9
    cwl1 = ava6 + cwk3
    cwl2 = max(cwl0, cwl1)
    cwl3 = cwj7 + cwl2
    cwl4 = cwj5 + cwk4
    cwl5 = max(cwl3, cwl4)
    cwl6 = cwj4 + cwl5
    cwl7 = cwi0 + cwj1
    cwl8 = cwh7 + cwj3
    cwl9 = max(cwl7, cwl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwm3, cwm7, cwm9.
    cwm0 = cwk5 + cwl9
    cwm1 = max(cwl6, cwm0)
    cwm2 = bv2 + cwm1
    cwm3 = max(cwk6, cwm2)
    cwm4 = cwf2 + cwm3
    cwm5 = cv2 + cwf2
    cwm6 = cwe5 + cwf0
    cwm7 = max(cwm5, cwm6)
    cwm8 = cwm1 + cwm7
    cwm9 = max(cwm4, cwm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwn1, cwn2, cwn4, cwn5, cwn6, cwn7, cwn9.
    cwn0 = gd6 + cfx7
    cwn1 = max(wc1, cwn0)
    cwn2 = max(bj9, ef9)
    cwn3 = cfx7 + cwn2
    cwn4 = max(cwn1, cwn3)
    cwn5 = max(du9, aji9)
    cwn6 = max(du9, eq4)
    cwn7 = cwn5 + cwn6
    cwn8 = ef9 + apl2
    cwn9 = max(apk8, cwn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwo0, cwo2, cwo4, cwo5, cwo7, cwo9.
    cwo0 = max(bc3, cv8)
    cwo1 = max(dq3, cwo0)
    cwo2 = cwn9 + cwo1
    cwo3 = cot5 + cwo2
    cwo4 = cwn7 + cwo3
    cwo5 = cwn4 + cwo4
    cwo6 = max(cwn5, cwn6)
    cwo7 = cwo3 + cwo6
    cwo8 = apl2 + cwo1
    cwo9 = max(cwn9, cwo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwp7, cwp8, cwp9.
    cwp0 = cot5 + cwo9
    cwp1 = cou5 + cwo2
    cwp2 = max(cwp0, cwp1)
    cwp3 = cwn7 + cwp2
    cwp4 = max(cwo7, cwp3)
    cwp5 = cwn1 + cwn2
    cwp6 = cwp4 + cwp5
    cwp7 = max(cwo5, cwp6)
    cwp8 = dg4 + cwp7
    cwp9 = cwo4 + cwp5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwq4, cwq9.
    cwq0 = max(cwp8, cwp9)
    cwq1 = anw8 + bxb0
    cwq2 = max(r8, cwq1)
    cwq3 = cwq0 + cwq2
    cwq4 = adw9 + cwq3
    cwq5 = bxb0 + cwq0
    cwq6 = cwp7 + cwq2
    cwq7 = max(cwq5, cwq6)
    cwq8 = adw9 + cwq7
    cwq9 = max(cwq3, cwq8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwr1, cwr3, cwr5, cwr8, cwr9.
    cwr0 = a8 + cwq9
    cwr1 = max(cwq4, cwr0)
    cwr2 = fc1 + cng3
    cwr3 = max(cng6, cwr2)
    cwr4 = xk3 + cng3
    cwr5 = max(cwr3, cwr4)
    cwr6 = dg4 + cwr5
    cwr7 = xk3 + cwr3
    cwr8 = max(cwr6, cwr7)
    cwr9 = max(dg4, it1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwt2, cwt4, cwt5, cwt6, cwt7, cwt8, cwt9.
    cwt0 = max(k5, cwr9)
    cwt1 = max(pl7, cwt0)
    cwt2 = max(y4, cwt1)
    cwt3 = akb9 + awg3
    cwt4 = max(cdl2, cwt3)
    cwt5 = max(ec5, it1)
    cwt6 = max(er9, cwt5)
    cwt7 = hp5 + cwt6
    cwt8 = cwt4 + cwt7
    cwt9 = max(dg4, og7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwu0, cwu1, cwu2, cwu3, cwu4, cwu5, cwu8, cwu9.
    cwu0 = max(wi6, cwt9)
    cwu1 = cfn9 + cwu0
    cwu2 = cwt8 + cwu1
    cwu3 = cep2 + cwu2
    cwu4 = cwt2 + cwu3
    cwu5 = cwr8 + cwu4
    cwu6 = hp7 + cwt6
    cwu7 = max(hp5, cwu6)
    cwu8 = cwt4 + cwu7
    cwu9 = awg3 + cwt7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwv9.
    cwv0 = max(cwu8, cwu9)
    cwv1 = cwu1 + cwv0
    cwv2 = cfo4 + cwu0
    cwv3 = max(cfn9, cwv2)
    cwv4 = cwt8 + cwv3
    cwv5 = max(cwv1, cwv4)
    cwv6 = cep2 + cwv5
    cwv7 = max(cwu2, cwv6)
    cwv8 = cwt2 + cwv7
    cwv9 = max(cwu3, cwv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cww2, cww4, cww5, cww8, cww9.
    cww0 = cwr8 + cwv9
    cww1 = cwr5 + cwu4
    cww2 = max(cww0, cww1)
    cww3 = aj5 + cww2
    cww4 = max(cwu5, cww3)
    cww5 = cwr1 + cww4
    cww6 = max(cpj9, cwr9)
    cww7 = dk4 + cww6
    cww8 = cpj9 + cwr9
    cww9 = max(cww7, cww8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwx4, cwx8, cwx9.
    cwx0 = xw4 + cww9
    cwx1 = dk4 + cww8
    cwx2 = max(cwx0, cwx1)
    cwx3 = cft3 + cwx2
    cwx4 = cww5 + cwx3
    cwx5 = cwq9 + cww4
    cwx6 = cwr1 + cww2
    cwx7 = max(cwx5, cwx6)
    cwx8 = cwx3 + cwx7
    cwx9 = cft0 + cwx2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwy5, cwy7, cwy9.
    cwy0 = cft3 + cww9
    cwy1 = max(cwx9, cwy0)
    cwy2 = cww5 + cwy1
    cwy3 = max(cwx8, cwy2)
    cwy4 = j7 + cwy3
    cwy5 = max(cwx4, cwy4)
    cwy6 = cwm9 + cwy5
    cwy7 = cwm3 + cwm7
    cwy8 = cwy3 + cwy7
    cwy9 = max(cwy6, cwy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cwz4, cwz7, cwz8, cwz9.
    cwz0 = max(qj6, ajg4)
    cwz1 = cfb0 + cwz0
    cwz2 = max(cfb6, cwz1)
    cwz3 = ew7 + cwz2
    cwz4 = max(cfb1, cwz3)
    cwz5 = bci4 + cwz4
    cwz6 = bci7 + cwz2
    cwz7 = max(cwz5, cwz6)
    cwz8 = aba1 + cah8
    cwz9 = cah6 + cwe0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxa1, cxa7, cxa9.
    cxa0 = max(cwz8, cwz9)
    cxa1 = qk2 + cxa0
    cxa2 = cwz7 + cxa1
    cxa3 = qj9 + cxa0
    cxa4 = qk2 + cah6
    cxa5 = aba1 + cxa4
    cxa6 = max(cxa3, cxa5)
    cxa7 = bci7 + cwz4
    cxa8 = cxa6 + cxa7
    cxa9 = max(cxa2, cxa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxb3, cxb4, cxb7, cxb9.
    cxb0 = ak5 + cxa9
    cxb1 = cxa1 + cxa7
    cxb2 = max(cxb0, cxb1)
    cxb3 = amf5 + cxb2
    cxb4 = abv0 + cxb3
    cxb5 = ame7 + cxb2
    cxb6 = amf5 + cxa9
    cxb7 = max(cxb5, cxb6)
    cxb8 = max(tv9, abu0)
    cxb9 = abv0 + cxb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxc2, cxc5, cxc6, cxc8, cxc9.
    cxc0 = max(abv2, cxb9)
    cxc1 = cxb7 + cxc0
    cxc2 = max(cxb4, cxc1)
    cxc3 = r9 + cxc2
    cxc4 = cxb3 + cxc0
    cxc5 = max(cxc3, cxc4)
    cxc6 = max(l1, r9)
    cxc7 = max(cen5, cge7)
    cxc8 = cwo2 + cxc7
    cxc9 = xp8 + cxc7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxd1, cxd3, cxd5, cxd6, cxd7, cxd8, cxd9.
    cxd0 = cen5 + cge7
    cxd1 = max(cxc9, cxd0)
    cxd2 = cwo9 + cxd1
    cxd3 = max(cxc8, cxd2)
    cxd4 = max(g0, ew7)
    cxd5 = max(e7, cxd4)
    cxd6 = max(du9, axe0)
    cxd7 = cxd5 + cxd6
    cxd8 = ih2 + cxd7
    cxd9 = cwt5 + cxd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxe0, cxe1, cxe2, cxe9.
    cxe0 = cpj9 + cxd9
    cxe1 = azf8 + cxe0
    cxe2 = cxd3 + cxe1
    cxe3 = max(cxd5, cxd6)
    cxe4 = ih2 + cxe3
    cxe5 = max(cxd7, cxe4)
    cxe6 = cwt5 + cxe5
    cxe7 = max(cxd8, cxe6)
    cxe8 = cpj9 + cxe7
    cxe9 = max(cxd9, cxe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxf3, cxf5, cxf8, cxf9.
    cxf0 = azf8 + cxe9
    cxf1 = azg9 + cxe0
    cxf2 = max(cxf0, cxf1)
    cxf3 = cwo2 + cxd1
    cxf4 = cxf2 + cxf3
    cxf5 = max(cxe2, cxf4)
    cxf6 = max(w8, ac5)
    cxf7 = cgr9 + cxf6
    cxf8 = max(j1, cxf7)
    cxf9 = cfy8 + cxf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxg1, cxg2, cxg3, cxg4, cxg5, cxg6, cxg7, cxg8, cxg9.
    cxg0 = cd1 + bwr5
    cxg1 = max(bwr2, cxg0)
    cxg2 = max(pl7, cge0)
    cxg3 = max(hy0, cge8)
    cxg4 = max(av8, dq3)
    cxg5 = pl9 + cvh6
    cxg6 = r4 + cxg5
    cxg7 = cxg4 + cxg6
    cxg8 = cxg3 + cxg7
    cxg9 = cvo4 + cxg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxh0, cxh2, cxh6, cxh7, cxh9.
    cxh0 = cxg2 + cxg9
    cxh1 = cxg1 + cxh0
    cxh2 = cxf9 + cxh1
    cxh3 = cfy8 + cgr9
    cxh4 = oh1 + cxf8
    cxh5 = max(cxh3, cxh4)
    cxh6 = cxh1 + cxh5
    cxh7 = x1 + cxg8
    cxh8 = max(pl9, cvh6)
    cxh9 = r4 + cxh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxi9.
    cxi0 = max(cxg5, cxh9)
    cxi1 = cxg4 + cxi0
    cxi2 = max(cxg6, cxi1)
    cxi3 = cxg3 + cxi2
    cxi4 = max(cxg7, cxi3)
    cxi5 = cvo4 + cxi4
    cxi6 = max(cxh7, cxi5)
    cxi7 = cxg2 + cxi6
    cxi8 = max(cxg9, cxi7)
    cxi9 = cxg1 + cxi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxj5, cxj7, cxj9.
    cxj0 = bwr5 + cxh0
    cxj1 = max(cxi9, cxj0)
    cxj2 = cxf9 + cxj1
    cxj3 = max(cxh6, cxj2)
    cxj4 = q3 + cxj3
    cxj5 = max(cxh2, cxj4)
    cxj6 = cxf5 + cxj5
    cxj7 = cxe1 + cxf3
    cxj8 = cxj3 + cxj7
    cxj9 = max(cxj6, cxj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxk5, cxk6, cxk9.
    cxk0 = azi9 + ctw5
    cxk1 = azi9 + ctx0
    cxk2 = max(ctw5, cxk1)
    cxk3 = al6 + cxk2
    cxk4 = max(cxk0, cxk3)
    cxk5 = azp6 + cxk4
    cxk6 = cxj9 + cxk5
    cxk7 = azp6 + cxk2
    cxk8 = azq6 + cxk4
    cxk9 = max(cxk7, cxk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxl2, cxl5, cxl6, cxl8, cxl9.
    cxl0 = cxj5 + cxj7
    cxl1 = cxk9 + cxl0
    cxl2 = max(cxk6, cxl1)
    cxl3 = cxc6 + cxl2
    cxl4 = cxk5 + cxl0
    cxl5 = max(cxl3, cxl4)
    cxl6 = cxc5 + cxl5
    cxl7 = a8 + crn5
    cxl8 = max(crn7, cxl7)
    cxl9 = max(abv4, bhb3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxm4, cxm5, cxm7, cxm9.
    cxm0 = ec5 + fr7
    cxm1 = max(ec5, fr7)
    cxm2 = ctp3 + cxm1
    cxm3 = max(cxm0, cxm2)
    cxm4 = cxl9 + cxm3
    cxm5 = e7 + cxm4
    cxm6 = max(y3, cfa9)
    cxm7 = max(ef9, cxm6)
    cxm8 = cxl9 + cxm1
    cxm9 = max(cxm3, cxm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxn4, cxn7, cxn8, cxn9.
    cxn0 = e7 + cxm9
    cxn1 = max(cxm4, cxn0)
    cxn2 = cxm7 + cxn1
    cxn3 = max(cxm5, cxn2)
    cxn4 = max(fm3, cez0)
    cxn5 = hz0 + cxn4
    cxn6 = max(j1, cxn5)
    cxn7 = bwv4 + cxn6
    cxn8 = cxn3 + cxn7
    cxn9 = aby0 + cxn6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxo4, cxo7, cxo9.
    cxo0 = bwv4 + cxn4
    cxo1 = max(cxn9, cxo0)
    cxo2 = cxm5 + cxm7
    cxo3 = cxo1 + cxo2
    cxo4 = max(cxn8, cxo3)
    cxo5 = ak5 + cxo4
    cxo6 = cxn7 + cxo2
    cxo7 = max(cxo5, cxo6)
    cxo8 = ach8 + crl7
    cxo9 = max(aci0, cxo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxp2, cxp5, cxp8, cxp9.
    cxp0 = cxo7 + cxo9
    cxp1 = am8 + cxo9
    cxp2 = aci0 + crl7
    cxp3 = max(cxp1, cxp2)
    cxp4 = cxo4 + cxp3
    cxp5 = max(cxp0, cxp4)
    cxp6 = pr9 + cxp5
    cxp7 = cxo7 + cxp3
    cxp8 = max(cxp6, cxp7)
    cxp9 = cxl8 + cxp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxq0, cxq1, cxq5, cxq9.
    cxq0 = cxl6 + cxp9
    cxq1 = cwy9 + cxq0
    cxq2 = cxc5 + cxl2
    cxq3 = cxc2 + cxl5
    cxq4 = max(cxq2, cxq3)
    cxq5 = cxp9 + cxq4
    cxq6 = cxl8 + cxp5
    cxq7 = crn5 + cxp8
    cxq8 = max(cxq6, cxq7)
    cxq9 = cxl6 + cxq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxr3, cxr6, cxr8, cxr9.
    cxr0 = max(cxq5, cxq9)
    cxr1 = cwy5 + cwy7
    cxr2 = cxr0 + cxr1
    cxr3 = max(cxq1, cxr2)
    cxr4 = b4 + cxr3
    cxr5 = cxq0 + cxr1
    cxr6 = max(cxr4, cxr5)
    cxr7 = pr9 + cxo9
    cxr8 = max(cxp2, cxr7)
    cxr9 = max(w2, anm2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxt5, cxt7, cxt8, cxt9.
    cxt0 = max(ol5, ajl5)
    cxt1 = cv2 + cxt0
    cxt2 = max(ad3, cxt1)
    cxt3 = am8 + cxt2
    cxt4 = am8 + cxt0
    cxt5 = max(cxt2, cxt4)
    cxt6 = gh1 + cxt5
    cxt7 = max(cxt3, cxt6)
    cxt8 = cxr9 + cxt7
    cxt9 = cxr8 + cxt8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxu6, cxu7, cxu9.
    cxu0 = cxo9 + cxt8
    cxu1 = cxr9 + cxt5
    cxu2 = max(cxt7, cxu1)
    cxu3 = cxr8 + cxu2
    cxu4 = max(cxu0, cxu3)
    cxu5 = ank7 + cxu4
    cxu6 = max(cxt9, cxu5)
    cxu7 = aw4 + axe0
    cxu8 = bw9 + axe0
    cxu9 = max(aw4, cxu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxv1, cxv2, cxv6, cxv9.
    cxv0 = dr5 + cxu9
    cxv1 = max(cxu7, cxv0)
    cxv2 = cty1 + cxv1
    cxv3 = er9 + com9
    cxv4 = max(com7, cxv3)
    cxv5 = ef6 + cxv4
    cxv6 = max(coo1, cxv5)
    cxv7 = awy9 + cxv6
    cxv8 = awy2 + cxv4
    cxv9 = max(cxv7, cxv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxw2, cxw4, cxw6, cxw7, cxw9.
    cxw0 = ae3 + cxv9
    cxw1 = awy2 + cxv6
    cxw2 = max(cxw0, cxw1)
    cxw3 = max(az4, it1)
    cxw4 = max(aat4, cxw3)
    cxw5 = max(bu7, aat4)
    cxw6 = axj1 + cxw5
    cxw7 = cxw4 + cxw6
    cxw8 = axi3 + cxw5
    cxw9 = max(axj1, cxw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxx4, cxx5, cxx9.
    cxx0 = cxw4 + cxw9
    cxx1 = max(cxw6, cxx0)
    cxx2 = kd3 + cxx1
    cxx3 = max(cxw7, cxx2)
    cxx4 = cxw2 + cxx3
    cxx5 = cxv2 + cxx4
    cxx6 = cxw2 + cxx1
    cxx7 = cxv9 + cxx3
    cxx8 = max(cxx6, cxx7)
    cxx9 = cxv2 + cxx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxy6, cxy7, cxy8, cxy9.
    cxy0 = cty1 + cxu9
    cxy1 = cty6 + cxv1
    cxy2 = max(cxy0, cxy1)
    cxy3 = cxx4 + cxy2
    cxy4 = max(cxx9, cxy3)
    cxy5 = e8 + cxy4
    cxy6 = max(cxx5, cxy5)
    cxy7 = cxu6 + cxy6
    cxy8 = ank7 + cxt9
    cxy9 = cxy4 + cxy8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cxz0, cxz5, cxz7, cxz8, cxz9.
    cxz0 = max(cxy7, cxy9)
    cxz1 = max(ec5, kd4)
    cxz2 = max(ctn5, cxz1)
    cxz3 = j1 + cxz2
    cxz4 = max(ft7, aup2)
    cxz5 = ctn5 + cxz1
    cxz6 = cxz4 + cxz5
    cxz7 = max(cxz3, cxz6)
    cxz8 = ii6 + bqw3
    cxz9 = cxz7 + cxz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cya2, cya7, cya8, cya9.
    cya0 = j1 + cxz5
    cya1 = ab8 + cxz7
    cya2 = max(cya0, cya1)
    cya3 = ii6 + bqw1
    cya4 = ha7 + bqw3
    cya5 = max(cya3, cya4)
    cya6 = cya2 + cya5
    cya7 = max(cxz9, cya6)
    cya8 = max(ii4, pi6)
    cya9 = y6 + cya8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyb2, cyb7, cyb9.
    cyb0 = max(y6, cya8)
    cyb1 = aum9 + cyb0
    cyb2 = max(cya9, cyb1)
    cyb3 = cya7 + cyb2
    cyb4 = cxz8 + cya2
    cyb5 = max(c6, am8)
    cyb6 = cya7 + cyb5
    cyb7 = max(cyb4, cyb6)
    cyb8 = cyb0 + cyb7
    cyb9 = max(cyb3, cyb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyc2, cyc3, cyc5, cyc6, cyc9.
    cyc0 = aof5 + cyb9
    cyc1 = cyb2 + cyb7
    cyc2 = max(cyc0, cyc1)
    cyc3 = max(hg9, atm0)
    cyc4 = aur0 + cyc3
    cyc5 = ge6 + cyc4
    cyc6 = gf3 + cyc4
    cyc7 = max(auq7, aux3)
    cyc8 = auq9 + cyc7
    cyc9 = max(aur4, cyc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyd3, cyd5, cyd6, cyd8, cyd9.
    cyd0 = cyc3 + cyc9
    cyd1 = max(aur0, cyd0)
    cyd2 = ge6 + cyd1
    cyd3 = max(cyc6, cyd2)
    cyd4 = c9 + cyd3
    cyd5 = max(cyc5, cyd4)
    cyd6 = max(ok0, bqv1)
    cyd7 = gd8 + aup9
    cyd8 = max(auq1, cyd7)
    cyd9 = max(g6, nc1)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cye1, cye3, cye5, cye6, cye7, cye9.
    cye0 = max(h7, qc4)
    cye1 = axr0 + cye0
    cye2 = cyd9 + cye1
    cye3 = cyd8 + cye2
    cye4 = cyd6 + cye3
    cye5 = cyd5 + cye4
    cye6 = cyd3 + cye4
    cye7 = aup9 + cye2
    cye8 = max(axr0, cye0)
    cye9 = cyd9 + cye8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyf6, cyf8, cyf9.
    cyf0 = max(cye1, cye9)
    cyf1 = cyd8 + cyf0
    cyf2 = max(cye7, cyf1)
    cyf3 = cyd6 + cyf2
    cyf4 = max(cye3, cyf3)
    cyf5 = cyd5 + cyf4
    cyf6 = max(cye6, cyf5)
    cyf7 = o6 + cyf6
    cyf8 = max(cye5, cyf7)
    cyf9 = cyc2 + cyf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyg4, cyg6, cyg8, cyg9.
    cyg0 = cxz0 + cyf9
    cyg1 = cyc2 + cyf6
    cyg2 = cyb9 + cyf8
    cyg3 = max(cyg1, cyg2)
    cyg4 = cxy6 + cxy8
    cyg5 = cyg3 + cyg4
    cyg6 = max(cyg0, cyg5)
    cyg7 = max(ab8, az4)
    cyg8 = fz8 + cyg7
    cyg9 = max(fz8, cyg7)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyh0, cyh2, cyh4, cyh6, cyh7, cyh9.
    cyh0 = max(ab8, cvm9)
    cyh1 = cyg9 + cyh0
    cyh2 = max(cyg8, cyh1)
    cyh3 = bvc5 + bwl2
    cyh4 = max(j1, cyh3)
    cyh5 = ml5 + cyh4
    cyh6 = max(bvc6, cyh5)
    cyh7 = max(ii4, iv3)
    cyh8 = gb5 + cyh7
    cyh9 = max(fz5, cyh8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyi3, cyi4, cyi7, cyi8, cyi9.
    cyi0 = y6 + cyh9
    cyi1 = fz5 + cyh7
    cyi2 = max(cyi0, cyi1)
    cyi3 = cyh6 + cyi2
    cyi4 = cyh2 + cyi3
    cyi5 = cyh6 + cyh9
    cyi6 = cyh4 + cyi2
    cyi7 = max(cyi5, cyi6)
    cyi8 = t9 + cyh2
    cyi9 = cyg8 + cyh0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyj6, cyj9.
    cyj0 = max(cyi8, cyi9)
    cyj1 = cyi7 + cyj0
    cyj2 = max(cyi4, cyj1)
    cyj3 = max(v0, dk4)
    cyj4 = cyj2 + cyj3
    cyj5 = cyi3 + cyj0
    cyj6 = max(cyj4, cyj5)
    cyj7 = bv2 + cyj6
    cyj8 = cyj3 + cyj5
    cyj9 = max(cyj7, cyj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyk7, cyk9.
    cyk0 = cyg6 + cyj9
    cyk1 = cyf9 + cyg4
    cyk2 = cyj6 + cyk1
    cyk3 = max(cyk0, cyk2)
    cyk4 = cxr6 + cyk3
    cyk5 = l1 + cyk3
    cyk6 = cyj9 + cyk1
    cyk7 = max(cyk5, cyk6)
    cyk8 = cxr3 + cyk7
    cyk9 = max(cyk4, cyk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyl2, cyl4, cyl8, cyl9.
    cyl0 = ac9 + cyk9
    cyl1 = cxr6 + cyk7
    cyl2 = max(cyl0, cyl1)
    cyl3 = cvy1 + cyl2
    cyl4 = cuz1 + cyl3
    cyl5 = cuh0 + cuy7
    cyl6 = cug7 + cuz0
    cyl7 = max(cyl5, cyl6)
    cyl8 = cyl3 + cyl7
    cyl9 = cvy1 + cyk9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cym5, cym7, cym9.
    cym0 = cvx8 + cyl2
    cym1 = max(cyl9, cym0)
    cym2 = cuz1 + cym1
    cym3 = max(cyl8, cym2)
    cym4 = cx1 + cym3
    cym5 = max(cyl4, cym4)
    cym6 = coy1 + cym5
    cym7 = cox4 + cox9
    cym8 = cym3 + cym7
    cym9 = max(cym6, cym8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyn2, cyn3, cyn4, cyn5, cyn6, cyn7, cyn8, cyn9.
    cyn0 = c3 + cym9
    cyn1 = cym5 + cym7
    cyn2 = max(cyn0, cyn1)
    cyn3 = bur1 + cyn2
    cyn4 = brm1 + cyn3
    cyn5 = apy4 + cyn4
    cyn6 = max(bj3, cd6)
    cyn7 = max(co6, eu6)
    cyn8 = awj3 + cyn7
    cyn9 = co6 + eu6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyo3, cyo5, cyo6, cyo7, cyo9.
    cyo0 = max(e7, ad5)
    cyo1 = max(dw4, cyo0)
    cyo2 = cyn7 + cyo1
    cyo3 = max(cyn9, cyo2)
    cyo4 = awj1 + cyo3
    cyo5 = max(cyn8, cyo4)
    cyo6 = max(aw8, bx0)
    cyo7 = j1 + cyo6
    cyo8 = ad5 + cyo6
    cyo9 = max(ar3, cyo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyp1, cyp3, cyp6, cyp9.
    cyp0 = cgv2 + cyo9
    cyp1 = max(cyo7, cyp0)
    cyp2 = dw4 + cyp1
    cyp3 = j1 + cyo9
    cyp4 = cge1 + cyp1
    cyp5 = max(cyp3, cyp4)
    cyp6 = max(cyp2, cyp5)
    cyp7 = bf8 + cyp6
    cyp8 = dw4 + cyp5
    cyp9 = max(cyp7, cyp8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyq2, cyq3, cyq4, cyq7, cyq9.
    cyq0 = max(d7, mh9)
    cyq1 = bwg8 + cyq0
    cyq2 = j1 + cyq1
    cyq3 = awj6 + cyq2
    cyq4 = cyp1 + cyq3
    cyq5 = bwg6 + cyq0
    cyq6 = max(bwg8, cyq5)
    cyq7 = j1 + cyq6
    cyq8 = max(of0, bxb3)
    cyq9 = cyq1 + cyq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyr6, cyr9.
    cyr0 = max(cyq7, cyq9)
    cyr1 = awj6 + cyr0
    cyr2 = max(cyq2, cyr1)
    cyr3 = ac5 + cyp1
    cyr4 = max(cyp3, cyr3)
    cyr5 = cyr2 + cyr4
    cyr6 = max(cyq4, cyr5)
    cyr7 = anw8 + cyr6
    cyr8 = cyq3 + cyr4
    cyr9 = max(cyr7, cyr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyt7, cyt8, cyt9.
    cyt0 = cyp9 + cyr9
    cyt1 = cyo5 + cyt0
    cyt2 = cyp6 + cyr9
    cyt3 = cyp9 + cyr6
    cyt4 = max(cyt2, cyt3)
    cyt5 = awj3 + cyo3
    cyt6 = cyt4 + cyt5
    cyt7 = max(cyt1, cyt6)
    cyt8 = cyn6 + cyt7
    cyt9 = cyt0 + cyt5

    # Sums of side lengths: s2+s5+s6+s7+s9+s10.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyu0, cyu1, cyu2, cyu3, cyu4, cyu5, cyu7, cyu9.
    cyu0 = max(cyt8, cyt9)
    cyu1 = max(hv5, qc4)
    cyu2 = s5 + an3
    cyu3 = max(d7, cyu2)
    cyu4 = j1 + cyu3
    cyu5 = cyu1 + cyu4
    cyu6 = s6 + bhh0
    cyu7 = max(uz1, cyu6)
    cyu8 = max(rj9, cyu7)
    cyu9 = max(qu2, cyu8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyv3, cyv5, cyv6, cyv8, cyv9.
    cyv0 = cyu3 + cyu9
    cyv1 = max(j1, cyv0)
    cyv2 = cyu1 + cyv1
    cyv3 = max(cyu4, cyv2)
    cyv4 = awo3 + cyv3
    cyv5 = max(cyu5, cyv4)
    cyv6 = max(kl2, bwc0)
    cyv7 = e8 + cyv6
    cyv8 = max(j1, cyv7)
    cyv9 = cyv5 + cyv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyw5, cyw8, cyw9.
    cyw0 = cyv3 + cyv8
    cyw1 = cyv5 + cyv6
    cyw2 = max(cyw0, cyw1)
    cyw3 = nd1 + cyw2
    cyw4 = max(cyv9, cyw3)
    cyw5 = cyu0 + cyw4
    cyw6 = cyt7 + cyw4
    cyw7 = cyu0 + cyw2
    cyw8 = max(cyw6, cyw7)
    cyw9 = cr2 + cyw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyx0, cyx1, cyx2, cyx3, cyx4, cyx7, cyx9.
    cyx0 = max(cyw5, cyw9)
    cyx1 = max(h9, jf8)
    cyx2 = cfe1 + cyx1
    cyx3 = ng2 + aix1
    cyx4 = axd9 + cyx3
    cyx5 = ng2 + aiw7
    cyx6 = du8 + aix1
    cyx7 = max(cyx5, cyx6)
    cyx8 = max(v6, y5)
    cyx9 = axd9 + cyx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyy2, cyy7, cyy9.
    cyy0 = max(axd8, cyx9)
    cyy1 = cyx7 + cyy0
    cyy2 = max(cyx4, cyy1)
    cyy3 = cyx2 + cyy2
    cyy4 = max(cfe1, cyx1)
    cyy5 = cyx3 + cyy0
    cyy6 = abt5 + cyy2
    cyy7 = max(cyy5, cyy6)
    cyy8 = cyy4 + cyy7
    cyy9 = max(cyy3, cyy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cyz7, cyz9.
    cyz0 = abc8 + bei4
    cyz1 = fc9 + bei4
    cyz2 = max(bei6, cyz1)
    cyz3 = max(cyz0, cyz2)
    cyz4 = bjy1 + cyz3
    cyz5 = ay0 + cyz3
    cyz6 = abc8 + cyz2
    cyz7 = max(cyz5, cyz6)
    cyz8 = bjy3 + cyz7
    cyz9 = max(cyz4, cyz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cza2, cza3, cza7, cza9.
    cza0 = pr9 + cyz9
    cza1 = bjy1 + cyz7
    cza2 = max(cza0, cza1)
    cza3 = max(fq3, nc1)
    cza4 = j1 + bvr8
    cza5 = max(jl8, ava5)
    cza6 = bvr8 + cza5
    cza7 = max(j1, cza6)
    cza8 = du7 + cza7
    cza9 = max(cza4, cza8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czb5, czb6, czb9.
    czb0 = cza3 + cza9
    czb1 = cza3 + cza7
    czb2 = max(cza9, czb1)
    czb3 = h8 + czb2
    czb4 = max(czb0, czb3)
    czb5 = cza2 + czb4
    czb6 = cyy9 + czb5
    czb7 = cza2 + czb2
    czb8 = cyz9 + czb4
    czb9 = max(czb7, czb8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czc0, czc2, czc3, czc5, czc6, czc7, czc9.
    czc0 = cyx2 + cyy7
    czc1 = czb9 + czc0
    czc2 = max(czb6, czc1)
    czc3 = max(r9, ay0)
    czc4 = z8 + pk4
    czc5 = max(j1, czc4)
    czc6 = cfc2 + czc5
    czc7 = max(ox7, oy1)
    czc8 = cfc1 + czc7
    czc9 = max(j1, czc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czd5, czd6, czd7, czd9.
    czd0 = czc5 + czc9
    czd1 = pk4 + cfc2
    czd2 = max(czd0, czd1)
    czd3 = ew7 + czd2
    czd4 = max(czc6, czd3)
    czd5 = ctj2 + czd4
    czd6 = max(gm9, go9)
    czd7 = czd5 + czd6
    czd8 = ctj2 + czd2
    czd9 = max(czd4, czd8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: cze1, cze3, cze4, cze7, cze8, cze9.
    cze0 = czd6 + czd9
    cze1 = max(czd5, cze0)
    cze2 = jz6 + cze1
    cze3 = max(czd7, cze2)
    cze4 = cvy4 + cze3
    cze5 = abq0 + cvy4
    cze6 = gg1 + cvy4
    cze7 = max(cvz3, cze6)
    cze8 = max(cze5, cze7)
    cze9 = cze1 + cze8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czf0, czf4, czf6, czf7, czf9.
    czf0 = max(cze4, cze9)
    czf1 = j1 + adz0
    czf2 = max(oy1, pr5)
    czf3 = adz0 + czf2
    czf4 = max(j1, czf3)
    czf5 = qj4 + czf4
    czf6 = max(czf1, czf5)
    czf7 = max(cr5, cyv6)
    czf8 = cf7 + czf7
    czf9 = max(j1, czf8)

    # Sums of side lengths: s0+s1+s2+s4+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czg0, czg1, czg2, czg3, czg4, czg5, czg7, czg9.
    czg0 = max(dr6, fr1)
    czg1 = czf9 + czg0
    czg2 = max(fa5, gm9)
    czg3 = max(az4, czg2)
    czg4 = czg1 + czg3
    czg5 = czf6 + czg4
    czg6 = a0 + ay0
    czg7 = max(cgr8, czg6)
    czg8 = e7 + czg7
    czg9 = max(j1, czg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czh0, czh1, czh2, czh3, czh4, czh9.
    czh0 = zu2 + czg9
    czh1 = cvj4 + czh0
    czh2 = czg5 + czh1
    czh3 = czf0 + czh2
    czh4 = czf4 + czg4
    czh5 = czf7 + czg0
    czh6 = max(czf9, czh5)
    czh7 = czg3 + czh6
    czh8 = max(czg1, czh7)
    czh9 = czf6 + czh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czi7, czi9.
    czi0 = max(czh4, czh9)
    czi1 = czh1 + czi0
    czi2 = ccw9 + czg7
    czi3 = cvj4 + czi2
    czi4 = max(czh0, czi3)
    czi5 = czg5 + czi4
    czi6 = max(czi1, czi5)
    czi7 = cze3 + cze8
    czi8 = czi6 + czi7
    czi9 = max(czh3, czi8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czj2, czj3, czj5, czj7, czj9.
    czj0 = czc3 + czi9
    czj1 = czh2 + czi7
    czj2 = max(czj0, czj1)
    czj3 = max(hk0, ln0)
    czj4 = bp7 + czj3
    czj5 = max(j1, czj4)
    czj6 = max(wc0, cew0)
    czj7 = max(ln0, czj6)
    czj8 = ala1 + czj7
    czj9 = max(j1, czj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czk0, czk2, czk5, czk9.
    czk0 = czj5 + czj9
    czk1 = cnz3 + czk0
    czk2 = coa0 + czk1
    czk3 = cnz3 + coa3
    czk4 = cny9 + coa0
    czk5 = max(czk3, czk4)
    czk6 = czj5 + czj7
    czk7 = czj3 + czj9
    czk8 = max(czk6, czk7)
    czk9 = czk5 + czk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czl0, czl3, czl4, czl5, czl6, czl9.
    czl0 = max(czk2, czk9)
    czl1 = ae3 + czl0
    czl2 = czk0 + czk5
    czl3 = max(czl1, czl2)
    czl4 = max(ac9, at8)
    czl5 = aie6 + czl4
    czl6 = ld0 + czl5
    czl7 = dt2 + vp1
    czl8 = j1 + dt5
    czl9 = max(czl7, czl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czm3, czm5, czm6, czm8, czm9.
    czm0 = czl4 + czl9
    czm1 = max(aie6, czm0)
    czm2 = ld0 + czm1
    czm3 = max(czl5, czm2)
    czm4 = be5 + czm3
    czm5 = max(czl6, czm4)
    czm6 = max(o1, iq3)
    czm7 = max(d7, k5)
    czm8 = max(ec5, czm7)
    czm9 = iq8 + czm8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czn1, czn3, czn5, czn7, czn8, czn9.
    czn0 = ir3 + czm8
    czn1 = max(iq8, czn0)
    czn2 = fc2 + czn1
    czn3 = max(czm9, czn2)
    czn4 = azi9 + cnu1
    czn5 = max(j1, czn4)
    czn6 = anx0 + czn5
    czn7 = j1 + og7
    czn8 = max(czn6, czn7)
    czn9 = nd9 + czn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czo0, czo1, czo2, czo3, czo7, czo9.
    czo0 = czn3 + czn9
    czo1 = czm6 + czo0
    czo2 = czm5 + czo1
    czo3 = max(fb7, cnh8)
    czo4 = rr1 + czo3
    czo5 = max(bd8, awv5)
    czo6 = czo3 + czo5
    czo7 = max(rr1, czo6)
    czo8 = gg1 + czo7
    czo9 = max(czo4, czo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czp3, czp4, czp9.
    czp0 = r7 + ayx7
    czp1 = max(ayx1, czp0)
    czp2 = cew8 + cnp4
    czp3 = czp1 + czp2
    czp4 = czo9 + czp3
    czp5 = ayx7 + czp2
    czp6 = max(cew8, cnp4)
    czp7 = czp1 + czp6
    czp8 = max(czp5, czp7)
    czp9 = czo9 + czp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czq6, czq8, czq9.
    czq0 = czo7 + czp3
    czq1 = max(czp9, czq0)
    czq2 = azp5 + czq1
    czq3 = max(czp4, czq2)
    czq4 = iq8 + axb9
    czq5 = ir3 + axb9
    czq6 = max(iq8, czq5)
    czq7 = ac9 + czq6
    czq8 = max(czq4, czq7)
    czq9 = czq3 + czq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czr2, czr5, czr6, czr8, czr9.
    czr0 = azp5 + czp4
    czr1 = czq6 + czr0
    czr2 = max(czq9, czr1)
    czr3 = au2 + czr2
    czr4 = czq8 + czr0
    czr5 = max(czr3, czr4)
    czr6 = be5 + cng6
    czr7 = be5 + cng3
    czr8 = max(cng6, czr7)
    czr9 = am2 + czr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czt0, czt3, czt5, czt7, czt8, czt9.
    czt0 = max(czr6, czr9)
    czt1 = max(cc4, fc1)
    czt2 = czr8 + czt1
    czt3 = max(czt0, czt2)
    czt4 = cfm2 + cno0
    czt5 = czt3 + czt4
    czt6 = czm8 + czt5
    czt7 = awj3 + czt6
    czt8 = awj1 + czt6
    czt9 = czr8 + czt4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czu8, czu9.
    czu0 = cfm2 + cnn7
    czu1 = cfm4 + cno0
    czu2 = max(czu0, czu1)
    czu3 = czt3 + czu2
    czu4 = max(czt9, czu3)
    czu5 = czm8 + czu4
    czu6 = max(czt5, czu5)
    czu7 = awj3 + czu6
    czu8 = max(czt8, czu7)
    czu9 = it1 + czu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czv0, czv1, czv2, czv5, czv8, czv9.
    czv0 = max(czt7, czu9)
    czv1 = max(g4, bj3)
    czv2 = max(ala1, czv1)
    czv3 = cnt7 + czv2
    czv4 = au4 + cno5
    czv5 = max(czv3, czv4)
    czv6 = ay0 + czv5
    czv7 = czv2 + czv4
    czv8 = max(czv6, czv7)
    czv9 = a0 + acm4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czw1, czw2, czw9.
    czw0 = czv8 + czv9
    czw1 = clp6 + czw0
    czw2 = axk2 + czw1
    czw3 = czv5 + czv9
    czw4 = max(ic2, cnq7)
    czw5 = czv8 + czw4
    czw6 = max(czw3, czw5)
    czw7 = clp6 + czw6
    czw8 = max(czw0, czw7)
    czw9 = axk2 + czw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czx3, czx5, czx6, czx7, czx8, czx9.
    czx0 = axk5 + czw1
    czx1 = max(czw9, czx0)
    czx2 = xk2 + czx1
    czx3 = max(czw2, czx2)
    czx4 = czv0 + czx3
    czx5 = czr5 + czx4
    czx6 = czo2 + czx5
    czx7 = czl3 + czx6
    czx8 = czr2 + czx4
    czx9 = czv0 + czx1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czy4, czy9.
    czy0 = czu8 + czx3
    czy1 = max(czx9, czy0)
    czy2 = czr5 + czy1
    czy3 = max(czx8, czy2)
    czy4 = czo2 + czy3
    czy5 = nd9 + czn5
    czy6 = max(czn8, czy5)
    czy7 = czn3 + czy6
    czy8 = czn1 + czn9
    czy9 = max(czy7, czy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: czz9.
    czz0 = czm6 + czy9
    czz1 = max(czo0, czz0)
    czz2 = czm5 + czz1
    czz3 = czm3 + czo1
    czz4 = max(czz2, czz3)
    czz5 = czx5 + czz4
    czz6 = max(czy4, czz5)
    czz7 = czl3 + czz6
    czz8 = czl0 + czx6
    czz9 = max(czz7, czz8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: daa1, daa2, daa3, daa4, daa5, daa6, daa7, daa9.
    daa0 = bj3 + czz9
    daa1 = max(czx7, daa0)
    daa2 = max(hy0, app8)
    daa3 = max(i9, qa0)
    daa4 = max(d7, cbv2)
    daa5 = max(ay0, hv5)
    daa6 = aae9 + daa5
    daa7 = ajm8 + daa6
    daa8 = max(rr9, cyu7)
    daa9 = ajk8 + daa8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dab5, dab7, dab8, dab9.
    dab0 = max(cwb5, daa9)
    dab1 = daa6 + dab0
    dab2 = max(yr1, daa5)
    dab3 = ajm8 + dab2
    dab4 = j1 + dab3
    dab5 = max(dab1, dab4)
    dab6 = ew7 + dab5
    dab7 = max(daa7, dab6)
    dab8 = cze7 + dab7
    dab9 = czg2 + dab8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dac0, dac1, dac9.
    dac0 = acb4 + dab9
    dac1 = daa4 + dac0
    dac2 = cvy4 + dab7
    dac3 = cze7 + dab5
    dac4 = max(dac2, dac3)
    dac5 = czg2 + dac4
    dac6 = max(dab8, dac5)
    dac7 = acb4 + dac6
    dac8 = max(dab9, dac7)
    dac9 = daa4 + dac8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dad0, dad2, dad3, dad5, dad7, dad9.
    dad0 = max(dac0, dac9)
    dad1 = au2 + dad0
    dad2 = max(dac1, dad1)
    dad3 = max(it1, vv7)
    dad4 = j1 + dad3
    dad5 = max(ad2, ua3)
    dad6 = dad3 + dad5
    dad7 = max(j1, dad6)
    dad8 = dq4 + dad7
    dad9 = max(dad4, dad8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dae1, dae2, dae3, dae4, dae7, dae8, dae9.
    dae0 = dad2 + dad9
    dae1 = qu5 + cew5
    dae2 = dae0 + dae1
    dae3 = daa3 + dae2
    dae4 = daa2 + dae3
    dae5 = qu3 + cew5
    dae6 = qu5 + cew3
    dae7 = max(dae5, dae6)
    dae8 = dae0 + dae7
    dae9 = dad2 + dad7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: daf7, daf9.
    daf0 = dad0 + dad9
    daf1 = max(dae9, daf0)
    daf2 = dae1 + daf1
    daf3 = max(dae8, daf2)
    daf4 = daa3 + daf3
    daf5 = max(dae2, daf4)
    daf6 = daa2 + daf5
    daf7 = max(dae3, daf6)
    daf8 = ac2 + daf7
    daf9 = max(dae4, daf8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dag1, dag2, dag8, dag9.
    dag0 = daa1 + daf9
    dag1 = czj2 + dag0
    dag2 = czc2 + dag1
    dag3 = czi9 + dag0
    dag4 = daa1 + daf7
    dag5 = czz9 + daf9
    dag6 = max(dag4, dag5)
    dag7 = czj2 + dag6
    dag8 = max(dag3, dag7)
    dag9 = czb5 + czc0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dah5, dah7, dah8, dah9.
    dah0 = dag8 + dag9
    dah1 = max(dag2, dah0)
    dah2 = cyx0 + dah1
    dah3 = dag1 + dag9
    dah4 = b4 + dah1
    dah5 = max(dah3, dah4)
    dah6 = cyw8 + dah5
    dah7 = max(dah2, dah6)
    dah8 = ayl7 + czt0
    dah9 = aad0 + ayl7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dai2, dai3, dai5, dai6, dai9.
    dai0 = max(aym1, dah9)
    dai1 = czr8 + dai0
    dai2 = max(dah8, dai1)
    dai3 = max(r6, am2)
    dai4 = ec5 + dai3
    dai5 = max(dj3, dai4)
    dai6 = dai2 + dai5
    dai7 = czt0 + dai0
    dai8 = mz6 + dai2
    dai9 = max(dai7, dai8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: daj2, daj3, daj6, daj9.
    daj0 = dai3 + dai9
    daj1 = max(dai6, daj0)
    daj2 = z7 + hp5
    daj3 = daj1 + daj2
    daj4 = z5 + hp5
    daj5 = z7 + hp7
    daj6 = max(daj4, daj5)
    daj7 = cc4 + daj1
    daj8 = dai5 + dai9
    daj9 = max(daj7, daj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dak1, dak3, dak4, dak7, dak9.
    dak0 = daj6 + daj9
    dak1 = max(daj3, dak0)
    dak2 = ar8 + dak1
    dak3 = daj2 + daj9
    dak4 = max(dak2, dak3)
    dak5 = ek4 + dak4
    dak6 = ar8 + dak3
    dak7 = max(dak5, dak6)
    dak8 = max(hb3, h0)
    dak9 = dak8 + z7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dal1, dal8, dal9.
    dal0 = dak7 + dak9
    dal1 = ayv7 + dal0
    dal2 = dak4 + dak9
    dal3 = h0 + z5
    dal4 = max(z7, dal3)
    dal5 = dak7 + dal4
    dal6 = max(dal2, dal5)
    dal7 = ayv7 + dal6
    dal8 = max(dal0, dal7)
    dal9 = ad5 + dal8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dam0, dam2, dam4, dam5, dam6, dam7, dam9.
    dam0 = max(dal1, dal9)
    dam1 = qj4 + aiy0
    dam2 = max(aix6, dam1)
    dam3 = ml5 + czc7
    dam4 = max(j1, dam3)
    dam5 = bgd6 + dam4
    dam6 = q4 + buy2
    dam7 = ac5 + dam6
    dam8 = max(eh5, bqc7)
    dam9 = bk5 + dam8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dan0, dan2, dan3, dan4, dan5, dan6, dan7, dan9.
    dan0 = max(dam6, dam9)
    dan1 = gm9 + dan0
    dan2 = max(dam7, dan1)
    dan3 = dae1 + dan2
    dan4 = dam5 + dan3
    dan5 = dam2 + dan4
    dan6 = dam0 + dan5
    dan7 = max(kl2, dad5)
    dan8 = max(of0, dan7)
    dan9 = rk2 + dan8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dao0, dao2, dao4, dao5, dao7, dao8, dao9.
    dao0 = max(rk7, dan9)
    dao1 = gv8 + dao0
    dao2 = max(rk3, dao1)
    dao3 = pd6 + awq8
    dao4 = max(ad3, dao3)
    dao5 = byf4 + dao4
    dao6 = max(ac9, bj3)
    dao7 = max(bf8, dao6)
    dao8 = max(dr6, ra8)
    dao9 = max(c9, iq6)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dap0, dap1, dap2, dap3, dap5, dap6, dap8, dap9.
    dap0 = dao8 + dao9
    dap1 = dao7 + dap0
    dap2 = max(of1, ctt5)
    dap3 = max(dw7, dap2)
    dap4 = cvm9 + dap3
    dap5 = max(ad3, dap4)
    dap6 = max(cm6, cre6)
    dap7 = m2 + dap6
    dap8 = max(j1, dap7)
    dap9 = dap5 + dap8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: daq0, daq1, daq2, daq3, daq4, daq8, daq9.
    daq0 = qv0 + dap9
    daq1 = dap1 + daq0
    daq2 = dao5 + daq1
    daq3 = dao2 + daq2
    daq4 = dan6 + daq3
    daq5 = dae7 + dan2
    daq6 = dae1 + dan0
    daq7 = max(daq5, daq6)
    daq8 = dam5 + daq7
    daq9 = bgd6 + czc7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dar2, dar9.
    dar0 = max(dam4, daq9)
    dar1 = dan3 + dar0
    dar2 = max(daq8, dar1)
    dar3 = dam2 + dar2
    dar4 = aiy0 + dan4
    dar5 = max(dar3, dar4)
    dar6 = dam0 + dar5
    dar7 = dal8 + dan5
    dar8 = max(dar6, dar7)
    dar9 = daq3 + dar8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dat0, dat3, dat7, dat8, dat9.
    dat0 = dao0 + daq2
    dat1 = awq8 + byf4
    dat2 = max(dao4, dat1)
    dat3 = daq1 + dat2
    dat4 = max(dao8, dao9)
    dat5 = dao7 + dat4
    dat6 = max(dap0, dat5)
    dat7 = daq0 + dat6
    dat8 = qv6 + dap9
    dat9 = dap3 + dap8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dau9.
    dau0 = dap5 + dap6
    dau1 = max(dat9, dau0)
    dau2 = qv0 + dau1
    dau3 = max(dat8, dau2)
    dau4 = dap1 + dau3
    dau5 = max(dat7, dau4)
    dau6 = dao5 + dau5
    dau7 = max(dat3, dau6)
    dau8 = dao2 + dau7
    dau9 = max(dat0, dau8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dav1, dav3, dav5, dav7, dav8, dav9.
    dav0 = dan6 + dau9
    dav1 = max(dar9, dav0)
    dav2 = e8 + dav1
    dav3 = max(daq4, dav2)
    dav4 = dq4 + dao0
    dav5 = max(rk3, dav4)
    dav6 = max(c9, xc5)
    dav7 = max(pd6, dav6)
    dav8 = dav5 + dav7
    dav9 = max(c9, hv5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: daw1, daw8, daw9.
    daw0 = dan4 + dav9
    daw1 = dav8 + daw0
    daw2 = dao0 + dav7
    daw3 = max(dav5, daw2)
    daw4 = daw0 + daw3
    daw5 = dar2 + dav9
    daw6 = max(dan4, daw5)
    daw7 = dav8 + daw6
    daw8 = max(daw4, daw7)
    daw9 = ac2 + daw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dax0, dax2, dax3, dax5, dax7, dax8, dax9.
    dax0 = max(daw1, daw9)
    dax1 = max(bj3, hk4)
    dax2 = cno5 + dax1
    dax3 = max(bj3, hj3)
    dax4 = e8 + ctu3
    dax5 = max(ctu7, dax4)
    dax6 = ac2 + ctu3
    dax7 = max(ctu7, dax6)
    dax8 = dax5 + dax7
    dax9 = aat6 + cvu2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: day3, day4, day9.
    day0 = max(j1, dax9)
    day1 = awp8 + day0
    day2 = max(cvu3, day1)
    day3 = dax8 + day2
    day4 = dax3 + day3
    day5 = dax8 + day0
    day6 = max(dax5, dax7)
    day7 = ctu3 + day2
    day8 = day6 + day7
    day9 = max(day5, day8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: daz1, daz3, daz5, daz6, daz8, daz9.
    daz0 = dax3 + day9
    daz1 = max(day3, daz0)
    daz2 = gg1 + daz1
    daz3 = max(day4, daz2)
    daz4 = e8 + dap2
    daz5 = max(ad3, daz4)
    daz6 = max(ua3, ctt5)
    daz7 = ac2 + daz6
    daz8 = max(ad3, daz7)
    daz9 = daz5 + daz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dba5, dba6, dba9.
    dba0 = daz5 + daz6
    dba1 = dap2 + daz8
    dba2 = max(dba0, dba1)
    dba3 = og3 + dba2
    dba4 = max(daz9, dba3)
    dba5 = daz3 + dba4
    dba6 = dax2 + dba5
    dba7 = daz3 + dba2
    dba8 = daz1 + dba4
    dba9 = max(dba7, dba8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbb3, dbb5, dbb7, dbb8, dbb9.
    dbb0 = dax2 + dba9
    dbb1 = max(avx7, cno5)
    dbb2 = dba5 + dbb1
    dbb3 = max(dbb0, dbb2)
    dbb4 = d7 + dbb3
    dbb5 = max(dba6, dbb4)
    dbb6 = dax0 + dbb5
    dbb7 = dav3 + dbb6
    dbb8 = max(v6, cr2)
    dbb9 = dav1 + dbb6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbc6, dbc7, dbc8, dbc9.
    dbc0 = dax0 + dbb3
    dbc1 = daw8 + dbb5
    dbc2 = max(dbc0, dbc1)
    dbc3 = dav3 + dbc2
    dbc4 = max(dbb9, dbc3)
    dbc5 = dbb8 + dbc4
    dbc6 = max(dbb7, dbc5)
    dbc7 = dah7 + dbc6
    dbc8 = cyx0 + dah5
    dbc9 = dbc4 + dbc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbd0, dbd1, dbd3, dbd4, dbd5, dbd6, dbd7, dbd9.
    dbd0 = max(dbc7, dbc9)
    dbd1 = max(j7, jf7)
    dbd2 = lx8 + cfl6
    dbd3 = max(cfl1, dbd2)
    dbd4 = max(cd5, ia9)
    dbd5 = dbd3 + dbd4
    dbd6 = axb9 + dbd5
    dbd7 = cih8 + dbd6
    dbd8 = max(bxb3, cea5)
    dbd9 = axg4 + dbd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbe7, dbe9.
    dbe0 = max(j1, dbd9)
    dbe1 = dbd6 + dbe0
    dbe2 = cfl6 + dbd4
    dbe3 = max(dbd3, dbe2)
    dbe4 = axb9 + dbe3
    dbe5 = max(dbd5, dbe4)
    dbe6 = cih8 + dbe5
    dbe7 = max(dbe1, dbe6)
    dbe8 = anw8 + dbe7
    dbe9 = max(dbd7, dbe8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbf6, dbf8, dbf9.
    dbf0 = alp3 + dbe9
    dbf1 = axe6 + dbe7
    dbf2 = max(dbf0, dbf1)
    dbf3 = bzx3 + dbf2
    dbf4 = cd6 + dbf2
    dbf5 = axe6 + dbe9
    dbf6 = max(dbf4, dbf5)
    dbf7 = awj1 + dbf6
    dbf8 = max(dbf3, dbf7)
    dbf9 = max(am2, bj3)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbg0, dbg2, dbg4, dbg8, dbg9.
    dbg0 = max(bx4, dbf9)
    dbg1 = cok0 + dbg0
    dbg2 = max(coj2, dbg1)
    dbg3 = ceq0 + czv1
    dbg4 = max(dj3, dbg3)
    dbg5 = bp7 + dbg4
    dbg6 = dj3 + czv1
    dbg7 = cwo0 + dbg4
    dbg8 = max(dbg6, dbg7)
    dbg9 = max(dbg5, dbg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbh2, dbh3, dbh8, dbh9.
    dbh0 = czv2 + dbg9
    dbh1 = cfq5 + cft4
    dbh2 = dbh0 + dbh1
    dbh3 = dbg2 + dbh2
    dbh4 = cfu6 + dbh0
    dbh5 = czv2 + dbg4
    dbh6 = max(dbg9, dbh5)
    dbh7 = cft4 + dbh6
    dbh8 = max(dbh4, dbh7)
    dbh9 = coj2 + dbg0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbi2, dbi5, dbi8, dbi9.
    dbi0 = dbh8 + dbh9
    dbi1 = cfq5 + dbi0
    dbi2 = max(dbh3, dbi1)
    dbi3 = cv8 + dbi2
    dbi4 = dbh2 + dbh9
    dbi5 = max(dbi3, dbi4)
    dbi6 = max(r9, akb9)
    dbi7 = ayc0 + dbi6
    dbi8 = max(ayc2, dbi7)
    dbi9 = max(fq3, anw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbj6, dbj9.
    dbj0 = max(eq4, fl2)
    dbj1 = max(bj9, dq7)
    dbj2 = dbj0 + dbj1
    dbj3 = max(dbj0, dbj1)
    dbj4 = max(fb7, gd6)
    dbj5 = dbj3 + dbj4
    dbj6 = max(dbj2, dbj5)
    dbj7 = dg4 + dbj6
    dbj8 = dbj2 + dbj4
    dbj9 = max(dbj7, dbj8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbk3, dbk5, dbk9.
    dbk0 = max(g4, fu5)
    dbk1 = max(am2, bd8)
    dbk2 = rr1 + dbk1
    dbk3 = dbk0 + dbk2
    dbk4 = max(bf8, wh7)
    dbk5 = max(de2, dbk4)
    dbk6 = dbk1 + dbk4
    dbk7 = max(rr1, dbk6)
    dbk8 = dbk0 + dbk7
    dbk9 = max(dbk2, dbk8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbl3, dbl5, dbl6, dbl7, dbl8, dbl9.
    dbl0 = dbk5 + dbk9
    dbl1 = max(dbk3, dbl0)
    dbl2 = ayc8 + dbl1
    dbl3 = dbj9 + dbl2
    dbl4 = dbi9 + dbl3
    dbl5 = dbi8 + dbl4
    dbl6 = ayc0 + dbl4
    dbl7 = dbj6 + dbl2
    dbl8 = ayc5 + dbl1
    dbl9 = ayc8 + dbk9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbm7, dbm9.
    dbm0 = max(dbl8, dbl9)
    dbm1 = dbj9 + dbm0
    dbm2 = max(dbl7, dbm1)
    dbm3 = dbi9 + dbm2
    dbm4 = max(dbl3, dbm3)
    dbm5 = dbi8 + dbm4
    dbm6 = max(dbl6, dbm5)
    dbm7 = max(du7, eu6)
    dbm8 = dbm6 + dbm7
    dbm9 = max(dbl5, dbm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbn3, dbn5, dbn6, dbn7, dbn9.
    dbn0 = dbi5 + dbm9
    dbn1 = dbl5 + dbm7
    dbn2 = l1 + dbm9
    dbn3 = max(dbn1, dbn2)
    dbn4 = dbi2 + dbn3
    dbn5 = max(dbn0, dbn4)
    dbn6 = max(og4, xk3)
    dbn7 = aoc0 + dbn6
    dbn8 = ac9 + aoc0
    dbn9 = max(aob0, dbn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbo4, dbo5, dbo9.
    dbo0 = max(dbn7, dbn9)
    dbo1 = max(it1, cew8)
    dbo2 = max(og4, dbo1)
    dbo3 = cwr3 + dad3
    dbo4 = dbo2 + dbo3
    dbo5 = dbo0 + dbo4
    dbo6 = cng3 + dad3
    dbo7 = max(cwr3, dbo6)
    dbo8 = dbo2 + dbo7
    dbo9 = max(dbo3, dbo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbp2, dbp5, dbp6, dbp7, dbp8, dbp9.
    dbp0 = dbn6 + dbn9
    dbp1 = dbo9 + dbp0
    dbp2 = max(dbo5, dbp1)
    dbp3 = dg4 + dbp2
    dbp4 = dbo4 + dbp0
    dbp5 = max(dbp3, dbp4)
    dbp6 = abt7 + cfj1
    dbp7 = cwt9 + dbp6
    dbp8 = r6 + dbp7
    dbp9 = max(r7, r9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbq6, dbq8, dbq9.
    dbq0 = abt7 + cfj3
    dbq1 = abu4 + cfj1
    dbq2 = max(dbq0, dbq1)
    dbq3 = cwt9 + dbq2
    dbq4 = max(dbp6, dbq3)
    dbq5 = r6 + dbq4
    dbq6 = max(dbp7, dbq5)
    dbq7 = dbp9 + dbq6
    dbq8 = max(dbp8, dbq7)
    dbq9 = aeq9 + awv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbr2, dbr8, dbr9.
    dbr0 = max(aww1, dbq9)
    dbr1 = cfn5 + dbr0
    dbr2 = dbq8 + dbr1
    dbr3 = awv8 + cfn5
    dbr4 = cfo2 + dbr0
    dbr5 = max(dbr3, dbr4)
    dbr6 = dbq8 + dbr5
    dbr7 = dbq6 + dbr1
    dbr8 = max(dbr6, dbr7)
    dbr9 = au2 + dbr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbt0, dbt2, dbt7, dbt9.
    dbt0 = max(dbr2, dbr9)
    dbt1 = rk2 + abc2
    dbt2 = ajr7 + dbt1
    dbt3 = rk0 + abc2
    dbt4 = rk2 + abc0
    dbt5 = max(dbt3, dbt4)
    dbt6 = ajr7 + dbt5
    dbt7 = max(dbt1, dbt6)
    dbt8 = at8 + dbt7
    dbt9 = max(dbt2, dbt8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbu4, dbu7, dbu8, dbu9.
    dbu0 = of6 + dbt7
    dbu1 = max(dbt9, dbu0)
    dbu2 = ed1 + dbu1
    dbu3 = of6 + dbt9
    dbu4 = max(dbu2, dbu3)
    dbu5 = axe0 + dbu4
    dbu6 = ed1 + dbu3
    dbu7 = max(dbu5, dbu6)
    dbu8 = dbt0 + dbu7
    dbu9 = cgi5 + dbu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbv4, dbv6, dbv9.
    dbv0 = dbr8 + dbu7
    dbv1 = dbt0 + dbu4
    dbv2 = max(dbv0, dbv1)
    dbv3 = ck8 + cgi5
    dbv4 = max(cgh9, dbv3)
    dbv5 = dbv2 + dbv4
    dbv6 = max(dbu9, dbv5)
    dbv7 = max(cv8, it1)
    dbv8 = h6 + dbv7
    dbv9 = max(hk0, dbv8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbw3, dbw4, dbw5, dbw9.
    dbw0 = ke8 + dbv9
    dbw1 = max(j1, dbw0)
    dbw2 = cfn8 + dbw1
    dbw3 = awx3 + dbw2
    dbw4 = dbv6 + dbw3
    dbw5 = awx1 + dbw2
    dbw6 = cfn6 + dbw1
    dbw7 = cfn8 + dbv9
    dbw8 = max(dbw6, dbw7)
    dbw9 = awx3 + dbw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbx3, dbx7, dbx8, dbx9.
    dbx0 = max(dbw5, dbw9)
    dbx1 = dbu8 + dbv4
    dbx2 = dbx0 + dbx1
    dbx3 = max(dbw4, dbx2)
    dbx4 = aj5 + dbx3
    dbx5 = dbw3 + dbx1
    dbx6 = max(dbx4, dbx5)
    dbx7 = dbp5 + dbx6
    dbx8 = dbn5 + dbx7
    dbx9 = dbp2 + dbx6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dby4, dby7, dby8, dby9.
    dby0 = dbp5 + dbx3
    dby1 = max(dbx9, dby0)
    dby2 = dbi5 + dbn3
    dby3 = dby1 + dby2
    dby4 = max(dbx8, dby3)
    dby5 = b4 + dby4
    dby6 = dbx7 + dby2
    dby7 = max(dby5, dby6)
    dby8 = dbf8 + dby7
    dby9 = bzx3 + dbf6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dbz1, dbz4, dbz8, dbz9.
    dbz0 = dby4 + dby9
    dbz1 = max(dby8, dbz0)
    dbz2 = dbd1 + dbz1
    dbz3 = dby7 + dby9
    dbz4 = max(dbz2, dbz3)
    dbz5 = max(e7, gd6)
    dbz6 = max(bm2, cnq8)
    dbz7 = og7 + dbz6
    dbz8 = max(j1, dbz7)
    dbz9 = dbz5 + dbz8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dca0, dca1, dca4, dca7, dca8, dca9.
    dca0 = max(czn7, dbz9)
    dca1 = dai9 + dca0
    dca2 = a6 + ayc1
    dca3 = da3 + dbi8
    dca4 = max(dca2, dca3)
    dca5 = j7 + dca4
    dca6 = abt6 + dbi8
    dca7 = max(dca5, dca6)
    dca8 = i5 + dca7
    dca9 = max(bj9, bl0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcb1, dcb3, dcb4, dcb6, dcb8, dcb9.
    dcb0 = i5 + dca4
    dcb1 = max(dca7, dcb0)
    dcb2 = dca9 + dcb1
    dcb3 = max(dca8, dcb2)
    dcb4 = cge1 + dcb3
    dcb5 = xk2 + cyo6
    dcb6 = max(aw4, dcb5)
    dcb7 = ayv7 + bmf2
    dcb8 = max(fc7, dcb7)
    dcb9 = ad3 + dcb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcc3, dcc5, dcc7, dcc8, dcc9.
    dcc0 = ad3 + bmf2
    dcc1 = max(gm1, pu6)
    dcc2 = dcb8 + dcc1
    dcc3 = max(dcc0, dcc2)
    dcc4 = eq4 + dcc3
    dcc5 = max(dcb9, dcc4)
    dcc6 = dbg8 + dcc5
    dcc7 = col0 + dcc6
    dcc8 = dcb6 + dcc7
    dcc9 = dcb4 + dcc8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcd0, dcd8, dcd9.
    dcd0 = dca1 + dcc9
    dcd1 = cyo6 + dcc7
    dcd2 = dbg4 + dcc5
    dcd3 = dbg8 + dcc3
    dcd4 = max(dcd2, dcd3)
    dcd5 = dcb6 + dcd4
    dcd6 = col0 + dcd5
    dcd7 = max(dcd1, dcd6)
    dcd8 = dcb4 + dcd7
    dcd9 = cge1 + dcb1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dce8, dce9.
    dce0 = max(dcb3, dcd9)
    dce1 = dcc8 + dce0
    dce2 = max(dcd8, dce1)
    dce3 = dca1 + dce2
    dce4 = dai2 + dca0
    dce5 = dai9 + dbz8
    dce6 = max(dce4, dce5)
    dce7 = dcc9 + dce6
    dce8 = max(dce3, dce7)
    dce9 = ac5 + dce8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcf0, dcf3, dcf5, dcf8, dcf9.
    dcf0 = max(dcd0, dce9)
    dcf1 = dak1 + dcf0
    dcf2 = dak3 + dce8
    dcf3 = max(dcf1, dcf2)
    dcf4 = aya0 + ayb3
    dcf5 = max(aya8, dcf4)
    dcf6 = fj2 + dcf5
    dcf7 = aya8 + ayb3
    dcf8 = max(dcf6, dcf7)
    dcf9 = coa3 + dcf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcg0, dcg2, dcg3, dcg4, dcg5, dcg6, dcg7, dcg8, dcg9.
    dcg0 = max(kx6, ln1)
    dcg1 = lm0 + dcg0
    dcg2 = max(j1, dcg1)
    dcg3 = max(bv2, aab1)
    dcg4 = dcg2 + dcg3
    dcg5 = ga3 + azp4
    dcg6 = czo3 + dcg5
    dcg7 = an7 + dcg6
    dcg8 = dcg4 + dcg7
    dcg9 = dcf9 + dcg8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dch0, dch4, dch7, dch9.
    dch0 = dcf3 + dcg9
    dch1 = coa3 + dcf5
    dch2 = coa0 + dcf8
    dch3 = max(dch1, dch2)
    dch4 = dcg8 + dch3
    dch5 = dcg0 + dcg3
    dch6 = max(dcg2, dch5)
    dch7 = dcg7 + dch6
    dch8 = max(ga3, azp4)
    dch9 = czo3 + dch8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dci7, dci9.
    dci0 = max(dcg5, dch9)
    dci1 = an7 + dci0
    dci2 = max(dcg6, dci1)
    dci3 = dcg4 + dci2
    dci4 = max(dch7, dci3)
    dci5 = dcf9 + dci4
    dci6 = max(dch4, dci5)
    dci7 = dak3 + dcf0
    dci8 = dci6 + dci7
    dci9 = max(dch0, dci8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcj1, dcj3, dcj5, dcj6, dcj7, dcj8, dcj9.
    dcj0 = max(bh7, cd5)
    dcj1 = max(bk5, dcj0)
    dcj2 = au2 + ig7
    dcj3 = max(ig3, dcj2)
    dcj4 = ano6 + axx7
    dcj5 = max(nk7, dcj4)
    dcj6 = nk7 + dcj5
    dcj7 = max(r2, bd8)
    dcj8 = nk7 + ano6
    dcj9 = max(c6, o0)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dck6, dck7, dck8, dck9.
    dck0 = dcj5 + dcj9
    dck1 = max(dcj8, dck0)
    dck2 = dcj7 + dck1
    dck3 = max(dcj6, dck2)
    dck4 = bk5 + dck3
    dck5 = dcj6 + dcj7
    dck6 = max(dck4, dck5)
    dck7 = dcj3 + dck6
    dck8 = fc7 + dck7
    dck9 = dcj3 + dck3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcl6, dcl8, dcl9.
    dcl0 = ig7 + dck6
    dcl1 = max(dck9, dcl0)
    dcl2 = fc7 + dcl1
    dcl3 = max(bo5, hl5)
    dcl4 = max(bmf2, dcl3)
    dcl5 = dck7 + dcl4
    dcl6 = max(dcl2, dcl5)
    dcl7 = anw8 + dcl6
    dcl8 = max(dck8, dcl7)
    dcl9 = bk9 + fc2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcm6, dcm9.
    dcm0 = max(cb6, dcl9)
    dcm1 = dcl8 + dcm0
    dcm2 = cb6 + fc2
    dcm3 = eu6 + dcm0
    dcm4 = max(dcm2, dcm3)
    dcm5 = dcl6 + dcm4
    dcm6 = max(dcm1, dcm5)
    dcm7 = a3 + dcm6
    dcm8 = dcl8 + dcm4
    dcm9 = max(dcm7, dcm8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcn4, dcn9.
    dcn0 = max(i9, cd1)
    dcn1 = aoe8 + dcn0
    dcn2 = max(azi8, dcn1)
    dcn3 = dcm9 + dcn2
    dcn4 = dcj1 + dcn3
    dcn5 = aoe8 + dcm9
    dcn6 = dcm6 + dcn2
    dcn7 = max(dcn5, dcn6)
    dcn8 = dcj1 + dcn7
    dcn9 = max(dcn3, dcn8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dco3, dco6, dco7, dco8, dco9.
    dco0 = max(ab0, mp2)
    dco1 = max(m6, dco0)
    dco2 = dcn9 + dco1
    dco3 = max(dcn4, dco2)
    dco4 = dg4 + dco3
    dco5 = dcn4 + dco1
    dco6 = max(dco4, dco5)
    dco7 = dci9 + dco6
    dco8 = b4 + dci9
    dco9 = dcg9 + dci7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcp6, dcp7, dcp8, dcp9.
    dcp0 = max(dco8, dco9)
    dcp1 = dco3 + dcp0
    dcp2 = max(dco7, dcp1)
    dcp3 = ad5 + dcp2
    dcp4 = dco6 + dcp0
    dcp5 = max(dcp3, dcp4)
    dcp6 = dbz4 + dcp5
    dcp7 = dbd0 + dcp6
    dcp8 = dbz1 + dcp5
    dcp9 = dbz4 + dcp2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcq5, dcq8, dcq9.
    dcq0 = max(dcp8, dcp9)
    dcq1 = jf7 + dbd0
    dcq2 = dbc6 + dbc8
    dcq3 = max(dcq1, dcq2)
    dcq4 = dcq0 + dcq3
    dcq5 = max(dcp7, dcq4)
    dcq6 = bl9 + dcq5
    dcq7 = dcp6 + dcq3
    dcq8 = max(dcq6, dcq7)
    dcq9 = c8 + qo7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcr3, dcr6, dcr7, dcr9.
    dcr0 = max(o4, dcq9)
    dcr1 = blj0 + dcr0
    dcr2 = qo7 + blj2
    dcr3 = max(dcr1, dcr2)
    dcr4 = bv2 + dcr3
    dcr5 = blj2 + dcr0
    dcr6 = max(dcr4, dcr5)
    dcr7 = nr1 + dcr6
    dcr8 = iv8 + nr1
    dcr9 = max(nr4, dcr8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dct1, dct2, dct3, dct6, dct8, dct9.
    dct0 = dcr3 + dcr9
    dct1 = max(dcr7, dct0)
    dct2 = max(eh4, ri5)
    dct3 = max(if6, abq0)
    dct4 = c8 + ajo5
    dct5 = max(j1, dct4)
    dct6 = cql0 + dct5
    dct7 = ajo5 + cql0
    dct8 = max(dct5, dct7)
    dct9 = vi2 + dct8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcu0, dcu1, dcu2, dcu3, dcu4, dcu5, dcu7, dcu8, dcu9.
    dcu0 = max(dct6, dct9)
    dcu1 = cva2 + dcu0
    dcu2 = dct3 + dcu1
    dcu3 = dct2 + dcu2
    dcu4 = max(rj1, bfb6)
    dcu5 = ctk5 + dcu4
    dcu6 = abg7 + dcu5
    dcu7 = cqm4 + dcu6
    dcu8 = dcu3 + dcu7
    dcu9 = dct1 + dcu8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcv5, dcv9.
    dcv0 = cqk0 + dcu5
    dcv1 = max(ctk5, dcu4)
    dcv2 = cqm4 + dcv1
    dcv3 = max(dcv0, dcv2)
    dcv4 = dcu3 + dcv3
    dcv5 = abg7 + dcv4
    dcv6 = cuz4 + dcu0
    dcv7 = cva2 + dct8
    dcv8 = max(dcv6, dcv7)
    dcv9 = dct3 + dcv8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcw7, dcw9.
    dcw0 = max(dcu1, dcv9)
    dcw1 = dct2 + dcw0
    dcw2 = max(dcu2, dcw1)
    dcw3 = dcu7 + dcw2
    dcw4 = max(dcv5, dcw3)
    dcw5 = ek4 + dct1
    dcw6 = dcr6 + dcr9
    dcw7 = max(dcw5, dcw6)
    dcw8 = dcw4 + dcw7
    dcw9 = max(dcu9, dcw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcx3, dcx7, dcx8, dcx9.
    dcx0 = max(oh9, awg3)
    dcx1 = aej7 + dcx0
    dcx2 = max(j1, dcx1)
    dcx3 = max(p4, if6)
    dcx4 = dcx2 + dcx3
    dcx5 = j1 + aej7
    dcx6 = akw3 + dcx2
    dcx7 = max(dcx5, dcx6)
    dcx8 = max(dcx4, dcx7)
    dcx9 = lu1 + afe0

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcy6, dcy9.
    dcy0 = dcx8 + dcx9
    dcy1 = lt9 + afe0
    dcy2 = lu1 + afd5
    dcy3 = max(dcy1, dcy2)
    dcy4 = dcx3 + dcx7
    dcy5 = dcy3 + dcy4
    dcy6 = max(dcy0, dcy5)
    dcy7 = hb3 + dcy6
    dcy8 = dcx9 + dcy4
    dcy9 = max(dcy7, dcy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dcz3, dcz6, dcz8, dcz9.
    dcz0 = dcw9 + dcy9
    dcz1 = dcu8 + dcw7
    dcz2 = dcy6 + dcz1
    dcz3 = max(dcz0, dcz2)
    dcz4 = ad5 + dcz3
    dcz5 = dcy9 + dcz1
    dcz6 = max(dcz4, dcz5)
    dcz7 = max(of0, buy2)
    dcz8 = bcy0 + dcz7
    dcz9 = fr1 + dcz7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dda0, dda1, dda4, dda7, dda8, dda9.
    dda0 = max(ad3, dcz9)
    dda1 = max(dcz8, dda0)
    dda2 = nc1 + aja5
    dda3 = nc1 + aja1
    dda4 = max(aja5, dda3)
    dda5 = max(h8, v6)
    dda6 = dda4 + dda5
    dda7 = max(dda2, dda6)
    dda8 = max(bbn6, bwt2)
    dda9 = iv5 + dda8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddb3, ddb4, ddb6, ddb7, ddb8, ddb9.
    ddb0 = max(ad3, dda9)
    ddb1 = max(of3, awi8)
    ddb2 = cf8 + ddb1
    ddb3 = max(ad3, ddb2)
    ddb4 = ddb0 + ddb3
    ddb5 = dda7 + ddb4
    ddb6 = bzv2 + ddb5
    ddb7 = dda1 + ddb6
    ddb8 = bzu6 + ddb5
    ddb9 = ddb0 + ddb1

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddc7, ddc9.
    ddc0 = dda8 + ddb3
    ddc1 = max(ddb9, ddc0)
    ddc2 = dda7 + ddc1
    ddc3 = dda4 + ddb4
    ddc4 = max(ddc2, ddc3)
    ddc5 = bzv2 + ddc4
    ddc6 = max(ddb8, ddc5)
    ddc7 = bcy0 + dda0
    ddc8 = ddc6 + ddc7
    ddc9 = max(ddb7, ddc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddd6, ddd8, ddd9.
    ddd0 = ahl7 + ddc9
    ddd1 = ddb6 + ddc7
    ddd2 = max(ddd0, ddd1)
    ddd3 = dcz6 + ddd2
    ddd4 = dcz6 + ddc9
    ddd5 = dcz3 + ddd2
    ddd6 = max(ddd4, ddd5)
    ddd7 = y5 + ddd6
    ddd8 = max(ddd3, ddd7)
    ddd9 = max(bg5, bl9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dde6, dde7, dde9.
    dde0 = max(xp4, cqg6)
    dde1 = qr6 + dde0
    dde2 = max(j1, dde1)
    dde3 = max(fk6, xc7)
    dde4 = dde0 + dde3
    dde5 = max(dde2, dde4)
    dde6 = j1 + dde5
    dde7 = dde2 + dde3
    dde8 = max(mi4, cre6)
    dde9 = dde7 + dde8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddf0, ddf1, ddf4, ddf5, ddf8, ddf9.
    ddf0 = max(dde6, dde9)
    ddf1 = max(z0, gm9)
    ddf2 = max(ot0, wt7)
    ddf3 = bev9 + ddf2
    ddf4 = max(j1, ddf3)
    ddf5 = abo5 + ddf4
    ddf6 = wh6 + ddf4
    ddf7 = dw5 + chu2
    ddf8 = max(ddf6, ddf7)
    ddf9 = bxi3 + ddf8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddg3, ddg7, ddg8, ddg9.
    ddg0 = max(ddf5, ddf9)
    ddg1 = lx8 + ddg0
    ddg2 = abo5 + ddf8
    ddg3 = max(ddg1, ddg2)
    ddg4 = ddf1 + ddg3
    ddg5 = lx8 + ddg2
    ddg6 = max(ddg4, ddg5)
    ddg7 = cvr8 + ddg6
    ddg8 = ddf0 + ddg7
    ddg9 = cvr4 + ddg6

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddh2, ddh4, ddh6, ddh8, ddh9.
    ddh0 = cvr8 + ddg3
    ddh1 = max(ddg9, ddh0)
    ddh2 = j1 + dde7
    ddh3 = ddh1 + ddh2
    ddh4 = max(ddg8, ddh3)
    ddh5 = max(oe3, cbv2)
    ddh6 = max(r9, ddh5)
    ddh7 = ml5 + bjx6
    ddh8 = max(j1, ddh7)
    ddh9 = ddh6 + ddh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddi0, ddi1, ddi2, ddi4, ddi7, ddi8, ddi9.
    ddi0 = max(fk6, bve9)
    ddi1 = ddh9 + ddi0
    ddi2 = max(mi5, qu2)
    ddi3 = gv8 + ddi2
    ddi4 = max(j1, ddi3)
    ddi5 = gg1 + bbm9
    ddi6 = max(j1, ddi5)
    ddi7 = qt5 + ddi6
    ddi8 = qt3 + ddi6
    ddi9 = qt5 + bbm9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddj0, ddj2, ddj7, ddj8, ddj9.
    ddj0 = max(ddi8, ddi9)
    ddj1 = lx8 + ddj0
    ddj2 = max(ddi7, ddj1)
    ddj3 = byq4 + bzp6
    ddj4 = max(byq7, ddj3)
    ddj5 = iv8 + ddj4
    ddj6 = max(byq5, ddj5)
    ddj7 = blm2 + ddj6
    ddj8 = bll9 + ddj6
    ddj9 = blm2 + ddj4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddk0, ddk2, ddk4, ddk5, ddk6, ddk7, ddk8, ddk9.
    ddk0 = max(ddj8, ddj9)
    ddk1 = ml5 + ddk0
    ddk2 = max(ddj7, ddk1)
    ddk3 = blt3 + ctk7
    ddk4 = max(ago4, ddk3)
    ddk5 = ddk2 + ddk4
    ddk6 = ddj2 + ddk5
    ddk7 = ddi4 + ddk6
    ddk8 = ddi1 + ddk7
    ddk9 = ddh4 + ddk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddl3, ddl9.
    ddl0 = ddi2 + ddk6
    ddl1 = blt3 + ddk2
    ddl2 = ddk0 + ddk4
    ddl3 = max(ddl1, ddl2)
    ddl4 = ddj2 + ddl3
    ddl5 = ddj0 + ddk5
    ddl6 = max(ddl4, ddl5)
    ddl7 = ddi4 + ddl6
    ddl8 = max(ddl0, ddl7)
    ddl9 = ddi1 + ddl8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddm6, ddm8, ddm9.
    ddm0 = bjx6 + ddh6
    ddm1 = max(ddh8, ddm0)
    ddm2 = ddi0 + ddm1
    ddm3 = max(ddh9, ddm2)
    ddm4 = ddk7 + ddm3
    ddm5 = max(ddl9, ddm4)
    ddm6 = ddg7 + ddh2
    ddm7 = ddm5 + ddm6
    ddm8 = max(ddk9, ddm7)
    ddm9 = cqg9 + ddf4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddn3, ddn5, ddn7, ddn8, ddn9.
    ddn0 = bej0 + cqg8
    ddn1 = max(cqh1, ddn0)
    ddn2 = ddf8 + ddn1
    ddn3 = max(ddm9, ddn2)
    ddn4 = fk6 + cqu6
    ddn5 = max(fk6, cqu6)
    ddn6 = qr6 + ddn5
    ddn7 = max(ddn4, ddn6)
    ddn8 = max(hk0, bvf2)
    ddn9 = du7 + ddn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddo1, ddo5, ddo7, ddo9.
    ddo0 = max(j1, ddn9)
    ddo1 = bgg9 + ddo0
    ddo2 = abt8 + ddo1
    ddo3 = bgg9 + ddn8
    ddo4 = bgh8 + ddo0
    ddo5 = max(ddo3, ddo4)
    ddo6 = abt8 + ddo5
    ddo7 = max(ddo1, ddo6)
    ddo8 = ml5 + ddo7
    ddo9 = max(ddo2, ddo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddp0, ddp1, ddp3, ddp4, ddp9.
    ddp0 = ddn7 + ddo9
    ddp1 = max(w1, fk6)
    ddp2 = cma5 + ddp1
    ddp3 = buw0 + ddp2
    ddp4 = byl4 + ddp3
    ddp5 = cma8 + ddp1
    ddp6 = max(cma5, ddp5)
    ddp7 = buw0 + ddp6
    ddp8 = max(ddp2, ddp7)
    ddp9 = j1 + ddp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddq0, ddq3, ddq5, ddq7, ddq8, ddq9.
    ddq0 = max(ddp4, ddp9)
    ddq1 = afu5 + ddq0
    ddq2 = j1 + ddp3
    ddq3 = max(ddq1, ddq2)
    ddq4 = clv0 + ddp3
    ddq5 = max(ddp9, ddq4)
    ddq6 = oe3 + ddq5
    ddq7 = max(ddq2, ddq6)
    ddq8 = ddq3 + ddq7
    ddq9 = ddp0 + ddq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddr8, ddr9.
    ddr0 = ddn7 + ddo7
    ddr1 = ddn5 + ddo9
    ddr2 = max(ddr0, ddr1)
    ddr3 = ddq8 + ddr2
    ddr4 = ddq0 + ddq7
    ddr5 = ddq3 + ddq5
    ddr6 = max(ddr4, ddr5)
    ddr7 = ddp0 + ddr6
    ddr8 = max(ddr3, ddr7)
    ddr9 = ew7 + ddr8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddt0, ddt2, ddt3, ddt4, ddt5, ddt7, ddt8, ddt9.
    ddt0 = max(ddq9, ddr9)
    ddt1 = fc1 + cqg7
    ddt2 = max(j1, ddt1)
    ddt3 = max(fk6, boy4)
    ddt4 = j1 + ddt3
    ddt5 = ddt2 + ddt4
    ddt6 = ua3 + ddt3
    ddt7 = ddt2 + ddt6
    ddt8 = cqg7 + ddt4
    ddt9 = mi6 + ddt3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddu2, ddu3, ddu5, ddu6, ddu7, ddu8, ddu9.
    ddu0 = max(j1, ddt9)
    ddu1 = ddt2 + ddu0
    ddu2 = max(ddt8, ddu1)
    ddu3 = max(ddt7, ddu2)
    ddu4 = dq4 + ddu3
    ddu5 = max(ddt5, ddu4)
    ddu6 = j1 + ctu7
    ddu7 = ddp1 + ddu6
    ddu8 = cj8 + ctu4
    ddu9 = bvi8 + ctu7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddv5, ddv6, ddv7, ddv8, ddv9.
    ddv0 = max(ddu8, ddu9)
    ddv1 = ddp1 + ddv0
    ddv2 = max(ddu6, ddv1)
    ddv3 = gg1 + ddv2
    ddv4 = max(ddu7, ddv3)
    ddv5 = ddu5 + ddv4
    ddv6 = ddt0 + ddv5
    ddv7 = ddn3 + ddv6
    ddv8 = ddu5 + ddv2
    ddv9 = ddu3 + ddv4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddw7, ddw9.
    ddw0 = max(ddv8, ddv9)
    ddw1 = ddt0 + ddw0
    ddw2 = ddr8 + ddv5
    ddw3 = max(ddw1, ddw2)
    ddw4 = cqg9 + ddf8
    ddw5 = max(q4, gm9)
    ddw6 = ddn3 + ddw5
    ddw7 = max(ddw4, ddw6)
    ddw8 = ddw3 + ddw7
    ddw9 = max(ddv7, ddw8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddx3, ddx4, ddx8, ddx9.
    ddx0 = max(qu1, clv1)
    ddx1 = qr6 + ddx0
    ddx2 = max(j1, ddx1)
    ddx3 = acc8 + ddx2
    ddx4 = ddw9 + ddx3
    ddx5 = acc8 + ddx0
    ddx6 = acc6 + ddx2
    ddx7 = max(ddx5, ddx6)
    ddx8 = ddv6 + ddw7
    ddx9 = ddx7 + ddx8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddy3, ddy7, ddy9.
    ddy0 = max(ddx4, ddx9)
    ddy1 = ac2 + ddy0
    ddy2 = ddx3 + ddx8
    ddy3 = max(ddy1, ddy2)
    ddy4 = ddm8 + ddy3
    ddy5 = e8 + ddm8
    ddy6 = ddk8 + ddm6
    ddy7 = max(ddy5, ddy6)
    ddy8 = ddy0 + ddy7
    ddy9 = max(ddy4, ddy8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ddz2, ddz3, ddz4, ddz7, ddz8, ddz9.
    ddz0 = ddd9 + ddy9
    ddz1 = ddy3 + ddy7
    ddz2 = max(ddz0, ddz1)
    ddz3 = max(c8, v6)
    ddz4 = max(w1, eq1)
    ddz5 = pe6 + ddz4
    ddz6 = max(pe8, ddz5)
    ddz7 = rb3 + dbt2
    ddz8 = ddz6 + ddz7
    ddz9 = rb0 + dbt2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dea4, dea7, dea8, dea9.
    dea0 = rb3 + dbt7
    dea1 = max(ddz9, dea0)
    dea2 = pe8 + ddz4
    dea3 = dea1 + dea2
    dea4 = max(ddz8, dea3)
    dea5 = ddz3 + dea4
    dea6 = ddz7 + dea2
    dea7 = max(dea5, dea6)
    dea8 = wr1 + ddt5
    dea9 = wq9 + ddu2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: deb0, deb1, deb3, deb5, deb6, deb7, deb8, deb9.
    deb0 = max(dea8, dea9)
    deb1 = bwq9 + deb0
    deb2 = s5 + ado3
    deb3 = max(fl4, deb2)
    deb4 = bw2 + hv6
    deb5 = max(hv8, deb4)
    deb6 = max(ra8, bav2)
    deb7 = deb5 + deb6
    deb8 = deb3 + deb7
    deb9 = ddi0 + deb8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dec0, dec5, dec9.
    dec0 = deb1 + deb9
    dec1 = bwq7 + deb0
    dec2 = wr1 + ddu2
    dec3 = bwq9 + dec2
    dec4 = max(dec1, dec3)
    dec5 = deb9 + dec4
    dec6 = hv6 + deb6
    dec7 = max(deb5, dec6)
    dec8 = deb3 + dec7
    dec9 = max(deb7, dec8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ded6, ded9.
    ded0 = ddi0 + dec9
    ded1 = max(deb8, ded0)
    ded2 = deb1 + ded1
    ded3 = max(dec5, ded2)
    ded4 = q4 + ded3
    ded5 = max(dec0, ded4)
    ded6 = dea7 + ded5
    ded7 = dea4 + ded5
    ded8 = dea7 + ded3
    ded9 = max(ded7, ded8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dee6, dee8, dee9.
    dee0 = max(z0, wh6)
    dee1 = ded9 + dee0
    dee2 = max(ded6, dee1)
    dee3 = ddz2 + dee2
    dee4 = ded6 + dee0
    dee5 = fr1 + dee2
    dee6 = max(dee4, dee5)
    dee7 = ddy9 + dee6
    dee8 = max(dee3, dee7)
    dee9 = max(fk7, bvy2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: def2, def3, def9.
    def0 = bv2 + dee9
    def1 = ajr4 + def0
    def2 = bfb7 + def1
    def3 = max(ek4, aba4)
    def4 = ajr2 + def0
    def5 = max(bv2, dee9)
    def6 = ajr4 + def5
    def7 = max(def4, def6)
    def8 = bfb7 + def7
    def9 = max(def1, def8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: deg7, deg8, deg9.
    deg0 = def3 + def9
    deg1 = max(def2, deg0)
    deg2 = bbj5 + deg1
    deg3 = max(dr0, hb3)
    deg4 = bbj5 + deg3
    deg5 = max(bbi9, deg4)
    deg6 = def9 + deg5
    deg7 = max(deg2, deg6)
    deg8 = et5 + deg7
    deg9 = deg1 + deg5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: deh0, deh2, deh4, deh5, deh9.
    deh0 = max(deg8, deg9)
    deh1 = pj1 + xk0
    deh2 = max(j1, deh1)
    deh3 = xq7 + ckr5
    deh4 = bbk6 + deh3
    deh5 = bbk4 + deh3
    deh6 = xq7 + cko5
    deh7 = xq5 + ckr5
    deh8 = max(deh6, deh7)
    deh9 = bbk6 + deh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dei2, dei5, dei8, dei9.
    dei0 = max(deh5, deh9)
    dei1 = fz6 + dei0
    dei2 = max(deh4, dei1)
    dei3 = deh2 + dei2
    dei4 = vm1 + deh2
    dei5 = max(xk1, dei4)
    dei6 = dei0 + dei5
    dei7 = max(dei3, dei6)
    dei8 = max(wk1, bbl7)
    dei9 = dei7 + dei8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dej5, dej8, dej9.
    dej0 = dei2 + dei5
    dej1 = max(dei9, dej0)
    dej2 = l3 + dej1
    dej3 = dei8 + dej0
    dej4 = max(dej2, dej3)
    dej5 = deh0 + dej4
    dej6 = deh0 + dej1
    dej7 = deg7 + dej4
    dej8 = max(dej6, dej7)
    dej9 = ac9 + dej8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dek0, dek1, dek5, dek7, dek8, dek9.
    dek0 = max(dej5, dej9)
    dek1 = max(bux2, cyu2)
    dek2 = bvb6 + bxg7
    dek3 = ajt8 + bvb6
    dek4 = bvb7 + bxg7
    dek5 = max(dek3, dek4)
    dek6 = iv8 + dek5
    dek7 = max(dek2, dek6)
    dek8 = max(hb3, abn4)
    dek9 = max(bv2, co4)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: del0, del1, del4, del5, del8, del9.
    del0 = bvc4 + dek9
    del1 = dek8 + del0
    del2 = dek7 + del1
    del3 = cbu7 + del2
    del4 = j1 + bzl7
    del5 = del3 + del4
    del6 = bzl7 + cei5
    del7 = max(bzm1, del6)
    del8 = del3 + del7
    del9 = ayd5 + del2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dem9.
    dem0 = bvc2 + dek9
    dem1 = max(bvc4, dem0)
    dem2 = dek8 + dem1
    dem3 = max(del0, dem2)
    dem4 = dek7 + dem3
    dem5 = dek5 + del1
    dem6 = max(dem4, dem5)
    dem7 = cbu7 + dem6
    dem8 = max(del9, dem7)
    dem9 = del4 + dem8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: den5, den7, den8, den9.
    den0 = max(del8, dem9)
    den1 = z0 + den0
    den2 = max(del5, den1)
    den3 = bfb7 + den2
    den4 = bfb7 + den0
    den5 = max(den2, den4)
    den6 = iw2 + den5
    den7 = max(den3, den6)
    den8 = bvi2 + den7
    den9 = bzp3 + den8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: deo7, deo9.
    deo0 = btt0 + den7
    deo1 = bvi2 + den5
    deo2 = max(deo0, deo1)
    deo3 = bzp3 + deo2
    deo4 = max(den8, deo3)
    deo5 = gq9 + deo4
    deo6 = max(den9, deo5)
    deo7 = dek1 + deo6
    deo8 = dek1 + deo4
    deo9 = max(deo6, deo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dep1, dep2, dep4, dep6, dep7, dep9.
    dep0 = ad5 + deo9
    dep1 = max(deo7, dep0)
    dep2 = max(fc1, bhb6)
    dep3 = oi9 + ddt3
    dep4 = max(j1, dep3)
    dep5 = dq4 + dep4
    dep6 = max(ddt4, dep5)
    dep7 = max(v0, wh6)
    dep8 = byk0 + dep7
    dep9 = max(gq2, dep8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: deq3, deq5, deq7, deq9.
    deq0 = dep6 + dep9
    deq1 = gq2 + dep7
    deq2 = gm9 + dep9
    deq3 = max(deq1, deq2)
    deq4 = dep4 + deq3
    deq5 = max(deq0, deq4)
    deq6 = max(fa5, fk6)
    deq7 = j1 + deq6
    deq8 = max(bez8, cle2)
    deq9 = deq6 + deq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: der6, der9.
    der0 = max(j1, deq9)
    der1 = t9 + der0
    der2 = max(deq7, der1)
    der3 = deq5 + der2
    der4 = dep6 + deq3
    der5 = der0 + der4
    der6 = max(der3, der5)
    der7 = fc5 + der6
    der8 = der2 + der4
    der9 = max(der7, der8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: det0, det1, det3, det5, det7, det8, det9.
    det0 = ccw0 + der9
    det1 = max(oj0, xp4)
    det2 = oh6 + det1
    det3 = max(j1, det2)
    det4 = max(c8, dq4)
    det5 = max(oi9, dan7)
    det6 = det4 + det5
    det7 = max(j1, det6)
    det8 = dan2 + det7
    det9 = det3 + det8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: deu7, deu8, deu9.
    deu0 = det1 + det8
    deu1 = dan2 + det5
    deu2 = dan0 + det7
    deu3 = max(deu1, deu2)
    deu4 = det3 + deu3
    deu5 = max(deu0, deu4)
    deu6 = y5 + deu5
    deu7 = max(det9, deu6)
    deu8 = cze1 + deu7
    deu9 = cze3 + deu5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dev0, dev3, dev4, dev5, dev6, dev7, dev8, dev9.
    dev0 = max(deu8, deu9)
    dev1 = hz1 + dev0
    dev2 = cze3 + deu7
    dev3 = max(dev1, dev2)
    dev4 = cvj2 + dev3
    dev5 = max(acb7, bim7)
    dev6 = dev4 + dev5
    dev7 = jd8 + dev6
    dev8 = hw2 + dev7
    dev9 = det0 + dev8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dew0, dew4, dew5, dew9.
    dew0 = dep2 + dev9
    dew1 = ccw9 + der9
    dew2 = ccw0 + der6
    dew3 = max(dew1, dew2)
    dew4 = dev8 + dew3
    dew5 = hv6 + dev7
    dew6 = cvj2 + dev0
    dew7 = max(dev3, dew6)
    dew8 = dev5 + dew7
    dew9 = max(dev4, dew8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dex7, dex9.
    dex0 = jd8 + dew9
    dex1 = max(dev6, dex0)
    dex2 = hw2 + dex1
    dex3 = max(dew5, dex2)
    dex4 = det0 + dex3
    dex5 = max(dew4, dex4)
    dex6 = dep2 + dex5
    dex7 = max(dev9, dex6)
    dex8 = cf8 + dex7
    dex9 = max(dew0, dex8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dey0, dey1, dey2, dey3, dey4, dey9.
    dey0 = dep1 + dex9
    dey1 = dek0 + dey0
    dey2 = max(iv3, adw5)
    dey3 = mb1 + cyy7
    dey4 = dey2 + dey3
    dey5 = max(jh3, og6)
    dey6 = max(jl8, dey5)
    dey7 = max(bxr4, dey6)
    dey8 = cpc5 + dey7
    dey9 = max(cpv1, dey8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dez0, dez6, dez8, dez9.
    dez0 = chx5 + ddk5
    dez1 = dey9 + dez0
    dez2 = chx0 + ddk5
    dez3 = chx5 + ddl3
    dez4 = max(dez2, dez3)
    dez5 = byp4 + dey9
    dez6 = max(cpu8, dez5)
    dez7 = dez4 + dez6
    dez8 = max(dez1, dez7)
    dez9 = gq9 + dez8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfa1, dfa6, dfa9.
    dfa0 = dez0 + dez6
    dfa1 = max(dez9, dfa0)
    dfa2 = nc1 + bli5
    dfa3 = max(nc1, bli5)
    dfa4 = aa7 + dfa3
    dfa5 = max(dfa2, dfa4)
    dfa6 = ctj0 + dfa5
    dfa7 = cti8 + dfa5
    dfa8 = ctj0 + dfa3
    dfa9 = max(dfa7, dfa8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfb3, dfb4, dfb8, dfb9.
    dfb0 = ak1 + dfa9
    dfb1 = max(dfa6, dfb0)
    dfb2 = bzv3 + dfb1
    dfb3 = dfa1 + dfb2
    dfb4 = dey4 + dfb3
    dfb5 = bzu6 + dfb1
    dfb6 = bzv3 + dfa9
    dfb7 = max(dfb5, dfb6)
    dfb8 = dfa1 + dfb7
    dfb9 = dez8 + dfb2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfc7, dfc9.
    dfc0 = max(dfb8, dfb9)
    dfc1 = dey4 + dfc0
    dfc2 = mb1 + cyy2
    dfc3 = max(cyy7, dfc2)
    dfc4 = dey2 + dfc3
    dfc5 = max(dey3, dfc4)
    dfc6 = dfb3 + dfc5
    dfc7 = max(dfc1, dfc6)
    dfc8 = h8 + dfc7
    dfc9 = max(dfb4, dfc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfd5, dfd7, dfd8, dfd9.
    dfd0 = zr8 + bjy0
    dfd1 = byu3 + dfd0
    dfd2 = zr8 + bjx8
    dfd3 = max(bjy0, dfd2)
    dfd4 = byu3 + dfd3
    dfd5 = max(dfd0, dfd4)
    dfd6 = y5 + dfd5
    dfd7 = max(dfd1, dfd6)
    dfd8 = oi5 + dfd7
    dfd9 = bwp3 + dfd8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfe6, dfe8, dfe9.
    dfe0 = bwp0 + dfd8
    dfe1 = oi5 + dfd5
    dfe2 = on4 + dfd7
    dfe3 = max(dfe1, dfe2)
    dfe4 = bwp3 + dfe3
    dfe5 = max(dfe0, dfe4)
    dfe6 = max(fc5, alz8)
    dfe7 = dfe5 + dfe6
    dfe8 = max(dfd9, dfe7)
    dfe9 = og3 + ddo5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dff6, dff9.
    dff0 = max(ddo1, dfe9)
    dff1 = cpf9 + dff0
    dff2 = dq7 + dff0
    dff3 = og3 + ddo1
    dff4 = max(dff2, dff3)
    dff5 = cpf7 + dff4
    dff6 = max(dff1, dff5)
    dff7 = fc5 + dff6
    dff8 = cpf9 + dff4
    dff9 = max(dff7, dff8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfg4, dfg6, dfg7, dfg9.
    dfg0 = bge7 + bye4
    dfg1 = beb6 + bye2
    dfg2 = max(byp7, dfg1)
    dfg3 = bge7 + dfg2
    dfg4 = max(bye4, dfg3)
    dfg5 = abq0 + dfg4
    dfg6 = max(dfg0, dfg5)
    dfg7 = dff9 + dfg6
    dfg8 = pk3 + byq4
    dfg9 = max(byq7, dfg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfh1, dfh3, dfh5, dfh7, dfh8, dfh9.
    dfh0 = bye2 + dfg9
    dfh1 = max(byq5, dfh0)
    dfh2 = gg1 + dfh1
    dfh3 = max(bzo5, dfh2)
    dfh4 = ad5 + bvm2
    dfh5 = max(bo2, dfh4)
    dfh6 = bxm9 + byu3
    dfh7 = max(j1, dfh6)
    dfh8 = dfh5 + dfh7
    dfh9 = dfh3 + dfh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfi0, dfi8, dfi9.
    dfi0 = alw7 + dfh9
    dfi1 = bxm9 + dfh5
    dfi2 = bvm2 + dfh7
    dfi3 = max(dfi1, dfi2)
    dfi4 = dfh3 + dfi3
    dfi5 = dfh1 + dfh8
    dfi6 = max(dfi4, dfi5)
    dfi7 = fc9 + alw7
    dfi8 = max(alw0, dfi7)
    dfi9 = dfi6 + dfi8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfj3, dfj6, dfj7, dfj8, dfj9.
    dfj0 = max(dfi0, dfi9)
    dfj1 = arx0 + dfj0
    dfj2 = dfh9 + dfi8
    dfj3 = max(dfj1, dfj2)
    dfj4 = iw2 + dfj3
    dfj5 = arx0 + dfj2
    dfj6 = max(dfj4, dfj5)
    dfj7 = bvo1 + byw3
    dfj8 = dfj6 + dfj7
    dfj9 = dfg7 + dfj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfk0, dfk4, dfk8, dfk9.
    dfk0 = dfe8 + dfj9
    dfk1 = dff6 + dfg6
    dfk2 = dff9 + dfg4
    dfk3 = max(dfk1, dfk2)
    dfk4 = dfj8 + dfk3
    dfk5 = bvo1 + bxn1
    dfk6 = bvo6 + byw3
    dfk7 = max(dfk5, dfk6)
    dfk8 = dfj6 + dfk7
    dfk9 = dfj3 + dfj7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfl7, dfl8, dfl9.
    dfl0 = max(dfk8, dfk9)
    dfl1 = dfg7 + dfl0
    dfl2 = max(dfk4, dfl1)
    dfl3 = dfd9 + dfe6
    dfl4 = v6 + dfe8
    dfl5 = max(dfl3, dfl4)
    dfl6 = dfl2 + dfl5
    dfl7 = max(dfk0, dfl6)
    dfl8 = pr9 + dfl7
    dfl9 = dfj9 + dfl5

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfm1, dfm2, dfm6, dfm7, dfm8, dfm9.
    dfm0 = max(dfl8, dfl9)
    dfm1 = dfc9 + dfm0
    dfm2 = dey1 + dfm1
    dfm3 = dfc9 + dfl7
    dfm4 = dfc7 + dfm0
    dfm5 = max(dfm3, dfm4)
    dfm6 = dey1 + dfm5
    dfm7 = dej8 + dey0
    dfm8 = dep1 + dex7
    dfm9 = deo9 + dex9

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfn6, dfn7, dfn8, dfn9.
    dfn0 = max(dfm8, dfm9)
    dfn1 = dek0 + dfn0
    dfn2 = max(dfm7, dfn1)
    dfn3 = dfm1 + dfn2
    dfn4 = max(dfm6, dfn3)
    dfn5 = bl9 + dfn4
    dfn6 = max(dfm2, dfn5)
    dfn7 = dee8 + dfn6
    dfn8 = ddz2 + dee6
    dfn9 = dfn4 + dfn8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfo6, dfo9.
    dfo0 = max(dfn7, dfn9)
    dfo1 = ddd8 + dfo0
    dfo2 = jf7 + dfo0
    dfo3 = dfn6 + dfn8
    dfo4 = max(dfo2, dfo3)
    dfo5 = ddd6 + dfo4
    dfo6 = max(dfo1, dfo5)
    dfo7 = cd6 + dfo6
    dfo8 = ddd8 + dfo4
    dfo9 = max(dfo7, dfo8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfp0, dfp1, dfp3, dfp4, dfp8, dfp9.
    dfp0 = dcq8 + dfo9
    dfp1 = cyn5 + dfp0
    dfp2 = max(a0, aa6)
    dfp3 = max(h6, dfp2)
    dfp4 = apy2 + cyn4
    dfp5 = bur1 + cym9
    dfp6 = buq9 + cyn2
    dfp7 = max(dfp5, dfp6)
    dfp8 = brm1 + dfp7
    dfp9 = azv6 + blr7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfq2, dfq9.
    dfq0 = azv4 + blr9
    dfq1 = max(dfp9, dfq0)
    dfq2 = brl9 + dfq1
    dfq3 = bqt4 + brl7
    dfq4 = bqt6 + brl4
    dfq5 = max(dfq3, dfq4)
    dfq6 = boy3 + dfq5
    dfq7 = boy1 + brl8
    dfq8 = max(dfq6, dfq7)
    dfq9 = blt0 + dfq8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: dfr8, dfr9.
    dfr0 = max(dfq2, dfq9)
    dfr1 = awn8 + dfr0
    dfr2 = awn6 + brm0
    dfr3 = max(dfr1, dfr2)
    dfr4 = cyn3 + dfr3
    dfr5 = max(dfp8, dfr4)
    dfr6 = apy4 + dfr5
    dfr7 = max(dfp4, dfr6)
    dfr8 = dfp0 + dfr7
    dfr9 = dcq5 + dfo9

    # Add terms and take maxima for the two convex outputs.
    # The first convex output is dft6 and the second is dft9.
    # Used in later blocks: dft6, dft9.
    dft0 = dcq8 + dfo6
    dft1 = max(dfr9, dft0)
    dft2 = cyn5 + dft1
    dft3 = max(dfr8, dft2)
    dft4 = dfp3 + dft3
    dft5 = max(dfp1, dft4)
    dft6 = f6 + dft5
    dft7 = f3 + dft5
    dft8 = f6 + dft3
    dft9 = max(dft7, dft8)

    # output: L = A - B, the only subtraction
    L = dft6 - dft9
    return L
