"""ข้อ 1 — The values are 0, 0, −4 and 4, so 2 − 3 + 5 is the positive one.

Signs on a, b, c in each option; the answer lists the positive options. ``check`` steps along a line."""

PARAMS = {'a': 2, 'b': 3, 'c': 5}
ANSWER = 'ง'
VARIANTS = [{'a': 1}, {'b': 4}, {'a': 6, 'b': 2, 'c': 9}]
SIGNS = {'ก': (-1, -1, 1), 'ข': (1, 1, -1), 'ค': (-1, 1, -1), 'ง': (1, -1, 1)}


def solve(a=2, b=3, c=5):
    return ', '.join(k for k, (p, q, r) in SIGNS.items() if p * a + q * b + r * c > 0)


def check(a=2, b=3, c=5):
    out = []
    for k, signs in SIGNS.items():
        place = 0
        for s, steps in zip(signs, (a, b, c)):
            for _ in range(steps):
                place += s
        if place > 0:
            out.append(k)
    return ', '.join(out)
