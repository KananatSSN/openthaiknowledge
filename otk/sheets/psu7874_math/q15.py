"""ข้อ 15 — ก, ข, ค are even (f(1) = f(−1)) and ง has f(0) = f(−1/4) = 4: none is one-to-one, so none has an inverse (option 5).

The answer is the number of invertible functions. ``which`` lists those considered. ``solve`` checks the named pairs exactly where it
can; ``check`` scans for two inputs with nearly equal values."""

from fractions import Fraction

PARAMS = {'which': ('ก', 'ข', 'ค', 'ง')}
ANSWER = 0
VARIANTS = [{'which': ('ก', 'ง')}, {'which': ('ข',)}, {'which': ('ค', 'ง')}]


def solve(which=('ก', 'ข', 'ค', 'ง')):
    import math
    fs = {"ก": lambda x: (abs(x) + 3) / (x * x + 1), "ข": lambda x: math.cos(x) / (abs(x) + 1),
          "ค": lambda x: x * x / (math.sin(abs(x)) + abs(x)), "ง": lambda x: abs(x - 4) / (x * x + 1)}
    pairs = {"ก": (1, -1), "ข": (1, -1), "ค": (1, -1), "ง": (0, Fraction(-1, 4))}
    assert Fraction(abs(0 - 4), 1) == Fraction(abs(Fraction(-1, 4) - 4)) / (Fraction(1, 16) + 1)
    return sum(1 for w in which if abs(fs[w](float(pairs[w][0])) - fs[w](float(pairs[w][1]))) > 1e-12)


def check(which=('ก', 'ข', 'ค', 'ง')):
    import math
    fs = {"ก": lambda x: (abs(x) + 3) / (x * x + 1), "ข": lambda x: math.cos(x) / (abs(x) + 1),
          "ค": lambda x: x * x / (math.sin(abs(x)) + abs(x)), "ง": lambda x: abs(x - 4) / (x * x + 1)}
    count = 0
    for w in which:
        xs = [-10 + i * 0.0137 for i in range(1460) if abs(-10 + i * 0.0137) > 1e-9]
        vals = sorted((fs[w](x), x) for x in xs)
        hit = any(abs(a[0] - b[0]) < 1e-3 and abs(a[1] - b[1]) > 0.1 for a, b in zip(vals, vals[1:]))
        count += not hit
    return count
