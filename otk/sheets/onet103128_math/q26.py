"""ข้อ 26 — p is 7 or −3 and q is 8 or −10, so the greatest p − 2q is 7 + 20 = 27.

``check`` tries whole numbers."""
import math

PARAMS = {'p_square': 25, 'q_square': 81, 'times': 2}
ANSWER = 27
VARIANTS = [{'q_square': 49}, {'times': 3}]


def solve(p_square=25, q_square=81, times=2):
    return 2 + math.isqrt(p_square) + times * (1 + math.isqrt(q_square))


def check(p_square=25, q_square=81, times=2):
    span = range(-60, 61)
    return max(p - times * q for p in span if (p - 2) ** 2 == p_square for q in span if (q + 1) ** 2 == q_square)
