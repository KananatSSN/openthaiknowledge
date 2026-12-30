"""ข้อ 13 — Times √2 the roots are s + 1 and s + 3 with s = √(2x − 5): 2s + 4 = 14, x = 15, and 5 divides 225.

``check`` bisects the equation; r is the 7 in 7√2. The answer lists the divisors among 4, 5, 6, 7."""
from math import sqrt

PARAMS = {'r': 7}
ANSWER = '5'
VARIANTS = [{'r': 5}]


def solve(r=7):
    s = r - 2
    x2 = ((s * s + 5) // 2) ** 2
    return ', '.join(str(d) for d in (4, 5, 6, 7) if x2 % d == 0) or 'ไม่มี'


def check(r=7):
    lo, hi = 2.5, 500.0
    for _ in range(200):
        x = (lo + hi) / 2
        s = sqrt(2 * x - 5)
        lo, hi = (x, hi) if sqrt(x - 2 + s) + sqrt(x + 2 + 3 * s) < r * sqrt(2) else (lo, x)
    n = round(lo)
    assert abs(n - lo) < 1e-6
    return ', '.join(str(d) for d in (4, 5, 6, 7) if n * n % d == 0) or 'ไม่มี'
