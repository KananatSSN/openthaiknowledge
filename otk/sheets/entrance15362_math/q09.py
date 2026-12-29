"""ข้อ 9 — ก a divides 2(b + c) − (2b − c) = 3c; ข A is x < 2, but x³ − 2x² < 0 also needs x ≠ 0.

``check`` tries small whole numbers, and a grid of x."""
PARAMS = {'k': 3, 'power': 2}
ANSWER = 'ก'
VARIANTS = [{'k': 1}, {'power': 0}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(k=3, power=2):
    return _label(k % 3 == 0, power == 0)


def check(k=3, power=2):
    span = range(-20, 21)
    first = all(k * c % a == 0 for a in span if a for b in span for c in span
                if (2 * b - c) % a == 0 and (b + c) % (a * a) == 0)
    xs = [i / 10 for i in range(-100, 101) if i != 20]
    second = all(((x * x - 2 * x + 2) / (x - 2) < 1) == (x ** power * (x - 2) < 0) for x in xs)
    return _label(first, second)
