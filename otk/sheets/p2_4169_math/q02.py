"""ข้อ 2 — 550 + 205 = 755 limes (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 550, 'steps': [('+', 205)]}
ANSWER = 755
VARIANTS = [{'start': 600}, {'steps': [('+', 206)]}, {'start': 125, 'steps': [('+', 75)]}]


def solve(start=550, steps=[('+', 205)]):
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


def check(start=550, steps=[('+', 205)]):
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
