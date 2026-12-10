"""ข้อ 6 — 450 + 840 = 1,290 ml (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 450, 'steps': [('+', 840)]}
ANSWER = 1290
VARIANTS = [{'start': 560}, {'steps': [('+', 975)]}, {'start': 1250, 'steps': [('+', 375)]}]


def solve(start=450, steps=[('+', 840)]):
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


def check(start=450, steps=[('+', 840)]):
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
