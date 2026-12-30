"""ข้อ 28 — a divides 2548 = 2² · 7² · 13 and is larger than the remainder 7, so the least a is 13 and q = 196.

``check`` divides 2555 by every number; r is the 7."""
PARAMS = {'r': 7}
ANSWER = 196
VARIANTS = [{'r': 5}]


def solve(r=7):
    m = 2555 - r
    return m // next(a for a in range(r + 1, m + 1) if m % a == 0)


def check(r=7):
    return max(2555 // a for a in range(3, 2556) if 2555 % a == r)
