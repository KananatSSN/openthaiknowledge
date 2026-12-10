"""ข้อ 1 — 5 kg at 455 baht cost 2,275 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 455, 'steps': [('*', 5)]}
ANSWER = 2275
VARIANTS = [{'start': 480}, {'steps': [('*', 7)]}, {'start': 125, 'steps': [('*', 4)]}]


def solve(start=455, steps=[('*', 5)]):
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


def check(start=455, steps=[('*', 5)]):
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
