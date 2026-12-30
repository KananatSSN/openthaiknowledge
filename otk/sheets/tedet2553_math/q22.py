"""ข้อ 22 — 3377 = 17 + 16 · 210.

``check`` tries every A and B; k is the factor 2 of A."""
from math import prod

PARAMS = {'k': 2}
ANSWER = 13
VARIANTS = [{'k': 3}]


def solve(k=2):
    n = next(n for n in range(17, 10000, 210) if n > 1000 and n // 100 % 11 == 0 and n % 100 % 11 == 0)
    return k * (n // 1000) + n % 10


def check(k=2):
    small = [p for p in range(2, 10) if all(p % d for d in range(2, p))]
    out = [k * a + b for a in range(1, 10) for b in range(10) if (1100 * a + 11 * b - sum(small)) % prod(small) == 0]
    return out[0] if len(out) == 1 else None

