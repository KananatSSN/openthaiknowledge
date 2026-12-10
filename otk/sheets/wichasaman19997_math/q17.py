"""ข้อ 17 — ABᵗ = 2I makes A⁻¹ = Bᵗ/2, so (x, y, z)ᵗ = Bᵗ(−1, 5, 3)ᵗ/2 and x = (2·(−1) + 1·5 + 3·3)/2 = 6.

The answer is x. ``check`` builds A = 2(Bᵗ)⁻¹ by Gauss–Jordan and solves A(x, y, z)ᵗ = rhs by elimination."""

from fractions import Fraction

PARAMS = {'B': ((2, 1, 2), (1, 1, -1), (3, 2, -2)), 'rhs': (-1, 5, 3), 'k': 2}
ANSWER = 6
VARIANTS = [{'rhs': (1, 1, 1)}, {'k': 3}, {'B': ((1, 2, 0), (0, 1, 3), (2, 0, 1)), 'rhs': (4, -2, 5)}]


def solve(B=PARAMS['B'], rhs=(-1, 5, 3), k=2):
    return Fraction(sum(B[i][0] * rhs[i] for i in range(3)), k)


def _gauss(m, cols):
    m = [[Fraction(x) for x in row] for row in m]
    n = len(m)
    for i in range(n):
        p = next(r for r in range(i, n) if m[r][i] != 0)
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for r in range(n):
            if r != i:
                m[r] = [x - m[r][i] * y for x, y in zip(m[r], m[i])]
    return [row[n:n + cols] for row in m]


def check(B=PARAMS['B'], rhs=(-1, 5, 3), k=2):
    bt = [[B[j][i] for j in range(3)] for i in range(3)]
    inv = _gauss([bt[i] + [int(i == j) for j in range(3)] for i in range(3)], 3)
    A = [[k * x for x in row] for row in inv]
    sol = _gauss([A[i] + [rhs[i]] for i in range(3)], 1)
    return sol[0][0]
