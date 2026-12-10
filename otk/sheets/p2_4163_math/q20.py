"""ข้อ 20 — 250 + 180 + 190 = 620 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 250, 'steps': [('+', 180), ('+', 190)]}
ANSWER = 620
VARIANTS = [{'start': 300}, {'steps': [('+', 181), ('+', 190)]}, {'start': 75, 'steps': [('+', 25), ('+', 60)]}]


def solve(start=250, steps=[('+', 180), ('+', 190)]):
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


def check(start=250, steps=[('+', 180), ('+', 190)]):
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
