"""ข้อ 13 — (x² + 2)² + 5 is at least 9, so its square is at least 81 and never 63: no solution.

``check`` counts the changes of sign; right is the 63."""
PARAMS = {'right': 63}
ANSWER = 0
VARIANTS = [{'right': 100}]


def solve(right=63):
    inner = right ** 0.5 - 5
    square = inner ** 0.5 - 2 if inner >= 0 else -1
    return 0 if square < 0 else 1 if square == 0 else 2


def check(right=63):
    def f(x):
        return ((x * x + 2) ** 2 + 5) ** 2 - right
    values = [f(-10 + 0.0107 * k) for k in range(1900)]
    return sum(a * b < 0 for a, b in zip(values, values[1:]))

