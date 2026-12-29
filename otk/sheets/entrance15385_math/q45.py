"""ข้อ 45 — det(2A + Aᵗ) = 55 and det A = 7, so 7x² + 24x − 55 = 0.

``check`` multiplies the matrix out and tests sevenths."""
from fractions import Fraction as F

PARAMS = {'A': ((2, -1), (1, 3))}
ANSWER = '-5, 11/7'
VARIANTS = [{'A': ((1, 0), (0, -5))}]


def solve(A=((2, -1), (1, 3))):
    (a, b), (c, d) = A
    k = F(9 * a * d - (2 * b + c) * (2 * c + b), a * d - b * c)
    # x² + 24x/7 = k
    r = (F(144, 49) + k)
    root = F(round((r.numerator) ** 0.5), round(r.denominator ** 0.5))
    if root * root != r:
        return 'ไม่มี'
    return f'{F(-12, 7) - root}, {F(-12, 7) + root}'


def check(A=((2, -1), (1, 3))):
    (a, b), (c, d) = A
    e = a * d - b * c
    inv = ((F(d, e), F(-b, e)), (F(-c, e), F(a, e)))
    S = ((3 * a, 2 * b + c), (2 * c + b, 3 * d))
    P = [[sum(S[i][k] * inv[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    goal = P[0][0] * P[1][1] - P[0][1] * P[1][0]
    xs = [F(n, 7) for n in range(-200, 201)]
    return ', '.join(str(x) for x in xs if x * (x + 3) + x * F(3, 7) == goal) or 'ไม่มี'
