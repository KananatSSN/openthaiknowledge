"""ข้อ 6 — every example fits a ☆ b = ab + 1 (3 + 1, 12 + 1, 27 + 1, 48 + 1), so 7 ☆ 21 = 148.

The answer is 7 ☆ 21. ``check`` fits ab + c from the first example and confirms the others."""

PARAMS = {'ex': ((1, 3, 4), (2, 6, 13), (3, 9, 28), (4, 12, 49)), 'q': (7, 21)}
ANSWER = 148
VARIANTS = [{'q': (5, 15)}, {'ex': ((1, 3, 5), (2, 6, 14), (3, 9, 29), (4, 12, 50))}, {'q': (10, 30)}]


def solve(ex=((1, 3, 4), (2, 6, 13), (3, 9, 28), (4, 12, 49)), q=(7, 21)):
    c = ex[0][2] - ex[0][0] * ex[0][1]
    assert all(a * b + c == r for a, b, r in ex)
    return q[0] * q[1] + c


def check(ex=((1, 3, 4), (2, 6, 13), (3, 9, 28), (4, 12, 49)), q=(7, 21)):
    for c in range(-100, 101):
        if all(a * b + c == r for a, b, r in ex):
            return q[0] * q[1] + c
    return None
