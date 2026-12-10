"""ข้อ 9 — red is 27 cm shorter: 13 + 27 = 40 (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 13, 'steps': [('+', 27)]}
ANSWER = 40
VARIANTS = [{'start': 15}, {'steps': [('+', 28)]}, {'start': 18, 'steps': [('+', 29)]}]


def solve(start=13, steps=[('+', 27)]):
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


def check(start=13, steps=[('+', 27)]):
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
