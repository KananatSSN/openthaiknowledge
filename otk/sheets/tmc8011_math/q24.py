"""ข้อ 24 — P and Q are (0, 0) and (4, 4), so the line is y = x: c = 0 and 2t = −3m, that is c² + (2t + 3m)² = 0; no option says this.

``check`` tests the options on lines through both points; n is the 3 in 3my."""
PARAMS = {'n': 3}
ANSWER = 'ไม่มี'
VARIANTS = [{'n': 1}]


def solve(n=3):
    # the line 2tx + n·my + 4c = 0 needs c = 0 and 2t = −n·m; the second option is the case n = 1
    return 'ข' if n == 1 else 'ไม่มี'


def check(n=3):
    good = [True] * 4
    for t in range(-6, 7):
        for m in range(-6, 7):
            for c in range(-3, 4):
                if (t, m) != (0, 0) and all(2 * t * x + n * m * y + 4 * c == 0 for x, y in ((0, 0), (4, 4))):
                    rows = (c * c == (2 * t - 3 * m) ** 2, c * c + (2 * t + m) ** 2 == 0, c * c + (2 * t - 3 * m) ** 2 == 0,
                            c * c + (3 * t - 2 * m) ** 2 == 0)
                    good = [p and q for p, q in zip(good, rows)]
    return ', '.join(k for k, ok in zip('กขคง', good) if ok) or 'ไม่มี'
