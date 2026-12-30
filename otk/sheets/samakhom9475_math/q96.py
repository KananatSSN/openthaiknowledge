"""ข้อ 96 — y² = xy + 1 = x² gives y = −x (y = x is impossible) and 2x² = 1: two members.

``check`` puts y = x − k/x from x² = xy + k into the other equation and counts sign changes; k is the constant 1."""
PARAMS = {'k': 1}
ANSWER = 2
VARIANTS = [{'k': -1}]


def solve(k=1):
    return 2 if k > 0 else 0


def check(k=1):
    count = 0
    for side in (-1, 1):
        values = []
        for n in range(1, 4000):
            x = side * (n + 0.5) / 400
            y = x - k / x
            values.append(y * y - x * y - k)
        count += sum(a * b < 0 for a, b in zip(values, values[1:]))
    return count
