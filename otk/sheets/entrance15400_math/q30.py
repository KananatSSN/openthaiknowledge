"""ข้อ 30 — 2x − 1 = (x + 3)/1000 gives x = 1003/1999 = 0.50175…, which is 0.502 to three places. (The key has 0.501.)

``check`` bisects on the logarithms and takes the nearest option."""
from math import log10

PARAMS = {'d': 3}                               # log(x + 3) − d
ANSWER = '2'
VARIANTS = [{'d': 5}]
_O = (0.501, 0.502, 0.5, 0.499)


def solve(d=3):
    p = 10 ** d
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == round((p + 3) / (2 * p - 1), 3))


def check(d=3):
    lo, hi = 0.5 + 1e-12, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if log10(2 * x - 1) < log10(x + 3) - d else (lo, x)
    return str(min(range(1, 5), key=lambda i: abs(_O[i - 1] - lo)))
