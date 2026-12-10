"""ข้อ 15 — 60 − 40 = 20 (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 60, 'steps': [('-', 40)]}
ANSWER = 20
VARIANTS = [{'start': 62}, {'steps': [('-', 41)]}, {'start': 65, 'steps': [('-', 42)]}]


def solve(start=60, steps=[('-', 40)]):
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


def check(start=60, steps=[('-', 40)]):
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
