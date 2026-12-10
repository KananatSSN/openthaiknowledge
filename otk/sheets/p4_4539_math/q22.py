"""ข้อ 22 — 250,000 + 6 × 24,000 = 394,000 baht.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 24000, 'steps': [('*', 6), ('+', 250000)]}
ANSWER = 394000
VARIANTS = [{'start': 30000}, {'steps': [('*', 8), ('+', 250000)]}, {'start': 12500, 'steps': [('*', 4), ('+', 75000)]}]


def solve(start=24000, steps=[('*', 6), ('+', 250000)]):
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


def check(start=24000, steps=[('*', 6), ('+', 250000)]):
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
