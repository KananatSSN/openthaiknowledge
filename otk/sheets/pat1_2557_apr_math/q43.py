"""ข้อ 43 — A + B = 14 in 5 ways. The three gaps are at least 3, 2, 1 with total C − F ≤ 8: (3,2,1), (4,2,1), (5,2,1), (4,3,1) leave
3 + 2 + 1 + 1 = 7 ways. 5·7 = 35.

14 is ``total``. ``check`` lists the digits."""
from itertools import product

PARAMS = {'total': 14}
ANSWER = 35
VARIANTS = [{'total': 10}, {'total': 18}, {'total': 5}]


def solve(total):
    pairs = 9 - abs(total - 10)
    ways = sum(max(0, 9 - x - y - z) for z in range(1, 9) for y in range(z + 1, 9) for x in range(y + 1, 9))
    return pairs * ways


def check(total):
    R = range(1, 10)
    pairs = sum(a + b == total for a, b in product(R, repeat=2))
    return pairs * sum(c - d > d - e > e - f > 0 for c, d, e, f in product(R, repeat=4))
