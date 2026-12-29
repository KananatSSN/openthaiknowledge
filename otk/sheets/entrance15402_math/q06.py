"""ข้อ 6 — (i + 1)(i + 4) = 3 + 5i and (i + 2)(i + 3) = 5 + 5i; the product with i is −40 − 10i, and 10/(−40 − 10i) = (−4 + i)/17.

``check`` multiplies with whole numbers and tests the options."""
PARAMS = {'top': 10}
ANSWER = '1'
VARIANTS = [{'top': -10}]
_O = ((-4, 1), (4, -1), (-5, -5), (5, 5), (4, -5))     # over 17


def solve(top=10):
    z = top / (1j * (3 + 5j) * (5 + 5j)) * 17
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if abs(z - complex(a, b)) < 1e-9)


def check(top=10):
    x, y = 0, 1                                 # x + yi, starting at i
    for k in range(1, 5):
        x, y = k * x - y, k * y + x             # times (k + i)
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if (a * x - b * y, a * y + b * x) == (17 * top, 0))
