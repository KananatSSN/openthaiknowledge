"""ข้อ 29 — the mid-points 1, 4, 7, 10 give 53 + 7a = 5(11 + a), a = 1. Of 12 scores the 6th is in 3–5:
2.5 + 3·(6 − 3)/5 = 4.3.

``freq`` are the known frequencies of the first, second and last classes. ``check`` tries a and finds the median by filling the
classes evenly."""
from fractions import Fraction

PARAMS = {'freq': (3, 5, 3), 'mean': 5}
ANSWER = Fraction(43, 10)
VARIANTS = [{'freq': (4, 5, 3)}, {'freq': (3, 5, 1)}, {'freq': (2, 5, 3), 'mean': Fraction(11, 2)}]


def solve(freq, mean):
    f, g, h = freq
    a = (mean * (f + g + h) - f - 4 * g - 10 * h) / Fraction(7 - mean)
    half = (f + g + h + a) / 2
    assert f <= half <= f + g                            # the median class is 3–5
    return Fraction(5, 2) + 3 * (half - f) / g


def check(freq, mean):
    f, g, h = freq
    fits = [a for a in range(1, 200) if f + 4 * g + 7 * a + 10 * h == mean * (f + g + h + a)]
    assert len(fits) == 1
    counts = (f, g, fits[0], h)

    def below(x):
        return sum(n * min(1, max(0, (x - Fraction(6 * i - 1, 2)) / 3)) for i, n in enumerate(counts))
    grid = [Fraction(k, 60) for k in range(-30, 691)]
    return next(x for x in grid if 2 * below(x) >= sum(counts))
