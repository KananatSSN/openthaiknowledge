"""ข้อ 26 — 2013/11 = 183 = 1 + r² + r⁴ gives r² = 13, so S₄ = 11(1 + 13) = 154.

``check`` finds r by bisection and adds terms, for r > 0 and r < 0; s is the sum of six terms."""
PARAMS = {'s': 2013}
ANSWER = 154
VARIANTS = [{'s': 1001}]


def solve(s=2013):
    q = (-1 + (4 * s / 11 - 3) ** 0.5) / 2
    return 11 * (1 + q)


def check(s=2013):
    values = set()
    for lo, hi in ((0.0, 50.0), (-1.001, -50.0)):
        def total(r, n):
            a = 11 / (1 + r)
            return sum(a * r ** k for k in range(n))
        for _ in range(200):
            r = (lo + hi) / 2
            lo, hi = (r, hi) if total(r, 6) < s else (lo, r)
        values.add(round(total(lo, 4), 6))
    assert len(values) == 1
    return values.pop()
