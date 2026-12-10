"""ข้อ 1 — 31 + 21 = 52 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 31, 'steps': [('+', 21)]}
ANSWER = 52
VARIANTS = [{'start': 33}, {'steps': [('+', 22)]}, {'start': 36, 'steps': [('+', 23)]}]


def solve(start=31, steps=[('+', 21)]):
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


def check(start=31, steps=[('+', 21)]):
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
