"""ข้อ 4 — The product is ⁶√(a⁶b²) = |a|·∛b = 5·2.

``check`` takes the roots one by one."""
PARAMS = {'a': -5, 'b': 8}
ANSWER = 10
VARIANTS = [{'a': -3}]


def solve(a=-5, b=8):
    return abs(a) * round(b ** (1 / 3))


def check(a=-5, b=8):
    return (a ** 2 * b) ** (1 / 6) * (a ** 4 * b) ** (1 / 6)
