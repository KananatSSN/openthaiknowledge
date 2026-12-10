"""Small finite rings for brute-force checks: Z_n and the 2×2 matrices over Z_p."""

from itertools import product


def ring(name):
    """(elements, add, mul, zero, one)."""
    if name.startswith("Z"):
        n = int(name[1:])
        return list(range(n)), (lambda a, b: (a + b) % n), (lambda a, b: a * b % n), 0, 1 % n
    p = int(name[-1])                                     # "M2Zp"
    els = [((a, b), (c, d)) for a, b, c, d in product(range(p), repeat=4)]

    def add(x, y):
        return tuple(tuple((x[i][j] + y[i][j]) % p for j in range(2)) for i in range(2))

    def mul(x, y):
        return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))

    return els, add, mul, ((0, 0), (0, 0)), ((1, 0), (0, 1))
