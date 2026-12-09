"""ข้อ 30 — C(−2, −3) reflected back in the y-axis is B(2, −3), so the shift is B − A = (1, −7) = N − M and M = (−3 − 1, 5 + 7) = (−4, 12).

The answer is M. ``check`` searches integer points M."""

PARAMS = {'N': (-3, 5), 'A': (1, 4), 'C': (-2, -3)}
ANSWER = (-4, 12)
VARIANTS = [{'N': (0, 0)}, {'C': (1, -2)}, {'A': (3, 3), 'N': (2, 5)}]


def solve(N=(-3, 5), A=(1, 4), C=(-2, -3)):
    B = (-C[0], C[1])
    v = (B[0] - A[0], B[1] - A[1])
    return N[0] - v[0], N[1] - v[1]


def check(N=(-3, 5), A=(1, 4), C=(-2, -3)):
    for mx in range(-50, 51):
        for my in range(-50, 51):
            B = (A[0] + N[0] - mx, A[1] + N[1] - my)
            if (-B[0], B[1]) == C:
                return mx, my
    return None
