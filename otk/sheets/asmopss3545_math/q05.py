"""ข้อ 5 — 3^(1/x) grows without bound as x → 0⁺, so the limit is 8/2.

``check`` evaluates the quotient at a small x."""
PARAMS = {'p': 8, 'q': 2}
ANSWER = 4
VARIANTS = [{'p': 6}]


def solve(p=8, q=2):
    return p / q


def check(p=8, q=2):
    t = 3 ** (1 / 0.01)
    return (1 + p * t) / (5 + q * t)
