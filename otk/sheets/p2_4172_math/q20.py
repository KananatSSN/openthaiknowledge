"""ข้อ 20 — 140 − 128 = 12 km to go (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 140, 'steps': [('-', 128)]}
ANSWER = 12
VARIANTS = [{'start': 177}, {'steps': [('-', 139)]}, {'start': 240, 'steps': [('-', 119)]}]


def solve(start=140, steps=[('-', 128)]):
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


def check(start=140, steps=[('-', 128)]):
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
