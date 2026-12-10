"""ข้อ 6 — the mother is 35 − 10 = 25 years older, so she was 25 when บี was born.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 35, 'steps': [('-', 10)]}
ANSWER = 25
VARIANTS = [{'start': 40}, {'steps': [('-', 12)]}, {'start': 29, 'steps': [('-', 3)]}]


def solve(start=35, steps=[('-', 10)]):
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


def check(start=35, steps=[('-', 10)]):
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
