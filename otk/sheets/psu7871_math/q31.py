"""ข้อ 31 — away from 20 and 24, f(x) = 1/(x − 20), which misses 0 and 1/4; f is onto, so {a, b} = {0, 1/4}. 2f = √f means f = 0 or
1/4, reached only at those two points: two solutions.

The answer is the number of solutions. ``pole``, ``hole`` are 20 and 24; ``k`` from kf = √f. ``solve`` reasons from the missing values;
``check`` finds them numerically and counts solutions for both ways of assigning a and b."""

from fractions import Fraction

PARAMS = {'pole': 20, 'hole': 24, 'k': 2}
ANSWER = 2
VARIANTS = [{'hole': 22}, {'hole': 28}, {'k': 1, 'hole': 21}]


def solve(pole=20, hole=24, k=2):
    missing = {Fraction(0), Fraction(1, hole - pole)}
    targets = {Fraction(0), Fraction(1, k * k)}
    count = 0
    for t in targets:
        if t in missing:
            count += 1                               # the special point carrying that value
        if t != 0:
            x = pole + 1 / t
            if x not in (pole, hole):
                count += 1
    return count


def check(pole=20, hole=24, k=2):
    g = lambda x: (x - hole) / (x * x - (pole + hole) * x + pole * hole)
    near = (g(hole + 1e-7) + g(hole - 1e-7)) / 2
    missing = [0.0, near]
    targets = [0.0, 1 / k ** 2]
    out = set()
    for a, b in ((missing[0], missing[1]), (missing[1], missing[0])):
        n = 0
        for t in targets:
            n += sum(1 for v in (a, b) if abs(v - t) < 1e-6)
            if t != 0:
                x = pole + 1 / t
                if abs(x - pole) > 1e-9 and abs(x - hole) > 1e-9 and abs(g(x) - t) < 1e-9:
                    n += 1
        out.add(n)
    return out.pop() if len(out) == 1 else None
