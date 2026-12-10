"""ข้อ 11 — 67 − 34 = 33 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 67, 'steps': [('-', 34)]}
ANSWER = 33
VARIANTS = [{'start': 69}, {'steps': [('-', 35)]}, {'start': 72, 'steps': [('-', 36)]}]


def solve(start=67, steps=[('-', 34)]):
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


def check(start=67, steps=[('-', 34)]):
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
