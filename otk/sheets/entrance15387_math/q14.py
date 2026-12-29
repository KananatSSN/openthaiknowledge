"""ข้อ 14 — x^(x²/2) = x³ for x > 0 gives x = 1 or x² = 6: {1, √6}.

``check`` looks for sign changes of the logarithms."""
from math import log

PARAMS = {'p': 3}
ANSWER = '1'
VARIANTS = [{'p': 2}]


def _pick(s):
    sets = (lambda x: 0 <= x <= 3, lambda x: 2 <= x <= 4, lambda x: -3 <= x <= -2 or 2 <= x <= 3,
            lambda x: -2 <= x <= -1 or 1 <= x <= 2)
    return ', '.join(str(i) for i, f in enumerate(sets, 1) if all(map(f, s)))


def solve(p=3):
    return _pick([1, (2 * p) ** 0.5])


def check(p=3):
    def f(x):
        return x * x * log(x ** 0.5) - p * log(x)
    found, n = [], 997
    for i in range(1, 6 * n):
        lo, hi = i / n - 0.0004, (i + 1) / n - 0.0004
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(100):
                m = (lo + hi) / 2
                if (f(m) > 0) == up:
                    hi = m
                else:
                    lo = m
            found.append(round(lo, 9))
    assert len(found) == 2
    return _pick(found)
