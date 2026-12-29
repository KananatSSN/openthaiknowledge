"""ข้อ 18 — (ก) x ≤ x² fails at x = 1/2; (ข) x² − x − 6 ≥ 0 needs x ≤ −2 or x ≥ 3, outside (−2, 2).

``lo`` and ``hi`` are the ends of the open interval. The answer lists the true statements. ``check`` tests a grid."""
PARAMS = {'lo': -2, 'hi': 2}
ANSWER = 'ไม่มี'
VARIANTS = [{'lo': -3}, {'lo': -2, 'hi': 0}, {'lo': 1, 'hi': 4}]


def solve(lo=-2, hi=2):
    first = hi <= 0 or lo >= 1          # x ≤ x² fails exactly on (0, 1)
    second = lo < -2 or hi > 3
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'


def check(lo=-2, hi=2):
    xs = [lo + (hi - lo) * i / 1000 for i in range(1, 1000)]
    first = all(abs(x + x * x) <= abs(x) + x * x + 1e-12 and x <= x * x for x in xs)
    second = any(x * x - x - 6 >= 0 for x in xs)
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
