"""ข้อ 8 — ∠D = 30° and ∠ACB = 60° make ∠DAC = 30°, so AC = DC = 20, AB = 10√3, BC = 10, BD = 30, AD = 20√3. The triangles
are similar, the areas are in ratio 3, AD = 2AB, but BD = √3·AB, not 3AB: statement 5 is false.

The answer is the false statement's number (a tuple if several). ``solve`` uses the sine rule; ``check`` builds coordinates and the
shoelace formula."""

PARAMS = {'dc': 20, 'd': 30.0, 'acb': 60.0}
ANSWER = 5
VARIANTS = [{'dc': 10}, {'dc': 40}, {'d': 20.0, 'acb': 50.0}]


def solve(dc=20, d=30.0, acb=60.0):
    import math
    r = math.radians
    ac = dc * math.sin(r(d)) / math.sin(r(acb - d))
    ab, bc = ac * math.sin(r(acb)), ac * math.cos(r(acb))
    bd = bc + dc
    ad = ab / math.sin(r(d))
    close = lambda a, b: abs(a - b) < 1e-9
    claims = [sorted([90, d, 90 - d]) == sorted([90, acb, 90 - acb]), close(ab, 10 * math.sqrt(3)), close(ac, 20),
              close(bd / bc, 3), close(ad, 2 * ab) and close(bd, 3 * ab)]
    bad = [i + 1 for i, c in enumerate(claims) if not c]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(dc=20, d=30.0, acb=60.0):
    import math
    t = lambda a: math.tan(math.radians(a))
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m / t(d) - m / t(acb) < dc else (lo, m)
    h = lo
    B, A, C, D = (0.0, 0.0), (0.0, h), (-h / t(acb), 0.0), (-h / t(d), 0.0)
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    s1 = sorted([math.dist(A, B), math.dist(B, D), math.dist(A, D)])
    s2 = sorted([math.dist(A, B), math.dist(B, C), math.dist(A, C)])
    close = lambda a, b: abs(a - b) < 1e-6
    ab = math.dist(A, B)
    claims = [close(s1[0] / s2[0], s1[1] / s2[1]) and close(s1[1] / s2[1], s1[2] / s2[2]), close(ab, 10 * math.sqrt(3)),
              close(math.dist(A, C), 20), close(area(A, B, D), 3 * area(A, B, C)),
              close(math.dist(A, D), 2 * ab) and close(math.dist(B, D), 3 * ab)]
    bad = [i + 1 for i, c in enumerate(claims) if not c]
    return bad[0] if len(bad) == 1 else tuple(bad)
