"""ข้อ 5 — The left side is −4 + 2·4 = 4, so 3ᵃ = 4 and a = log₃ 4.

``check`` uses decimal logarithms and halves an interval."""
import math

PARAMS = {'num': 256, 'power': 625, 'k': 2}
ANSWER = math.log(4, 3)
VARIANTS = [{'num': 64}, {'power': 125}, {'k': 3}]


def solve(num=256, power=625, k=2):
    m = next(m for m in range(20) if 4 ** m == num)
    n = next(n for n in range(20) if 5 ** n == power)
    return math.log(k * n - m) / math.log(3)


def check(num=256, power=625, k=2):
    left = math.log10(num) / math.log10(0.25) + k * math.log10(power) / math.log10(5)
    lo, hi = -5.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 3 ** mid < left else (lo, mid)
    return lo
