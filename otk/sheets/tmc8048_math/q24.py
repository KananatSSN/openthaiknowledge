"""ข้อ 24 — Both roots need |x| = 2013, and x = 2013 makes the denominator 0; so x = −2013 and y = 0, in [0, 1).

``check`` tries whole numbers; s is added to y."""
PARAMS = {'s': 0}
ANSWER = '0 ≤ y < 1'
VARIANTS = [{'s': 2}]


def solve(s=0):
    return f'{s} ≤ y < {s + 1}'


def check(s=0):
    values = set()
    for x in range(-3000, 3001):
        u, v, d = abs(x) - 2013, 2013 - abs(x), abs(2013 - x)
        if u >= 0 and v >= 0 and d:
            values.add((u ** 0.5 + v ** 0.5) / d + s)
    assert len(values) == 1
    k = int(values.pop())
    return f'{k} ≤ y < {k + 1}'
