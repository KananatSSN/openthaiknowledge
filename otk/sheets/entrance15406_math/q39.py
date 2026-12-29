"""ข้อ 39 — A has two rows and one column, so it has no determinant.

``check`` works the products and sums out for several x and y."""
PARAMS = {'swap': False}                        # statement 2 has the vector (x, y) in place of (y, x)
ANSWER = '4'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return '2, 4' if swap else '4'


def check(swap=False):
    good = [True] * 5
    for x in (-1, 2, 3):
        for y in (0, 1, 5):
            A = [[2 * x + y], [4 * x + 3 * y]]
            p, q = (x, y) if swap else (y, x)
            square = len(A) == len(A[0])
            t = ([[2 * x + 1 * y], [4 * x + 3 * y]] == A, [[1 * p + 2 * q], [3 * p + 4 * q]] == A, [[2 * x + y], [3 * y + 4 * x]] == A, square, len(A) == 2 and len(A[0]) == 1 and not square)
            good = [g and v for g, v in zip(good, t)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if not g)
