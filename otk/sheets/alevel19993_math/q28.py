"""ข้อ 28 — f(1) = 2, then f(2·2) = f(4) = 7, so g(1) = 3·7 + 1 = 22.

``f`` lists f(1) to f(5). ``check`` follows the arrows backwards."""

PARAMS = {'f': (2, 3, 5, 7, 9), 'k': 3}
ANSWER = 22
VARIANTS = [{'f': (1, 3, 5, 7, 9)}, {'k': 5}, {'f': (2, 3, 5, 8, 9), 'k': 4}]


def solve(f=(2, 3, 5, 7, 9), k=3):
    return k * f[2 * f[0] - 1] + 1


def check(f=(2, 3, 5, 7, 9), k=3):
    F = dict(enumerate(f, 1))
    y, = [F[t] for t in F if t == F[1] + F[1]]
    return sum([y] * k, 1)
