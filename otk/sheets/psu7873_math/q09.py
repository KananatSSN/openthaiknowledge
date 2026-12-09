"""ข้อ 9 — the larger angle faces the longer side, so a > b gives BC > AC (statement 3); the others fail for some triangle (a + b may be
less than c, sin a ≠ cos b in general, a + b need not be 90, and a + b may be 179.5).

The answer is the statement true for every triangle. ``solve`` uses the sine rule and named counterexamples; ``check`` tests a grid of
triangles in half degrees."""

PARAMS = {'step': 0.5}
ANSWER = 3
VARIANTS = [{'step': 0.4}, {'step': 0.45}, {'step': 0.3}]


def solve(step=0.5):
    import math
    always = [True] * 5
    for a, b in ((20.0, 20.0), (60.0, 20.0), (179 + step / 2, step / 4)):
        c = 180 - a - b
        sts = [a + b > c, abs(math.sin(math.radians(a)) - math.cos(math.radians(b))) < 1e-12,
               (not a > b) or math.sin(math.radians(a)) > math.sin(math.radians(b)), a + b == 90, a + b <= 179]
        always = [x and y for x, y in zip(always, sts)]
    good = [i + 1 for i, s in enumerate(always) if s]
    return good[0] if len(good) == 1 else tuple(good)


def check(step=0.5):
    import math
    always = [True] * 5
    n = int(round(180 / step))
    for i in range(1, n):
        for j in range(1, n - i):
            a, b = i * step, j * step
            c = 180 - a - b
            BC, AC = math.sin(math.radians(a)), math.sin(math.radians(b))      # sides opposite A and B
            sts = [a + b > c, abs(math.sin(math.radians(a)) - math.cos(math.radians(b))) < 1e-12, (not a > b) or BC > AC,
                   a + b == 90, a + b <= 179]
            always = [x and y for x, y in zip(always, sts)]
    good = [i + 1 for i, s in enumerate(always) if s]
    return good[0] if len(good) == 1 else tuple(good)
