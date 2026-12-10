"""ข้อ 11 — 1,000 − 360 = 640 baht change (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1000, 'steps': [('-', 360)]}
ANSWER = 640
VARIANTS = [{'start': 500}, {'steps': [('-', 275)]}, {'start': 1000, 'steps': [('-', 845)]}]


def solve(start=1000, steps=[('-', 360)]):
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


def check(start=1000, steps=[('-', 360)]):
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
