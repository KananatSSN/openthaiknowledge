"""ข้อ 29 — The product is negative strictly between the zeros −b and a: −b < x < a.

The answer is the solution interval for the sample a, b. ``check`` scans hundredths."""

PARAMS = {'a': 2, 'b': 5}
ANSWER = (-5, 2)
VARIANTS = [{'a': 1}, {'b': 7}, {'a': 3, 'b': 4}]


def solve(a=2, b=5):
    return (-b, a)


def check(a=2, b=5):
    inside = [i for i in range(-1000, 1001) if (i / 100 - a) * (i / 100 + b) < 0]
    return ((inside[0] - 1) / 100, (inside[-1] + 1) / 100)
