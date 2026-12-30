"""ข้อ 8 — 1 + 1 − 1 + 1 + 1.

``check`` computes f from its rules; k is the 100."""
PARAMS = {'k': 100}
ANSWER = 3
VARIANTS = [{'k': 44}]


def solve(k=100):
    while k % 2 == 0:
        k //= 2
    return 2 + (1 if k % 4 == 1 else -1)


def check(k=100):
    def f(v):
        return f(v // 2) if v % 2 == 0 else (-1) ** ((v + 1) // 2 + 1)
    return sum(f(v) for v in (5, 10, 11, 32, k))

