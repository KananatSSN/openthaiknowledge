"""ข้อ 16 — 10² + 9².

``check`` counts the squares; n is the number of the picture."""
PARAMS = {'n': 10}
ANSWER = 181
VARIANTS = [{'n': 12}]


def solve(n=10):
    return n * n + (n - 1) * (n - 1)


def check(n=10):
    return sum(abs(x) + abs(y) < n for x in range(-n, n + 1) for y in range(-n, n + 1))

