"""ข้อ 1.33 — last year W + M = 1500 and 0.95W + 1.05M = 1515 give W = 600, so 570 women this year.

The answer is this year's women. ``check`` tries last year's split."""

from fractions import Fraction

PARAMS = {'now': 1515, 'up': 15, 'pw': 5, 'pm': 5}
ANSWER = 570
VARIANTS = [{'now': 1530, 'up': 30}, {'up': 25, 'now': 1525}, {'now': 1010, 'up': 10}]


def solve(now=1515, up=15, pw=5, pm=5):
    last = now - up
    W = Fraction(last * (100 + pm) - 100 * now, pm + pw)
    v = W * (100 - pw) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(now=1515, up=15, pw=5, pm=5):
    last = now - up
    for W in range(0, last + 1):
        M = last - W
        if Fraction(W * (100 - pw) + M * (100 + pm), 100) == now:
            v = Fraction(W * (100 - pw), 100)
            return int(v) if v.denominator == 1 else float(v)
    return None
