"""ข้อ 17 — 240 − 28 = 212 balloons (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 240, 'steps': [('-', 28)]}
ANSWER = 212
VARIANTS = [{'start': 277}, {'steps': [('-', 39)]}, {'start': 340, 'steps': [('-', 19)]}]


def solve(start=240, steps=[('-', 28)]):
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


def check(start=240, steps=[('-', 28)]):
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
