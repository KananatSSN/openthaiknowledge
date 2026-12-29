"""ข้อ 15 — 2A⁻¹ = −[[4, 2], [3, 1]] times Bᵗ = [[−1, 2], [1, 1]].

``check`` tests which option Y gives AY = 2Bᵗ."""
PARAMS = {'flip': True}                         # Bᵗ; False: B
ANSWER = '1'
VARIANTS = [{'flip': False}]
_O = (((2, -10), (2, -7)), ((2, -10), (2, 7)), ((5, 2), (6, 6)), ((-5, -2), (6, 6)))


def solve(flip=True):
    B = ((-1, 2), (1, 1)) if flip else ((-1, 1), (2, 1))
    M = ((-4, -2), (-3, -1))
    Y = tuple(tuple(sum(M[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == Y) or 'ไม่มี'


def check(flip=True):
    B = ((-1, 1), (2, 1))
    goal = tuple(tuple(2 * (B[j][i] if flip else B[i][j]) for j in range(2)) for i in range(2))
    A = ((1, -2), (-3, 4))
    return ', '.join(str(i) for i, Y in enumerate(_O, 1)
                     if tuple(tuple(A[r][0] * Y[0][c] + A[r][1] * Y[1][c] for c in range(2)) for r in range(2)) == goal) or 'ไม่มี'
