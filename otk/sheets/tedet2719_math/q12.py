"""ข้อ 12 — 105 − 65.

``check`` takes the triangle under AB; p and s are the printed angles."""
PARAMS = {'p': 105, 's': 65}
ANSWER = 40
VARIANTS = [{'s': 55}]


def solve(p=105, s=65):
    return p - s


def check(p=105, s=65):
    left, right = 180 - p, s                  # angles of the triangle on CD
    return next(x for x in range(1, 180) if left + right + x == 180)

