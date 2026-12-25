"""ข้อ 9 — x² = √(y² + 1) gives y = ±√(x⁴ − 1), two values for x > 1: r₃ is not a function.

``swap`` exchanges x and y in every rule and ``half`` keeps only y ≥ 0. The answer lists the relations that are not
functions. ``check`` counts the roots y of each rule for sample values of x."""
import math

PARAMS = {'swap': False, 'half': False}
ANSWER = (3,)
VARIANTS = [{'swap': True}, {'half': True}, {'swap': True, 'half': True}]


def solve(swap, half):
    r = math.sqrt
    if swap:
        rules = (lambda x: [-1 / x] if x else [], lambda x: [math.atan(x) + k * math.pi for k in range(-2, 3)],
                 lambda x: [r(r(x * x + 1)), -r(r(x * x + 1))], lambda x: [2 - x, 2 + x] if x >= 0 else [],
                 lambda x: [r(x / (x + 1)), -r(x / (x + 1))] if x >= 0 or x < -1 else [])
    else:
        rules = (lambda x: [-1 / x] if x else [], lambda x: [math.tan(x)],
                 lambda x: [r(x ** 4 - 1), -r(x ** 4 - 1)] if x * x >= 1 else [], lambda x: [abs(2 - x)],
                 lambda x: [x * x / (1 - x * x)] if x * x != 1 else [])
    out = []
    for i, f in enumerate(rules, 1):
        counts = [len({round(y, 9) for y in f(x) if y >= 0 or not half}) for x in (-3, -1.5, -0.5, 0.5, 1.5, 3)]
        if max(counts) > 1:
            out.append(i)
    return tuple(out)


def check(swap, half):
    # the rules written so that both sides are defined everywhere
    rules = (lambda x, y: x * y + 1, lambda x, y: y * math.cos(x) - math.sin(x), lambda x, y: x ** 4 - y * y - 1,
             lambda x, y: y - abs(2 - x), lambda x, y: x * x * (y + 1) - y)
    ys = [-10 + 0.0137 + k / 40 for k in range(800)]
    if half:
        ys = [y for y in ys if y >= 0]
    out = []
    for i, f in enumerate(rules, 1):
        g = (lambda x, y, f=f: f(y, x)) if swap else f
        for x in (-2.6, -1.4, -0.4, 0.6, 1.3, 2.7):
            if sum(g(x, a) * g(x, b) < 0 for a, b in zip(ys, ys[1:])) > 1:
                out.append(i)
                break
    return tuple(out)
