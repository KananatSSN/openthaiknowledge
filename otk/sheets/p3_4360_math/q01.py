"""ข้อ 1 — 36,608 + 12,390 = 48,998 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 36608, 'steps': [('+', 12390)]}
ANSWER = 48998
VARIANTS = [{'start': 40000}, {'steps': [('+', 9999)]}, {'start': 1205, 'steps': [('+', 3456)]}]


def solve(start=36608, steps=[('+', 12390)]):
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


def check(start=36608, steps=[('+', 12390)]):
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
