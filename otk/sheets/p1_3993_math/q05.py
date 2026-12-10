"""ข้อ 5 — 63 + 25 = 88 (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 63, 'steps': [('+', 25)]}
ANSWER = 88
VARIANTS = [{'start': 64}, {'steps': [('+', 26)]}, {'start': 58, 'steps': [('+', 22)]}]


def solve(start=63, steps=[('+', 25)]):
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


def check(start=63, steps=[('+', 25)]):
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
