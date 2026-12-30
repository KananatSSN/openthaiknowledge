"""ข้อ 13 — x ≥ 0 is needed; then x = 0 or x² ≤ 2015, so x = 0, 1, …, 44: 45 numbers.

``check`` tests whole numbers; c is the 2020."""
PARAMS = {'c': 2020}
ANSWER = 45
VARIANTS = [{'c': 105}]


def solve(c=2020):
    return int((c - 5) ** 0.5) + 1


def check(c=2020):
    return sum(abs(x ** 3 + 5 * x) <= c * x for x in range(-3000, 3001))
