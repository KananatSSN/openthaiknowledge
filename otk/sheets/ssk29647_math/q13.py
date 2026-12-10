"""ข้อ 1.13 — A′ = (5 + 8, −2 − 4) = (13, −6); reflecting in x = −3 gives (−19, −6).

The answer is A″. ``check`` reflects by distance."""

PARAMS = {'A': (5, -2), 'v': (8, -4), 'line': -3}
ANSWER = (-19, -6)
VARIANTS = [{'line': 2}, {'v': (-4, 3)}, {'A': (0, 0)}]


def solve(A=(5, -2), v=(8, -4), line=-3):
    x, y = A[0] + v[0], A[1] + v[1]
    return (2 * line - x, y)


def check(A=(5, -2), v=(8, -4), line=-3):
    x, y = A[0] + v[0], A[1] + v[1]
    d = x - line
    return (line - d, y)
