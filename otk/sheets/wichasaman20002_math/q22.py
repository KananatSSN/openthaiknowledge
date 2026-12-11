"""ข้อ 22 — for a > 1: ax² − a < 0 is (−1, 1); ax² + a < 0 is empty; ax − a² < 0 is x < a; ax + a² < 0 is x < −a; a²x − a < 0 is
x < 1/a. Only option 3 contains (0, a).

The answer is the option whose solution set contains (0, a). ``solve`` writes each solution set as an
interval; ``check`` tests sample points of (0, a)."""

import math

PARAMS = {'a': 2}
ANSWER = 3
VARIANTS = [{'a': 1.5}, {'a': 10}, {'a': 1.01}]

INEQ = {1: lambda a, x: a * x * x - a < 0, 2: lambda a, x: a * x * x + a < 0, 3: lambda a, x: a * x - a * a < 0,
        4: lambda a, x: a * x + a * a < 0, 5: lambda a, x: a * a * x - a < 0}


def solve(a=2):
    sets = {1: (-1, 1), 2: None, 3: (-math.inf, a), 4: (-math.inf, -a), 5: (-math.inf, 1 / a)}
    hits = [k for k, s in sets.items() if s is not None and s[0] <= 0 and a <= s[1]]
    return hits[0] if len(hits) == 1 else None


def check(a=2):
    xs = [a * i / 1000 for i in range(1, 1000)]
    hits = [k for k, f in INEQ.items() if all(f(a, x) for x in xs)]
    return hits[0] if len(hits) == 1 else None
