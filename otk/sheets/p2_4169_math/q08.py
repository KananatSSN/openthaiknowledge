"""ข้อ 8 — 520 − 107 = 413 more (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 520, 'steps': [('-', 107)]}
ANSWER = 413
VARIANTS = [{'start': 600}, {'steps': [('-', 108)]}, {'start': 250, 'steps': [('-', 125)]}]


def solve(start=520, steps=[('-', 107)]):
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


def check(start=520, steps=[('-', 107)]):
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
