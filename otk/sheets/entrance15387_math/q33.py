"""ข้อ 33 — A is |x + 2| ≤ 1 without −2, so A ∩ B = {−3}.

``check`` tests whole numbers."""
PARAMS = {'top': -2}
ANSWER = -3
VARIANTS = [{'top': -1}]


def solve(top=-2):
    return max(n for n in (-3, -1) if n <= top)


def check(top=-2):
    return max(n for n in range(-100, top + 1) if n * n + 4 * n + 4 > 0 and 1 / (n * n + 4 * n + 4) ** 0.5 >= 1)
