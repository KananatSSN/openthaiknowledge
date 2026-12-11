"""ข้อ 4 — (a⃗ × c⃗) is perpendicular to a⃗ and c⃗, so only b⃗ survives: (a⃗ × c⃗) · b⃗ = −a⃗ · (b⃗ × c⃗) = −(6 − 2 − 1) = −3.

The answer is (a⃗ × c⃗) · (a⃗ + b⃗ + c⃗). ``check`` builds explicit b⃗, c⃗ with b⃗ × c⃗ = n⃗ and computes directly."""

from fractions import Fraction

PARAMS = {'a': (2, -1, 1), 'n': (3, 2, -1)}
ANSWER = -3
VARIANTS = [{'a': (1, 1, 1)}, {'n': (1, 0, 2)}, {'a': (0, 4, -2), 'n': (2, -3, 5)}]


def _cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def _dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def solve(a=(2, -1, 1), n=(3, 2, -1)):
    return -_dot(a, n)


def check(a=(2, -1, 1), n=(3, 2, -1)):
    # b ⊥ n, then c = (n × b)/|b|² gives b × c = n
    b = next(v for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if _dot(_cross(v, n), _cross(v, n)))
    b = _cross(b, n)
    bb = _dot(b, b)
    c = tuple(Fraction(x, bb) for x in _cross(n, b))
    assert _cross(b, c) == tuple(n)
    s = tuple(x + y + z for x, y, z in zip(a, b, c))
    return _dot(_cross(a, c), s)
