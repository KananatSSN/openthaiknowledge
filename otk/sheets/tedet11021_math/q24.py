"""ข้อ 24 — The product less the difference: 126, then 882 − 119.

``check`` adds the numbers in rows; n is the first number."""
PARAMS = {'n': 24}
ANSWER = 763
VARIANTS = [{'n': 25}]


def solve(n=24):
    def f(a, b):
        return a * b - (a - b)


    assert (f(9, 3), f(8, 6), f(5, 5)) == (21, 46, 25)
    return f(f(n, 6), 7)


def check(n=24):
    # a times b − 1, and b more
    x = sum(n for _ in range(6 - 1)) + 6
    return sum(x for _ in range(7 - 1)) + 7

