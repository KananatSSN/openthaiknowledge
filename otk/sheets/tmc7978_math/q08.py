"""ข้อ 8 — 10000/7 = 1428.57…, and 1428 = 2² · 3 · 7 · 17 has four different digits; 13 is not a divisor.

``check`` counts down; m is the 7."""
PARAMS = {'m': 7}
ANSWER = (13,)
VARIANTS = [{'m': 6}]


def solve(m=7):
    n = next(1000 * i + 100 * t + 10 * u + c for i in range(9, 0, -1) for t in range(9, -1, -1) for u in range(9, -1, -1)
             for c in range(9, -1, -1) if len({i, t, u, c}) == 4 and m * (1000 * i + 100 * t + 10 * u + c) < 10000)
    return tuple(d for d in (2, 3, 7, 13, 17) if n % d)


def check(m=7):
    n = 9999
    while m * n >= 10000 or len(set(str(n))) < 4:
        n -= 1
    return tuple(d for d in (2, 3, 7, 13, 17) if n // d * d != n)

