"""ข้อ 28 — A 3 × 1 matrix times a 1 × 3 matrix is 3 × 3, with the rows 3B, 2B and 4B.

``check`` multiplies by the rule for rows and columns."""
PARAMS = {'order': 'AB'}
ANSWER = '5'
VARIANTS = [{'order': 'BA'}]
_A, _B = ((3,), (2,), (4,)), ((-1, 6, 7),)
_O = ([[37]], [[-3, 12, 28]], [[-3], [12], [28]], [[-3, -2, -4], [18, 12, 24], [21, 14, 28]], [[-3, 18, 21], [-2, 12, 14], [-4, 24, 28]])


def solve(order='AB'):
    if order == 'BA':
        return str(_O.index([[-3 + 12 + 28]]) + 1)
    return str(_O.index([[a * b for b in _B[0]] for a, in _A]) + 1)


def check(order='AB'):
    P, Q = (_A, _B) if order == 'AB' else (_B, _A)
    M = [[sum(P[i][k] * Q[k][j] for k in range(len(Q))) for j in range(len(Q[0]))] for i in range(len(P))]
    return str(_O.index(M) + 1)
