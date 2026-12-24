# L9-DC-001: computes L_9
# Model: DC. Gates: 675 (+: 444, -: 1, max: 230, min: 0). Depth: 42
# Credit: Matthew Badger, 2026-12-24. Verified with z3.

def L9(s0, s1, s2, s3, s4, s5, s6, s7, s8):
    # Sums of side lengths: s1+s2, s1+s2+s5, s4+s5, s5+s7, s6+s7, s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: a0, a1, a2, a4, a5, a6, a7, a8, a9.
    a0 = s1 + s2
    a1 = s5 + a0
    a2 = s4 + s5
    a3 = s5 + s7
    a4 = s6 + s7
    a5 = max(s3, a4)
    a6 = max(a3, a5)
    a7 = max(a2, a6)
    a8 = s3 + a7
    a9 = s5 + s8

    # Sums of side lengths: s3+s5+s8, s3+s7, s1+s2+s3+s7, s3+s5+s6+s7+s8, s0+s2, s0+s2+s6, s2+s7.
    # Take maxima of the preceding terms.
    # Used in later blocks: b0, b1, b2, b3, b4, b5, b6, b7, b8, b9.
    b0 = s3 + a9
    b1 = max(a0, b0)
    b2 = max(a8, b1)
    b3 = s3 + s7
    b4 = a0 + b3
    b5 = a4 + b0
    b6 = max(b4, b5)
    b7 = s0 + s2
    b8 = s6 + b7
    b9 = s2 + s7

    # Sums of side lengths: s4+s6, s2+s4+s6+s7, s5+s6+s7, s0+s1, s6+s8, s3+s4, s3+s4+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: c0, c1, c3, c4, c5, c6, c7, c8, c9.
    c0 = s4 + s6
    c1 = b9 + c0
    c2 = max(b8, c1)
    c3 = s5 + a4
    c4 = s0 + s1
    c5 = max(c3, c4)
    c6 = c2 + c5
    c7 = s6 + s8
    c8 = s3 + s4
    c9 = c7 + c8

    # Sums of side lengths: s2+s3, s0+s7, s3+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: d0, d1, d2, d3, d4, d5, d6, d7, d9.
    d0 = max(a1, c9)
    d1 = s2 + s3
    d2 = s0 + s7
    d3 = max(d1, d2)
    d4 = max(a1, d3)
    d5 = d0 + d4
    d6 = c6 + d5
    d7 = s4 + b0
    d8 = d6 + d7
    d9 = b6 + d8

    # Sums of side lengths: s0+s4, s1+s2+s6+s7, s1+s2+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: e0, e1, e3, e5, e6, e7, e9.
    e0 = s0 + s4
    e1 = max(a0, e0)
    e2 = max(a1, e1)
    e3 = a0 + a4
    e4 = d0 + e3
    e5 = e2 + e4
    e6 = a0 + c7
    e7 = max(d0, e6)
    e8 = e1 + e7
    e9 = d4 + e8

    # Sums of side lengths: s0+s5, s0+s3+s5, s1+s3, s1+s2+s3, s4+s5+s6+s8, s1+s2+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: f1, f2, f4, f5, f6, f7, f8, f9.
    f0 = max(e5, e9)
    f1 = s0 + s5
    f2 = s3 + f1
    f3 = f0 + f2
    f4 = max(d6, f3)
    f5 = s1 + s3
    f6 = s2 + f5
    f7 = a2 + c7
    f8 = max(f6, f7)
    f9 = s1 + b9

    # Sums of side lengths: s1+s2+s4+s7, s0+s6, s0+s6+s7, s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: g0, g2, g3, g5, g6, g7, g8, g9.
    g0 = s4 + f9
    g1 = max(b5, g0)
    g2 = f8 + g1
    g3 = f4 + g2
    g4 = max(d9, g3)
    g5 = b2 + g4
    g6 = s0 + s6
    g7 = s7 + g6
    g8 = s7 + s8
    g9 = max(s1, g8)

    # Sums of side lengths: s0+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: h0, h1, h3, h4, h5, h6, h9.
    h0 = max(d3, f5)
    h1 = max(f1, h0)
    h2 = g9 + h1
    h3 = g6 + h2
    h4 = b3 + g6
    h5 = g9 + h4
    h6 = max(b4, h2)
    h7 = a5 + h6
    h8 = max(h5, h7)
    h9 = a7 + h8

    # Sums of side lengths: s2+s3+s5+s8, s2+s3+s5+s6+s7+s8, s0+s4+s5, s0+s4+s5+s6, s2+s4.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: i1, i2, i3, i4, i5, i6, i7, i9.
    i0 = max(h3, h9)
    i1 = s0 + i0
    i2 = a9 + d1
    i3 = a4 + i2
    i4 = s4 + f1
    i5 = s6 + i4
    i6 = s2 + s4
    i7 = max(s0, c3)
    i8 = i6 + i7
    i9 = max(i5, i8)

    # Sums of side lengths: s3+s6+s7, s3+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: j1, j2, j3, j5, j6, j9.
    j0 = s7 + i9
    j1 = max(i3, j0)
    j2 = i1 + j1
    j3 = g7 + j2
    j4 = a0 + h9
    j5 = s3 + a4
    j6 = s8 + j5
    j7 = h6 + j6
    j8 = h1 + j7
    j9 = max(j4, j8)

    # Sums of side lengths: s0+s3, s0+s3+s8, s0+s0+s3+s4+s5+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: k2, k3, k5, k6, k7, k8, k9.
    k0 = e0 + j9
    k1 = j1 + k0
    k2 = max(j3, k1)
    k3 = g5 + k2
    k4 = i9 + j9
    k5 = max(j2, k4)
    k6 = s8 + g5
    k7 = s0 + s3
    k8 = s8 + k7
    k9 = i4 + k8

    # Sums of side lengths: s3+s6, s3+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: l3, l4, l7, l9.
    l0 = d5 + k9
    l1 = g2 + l0
    l2 = max(g3, l1)
    l3 = s3 + s6
    l4 = a2 + l3
    l5 = l2 + l4
    l6 = max(k6, l5)
    l7 = f9 + l6
    l8 = k5 + l7
    l9 = max(k3, l8)

    # Sums of side lengths: s2+s3+s7, s1+s6+s7, s1+s7+s8, s1+s3+s4.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: m2, m3, m5, m6, m7, m8, m9.
    m0 = a1 + l9
    m1 = k2 + l7
    m2 = max(m0, m1)
    m3 = s7 + d1
    m4 = s1 + a4
    m5 = s1 + g8
    m6 = max(k7, m5)
    m7 = max(m4, m6)
    m8 = max(m3, m7)
    m9 = s4 + f5

    # Sums of side lengths: s1+s4, s1+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: n0, n1, n2, n3, n4, n5, n6, n7, n9.
    n0 = m8 + m9
    n1 = s1 + s4
    n2 = max(s0, b9)
    n3 = s1 + s5
    n4 = max(n2, n3)
    n5 = max(n1, n4)
    n6 = s7 + n5
    n7 = max(m6, n6)
    n8 = max(m8, n7)
    n9 = n0 + n8

    # Sums of side lengths: s2+s8, s2+s3+s7+s8, s1+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: o0, o1, o2, o3, o4, o5, o7, o8, o9.
    o0 = s2 + s8
    o1 = b3 + o0
    o2 = max(d1, g6)
    o3 = s4 + o2
    o4 = max(o1, o3)
    o5 = n7 + o4
    o6 = m8 + o5
    o7 = max(n9, o6)
    o8 = s5 + h0
    o9 = s5 + m5

    # Sums of side lengths: s2+s3+s5, s2+s3+s4+s5, s1+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: p0, p1, p3, p4, p5, p6, p8, p9.
    p0 = s5 + d1
    p1 = s4 + p0
    p2 = max(g7, p1)
    p3 = max(o9, p2)
    p4 = max(o8, p3)
    p5 = s8 + n2
    p6 = s1 + p5
    p7 = d1 + n5
    p8 = max(p6, p7)
    p9 = s5 + n1

    # Sums of side lengths: s2+s3+s5+s6, s0+s7+s8, s0+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: q0, q1, q3, q5, q6, q7, q8, q9.
    q0 = p5 + p9
    q1 = s6 + p0
    q2 = n4 + q1
    q3 = max(q0, q2)
    q4 = max(a4, a9)
    q5 = f5 + q4
    q6 = q3 + q5
    q7 = s8 + d2
    q8 = s6 + q7
    q9 = d1 + q4

    # Sums of side lengths: s1+s5+s6, s1+s4+s5+s6, s1+s3+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: r0, r1, r2, r3, r4, r5, r8, r9.
    r0 = max(q8, q9)
    r1 = s6 + n3
    r2 = s4 + r1
    r3 = r0 + r2
    r4 = s1 + b3
    r5 = max(q8, r4)
    r6 = q9 + r5
    r7 = max(r3, r6)
    r8 = q6 + r7
    r9 = n4 + q5

    # Sums of side lengths: s1+s4+s6+s7, s1+s5+s6+s7, s2+s3+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: t1, t2, t4, t5, t6, t7, t8, t9.
    t0 = max(q3, r9)
    t1 = r3 + t0
    t2 = a4 + n1
    t3 = t1 + t2
    t4 = max(r8, t3)
    t5 = p8 + t4
    t6 = s1 + c3
    t7 = t5 + t6
    t8 = s2 + l3
    t9 = max(a0, j5)

    # Sums of side lengths: s2+s3+s4.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: u0, u2, u5, u6, u8, u9.
    u0 = max(t8, t9)
    u1 = n5 + u0
    u2 = max(s1, a9)
    u3 = c5 + u2
    u4 = max(u1, u3)
    u5 = s2 + c8
    u6 = u4 + u5
    u7 = t4 + u6
    u8 = max(t7, u7)
    u9 = p4 + u8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: v0, v4, v9.
    v0 = o7 + u9
    v1 = q6 + r0
    v2 = max(t1, v1)
    v3 = u6 + v2
    v4 = max(t5, v3)
    v5 = o7 + o8
    v6 = m7 + o1
    v7 = max(n0, v6)
    v8 = o5 + v7
    v9 = max(v5, v8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: w0, w2, w4, w5, w6, w8, w9.
    w0 = p3 + v9
    w1 = v4 + w0
    w2 = max(v0, w1)
    w3 = max(m3, r1)
    w4 = max(p9, w3)
    w5 = max(o1, w4)
    w6 = m9 + w5
    w7 = max(u0, w3)
    w8 = o9 + w7
    w9 = u5 + w3

    # Sums of side lengths: s1+s4+s7+s8, s4+s5+s6+s7, s3+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: x1, x2, x4, x6, x7, x8, x9.
    x0 = max(w8, w9)
    x1 = s4 + m5
    x2 = max(n6, p0)
    x3 = max(x1, x2)
    x4 = s4 + c3
    x5 = s3 + s8
    x6 = max(c0, x5)
    x7 = max(x4, x6)
    x8 = x3 + x7
    x9 = x0 + x8

    # Sums of side lengths: s3+s4+s5+s7+s8, s3+s4+s5+s6+s7+s8.
    # Combine sums used by the two convex outputs.
    # Used in later blocks: y1, y2, y3, y4, y5, y7, y8, y9.
    y0 = s8 + x9
    y1 = w6 + y0
    y2 = i3 + y0
    y3 = s7 + d7
    y4 = g9 + y3
    y5 = x9 + y4
    y6 = w8 + x8
    y7 = c8 + y6
    y8 = b3 + f7
    y9 = a7 + x7

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: z8, z9.
    z0 = max(y8, y9)
    z1 = p0 + z0
    z2 = x4 + y4
    z3 = max(z1, z2)
    z4 = w9 + z3
    z5 = max(y7, z4)
    z6 = w5 + z5
    z7 = max(y5, z6)
    z8 = max(y2, z7)
    z9 = o0 + z8

    # Sums of side lengths: s2+s4+s6, s2+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aa1, aa5, aa7, aa8, aa9.
    aa0 = max(y1, z9)
    aa1 = c3 + aa0
    aa2 = w2 + aa1
    aa3 = q7 + w2
    aa4 = u8 + w0
    aa5 = max(aa3, aa4)
    aa6 = z8 + aa5
    aa7 = max(aa2, aa6)
    aa8 = s6 + i6
    aa9 = s5 + aa8

    # Sums of side lengths: s1+s4+s6, s1+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ab4, ab6, ab7, ab8, ab9.
    ab0 = aa7 + aa9
    ab1 = aa1 + aa5
    ab2 = max(ab0, ab1)
    ab3 = m2 + ab2
    ab4 = l9 + ab2
    ab5 = l4 + ab4
    ab6 = max(ab3, ab5)
    ab7 = s1 + c0
    ab8 = a4 + f5
    ab9 = s8 + e1

    # Sums of side lengths: s0+s1+s3+s4+s5+s6+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ac2, ac3, ac5, ac9.
    ac0 = max(ab8, ab9)
    ac1 = k8 + w4
    ac2 = ac0 + ac1
    ac3 = c4 + y8
    ac4 = a6 + ab7
    ac5 = max(h4, ac4)
    ac6 = max(f2, ac5)
    ac7 = ac0 + ac6
    ac8 = max(ac3, ac7)
    ac9 = n1 + ac8

    # Sums of side lengths: s0+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ad1, ad4, ad8, ad9.
    ad0 = max(ac2, ac9)
    ad1 = s0 + c3
    ad2 = max(ab9, ad1)
    ad3 = ad0 + ad2
    ad4 = ab7 + ad3
    ad5 = max(t2, ad2)
    ad6 = e0 + ac9
    ad7 = ad5 + ad6
    ad8 = max(ad4, ad7)
    ad9 = max(a2, l3)

    # Sums of side lengths: s0+s1+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ae0, ae2, ae3, ae4, ae5, ae6, ae7, ae9.
    ae0 = b9 + ad9
    ae1 = max(l4, ae0)
    ae2 = max(y3, ae1)
    ae3 = max(r2, ae2)
    ae4 = max(d4, k8)
    ae5 = i5 + ae4
    ae6 = o1 + ae5
    ae7 = ae3 + ae6
    ae8 = s7 + c4
    ae9 = max(b8, ae8)

    # Sums of side lengths: s0+s5+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: af0, af1, af3, af5, af6, af9.
    af0 = max(p6, ae9)
    af1 = max(e6, af0)
    af2 = a2 + af1
    af3 = max(h5, af2)
    af4 = t8 + af3
    af5 = ad9 + af1
    af6 = s5 + d2
    af7 = af5 + af6
    af8 = max(af4, af7)
    af9 = c0 + af8

    # Sums of side lengths: s2+s3+s4+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ag1, ag2, ag3, ag5, ag9.
    ag0 = i3 + af3
    ag1 = max(af9, ag0)
    ag2 = ae7 + ag1
    ag3 = ae2 + ae5
    ag4 = b3 + i6
    ag5 = max(q1, ag4)
    ag6 = ae4 + ag5
    ag7 = max(q8, t6)
    ag8 = p1 + ag7
    ag9 = max(ag6, ag8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ah6, ah8, ah9.
    ah0 = ae3 + ag9
    ah1 = max(ag3, ah0)
    ah2 = ag1 + ah1
    ah3 = y8 + af9
    ah4 = a1 + ah3
    ah5 = ae4 + ah4
    ah6 = max(ah2, ah5)
    ah7 = f9 + ah6
    ah8 = max(ag2, ah7)
    ah9 = max(b7, c3)

    # Sums of side lengths: s0+s3+s7, s2+s4+s6+s8, s1+s4+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ai0, ai1, ai2, ai3, ai4, ai5, ai6, ai8, ai9.
    ai0 = s7 + k7
    ai1 = s8 + aa8
    ai2 = max(ai0, ai1)
    ai3 = m5 + ai2
    ai4 = ah9 + ai3
    ai5 = l3 + ai4
    ai6 = s5 + ai5
    ai7 = c7 + n1
    ai8 = max(o1, ai7)
    ai9 = max(i4, ai8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aj0, aj1, aj4, aj6, aj7, aj8, aj9.
    aj0 = max(ac5, ai9)
    aj1 = e7 + ai0
    aj2 = aj0 + aj1
    aj3 = max(ai6, aj2)
    aj4 = af0 + aj0
    aj5 = x1 + aj4
    aj6 = max(aj3, aj5)
    aj7 = u0 + aj6
    aj8 = max(b1, k7)
    aj9 = o0 + aj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ak0, ak1, ak5, ak6, ak8, ak9.
    ak0 = ai0 + aj9
    ak1 = j5 + ah9
    ak2 = d3 + aj8
    ak3 = max(ak1, ak2)
    ak4 = m6 + ak3
    ak5 = max(ak0, ak4)
    ak6 = a7 + b1
    ak7 = e1 + u2
    ak8 = max(ak6, ak7)
    ak9 = ae0 + ak8

    # Sums of side lengths: s2+s4+s5.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: al0, al1, al2, al3, al5, al7, al8, al9.
    al0 = ak5 + ak9
    al1 = aj7 + al0
    al2 = max(f8, ab9)
    al3 = g7 + al2
    al4 = a6 + al3
    al5 = max(aj4, al4)
    al6 = s6 + m6
    al7 = ak0 + al6
    al8 = s2 + a2
    al9 = ak5 + al8

    # Sums of side lengths: s2+s3+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: am6, am7, am9.
    am0 = s7 + al9
    am1 = max(al7, am0)
    am2 = a4 + d1
    am3 = ak8 + am2
    am4 = ab9 + ak6
    am5 = max(am3, am4)
    am6 = am1 + am5
    am7 = u0 + am6
    am8 = l3 + aj9
    am9 = al0 + am8

    # Sums of side lengths: s0+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: an0, an2, an3, an4, an5, an7, an8, an9.
    an0 = max(am7, am9)
    an1 = al5 + an0
    an2 = max(al1, an1)
    an3 = s6 + f1
    an4 = max(n6, an3)
    an5 = q8 + an4
    an6 = ai8 + an5
    an7 = p1 + an6
    an8 = an2 + an7
    an9 = max(p1, r2)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ao2, ao6, ao9.
    ao0 = an5 + an9
    ao1 = ag5 + an3
    ao2 = c8 + i7
    ao3 = an4 + ao2
    ao4 = max(ao1, ao3)
    ao5 = ai8 + ao4
    ao6 = max(ao0, ao5)
    ao7 = aj6 + an0
    ao8 = o3 + an2
    ao9 = max(ao7, ao8)

    # Sums of side lengths: s2+s5+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ap4, ap6, ap8, ap9.
    ap0 = ao6 + ao9
    ap1 = max(an8, ap0)
    ap2 = ah8 + ap1
    ap3 = an7 + ao9
    ap4 = s2 + c3
    ap5 = ap1 + ap4
    ap6 = max(ap3, ap5)
    ap7 = ah6 + ap6
    ap8 = max(ap2, ap7)
    ap9 = max(f8, ai9)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aq0, aq4, aq5, aq8, aq9.
    aq0 = c7 + af3
    aq1 = ap9 + aq0
    aq2 = g9 + af5
    aq3 = ai9 + aq2
    aq4 = max(aq1, aq3)
    aq5 = x6 + aj1
    aq6 = m5 + u0
    aq7 = c0 + af1
    aq8 = max(aq6, aq7)
    aq9 = aq8 + ai1

    # Sums of side lengths: s0+s3+s5+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ar0, ar3, ar4, ar6, ar9.
    ar0 = max(aq5, aq9)
    ar1 = a9 + ai0
    ar2 = a0 + i7
    ar3 = max(ar1, ar2)
    ar4 = ar3 + ai5
    ar5 = i7 + k7
    ar6 = ai4 + ar5
    ar7 = max(r5, ai2)
    ar8 = f5 + ar7
    ar9 = max(ai3, ar8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: at4, at5, at7, at8, at9.
    at0 = ah9 + ar9
    at1 = c5 + j5
    at2 = ai2 + at1
    at3 = max(at0, at2)
    at4 = ar3 + at3
    at5 = max(ar6, at4)
    at6 = a7 + at5
    at7 = max(ar4, at6)
    at8 = s0 + at7
    at9 = o0 + at6

    # Sums of side lengths: s2+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: au1, au3, au4, au5, au8, au9.
    au0 = max(at8, at9)
    au1 = d2 + o4
    au2 = au0 + au1
    au3 = ar0 + au2
    au4 = g8 + i6
    au5 = max(t6, au4)
    au6 = aq5 + at4
    au7 = aq8 + au0
    au8 = max(au6, au7)
    au9 = max(g6, p5)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: av2, av4, av5, av9.
    av0 = au4 + au9
    av1 = max(au1, av0)
    av2 = au8 + av1
    av3 = au5 + av2
    av4 = max(au3, av3)
    av5 = aq4 + av4
    av6 = ai9 + aq0
    av7 = f6 + av6
    av8 = f9 + aq4
    av9 = max(av7, av8)

    # Sums of side lengths: s0+s4+s7, s0+s2+s6+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: aw1, aw2, aw5, aw8, aw9.
    aw0 = av2 + av9
    aw1 = max(av5, aw0)
    aw2 = s4 + d2
    aw3 = aw1 + aw2
    aw4 = av4 + av9
    aw5 = max(aw3, aw4)
    aw6 = g6 + o0
    aw7 = a7 + d3
    aw8 = max(aw6, aw7)
    aw9 = e3 + aw8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ax6, ax7, ax9.
    ax0 = a0 + d3
    ax1 = s7 + aw8
    ax2 = max(ax0, ax1)
    ax3 = f7 + ax2
    ax4 = max(l4, t2)
    ax5 = aw8 + ax4
    ax6 = max(ax3, ax5)
    ax7 = max(aw9, ax6)
    ax8 = d7 + al3
    ax9 = ax7 + ax8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ay1, ay6, ay9.
    ay0 = al3 + ax6
    ay1 = b5 + e1
    ay2 = max(f1, x4)
    ay3 = al2 + ay2
    ay4 = max(ay1, ay3)
    ay5 = ax7 + ay4
    ay6 = max(ay0, ay5)
    ay7 = s4 + ay6
    ay8 = t9 + ay7
    ay9 = max(ax9, ay8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: az1, az3, az4, az5, az6, az8, az9.
    az0 = m6 + o4
    az1 = n2 + x6
    az2 = r1 + az1
    az3 = max(az0, az2)
    az4 = max(r1, r4)
    az5 = max(al8, az4)
    az6 = az3 + az5
    az7 = s8 + az6
    az8 = af6 + az7
    az9 = ae9 + aw2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: ba1, ba8, ba9.
    ba0 = max(aj1, az9)
    ba1 = az8 + ba0
    ba2 = af0 + az8
    ba3 = az1 + az5
    ba4 = max(az3, ba3)
    ba5 = af6 + ba4
    ba6 = max(az6, ba5)
    ba7 = ba0 + ba6
    ba8 = max(ba2, ba7)
    ba9 = o9 + ba8

    # Sums of side lengths: s0+s4+s6+s7.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bb2, bb7, bb8, bb9.
    bb0 = max(ba1, ba9)
    bb1 = am6 + bb0
    bb2 = ae6 + bb1
    bb3 = s6 + aw2
    bb4 = max(f2, bb3)
    bb5 = ae4 + bb4
    bb6 = max(ag9, bb5)
    bb7 = bb1 + bb6
    bb8 = al0 + bb0
    bb9 = am6 + ba8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bc5, bc6, bc9.
    bc0 = max(bb8, bb9)
    bc1 = ae6 + bc0
    bc2 = max(bb7, bc1)
    bc3 = c1 + bc2
    bc4 = max(bb2, bc3)
    bc5 = ay9 + bc4
    bc6 = aw5 + bc5
    bc7 = ay6 + bc4
    bc8 = ay9 + bc2
    bc9 = max(bc7, bc8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bd2, bd5, bd7, bd8, bd9.
    bd0 = aw5 + bc9
    bd1 = aw1 + bc5
    bd2 = max(bd0, bd1)
    bd3 = max(j6, m9)
    bd4 = bd2 + bd3
    bd5 = max(bc6, bd4)
    bd6 = ap8 + bd5
    bd7 = ad8 + bd6
    bd8 = o8 + bd7
    bd9 = ap8 + aw2

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: be2, be4, be6, be9.
    be0 = ah8 + ap6
    be1 = max(bd9, be0)
    be2 = ad4 + be1
    be3 = bd5 + be2
    be4 = max(bd8, be3)
    be5 = max(g7, m3)
    be6 = p9 + be5
    be7 = max(n6, be5)
    be8 = max(al8, be7)
    be9 = n7 + be8

    # Sums of side lengths: s0+s3+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bf0, bf1, bf4, bf6, bf7, bf9.
    bf0 = max(be6, be9)
    bf1 = ad1 + bf0
    bf2 = x1 + aj8
    bf3 = x2 + bf2
    bf4 = max(bf1, bf3)
    bf5 = s6 + k7
    bf6 = max(ab9, bf5)
    bf7 = max(i2, bf6)
    bf8 = max(o9, af6)
    bf9 = max(az4, bf8)

    # Sums of side lengths: s0+s1+s2+s3+s4+s5+s6+s7+s8, s0+s2+s4+s5+s6.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bg0, bg2, bg7, bg9.
    bg0 = s2 + ac3
    bg1 = bf9 + bg0
    bg2 = bf7 + bg1
    bg3 = s1 + ao2
    bg4 = max(ak1, bg3)
    bg5 = an3 + bg4
    bg6 = a2 + b8
    bg7 = max(bg3, bg6)
    bg8 = bf9 + bg7
    bg9 = max(bg5, bg8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bh1, bh3, bh5, bh6, bh8, bh9.
    bh0 = i2 + bf6
    bh1 = c0 + n2
    bh2 = bf7 + bh1
    bh3 = max(bh0, bh2)
    bh4 = bg9 + bh3
    bh5 = max(bg2, bh4)
    bh6 = s2 + bf6
    bh7 = g8 + bh6
    bh8 = max(be6, bh7)
    bh9 = aj0 + bh8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bi0, bi3, bi6, bi7, bi8, bi9.
    bi0 = bh5 + bh9
    bi1 = max(ab9, bh1)
    bi2 = h4 + bi1
    bi3 = max(ac3, bi2)
    bi4 = a5 + p9
    bi5 = bi1 + bi4
    bi6 = max(bi3, bi5)
    bi7 = bf6 + bi6
    bi8 = ay1 + bi7
    bi9 = bh6 + bi4

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bj4, bj6, bj9.
    bj0 = bi3 + bi9
    bj1 = bg0 + bi6
    bj2 = bg7 + bi7
    bj3 = max(bj1, bj2)
    bj4 = max(bj0, bj3)
    bj5 = s5 + bj4
    bj6 = max(bi8, bj5)
    bj7 = bi0 + bj6
    bj8 = ab7 + bj7
    bj9 = bf4 + bj8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bk5, bk7, bk9.
    bk0 = ab8 + ac5
    bk1 = max(ac3, bk0)
    bk2 = o2 + bk1
    bk3 = max(bh9, bk2)
    bk4 = bf1 + bk3
    bk5 = bk1 + bh8
    bk6 = bf0 + bk5
    bk7 = max(bk4, bk6)
    bk8 = max(an4, bf9)
    bk9 = n4 + bk8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bl4, bl6, bl9.
    bl0 = ai1 + bk9
    bl1 = bh3 + bl0
    bl2 = max(bh5, bl1)
    bl3 = e0 + bj6
    bl4 = bl2 + bl3
    bl5 = bk7 + bl4
    bl6 = bf4 + bk5
    bl7 = bj4 + bl6
    bl8 = bl2 + bl7
    bl9 = max(bl5, bl8)

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bm0, bm3, bm4, bm8, bm9.
    bm0 = max(bj9, bl9)
    bm1 = ap4 + bm0
    bm2 = bl4 + bl6
    bm3 = max(bm1, bm2)
    bm4 = q0 + ah9
    bm5 = max(aa8, af6)
    bm6 = max(x7, bm5)
    bm7 = s2 + c5
    bm8 = bm6 + bm7
    bm9 = s3 + bm8

    # Sums of side lengths: s0+s4+s7+s8.
    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bn0, bn6, bn7, bn8, bn9.
    bn0 = max(bm4, bm9)
    bn1 = s8 + aw2
    bn2 = ah9 + bn1
    bn3 = max(c6, bn2)
    bn4 = g0 + bn3
    bn5 = s6 + bn4
    bn6 = bn0 + bn5
    bn7 = bm8 + bn4
    bn8 = c6 + aw2
    bn9 = ab7 + bn3

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bo5, bo8, bo9.
    bo0 = max(bn8, bn9)
    bo1 = bn0 + bo0
    bo2 = max(bn7, bo1)
    bo3 = b3 + bo2
    bo4 = max(bn6, bo3)
    bo5 = at8 + bo4
    bo6 = at7 + bo2
    bo7 = at5 + bo4
    bo8 = max(bo6, bo7)
    bo9 = f9 + bo8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bp2, bp5, bp9.
    bp0 = max(bo5, bo9)
    bp1 = bm3 + bp0
    bp2 = be4 + bp1
    bp3 = bd2 + be2
    bp4 = max(bd7, bp3)
    bp5 = bp1 + bp4
    bp6 = bm3 + bo8
    bp7 = bm0 + bp0
    bp8 = max(bp6, bp7)
    bp9 = be4 + bp8

    # Add terms and take maxima for the two convex outputs.
    # Used in later blocks: bq4, bq9.
    bq0 = max(bp5, bp9)
    bq1 = s6 + bq0
    bq2 = h1 + bq1
    bq3 = max(bp2, bq2)
    bq4 = ab6 + bq3
    bq5 = m2 + aa7
    bq6 = max(ab4, bq5)
    bq7 = bq3 + bq6
    bq8 = ab6 + bq0
    bq9 = max(bq7, bq8)

    # Add terms and take maxima for the two convex outputs.
    # The first convex output is br3 and the second is bq9.
    # Used in later blocks: br3.
    br0 = max(c4, p9)
    br1 = max(u5, br0)
    br2 = bq9 + br1
    br3 = max(bq4, br2)

    # output: L = A - B, the only subtraction
    L = br3 - bq9
    return L
