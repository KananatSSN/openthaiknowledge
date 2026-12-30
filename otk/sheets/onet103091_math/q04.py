"""ข้อ 4 — lcm(25, 40) = 200 minutes after 6.00 is 9.20. The answer is the pair (hour, minute).

``check`` goes on minute by minute; b is the 40."""
from math import lcm

PARAMS = {'b': 40}
ANSWER = (9, 20)
VARIANTS = [{'b': 30}]


def solve(b=40):
    return divmod(360 + lcm(25, b), 60)


def check(b=40):
    h, m, k = 6, 0, 0
    while k == 0 or k % 25 or k % b:
        k, m = k + 1, m + 1
        if m == 60:
            h, m = h + 1, 0
    return (h, m)

