"""ข้อ 15 — 8 + 2 + 5 − 1 = 14.

``check`` works with the change each turned sign makes; r is the 14."""
from itertools import product

PARAMS = {'r': 14}
ANSWER = 2
VARIANTS = [{'r': 16}]


def solve(r=14):
    best = 9
    for a, b, c in product((1, -1), repeat=3):
        if 8 + 2 * a + 5 * b + c == r:
            best = min(best, (a == 1) + (b == -1) + (c == -1))
    return best


def check(r=14):
    # turning a sign changes the result 12 by +4, −10 or −2
    return min(bin(m).count('1') for m in range(8) if 12 + sum(d for k, d in enumerate((4, -10, -2)) if m >> k & 1) == r)

