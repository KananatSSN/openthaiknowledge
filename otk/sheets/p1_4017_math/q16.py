"""ข้อ 16 — 61 − 49 = 12 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 61, 'steps': [('-', 49)]}
ANSWER = 12
VARIANTS = [{'start': 63}, {'steps': [('-', 50)]}, {'start': 66, 'steps': [('-', 51)]}]


def solve(start=61, steps=[('-', 49)]):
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


def check(start=61, steps=[('-', 49)]):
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
