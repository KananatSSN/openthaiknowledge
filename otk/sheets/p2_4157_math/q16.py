"""ข้อ 16 — 10 eggs a day for a week (7 days) = 70 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 10, 'steps': [('*', 7)]}
ANSWER = 70
VARIANTS = [{'start': 12}, {'steps': [('*', 8)]}, {'start': 8, 'steps': [('*', 14)]}]


def solve(start=10, steps=[('*', 7)]):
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


def check(start=10, steps=[('*', 7)]):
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
