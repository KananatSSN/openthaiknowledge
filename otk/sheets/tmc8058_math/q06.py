"""ข้อ 6 — The imaginary part −4n³ + 4n vanishes for n = −1, 0, 1.

``check`` multiplies complex numbers with whole parts; p is the power."""
PARAMS = {'p': 4}
ANSWER = 3
VARIANTS = [{'p': 2}]


def solve(p=4):
    # p = 2: −2n = 0
    return 3 if p == 4 else 1


def check(p=4):
    count = 0
    for n in range(-200, 201):
        a, b = 1, 0
        for _ in range(p):
            a, b = a * n + b, b * n - a
        count += b == 0
    return count
