"""ข้อ 1 — S = {−1, 0, 1}, and x²(1 − x²) = 0 has the same three roots.

``check`` lists the sets over whole numbers, which hold every real root here; c is the 1 in x³ − cx."""
PARAMS = {'c': 1}
ANSWER = '1'
VARIANTS = [{'c': 0}]


def solve(c=1):
    # c = 0: S = {0}, which is the real root of x³ − x = −2x
    return '1' if c == 1 else '2'


def check(c=1):
    xs = range(-50, 51)
    S = {x for x in xs if x ** 3 - c * x == 0}
    options = {'1': {x for x in xs if x ** 2 - x ** 4 == 0}, '2': {x for x in xs if x ** 3 - x == -2 * x},
               '3': {x for x in xs if x ** 2 - 1 == 0}, '4': {x for x in xs if x ** 2 + 1 == -2 * x}}
    return ', '.join(k for k, v in options.items() if v == S)
