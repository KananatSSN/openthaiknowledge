"""ข้อ 9 — the discriminant needs (a + 5)(a − 2) ≥ 0; a positive root exists when the product a + 14 < 0, or when it is ≥ 0 and the sum
−2(a + 2) > 0; together a ≤ −5: (−∞, −5].

The answer is ("-inf", r) meaning (−∞, r] for x² + 2(a + p)x + a + q. ``check`` scans a and tests the roots."""

PARAMS = {'p': 2, 'q': 14}
ANSWER = ("-inf", -5.0)
VARIANTS = [{'p': 3, 'q': 15}, {'p': 1, 'q': 7}, {'p': 2, 'q': 20}]
TOL = 1e-7


def solve(p=2, q=14):
    import math
    b = 2 * p - 1
    c = p * p - q
    r1 = (-b - math.sqrt(b * b - 4 * c)) / 2
    assert r1 < -p
    return ("-inf", r1)


def check(p=2, q=14):
    import math
    def ok(a):
        B, C = 2 * (a + p), a + q
        d = B * B - 4 * C
        if d < 0:
            return False
        return max((-B + math.sqrt(d)) / 2, (-B - math.sqrt(d)) / 2) > 0
    assert ok(-1000.0) and ok(-100.0)
    lo, hi = -1000.0, 0.0
    a = -1000.0
    while ok(a + 0.01):
        a += 0.01
    lo, hi = a, a + 0.01
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ok(m) else (lo, m)
    return ("-inf", lo)
