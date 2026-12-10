"""ข้อ 11 — 489 − 127 = 362 pages left (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 489, 'steps': [('-', 127)]}
ANSWER = 362
VARIANTS = [{'start': 526}, {'steps': [('-', 138)]}, {'start': 589, 'steps': [('-', 118)]}]


def solve(start=489, steps=[('-', 127)]):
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


def check(start=489, steps=[('-', 127)]):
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
