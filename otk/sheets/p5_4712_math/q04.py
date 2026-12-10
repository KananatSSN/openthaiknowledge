"""ข้อ 4 — base 625 cm² and height 50 cm give 31,250 cm³ (option 1).

The answer is base area × height. ``check`` stacks 1-cm layers."""

PARAMS = {'A': 625, 'h': 50}
ANSWER = 31250
VARIANTS = [{'h': 40}, {'A': 900}, {'A': 400, 'h': 35}]


def solve(A=625, h=50):
    return A * h


def check(A=625, h=50):
    v = 0
    for _ in range(h):
        v += A
    return v
