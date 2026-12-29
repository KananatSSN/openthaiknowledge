"""ข้อ 11 — (x² − 1)(x² − 4) = 0 has roots ±1 and ±2, with product 4.

x⁴ + c = sx². ``check`` finds the integer roots."""

PARAMS = {'c': 4, 's': 5}
ANSWER = 4
VARIANTS = [{'c': 36, 's': 13}, {'c': 9, 's': 10}, {'c': 100, 's': 29}]


def solve(c=4, s=5):
    return c


def check(c=4, s=5):
    roots = [x for x in range(-20, 21) if x ** 4 + c == s * x * x]
    assert len(roots) == 4
    product = 1
    for x in roots:
        product *= x
    return product
