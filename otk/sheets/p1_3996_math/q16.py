"""ข้อ 16 — 86 − 24 = 62 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 86, 'steps': [('-', 24)]}
ANSWER = 62
VARIANTS = [{'start': 88}, {'steps': [('-', 25)]}, {'start': 91, 'steps': [('-', 26)]}]


def solve(start=86, steps=[('-', 24)]):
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


def check(start=86, steps=[('-', 24)]):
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
