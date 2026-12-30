"""ข้อ 13 — One of the factors is 1285 − 1285 = 0.

``check`` multiplies all factors; top is the 2569."""
PARAMS = {'top': 2569}
ANSWER = 0
VARIANTS = [{'top': 4}]


def solve(top=2569):
    if top % 2:
        return 0
    out = 1                                                 # n and top + 1 − n give the factor −(top + 1 − 2n)²
    for n in range(1, top // 2 + 1):
        out *= -(top + 1 - 2 * n) ** 2
    return out


def check(top=2569):
    out = 1
    for n in range(top, 0, -1):
        out *= n - (top + 1 - n)
    return out

