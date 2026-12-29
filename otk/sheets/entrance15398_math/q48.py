"""ข้อ 48 — 11.88 is z = −1.2: the shares are 0.1151, 0.5 and 0.8849.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'cut': 11.88}
ANSWER = '4'
VARIANTS = [{'cut': 12.12}]
_O = {(1, 2, 3): '1', (2, 1, 3): '2', (2, 3, 1): '3', (3, 2, 1): '4'}


def _pick(w):
    return _O[tuple(sorted((1, 2, 3), key=lambda i: -w[i - 1]))]


def solve(cut=11.88):
    a = 0.3849 if cut > 12 else -0.3849
    return _pick((0.5 + a, 0.5, 0.5 - a))


def check(cut=11.88):
    def below(x):
        return (1 + erf((x - 12) / 0.1 / sqrt(2))) / 2
    return _pick((below(cut), 1 - below(12), 1 - below(cut)))
