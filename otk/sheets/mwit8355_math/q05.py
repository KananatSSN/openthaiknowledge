"""ข้อ 5 — box 20 × 30 × 10 (surface 2200) becomes 22 × 24 × 11 (surface 2068): a 6% decrease, recorded as −6.

The answer is the percentage change. ``check`` counts unit faces on the surface of boxes ten times larger (so the sides are whole).
"""

PARAMS = {"dims": (20, 30, 10), "pct": (10, -20, 10)}
ANSWER = -6.0
VARIANTS = [{"pct": (10, 10, 10)}, {"dims": (10, 10, 10)}, {"pct": (-10, 20, 0)}]
TOL = 1e-9


def _surface(a, b, c):
    return 2 * (a * b + b * c + c * a)


def solve(dims=(20, 30, 10), pct=(10, -20, 10)):
    new = [d * (100 + p) / 100 for d, p in zip(dims, pct)]
    return (_surface(*new) / _surface(*dims) - 1) * 100


def check(dims=(20, 30, 10), pct=(10, -20, 10)):
    old = [10 * d for d in dims]
    new = [d * (100 + p) // 10 for d, p in zip(dims, pct)]
    count = lambda a, b, c: 2 * (a * b) + 2 * (b * c) + 2 * (a * c)  # noqa: E731
    return (count(*new) - count(*old)) * 100 / count(*old)
