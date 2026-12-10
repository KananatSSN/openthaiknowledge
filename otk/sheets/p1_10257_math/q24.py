"""ข้อ 24 — 20 + 5 − 7 + 10 = 28.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 20, 'steps': [('+', 5), ('-', 7), ('+', 10)]}
ANSWER = 28
VARIANTS = [{'start': 30}, {'steps': [('+', 6), ('-', 9), ('+', 10)]}, {'start': 8, 'steps': [('+', 2), ('-', 3), ('+', 4)]}]


def solve(start=20, steps=[('+', 5), ('-', 7), ('+', 10)]):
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


def check(start=20, steps=[('+', 5), ('-', 7), ('+', 10)]):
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
