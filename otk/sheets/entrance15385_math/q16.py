"""ข้อ 16 — (1) the product is |u|² − |v|²; (2) 4|u|² + 4u · v = 0.

``check`` looks for whole-number vectors that break either."""
PARAMS = {'k': 2}                               # |ku + v| = |v|
ANSWER = '(1), (2)'
VARIANTS = [{'k': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(k=2):
    # k²|u|² + 2k u · v = 0, which is u · (u + v) = 0 only for k = 2
    return _label(True, k == 2)


def check(k=2):
    R = range(-4, 5)
    first = second = True
    for a in R:
        for b in R:
            for c in R:
                for d in R:
                    if a * a + b * b == c * c + d * d != 0:
                        first = first and (a - c) * (a + c) + (b - d) * (b + d) == 0
                    if (k * a + c) ** 2 + (k * b + d) ** 2 == c * c + d * d:
                        second = second and a * (a + c) + b * (b + d) == 0
    return _label(first, second)
