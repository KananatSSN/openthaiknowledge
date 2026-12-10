"""ข้อ 16 — 360 − 117 = 243 passengers (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 360, 'steps': [('-', 117)]}
ANSWER = 243
VARIANTS = [{'start': 397}, {'steps': [('-', 128)]}, {'start': 460, 'steps': [('-', 108)]}]


def solve(start=360, steps=[('-', 117)]):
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


def check(start=360, steps=[('-', 117)]):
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
