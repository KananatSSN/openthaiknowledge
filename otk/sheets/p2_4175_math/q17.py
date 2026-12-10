"""ข้อ 17 — 425 + 75 − 399 = 101 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 425, 'steps': [('+', 75), ('-', 399)]}
ANSWER = 101
VARIANTS = [{'start': 500}, {'steps': [('+', 76), ('-', 399)]}, {'start': 120, 'steps': [('+', 30), ('-', 99)]}]


def solve(start=425, steps=[('+', 75), ('-', 399)]):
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


def check(start=425, steps=[('+', 75), ('-', 399)]):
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
