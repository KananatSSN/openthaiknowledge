"""ข้อ 124 — n/(n + 1) = 1 − 1/(n + 1) splits the sum into 1/20 and ln(4/5) + 1/5: 1/4 + ln(4/5).

``check`` adds the terms; b is the base 5."""
from math import log

PARAMS = {'b': 5}
ANSWER = 1 / 4 + log(4 / 5)
VARIANTS = [{'b': 3}]


def solve(b=5):
    return 1 / (b - 1) + log(1 - 1 / b)


def check(b=5):
    return sum(n / (n + 1) / b ** (n + 1) for n in range(1, 200))
