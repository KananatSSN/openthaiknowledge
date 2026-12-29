"""ข้อ 9 — r₁: domain [−1, 1] and range [−2, 2]; r₂: domain (0, ∞) and range R. [−1, 1] is not inside (0, ∞).

``check`` finds the four sets on a grid of quarters."""
PARAMS = {'a': 4, 'b': 1}                       # ax² + by² = 4
ANSWER = '3'
VARIANTS = [{'a': 1, 'b': 4}]


def solve(a=4, b=1):
    return '3' if a >= b else '1, 3'


def check(a=4, b=1):
    G = [k / 4 for k in range(-20, 21)]
    d1, r1 = {x for x in G if 4 - a * x * x >= 0}, {y for y in G if 4 - b * y * y >= 0}
    d2, r2 = {x for x in G if x > 0}, {y for y in G if 10.0 ** y > 0}
    t = (d1 <= r1, d2 <= r2, d1 <= d2, r1 <= r2)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
