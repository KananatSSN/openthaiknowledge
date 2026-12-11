"""ข้อ 21 — the graph opens downward (a < 0) with its vertex left of the y-axis (−b/2a < 0, so b < 0) and cuts the y-axis above
the origin (c > 0); its x-intercepts are one negative, one positive. ก, ข, ค are false and ง (c − a > 0) is true: 1.

The answer is how many of ก a > 0, ข b > 0, ค c < 0, ง c − a > 0 hold. ``solve`` reasons with the signs;
``check`` samples random parabolas with the figure's features and returns the count if it never varies."""

import random

PARAMS = {'opens': 'down', 'vertex': 'left', 'c_sign': 1}
ANSWER = 1
VARIANTS = [{'opens': 'up', 'vertex': 'right', 'c_sign': -1}, {'opens': 'down', 'vertex': 'right', 'c_sign': 1},
            {'opens': 'up', 'vertex': 'left', 'c_sign': -1}]


def solve(opens='down', vertex='left', c_sign=1):
    a = 1 if opens == 'up' else -1
    b = a if vertex == 'left' else -a                 # −b/(2a) < 0 ⇔ b has a's sign
    c = c_sign
    if a * c > 0:
        return None                                   # c − a would depend on sizes
    return (a > 0) + (b > 0) + (c < 0) + (c - a > 0)


def check(opens='down', vertex='left', c_sign=1):
    rng = random.Random(4)
    counts, kept = set(), 0
    while kept < 3000:
        a = rng.uniform(0.1, 5) * (1 if opens == 'up' else -1)
        b = rng.uniform(-10, 10)
        c = rng.uniform(-10, 10)
        if (-b / (2 * a) < 0) != (vertex == 'left') or (c > 0) != (c_sign > 0):
            continue
        kept += 1
        counts.add((a > 0) + (b > 0) + (c < 0) + (c - a > 0))
    return counts.pop() if len(counts) == 1 else None
