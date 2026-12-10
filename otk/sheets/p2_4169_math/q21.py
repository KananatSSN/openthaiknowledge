"""ข้อ 21 — 628 − 250 = 378 marigolds.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 628, 'steps': [('-', 250)]}
ANSWER = 378
VARIANTS = [{'start': 700}, {'steps': [('-', 251)]}, {'start': 99, 'steps': [('-', 45)]}]


def solve(start=628, steps=[('-', 250)]):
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


def check(start=628, steps=[('-', 250)]):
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
