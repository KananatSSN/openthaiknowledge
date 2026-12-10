"""ข้อ 6 — 497 − 135 = 362 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 497, 'steps': [('-', 135)]}
ANSWER = 362
VARIANTS = [{'start': 500}, {'steps': [('-', 136)]}, {'start': 99, 'steps': [('-', 45)]}]


def solve(start=497, steps=[('-', 135)]):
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


def check(start=497, steps=[('-', 135)]):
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
