"""ข้อ 22 — 8,790 × 69 = 606,510 baht, less 346,520 leaves 259,990 baht.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 8790, 'steps': [('*', 69), ('-', 346520)]}
ANSWER = 259990
VARIANTS = [{'start': 9000}, {'steps': [('*', 75), ('-', 346520)]}, {'start': 1250, 'steps': [('*', 48), ('-', 33000)]}]


def solve(start=8790, steps=[('*', 69), ('-', 346520)]):
    v = start
    for op, x in steps:
        if op == "+":
            v += x
        elif op == "-":
            v -= x
        elif op == "*":
            v *= x
        else:
            q, r = divmod(v, x)
            if r:
                return None
            v = q
    return v


def check(start=8790, steps=[('*', 69), ('-', 346520)]):
    v = start
    for op, x in steps:
        if op in "+-":
            v = v + x if op == "+" else v - x
        elif op == "*":
            t = 0
            for _ in range(x):
                t += v
            v = t
        else:
            q = 0
            while v >= x:
                v -= x
                q += 1
            if v:
                return None
            v = q
    return v
