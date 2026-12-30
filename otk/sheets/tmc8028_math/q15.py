"""ข้อ 15 — One of the factors is 1013 − 1013 = 0.

``check`` multiplies all factors; top is the 2025."""
PARAMS = {'top': 2025}
ANSWER = 0
VARIANTS = [{'top': 6}]


def solve(top=2025):
    if top % 2:
        return 0
    v = 1
    for d in range(1, top, 2):                                  # the pairs d and −d
        v *= -d * d
    return v


def check(top=2025):
    v = 1
    for k in range(1, top + 1):
        v *= (top + 1 - k) - k
    return v

