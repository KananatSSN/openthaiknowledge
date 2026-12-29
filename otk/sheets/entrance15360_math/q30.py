"""ข้อ 30 — x̄ = 2, ȳ = 7, Σ(x − x̄)(y − ȳ) = 13 and Σ(x − x̄)² = 4: Y = 3.25X + 0.5.

The answer is written as 'slope, intercept'. ``check`` solves the two normal equations."""
from fractions import Fraction

X, Y = (1, 2, 3, 2, 1, 3), (4, 7, 10, 8, 3, 10)
PARAMS = {'xs': X, 'ys': Y}
ANSWER = '3.25, 0.5'
VARIANTS = [{'ys': (4, 7, 10, 8, 4, 9)}, {'ys': (3, 6, 10, 8, 5, 10)}]


def text(m, c):
    return f'{float(m):g}, {float(c):g}'


def solve(xs=X, ys=Y):
    n = len(xs)
    mx, my = Fraction(sum(xs), n), Fraction(sum(ys), n)
    m = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return text(m, my - m * mx)


def check(xs=X, ys=Y):
    # Σy = mΣx + nc and Σxy = mΣx² + cΣx
    n, a, b = len(xs), sum(xs), sum(x * x for x in xs)
    p, q = sum(ys), sum(x * y for x, y in zip(xs, ys))
    det = a * a - n * b
    return text(Fraction(p * a - n * q, det), Fraction(a * q - b * p, det))
