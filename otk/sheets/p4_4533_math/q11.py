"""ข้อ 11 — 420 plots of 95 square wa are 39,900 square wa (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 420, 'steps': [('*', 95)]}
ANSWER = 39900
VARIANTS = [{'start': 380}, {'steps': [('*', 100)]}, {'start': 64, 'steps': [('*', 75)]}]


def solve(start=420, steps=[('*', 95)]):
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


def check(start=420, steps=[('*', 95)]):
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
