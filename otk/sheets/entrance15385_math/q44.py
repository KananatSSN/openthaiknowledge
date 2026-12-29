"""ข้อ 44 — adding rows gives (a − 1)x₂ + 3x₃ = 1 and (a − 2)x₃ = −2: no solution for a = 1 or 2.

``check`` reduces the system for many a."""
from fractions import Fraction as F

PARAMS = {'b3': -1}
ANSWER = '1, 2'                                 # the values of a without a solution
VARIANTS = [{'b3': 1}, {'b3': F(2, 3)}]


def solve(b3=-1):
    k = F(b3) - 1                               # (a − 2)x₃ = k
    out = []
    if -3 * 1 != 0 and F(k, -1) * 3 != 1:       # a = 1: 3x₃ = 1 and −x₃ = k
        out.append('1')
    if k != 0:
        out.append('2')
    return ', '.join(out) or 'ไม่มี'


def check(b3=-1):
    bad = []
    for n in range(-20, 21):
        a = F(n, 2)
        M = [[F(1), F(-1), F(2), F(1)], [F(-1), a, F(1), F(0)], [F(1), F(-1), a, F(b3)]]
        r = 0
        for c in range(3):
            p = next((i for i in range(r, 3) if M[i][c]), None)
            if p is None:
                continue
            M[r], M[p] = M[p], M[r]
            for i in range(3):
                if i != r and M[i][c]:
                    q = M[i][c] / M[r][c]
                    M[i] = [x - q * y for x, y in zip(M[i], M[r])]
            r += 1
        if any(not any(row[:3]) and row[3] for row in M):
            bad.append(str(a))
    return ', '.join(bad) or 'ไม่มี'
