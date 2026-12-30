"""ข้อ 7 — 30/96 = 31.25 percent, not 35. The answer is the option number.

``check`` computes all shares; c is the value shown for C."""
PARAMS = {'c': 35}
ANSWER = 3
VARIANTS = [{'c': 31}]


def solve(c=35):
    return 3 if abs(c - 31.25) > 2 else None


def check(c=35):
    data = ((150, 60, 40), (272, 68, 25), (96, 30, c), (280, 14, 5), (120, 63, 52.5))
    bad = [k for k, (n, u, shown) in enumerate(data, 1) if abs(100 * u / n - shown) > 2]
    return bad[0] if len(bad) == 1 else None

