"""ข้อ 62 — The remainder −3 + 4a + 6b + 5 = 4 gives 2a + 3b = 1, so the g.c.d. divides 1.

``check`` searches integer pairs; r is the remainder."""
from math import gcd

PARAMS = {'r': 4}
ANSWER = 1
VARIANTS = [{'r': 2}]


def solve(r=4):
    # 2a + 3b = (r − 2)/2: a multiple of the g.c.d.; r = 2 gives the pairs (3t, −2t), whose g.c.d. varies
    half = (r - 2) // 2
    return 1 if half in (1, -1) else 'ไม่คงที่'


def check(r=4):
    found = {gcd(a, b) for a in range(-30, 31) for b in range(-30, 31)
             if (a, b) != (0, 0) and 3 * (-1) ** 3 + 4 * a - 6 * b * (-1) + 5 == r}
    return found.pop() if len(found) == 1 else 'ไม่คงที่'
