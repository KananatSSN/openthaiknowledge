"""ข้อ 5 — g′ = (x² + 2x)/(1 + x)² = 24/25.

``check`` takes a small quotient."""
PARAMS = {'at': 4}
ANSWER = 0.96
TOL = 1e-7
VARIANTS = [{'at': 1}, {'at': -3}]


def solve(at=4):
    return (at * at + 2 * at) / (1 + at) ** 2


def check(at=4):
    h = 1e-5
    return ((at + h) ** 2 / (1 + at + h) - (at - h) ** 2 / (1 + at - h)) / (2 * h)
