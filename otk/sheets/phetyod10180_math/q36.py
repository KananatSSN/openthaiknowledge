"""ข้อ 36 — g(x) = (x − 1)² + 2(x − 1) + 3 = x² + 2, whose integral is 26/3 + 4 = 38/3.

``check`` uses Simpson's rule on g(f(x)); c is the constant."""
PARAMS = {'c': 3}
ANSWER = 38 / 3
VARIANTS = [{'c': 4}]


def solve(c=3):
    return 26 / 3 + 2 * (c - 1)


def check(c=3):
    def composite(x):
        return x * x + 2 * x + c
    # g on [1, 3] is the composite on [0, 2]
    return 2 / 6 * (composite(0) + 4 * composite(1) + composite(2))
