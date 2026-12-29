"""ข้อ 28 — det A · det B = 12(−3 − a³) = −132 gives a = 2; A + B = [[1, 3], [2, 4]] has determinant −2.

``check`` tries whole numbers a and multiplies A by Bᵗ."""
PARAMS = {'d': -132}
ANSWER = -2
VARIANTS = [{'d': -48}, {'d': -360}, {'d': 60}]


def solve(d=-132):
    cube = -3 - d // 12
    (a,) = [n for n in range(-20, 21) if n ** 3 == cube]
    return 4 - a * (a * a - 1)


def check(d=-132):
    B = ((4, -1), (0, 3))
    for a in range(-20, 21):
        A = ((-3, a * a), (a, 1))
        M = [[sum(A[i][k] * B[j][k] for k in range(2)) for j in range(2)] for i in range(2)]
        if M[0][0] * M[1][1] - M[0][1] * M[1][0] == d:
            S = [[p + q for p, q in zip(r, s)] for r, s in zip(A, B)]
            return S[0][0] * S[1][1] - S[0][1] * S[1][0]
