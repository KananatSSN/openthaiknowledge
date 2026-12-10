"""ข้อ 20 — 98 − 15 = 83 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 98, 'steps': [('-', 15)]}
ANSWER = 83
VARIANTS = [{'start': 100}, {'steps': [('-', 16)]}, {'start': 103, 'steps': [('-', 17)]}]


def solve(start=98, steps=[('-', 15)]):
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


def check(start=98, steps=[('-', 15)]):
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
