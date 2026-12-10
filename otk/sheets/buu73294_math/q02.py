"""ข้อ 2 — y = 1 − |x − 2|: an inverted V with apex (2, 1), x-intercepts (1, 0) and (3, 0), y-intercept (0, −1).

A sketch; recorded as ((x-intercepts), y-intercept) for k − |x − a|. ``check`` bisects each side."""

PARAMS = {'k': 1.0, 'a': 2.0}
ANSWER = ((1.0, 3.0), -1.0)
VARIANTS = [{'k': 3.0}, {'a': -1.0}, {'k': 0.5, 'a': 4.0}]
TOL = 1e-9
NOTE = 'A sketch, with no printed answer; recorded as the key features that fix it.'


def solve(k=1.0, a=2.0):
    return ((a - k, a + k), k - abs(a))


def check(k=1.0, a=2.0):
    y = lambda x: k - abs(x - a)
    def root(lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if y(lo) * y(m) > 0 else (lo, m)
        return round((lo + hi) / 2, 9)
    return ((root(a - 1e3, a), root(a, a + 1e3)), y(0.0))
