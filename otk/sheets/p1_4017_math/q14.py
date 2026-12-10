"""ข้อ 14 — 89 − 60 = 29 (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 89, 'steps': [('-', 60)]}
ANSWER = 29
VARIANTS = [{'start': 91}, {'steps': [('-', 61)]}, {'start': 94, 'steps': [('-', 62)]}]


def solve(start=89, steps=[('-', 60)]):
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


def check(start=89, steps=[('-', 60)]):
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
