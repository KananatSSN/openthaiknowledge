"""ข้อ 12 — xk + 6x + 6k + 30 = k for all x needs k = −6, and then −36 + 30 = −6 holds.

``check`` tries whole numbers k; m and c are the 6 and the 30."""
PARAMS = {'m': 6, 'c': 30}
ANSWER = -6
VARIANTS = [{'m': 5, 'c': 20}]


def solve(m=6, c=30):
    k = -m
    return k if m * k + c == k else None


def check(m=6, c=30):
    for k in range(-50, 51):
        if all(x * k + m * (x + k) + c == k for x in range(1, 20)):
            return k

