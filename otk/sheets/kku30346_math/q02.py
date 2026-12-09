"""ข้อ 2 — √(2 + √3) = (1 + √3)/√2, so (1 + √3)/√(2 + √3) = √2.

The answer is the value. ``solve`` denests √(m + √q) = √x + √y (x + y = m, 4xy = q); ``check`` evaluates directly."""

PARAMS = {'num': (1, 3), 'den': (2, 3)}
ANSWER = 2 ** 0.5
VARIANTS = [{'den': (3, 5)}, {'num': (2, 3)}, {'num': (1, 8), 'den': (3, 8)}]
TOL = 1e-12


def solve(num=(1, 3), den=(2, 3)):
    import math
    m, q = den
    x = (m + math.sqrt(m * m - q)) / 2
    y = (m - math.sqrt(m * m - q)) / 2
    return (num[0] + math.sqrt(num[1])) / (math.sqrt(x) + math.sqrt(y))


def check(num=(1, 3), den=(2, 3)):
    import math
    return (num[0] + math.sqrt(num[1])) / math.sqrt(den[0] + math.sqrt(den[1]))
