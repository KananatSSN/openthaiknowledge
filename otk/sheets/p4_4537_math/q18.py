"""ข้อ 18 — in rectangle ABCD, AD is opposite BC, so AD = 5 cm (option 3).

The answer is the length of AD. ``check`` places the rectangle on axes and measures AD."""

PARAMS = {'ab': 6, 'bc': 5}
ANSWER = 5
VARIANTS = [{'bc': 4}, {'ab': 9}, {'ab': 3, 'bc': 7}]


def solve(ab=6, bc=5):
    return bc


def check(ab=6, bc=5):
    A, B = (0, 0), (ab, 0)
    C = (ab, bc)
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    return abs(D[1] - A[1]) + abs(D[0] - A[0])
