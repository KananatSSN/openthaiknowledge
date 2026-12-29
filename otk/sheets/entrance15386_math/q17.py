"""ข้อ 17 — AB = (4, −3), Q = (10, −3), and (1, 4) · (5, 1) = 9.

``check`` tries whole points for Q."""
PARAMS = {'k': 2}
ANSWER = 9
VARIANTS = [{'k': 1}, {'k': 3}]


def solve(k=2):
    q = 2 + 4 * k, 3 - 3 * k
    return (q[0] - 5) + 4 * (q[1] + 4)


def check(k=2):
    A, B, P = (1, -1), (5, -4), (2, 3)
    out, = [(P[0] - A[0]) * (x - B[0]) + (P[1] - A[1]) * (y - B[1]) for x in range(-30, 31) for y in range(-30, 31)
            if x - P[0] == k * (B[0] - A[0]) and y - P[1] == k * (B[1] - A[1])]
    return out
