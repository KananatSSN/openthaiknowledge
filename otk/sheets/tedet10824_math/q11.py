"""ข้อ 11 — Divides by x − 2 twice: 2, 13, 24.

``check`` compares values of the two forms; k is the constant 6."""
PARAMS = {'k': 6}
ANSWER = 624
VARIANTS = [{'k': 9}]


def solve(k=6):
    c = 2 * 4 + 5 * 2 + k
    b = 4 * 2 + 5
    return 2 * b * c


def check(k=6):
    out = [2 * b * c for b in range(60) for c in range(60) if all(2 * x * x + 5 * x + k == 2 * (x - 2) ** 2 + b * (x - 2) + c for x in range(-3, 6))]
    return out[0] if len(out) == 1 else None

