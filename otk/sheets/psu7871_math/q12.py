"""ข้อ 12 — only ข holds (rational + irrational is irrational: otherwise the irrational one would be a difference of rationals).
Counterexamples: ก √2 + (1 − √2) = 1; ค 0·√2 = 0; ง √2·√8 = 4. One statement is true.

The answer is the count of true statements among ``which``. Numbers are a + b√2 with rational a, b. ``solve`` uses the closure
argument and the named counterexamples; ``check`` searches a grid for counterexamples."""

from fractions import Fraction

PARAMS = {'which': ('ก', 'ข', 'ค', 'ง')}
ANSWER = 1
VARIANTS = [{'which': ('ก', 'ค', 'ง')}, {'which': ('ข',)}, {'which': ('ข', 'ค')}]


def solve(which=('ก', 'ข', 'ค', 'ง')):
    mul = lambda x, y: (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    add = lambda x, y: (x[0] + y[0], x[1] + y[1])
    irr = lambda x: x[1] != 0
    differ = lambda x, y: x != y and x != (-y[0], -y[1])
    # each false statement with its counterexample (checked here); ข follows from closure of the rationals
    cx = {"ก": ((0, 1), (1, -1), lambda x, y: irr(x) and irr(y) and differ(x, y) and not irr(add(x, y))),
          "ค": ((0, 0), (0, 1), lambda x, y: not irr(x) and irr(y) and not irr(mul(x, y))),
          "ง": ((0, 1), (0, 2), lambda x, y: irr(x) and irr(y) and differ(x, y) and not irr(mul(x, y)))}
    truth = {"ข": True}
    for s, (x, y, ok) in cx.items():
        assert ok(x, y)
        truth[s] = False
    return sum(truth[s] for s in which)


def check(which=('ก', 'ข', 'ค', 'ง')):
    from itertools import product
    vals = [Fraction(k, 2) for k in range(-4, 5)]
    nums = list(product(vals, vals))
    mul = lambda x, y: (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    irr = lambda x: x[1] != 0
    differ = lambda x, y: x != y and x != (-y[0], -y[1])
    tests = {"ก": lambda x, y: not (irr(x) and irr(y) and differ(x, y)) or irr((x[0] + y[0], x[1] + y[1])),
             "ข": lambda x, y: not (not irr(x) and irr(y)) or irr((x[0] + y[0], x[1] + y[1])),
             "ค": lambda x, y: not (not irr(x) and irr(y)) or irr(mul(x, y)),
             "ง": lambda x, y: not (irr(x) and irr(y) and differ(x, y)) or irr(mul(x, y))}
    return sum(all(tests[s](x, y) for x in nums for y in nums) for s in which)
