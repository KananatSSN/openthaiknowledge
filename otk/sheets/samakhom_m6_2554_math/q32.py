"""ข้อ 32 — 0.10 ≤ sin x < 0.11 puts cos x above 0.9939 and at most 0.99499: 0.993… or 0.994….

``p`` is the 10 of 0.10…. The answer lists (m, n, k). ``solve`` uses the two ends; ``check`` runs through values of sin x."""
import math

PARAMS = {'p': 10}
ANSWER = ((9, 9, 3), (9, 9, 4))
VARIANTS = [{'p': 20}, {'p': 30}, {'p': 50}]


def solve(p):
    # whole numbers t with t ≤ 1000 cos x < t + 1; 1000 cos x = √(10⁶ − (10p)²)
    high, low = math.isqrt(10 ** 6 - 100 * p * p), math.isqrt(10 ** 6 - 100 * (p + 1) ** 2)
    return tuple((t // 100, t // 10 % 10, t % 10) for t in range(low, high + 1))


def check(p):
    seen = set()
    for k in range(20000):
        x = math.asin((p + k / 20000) / 100)
        seen.add(tuple(int(d) for d in f'{math.cos(x):.12f}'[2:5]))
    return tuple(sorted(seen))
