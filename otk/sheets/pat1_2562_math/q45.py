"""ข้อ 45 — A = CB⁻¹, so B⁻¹v = C⁻¹w = (3, 4, 3) and v = B(3, 4, 3): 3a + 5 = 4a + 1, 4b + 15 = 5b + 2, 3c + 9 = 4c + 3.
a + b + c = 4 + 13 + 6 = 23.

v = (4a + 1, 5b + 2, 4c + 3), w = (1, −2, 3) and ``diag`` is the diagonal of C. ``check`` rebuilds A from the entries it
finds one row at a time and confirms Av = w."""
from fractions import Fraction

PARAMS = {'diag': (Fraction(1, 3), Fraction(-1, 2), 1), 'w': (1, -2, 3)}
ANSWER = 23
VARIANTS = [{'w': (1, -1, 2)}, {'w': (2, 1, 5)}, {'diag': (1, 1, Fraction(1, 2)), 'w': (1, 3, 1)}]


def solve(diag, w):
    p, q, r = (Fraction(x) / d for x, d in zip(w, diag))
    a = (2 * q - r - 1) / (4 - p)
    b = (3 * p + 2 * r - 2) / (5 - q)
    c = (-p + 3 * q - 3) / (4 - r)
    return a + b + c


def inverse(M):
    n = len(M)
    M = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)] for i, row in enumerate(M)]
    for i in range(n):
        k = next(r for r in range(i, n) if M[r][i] != 0)
        M[i], M[k] = M[k], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(n):
            if r != i:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    return [row[n:] for row in M]


def check(diag, w):
    t = [Fraction(x) / d for x, d in zip(w, diag)]
    matrix = lambda e: [[e[0], 2, -1], [3, e[1], 2], [-1, 3, e[2]]]
    target = lambda e: [4 * e[0] + 1, 5 * e[1] + 2, 4 * e[2] + 3]
    miss = lambda e, i: sum(x * y for x, y in zip(matrix(e)[i], t)) - target(e)[i]
    entries = []
    for i in range(3):
        at0, at1 = miss([0, 0, 0], i), miss([1, 1, 1], i)  # row i is linear in its own unknown
        entries.append(at0 / (at0 - at1))
    A = [[d * x for x in row] for d, row in zip(diag, inverse(matrix(entries)))]
    assert [sum(x * y for x, y in zip(row, target(entries))) for row in A] == list(w)
    return sum(entries)
