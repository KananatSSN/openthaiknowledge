"""ข้อ 27 — f′ = (x + 1)(x − 1)(x − 2), so two critical points have c > 0; the signs of f at −1, 1, 2 count the crossings.

``check`` counts sign changes of f′ and f on a grid."""
PARAMS = {'k': -1 / 3}
ANSWER = '2, 2'
VARIANTS = [{'k': -1}, {'k': 3}]


def _f(x, k):
    return x ** 4 / 4 - 2 * x ** 3 / 3 - x * x / 2 + 2 * x + k


def solve(k=-1 / 3):
    path = [1] + [1 if _f(x, k) > 0 else -1 for x in (-1, 1, 2)] + [1]
    return f'2, {sum(p != q for p, q in zip(path, path[1:]))}'


def check(k=-1 / 3):
    xs = [-10 + 0.00317 * i for i in range(6400)]
    slope = [x ** 3 - 2 * x * x - x + 2 for x in xs]
    a = sum(p * q < 0 and x > 0 for x, p, q in zip(xs, slope, slope[1:]))
    v = [_f(x, k) for x in xs]
    return f'{a}, {sum(p * q < 0 for p, q in zip(v, v[1:]))}'
