"""ข้อ 5 — 36,796 + 2,804 = 39,600 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 36796, 'steps': [('+', 2804)]}
ANSWER = 39600
VARIANTS = [{'start': 38000}, {'steps': [('+', 1950)]}, {'start': 2500, 'steps': [('+', 375)]}]


def solve(start=36796, steps=[('+', 2804)]):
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


def check(start=36796, steps=[('+', 2804)]):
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
