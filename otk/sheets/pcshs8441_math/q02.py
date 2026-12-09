"""ข้อ 2 — multiples of ค.ร.น.(2, 3, 7) = 42 with remainder 6 on division by 12: the least three-digit one is 126.

The answer is k. ``check`` tries every three-digit number."""

PARAMS = {'divs': (2, 3, 7), 'm': 12, 'r': 6}
ANSWER = 126
VARIANTS = [{'r': 0}, {'divs': (2, 3, 5)}, {'m': 8, 'r': 2}]


def solve(divs=(2, 3, 7), m=12, r=6):
    import math
    L = math.lcm(*divs)
    k = (100 + L - 1) // L * L
    while k % m != r:
        k += L
    return k if k < 1000 else None


def check(divs=(2, 3, 7), m=12, r=6):
    return next((k for k in range(100, 1000) if all(k % d == 0 for d in divs) and k % m == r), None)
