"""ข้อ 19 — the product 216 makes the middle root 6; the others add to 20 with the product 36: 2 and 18. b = 12 + 36 + 108 = 156 and
f′(1) = 3 − 52 + 156 = 107.

``s`` and ``p`` are the 26 and 216. ``check`` looks for the common ratio."""
PARAMS = {'s': 26, 'p': 216}
ANSWER = 107
VARIANTS = [{'s': 14, 'p': 64}, {'s': 21}, {'s': 13, 'p': 27}]


def solve(s, p):
    m = round(p ** (1 / 3))
    return 3 - 2 * s + m * (s - m) + m * m


def check(s, p):
    lo, hi = 1.0, 1000.0                                  # m(1/r + 1 + r) = s with r ≥ 1
    m = p ** (1 / 3)
    for _ in range(100):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if m * (1 / r + 1 + r) < s else (lo, r)
    a, c = m / r, m * r
    f = lambda x: (x - a) * (x - m) * (x - c)
    return round((f(1.001) - f(0.999)) / 0.002 - 1e-6, 5)
