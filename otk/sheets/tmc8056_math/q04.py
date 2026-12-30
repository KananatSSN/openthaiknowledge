"""ข้อ 4 — (x − 1)²(x + 1) over (x − 1)(x² + 1): x = 1 is not allowed, so only x = −1.

``check`` tests exact values and sign changes on a net; d is the last constant −1 of the denominator."""
PARAMS = {'d': -1}
ANSWER = 1
VARIANTS = [{'d': 1}]


def solve(d=-1):
    return sum(1 - 1 + x + d != 0 if x == 1 else x ** 3 - x * x + x + d != 0 for x in (1, -1))


def check(d=-1):
    xs = [k / 16 for k in range(-160, 161)]
    zeros = {x for x in xs if x ** 3 - x * x - x + 1 == 0}
    top = [x ** 3 - x * x - x + 1 for x in xs]
    assert sum(a * b < 0 for a, b in zip(top, top[1:])) == 0          # no zero between the points
    return sum(x ** 3 - x * x + x + d != 0 for x in zeros)
