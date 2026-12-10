"""ข้อ 18 — 18 − 10 = 8 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 18, 'steps': [('-', 10)]}
ANSWER = 8
VARIANTS = [{'start': 19}, {'steps': [('-', 9)]}, {'start': 16, 'steps': [('-', 8)]}]


def solve(start=18, steps=[('-', 10)]):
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


def check(start=18, steps=[('-', 10)]):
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
