"""ข้อ 29 — Both absolute values must be 0: a = −5 and b = 7, so a + b = 2.

``check`` searches whole numbers."""

PARAMS = {'p': 5, 'q': 7}
ANSWER = 2
VARIANTS = [{'p': 3}, {'q': -4}, {'p': -6, 'q': 11}]


def solve(p=5, q=7):
    return q - p


def check(p=5, q=7):
    (a, b), = [(a, b) for a in range(-30, 31) for b in range(-30, 31) if abs(a + p) + abs(b - q) == 0]
    return a + b
