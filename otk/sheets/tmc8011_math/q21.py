"""ข้อ 21 — With t = |√x − 3|: t² + 2t − 3 = 0, so t = 1 and √x = 2 or 4: two solutions.

``check`` counts zeros and sign changes over √x; c is the constant 6."""
PARAMS = {'c': 6}
ANSWER = 2
VARIANTS = [{'c': 10}]


def solve(c=6):
    # t² + 2t + c − 9 = 0
    d = 10 - c
    if d < 1:
        return 0
    t = d ** 0.5 - 1
    return 1 if t == 0 else (t <= 3) + 1


def check(c=6):
    v = [2 * abs(s / 16 - 3) + s / 16 * (s / 16 - 6) + c for s in range(0, 400)]
    return sum(a == 0 for a in v) + sum(a * b < 0 for a, b in zip(v, v[1:]))
