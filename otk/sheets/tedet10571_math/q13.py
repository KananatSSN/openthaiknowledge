"""ข้อ 13 — B fills 20 squares, so a square is 200 persons; A lacks 3 squares.

``check`` fills the hidden bar; n is the 4000."""
PARAMS = {'n': 4000}
ANSWER = 600
VARIANTS = [{'n': 5000}]


def solve(n=4000):
    return 3 * n // 20


def check(n=4000):
    A, B = [3, 5, 8, 0, 1], [2, 4, 5, 7, 2]
    while sum(A) < sum(B):
        A[3] += 1
    return A[3] * n / sum(B)

