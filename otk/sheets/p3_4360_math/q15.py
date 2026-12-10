"""ข้อ 15 — 32,728 + 10,623 − 8,435 = 34,916 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 32728, 'steps': [('+', 10623), ('-', 8435)]}
ANSWER = 34916
VARIANTS = [{'start': 30000}, {'steps': [('+', 10623), ('-', 9999)]}, {'start': 1500, 'steps': [('+', 600), ('-', 875)]}]


def solve(start=32728, steps=[('+', 10623), ('-', 8435)]):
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


def check(start=32728, steps=[('+', 10623), ('-', 8435)]):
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
