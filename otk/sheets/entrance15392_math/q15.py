"""ข้อ 15 — a sin x + bx cos x is odd and equals 3 − 4 = −1 at 2, so f(−2) = 1 + 4.

``check`` chooses b and works out a."""
from math import cos, sin

PARAMS = {'v': 3}
ANSWER = 5
VARIANTS = [{'v': 1}]


def solve(v=3):
    return 8 - v


def check(v=3):
    out = []
    for b in (-2, 0, 1.5):
        a = (v - 4 - 2 * b * cos(2)) / sin(2)
        out.append(a * sin(-2) + b * -2 * cos(-2) + 4)
    return out[0] if max(out) - min(out) < 1e-9 else None
