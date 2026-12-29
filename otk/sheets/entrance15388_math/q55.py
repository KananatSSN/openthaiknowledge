"""ข้อ 55 — a + b = 10 and a² + b² = 58: 3 and 7.

``check`` tries quarters."""
PARAMS = {'var': 5}
ANSWER = 4
VARIANTS = [{'var': 7.5}, {'var': 11}]


def solve(var=5):
    return (2 * (4 * (var + 16) - 26) - 100) ** 0.5


def check(var=5):
    for i in range(4, 80):
        a, b = i / 4, 10 - i / 4
        if a < b and sum((x - 4) ** 2 for x in (5, a, b, 1)) / 4 == var:
            return b - a
