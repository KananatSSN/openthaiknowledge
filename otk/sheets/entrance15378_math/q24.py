"""ข้อ 24 — 4t² − 9t + 2 = 0 gives 2ˣ = 2 or 1/4, A = {1, −2}; (x + 1)(x − 2) = 4 with x > 2 gives B = {3}.

``check`` tries every quarter in both equations."""
from math import log

PARAMS = {'s': 9}
ANSWER = '3'
VARIANTS = [{'s': 32.25}]


def _pick(A, B):
    true = (A <= B, B <= A, not A & B, len(A) == len(B))
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t)


def solve(s=9):
    root = (s * s / 4 - 8) ** 0.5
    return _pick({round(log((s / 2 + k * root) / 4) / log(2), 6) for k in (1, -1)}, {(1 + 25 ** 0.5) / 2})


def check(s=9):
    A = {k / 4 for k in range(-80, 81) if abs(2 ** (k / 2 + 1) - s * 2 ** (k / 4 - 1) + 1) < 1e-9}
    lo, hi = 2 + 1e-9, 50.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if log(x + 1) + log(x - 2) < log(4) else (lo, x)
    return _pick(A, {round(lo, 6)})
