"""ข้อ 10 — (a + √(ab))/(b + √(ab)) = √a(√a + √b)/(√b(√b + √a)) = √(a/b) (option 4).

The answer is the matching option. ``a``, ``b`` are sample values. ``solve`` uses the factorisation; ``check`` evaluates every option."""

PARAMS = {'a': 2.0, 'b': 7.0}
ANSWER = 4
VARIANTS = [{'a': 9.0}, {'b': 0.5}, {'a': 3.0, 'b': 11.0}]


def solve(a=2.0, b=7.0):
    import math
    v = math.sqrt(a) / math.sqrt(b)
    opts = [1, a / b, b / a, math.sqrt(a / b), math.sqrt(b / a)]
    good = [i + 1 for i, o in enumerate(opts) if abs(o - v) < 1e-12]
    return good[0] if len(good) == 1 else tuple(good)


def check(a=2.0, b=7.0):
    import math
    v = (a + math.sqrt(a * b)) / (b + math.sqrt(a * b))
    opts = [1, a / b, b / a, math.sqrt(a / b), math.sqrt(b / a)]
    good = [i + 1 for i, o in enumerate(opts) if abs(o - v) < 1e-12]
    return good[0] if len(good) == 1 else tuple(good)
