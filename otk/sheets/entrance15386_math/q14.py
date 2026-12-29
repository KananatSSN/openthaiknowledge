"""ข้อ 14 — −3y = −6 and 2xy = 4 give y = 2 and x = 1; C₃₃ = 8x + 3y.

``check`` tries whole x and y."""
PARAMS = {'c21': -6, 'c23': 4}
ANSWER = 14
VARIANTS = [{'c23': 8}, {'c21': -3}]


def solve(c21=-6, c23=4):
    y = c21 / -3
    return 8 * c23 / (2 * y) + 3 * y


def check(c21=-6, c23=4):
    def cof(M, i, j):
        m = [[M[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
        return (-1) ** (i + j) * (m[0][0] * m[1][1] - m[0][1] * m[1][0])
    out, = [cof(M, 2, 2) for x in range(-20, 21) for y in range(-20, 21) for M in (((x, y, 4), (-3, 8, 0), (x, -y, -1)),)
            if (cof(M, 1, 0), cof(M, 1, 2)) == (c21, c23)]
    return out
