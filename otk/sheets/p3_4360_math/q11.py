"""ข้อ 11 — 15,000 − 2,790 − 1,189 = 11,021 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 15000, 'steps': [('-', 2790), ('-', 1189)]}
ANSWER = 11021
VARIANTS = [{'start': 20000}, {'steps': [('-', 3500), ('-', 1189)]}, {'start': 900, 'steps': [('-', 250), ('-', 99)]}]


def solve(start=15000, steps=[('-', 2790), ('-', 1189)]):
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


def check(start=15000, steps=[('-', 2790), ('-', 1189)]):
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
