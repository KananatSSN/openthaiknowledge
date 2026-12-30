"""ข้อ 20 — 45 × 43 = 1,935.

``check`` tries the digits; s is the second row."""
from itertools import product

PARAMS = {'s': 180}
ANSWER = 20
VARIANTS = [{'s': 225}]


def solve(s=180):
    a = next(d for d in range(10) if 3 * d % 10 == 5)
    b = s // 45
    first, total = 45 * 3, 45 * (10 * b + 3)
    return a + b + first // 100 + total // 1000 + total // 100 % 10


def check(s=180):
    for a, b in product(range(10), repeat=2):
        x = 40 + a
        if x * 3 % 100 == 35 and x * b == s:
            t = str(x * (10 * b + 3))
            return a + b + int(str(x * 3)[0]) + int(t[0]) + int(t[1])
    return None

