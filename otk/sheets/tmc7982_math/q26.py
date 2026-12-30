"""ข้อ 26 — Each even k below 50 counts (2k + 1) times and 50 counts 64 times: the factors 2 add up to 2526.

``check`` halves the product itself; last is the last index."""
from math import isqrt

PARAMS = {'last': 2563}
ANSWER = 2526
VARIANTS = [{'last': 2020}]


def solve(last=2563):
    top, total = isqrt(last), 0
    power = 2
    while power <= top:
        # multiples of this power of 2 among the roots
        total += sum(min((k + 1) ** 2 - 1, last) - k * k + 1 for k in range(power, top + 1, power))
        power *= 2
    return total


def check(last=2563):
    product = 1
    for n in range(1, last + 1):
        product *= isqrt(n)
    count = 0
    while product % 2 == 0:
        product //= 2
        count += 1
    return count
