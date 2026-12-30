"""ข้อ 11 — The logarithm bends down: its chords lie below the graph, so it is not convex.

``check`` compares chords with the graph at middle points; b is the base."""
from math import log

PARAMS = {'b': 2023}
ANSWER = 'log_b x'
VARIANTS = [{'b': 0.5}]


def solve(b=2023):
    return 'log_b x' if b > 1 else 'ไม่มี'


def check(b=2023):
    functions = {'x²': lambda x: x * x, 'b^x': lambda x: b ** x, 'b^(−x)': lambda x: b ** -x, '7 − x': lambda x: 7 - x,
                 'log_b x': lambda x: log(x) / log(b)}
    bad = []
    for name, f in functions.items():
        xs = [k / 4 for k in range(1, 17)]
        if any(f((p + q) / 2) > (f(p) + f(q)) / 2 + 1e-9 * (1 + abs(f(p)) + abs(f(q))) for p in xs for q in xs):
            bad.append(name)
    return ', '.join(bad) or 'ไม่มี'
