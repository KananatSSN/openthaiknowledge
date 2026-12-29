"""ข้อ 23 — with t = log₃ x < 0: t² + 3t/2 = 1 gives t = 1/2 or −2, and only −2 fits.

``check`` tests quarters for t in the printed equation."""
from math import sqrt

PARAMS = {'k': 1.5, 'c': 1}                     # log₃ √27 = 1.5; √(1 + k/t) · t + c = 0
ANSWER = 1
VARIANTS = [{'c': -1.5, 'k': 0}, {'c': 0, 'k': -1.5}, {'k': 0, 'c': 0}]


def solve(k=1.5, c=1):
    if c == 0:
        return 1 if k else 0                    # only t = −k
    r = sqrt(k * k + 4 * c * c)
    return sum(t * -c > 0 and 1 + k / t >= 0 for t in {(-k + r) / 2, (-k - r) / 2} if t)


def check(k=1.5, c=1):
    good = 0
    for i in range(-80, 81):
        t = i / 4
        if t and 1 + k / t >= 0:
            good += abs(sqrt(1 + k / t) * t + c) < 1e-9
    return good
