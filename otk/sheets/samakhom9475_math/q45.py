"""ข้อ 45 — 2a = 3c² and a² = 2c³ from y = 2ax − a² = 3c²x − 2c³ give c = 8/9 and the slope 64/27.

``check`` bisects for a line that touches both curves; k is the factor of x²."""
PARAMS = {'k': 1}
ANSWER = 64 / 27
VARIANTS = [{'k': 3}]


def solve(k=1):
    # m = 3c² and m²/(4k) = 2c³ give 9c⁴/(4k) = 2c³
    c = 8 * k / 9
    return 3 * c * c


def check(k=1):
    def gap(m):
        # intercepts of the lines of slope m touching kx² and x³ (x > 0)
        return -m * m / (4 * k) + 2 * (m / 3) ** 1.5
    lo, hi = 1e-3, 1e4
    assert gap(lo) > 0 > gap(hi)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if gap(m) > 0 else (lo, m)
    return lo
