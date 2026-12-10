"""ข้อ 15 — 587 − 262 = 325 kg more (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 587, 'steps': [('-', 262)]}
ANSWER = 325
VARIANTS = [{'start': 624}, {'steps': [('-', 273)]}, {'start': 687, 'steps': [('-', 253)]}]


def solve(start=587, steps=[('-', 262)]):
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


def check(start=587, steps=[('-', 262)]):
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
