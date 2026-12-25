"""ข้อ 32 — F has y = 2: 4x = −8, F = (−2, 2), p = 1. With x = −2 + 3t, y = 2 + 4t on L, the parabola (y − 2)² = 4(x + 3) gives 16t² = 4 + 12t, t = 1 (a > 0): FB⃗ = (3, 4), AF⃗ = (1, 0), and the product is 3.

The line is 4x − 3y + ``c`` = 0. ``check`` finds B from the focus–directrix rule."""
import math

PARAMS = {'c': 14}
ANSWER = 3
VARIANTS = [{'c': 10}, {'c': 6}, {'c': 12}]


def solve(c):
    p = (6 - c) / 4 + 3                                   # F = ((6 − c)/4, 2)
    if p == 0:
        return None
    # 16t² = 4p(p + 3t): t = p or −p/4
    ends = [t for t in (p, -p / 4) if (6 - c) / 4 + 3 * t > 0]
    return p * 3 * ends[0] if len(ends) == 1 else None


def check(c):
    fx = (6 - c) / 4
    p = fx + 3
    if p == 0:
        return None
    far = lambda x: math.hypot(x - fx, (4 * x + c) / 3 - 2) - abs(x + 3 + p)       # directrix x = −3 − p
    found = []
    xs = [1e-6 + k / 50 for k in range(5000)]
    for a, b in zip(xs, xs[1:]):
        if far(a) * far(b) <= 0 and far(a) != 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if far(m) * far(a) > 0 else (a, m)
            found.append(a)
    return round(p * (found[0] - fx), 6) if len(found) == 1 else None
