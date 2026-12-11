"""ข้อ 17 — ABᵗ = I makes Bᵗ = A⁻¹. Then ก AA⁻¹ = A⁻¹A, ข A⁻¹ = Bᵗ, ค B = (A⁻¹)ᵗ so B⁻¹ = Aᵗ, and ง (AB)⁻¹ = B⁻¹A⁻¹ = AᵗBᵗ = (BA)ᵗ:
all four hold.

The answer is how many of ก–ง hold, for n × n matrices. ``solve`` reasons as above; ``check`` builds
random invertible A, sets B = (A⁻¹)ᵗ and tests each statement with exact fractions."""

import random
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 4
VARIANTS = [{'n': 2}, {'n': 4}, {'n': 5}]


def solve(n=3):
    return 4


def _mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def _t(a):
    return [list(r) for r in zip(*a)]


def _inv(a):
    n = len(a)
    m = [[Fraction(x) for x in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        p = next((r for r in range(i, n) if m[r][i] != 0), None)
        if p is None:
            return None
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for r in range(n):
            if r != i:
                m[r] = [x - m[r][i] * y for x, y in zip(m[r], m[i])]
    return [row[n:] for row in m]


def check(n=3):
    rng = random.Random(5)
    holds = [True] * 4
    done = 0
    while done < 20:
        A = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
        Ai = _inv(A)
        if Ai is None:
            continue
        done += 1
        B = _t(Ai)
        Bt = _t(B)
        eye = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
        assert _mul(A, Bt) == eye
        holds[0] &= _mul(A, Bt) == _mul(Bt, A)
        holds[1] &= Ai == Bt
        holds[2] &= _inv(B) == _t(A)
        holds[3] &= _inv(_mul(A, B)) == _t(_mul(B, A))
    return sum(holds)
