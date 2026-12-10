"""ข้อ 8 — 356 + 644 = 1,000 baht paid (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 356, 'steps': [('+', 644)]}
ANSWER = 1000
VARIANTS = [{'start': 456}, {'steps': [('+', 44)]}, {'start': 275, 'steps': [('+', 225)]}]


def solve(start=356, steps=[('+', 644)]):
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


def check(start=356, steps=[('+', 644)]):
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
