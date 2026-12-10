"""ข้อ 5 — 360 + 123 = 483 eggs (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 360, 'steps': [('+', 123)]}
ANSWER = 483
VARIANTS = [{'start': 397}, {'steps': [('+', 134)]}, {'start': 460, 'steps': [('+', 114)]}]


def solve(start=360, steps=[('+', 123)]):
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


def check(start=360, steps=[('+', 123)]):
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
