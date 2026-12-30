"""ข้อ 26 — n divides 2548 = 2² · 7² · 13 and n > 7: 5586 − (1 + 2 + 4 + 7) = 5572.

``check`` divides 2555 by every number; r is the remainder."""
PARAMS = {'r': 7}
ANSWER = 5572
VARIANTS = [{'r': 5}]


def solve(r=7):
    m = 2555 - r
    small = [d for d in range(1, int(m ** 0.5) + 1) if m % d == 0]
    return sum(d for d in set(small) | {m // d for d in small} if d > r)


def check(r=7):
    return sum(n for n in range(1, 2556) if 2555 % n == r)
