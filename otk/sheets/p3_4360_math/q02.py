"""ข้อ 2 — 8,745 + 1,265 = 10,010 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 8745, 'steps': [('+', 1265)]}
ANSWER = 10010
VARIANTS = [{'start': 9000}, {'steps': [('+', 1500)]}, {'start': 456, 'steps': [('+', 789)]}]


def solve(start=8745, steps=[('+', 1265)]):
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


def check(start=8745, steps=[('+', 1265)]):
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
