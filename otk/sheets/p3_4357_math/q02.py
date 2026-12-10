"""ข้อ 2 — 179 children × 7 books = 1,253 books (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 179, 'steps': [('*', 7)]}
ANSWER = 1253
VARIANTS = [{'start': 210}, {'steps': [('*', 6)]}, {'start': 48, 'steps': [('*', 9)]}]


def solve(start=179, steps=[('*', 7)]):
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


def check(start=179, steps=[('*', 7)]):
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
