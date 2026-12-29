"""ข้อ 3 — h′(5) = f′(1) · ½ = 7/2.

``check`` takes a small quotient."""
PARAMS = {'at': 5}
ANSWER = 3.5
TOL = 1e-6
VARIANTS = [{'at': 3}, {'at': 9}]


def solve(at=5):
    return (2 * (at - 3) / 2 + 5) / 2


def check(at=5):
    def h(x):
        g = (x - 3) / 2
        return g * g + 5 * g + 2
    return (h(at + 1e-5) - h(at - 1e-5)) / 2e-5
