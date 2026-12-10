"""ข้อ 9 — 651 fifty-baht notes are 32,550 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 651, 'steps': [('*', 50)]}
ANSWER = 32550
VARIANTS = [{'start': 720}, {'steps': [('*', 20)]}, {'start': 88, 'steps': [('*', 100)]}]


def solve(start=651, steps=[('*', 50)]):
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


def check(start=651, steps=[('*', 50)]):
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
