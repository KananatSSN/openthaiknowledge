"""ข้อ 27 — f has a maximum at x = 1, so f′(1) = 0 and g(0) = −3; g′(x) = −6/√(4x + 1) − 1 gives g′(2) = −3, and f(−3) = −f(3) = 2:
total −1.

The answer is the sum. ``mx`` is f's maximum point and ``mn`` its minimum; g(x) = −k√(4x + 1) − x. ``check`` differentiates g
numerically and reads f from the graph's points."""

PARAMS = {'mx': (1, 3), 'mn': (3, -2), 'k': 3}
ANSWER = -1
VARIANTS = [{'mn': (3, -4)}, {'k': 0, 'mx': (1, 5)}, {'k': 6, 'mn': (5, -1)}]
NOTE = 'Variants keep g′(2) a whole number whose mirror is a marked point of the graph.'


def solve(mx=(1, 3), mn=(3, -2), k=3):
    g = lambda x: -k * (4 * x + 1) ** 0.5 - x
    gp2 = -2 * k / (4 * 2 + 1) ** 0.5 - 1
    fval = {mx[0]: mx[1], mn[0]: mn[1]}
    v = g(0) - fval[round(-gp2)]                       # f(−t) = −f(t); f′(1) = 0 at the maximum
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v


def check(mx=(1, 3), mn=(3, -2), k=3):
    g = lambda x: -k * (4 * x + 1) ** 0.5 - x
    h = 1e-6
    gp = (g(2 + h) - g(2 - h)) / (2 * h)
    pts = {mx[0]: mx[1], mn[0]: mn[1], 0: 0}
    x = round(gp)
    fx = -pts[-x] if x < 0 else pts[x]
    v = g(0.0) + fx                                    # f′(1) = 0 at the maximum
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
