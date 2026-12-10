"""ข้อ 10 — 3,600 − 2,500 = 1,100 ml less (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 3600, 'steps': [('-', 2500)]}
ANSWER = 1100
VARIANTS = [{'start': 4000}, {'steps': [('-', 1750)]}, {'start': 950, 'steps': [('-', 425)]}]


def solve(start=3600, steps=[('-', 2500)]):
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


def check(start=3600, steps=[('-', 2500)]):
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
