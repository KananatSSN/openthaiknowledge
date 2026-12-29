"""ข้อ 50 — 0.545 + 0.636·11 = 7.541. The line gives Y from X only, so 2 and 3 fail.

``check`` works out both lines from the data; the printed X = 2 must be 3 for the printed line."""
PARAMS = {'x': 11}                              # X in statement 4
ANSWER = '4'
VARIANTS = [{'x': 9}]


def solve(x=11):
    t = (abs(0.545 + 0.636 * 9 - 7) < 1e-9, False, False, abs(0.545 + 0.636 * x - 7.541) < 1e-9)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'


def check(x=11):
    X, Y = (1, 3, 4, 6, 8, 9, 11, 14), (1, 2, 4, 4, 5, 7, 8, 9)

    def line(u, v):                             # v from u, to three places
        n, su, sv = 8, sum(u), sum(v)
        b = (n * sum(p * q for p, q in zip(u, v)) - su * sv) / (n * sum(p * p for p in u) - su * su)
        return round((sv - b * su) / n, 3), round(b, 3)
    a, b = line(X, Y)
    c, d = line(Y, X)
    if (a, b) != (0.545, 0.636):
        return None
    t = (a + b * 9 - 7, c + d * 8 - 7, c + d * 7 - 10.149, a + b * x - 7.541)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if abs(v) < 1e-6) or 'ไม่มี'
