"""ข้อ 14 — 25 × 12 = 300 litres, less 275 sold, leaves 25 litres (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 25, 'steps': [('*', 12), ('-', 275)]}
ANSWER = 25
VARIANTS = [{'start': 30}, {'steps': [('*', 15), ('-', 275)]}, {'start': 18, 'steps': [('*', 9), ('-', 100)]}]


def solve(start=25, steps=[('*', 12), ('-', 275)]):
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


def check(start=25, steps=[('*', 12), ('-', 275)]):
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
