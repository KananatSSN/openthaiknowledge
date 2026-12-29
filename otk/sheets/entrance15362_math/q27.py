"""ข้อ 27 — the sum is [1/(1 − r)]·[1/(1 − rx)] with r = 1/2, so 2/(1 − x/2) = 16/7.

``check`` adds 200 terms and halves for x."""
from fractions import Fraction as F

PARAMS = {'r': F(1, 2), 'total': F(16, 7)}
ANSWER = 0.25
VARIANTS = [{'total': F(12, 7)}, {'r': F(1, 3), 'total': F(9, 5)}]


def solve(r=F(1, 2), total=F(16, 7)):
    return (1 - 1 / (total * (1 - r))) / r


def check(r=F(1, 2), total=F(16, 7)):
    r, total = float(r), float(total)

    def add(x):
        s, inner, power = 0, 0, 1
        for n in range(200):
            inner += x ** n
            s += inner * power
            power *= r
        return s
    lo, hi = -0.999, 0.999
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if add(x) < total else (lo, x)
    return lo
