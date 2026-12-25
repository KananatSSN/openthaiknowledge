"""ข้อ 16 — F = (2, 0). The ellipse has a − c = 2 and a − b = 1, so a² − 6a + 5 = 0, a = 5 (a = 1 is too small), c = 3
and e = 0.6.

The hyperbola is x² − my² = m and the axes differ by ``diff``. ``check`` bisects for a with b² + c² = a²."""
import math

PARAMS = {'m': 3, 'diff': 2}
ANSWER = 0.6
VARIANTS = [{'m': 8}, {'diff': 4}, {'m': 15, 'diff': 5}]


def solve(m, diff):
    f, h = math.sqrt(m + 1), diff / 2
    a = f + h + math.sqrt(2 * f * h)
    return (a - f) / a


def check(m, diff):
    f = math.sqrt(m + 1)
    assert abs(math.hypot(math.sqrt(m), 1) - f) < 1e-12
    gap = lambda a: a * a - (a - diff / 2) ** 2 - (a - f) ** 2
    lo = max(f, diff / 2)
    hi = 1000.0
    assert gap(lo) > 0 > gap(hi)
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if gap(a) > 0 else (lo, a)
    return math.sqrt(lo * lo - (lo - diff / 2) ** 2) / lo
