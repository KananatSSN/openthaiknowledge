"""ข้อ 2 — 2 dozen = 24 bottles, and 24 + 7 = 31 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 2, 'steps': [('*', 12), ('+', 7)]}
ANSWER = 31
VARIANTS = [{'start': 3}, {'steps': [('*', 12), ('+', 5)]}, {'start': 1, 'steps': [('*', 12), ('+', 9)]}]


def solve(start=2, steps=[('*', 12), ('+', 7)]):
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


def check(start=2, steps=[('*', 12), ('+', 7)]):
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
