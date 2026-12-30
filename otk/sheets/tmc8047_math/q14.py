"""ข้อ 14 — x⁴ − (3x − 2)² = (x² + 3x − 2)(x² − 3x + 2) = (x² + 3x − 2)(x − 1)(x − 2).

``check`` compares values; sign is the sign of the middle term 12x."""
PARAMS = {'sign': 1}
ANSWER = 5
VARIANTS = [{'sign': -1}]
OPTIONS = {1: ((2, 3, 1), (-1, 1), (2, 1)), 2: ((-2, -3, 1), (-1, 1), (-2, 1)), 3: ((-2, 3, 1), (1, 1), (2, 1)),
           4: ((2, -3, 1), (-1, 1), (-2, 1)), 5: ((-2, 3, 1), (-1, 1), (-2, 1))}


def solve(sign=1):
    for k, factors in OPTIONS.items():
        out = [1]
        for f in factors:
            new = [0] * (len(out) + len(f) - 1)
            for i, a in enumerate(out):
                for j, b in enumerate(f):
                    new[i + j] += a * b
            out = new
        if out == [-4, 12 * sign, -9, 0, 1]:
            return k
    return 'ไม่มี'


def check(sign=1):
    for k, factors in OPTIONS.items():
        good = True
        for x in range(-6, 7):
            value = 1
            for f in factors:
                value *= sum(c * x ** i for i, c in enumerate(f))
            good &= value == x ** 4 - 4 + 12 * sign * x - 9 * x * x
        if good:
            return k
    return 'ไม่มี'

