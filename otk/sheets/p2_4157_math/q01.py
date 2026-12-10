"""ข้อ 1 — 247 + 220 = 467 chairs (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 247, 'steps': [('+', 220)]}
ANSWER = 467
VARIANTS = [{'start': 300}, {'steps': [('+', 199)]}, {'start': 58, 'steps': [('+', 76)]}]


def solve(start=247, steps=[('+', 220)]):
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


def check(start=247, steps=[('+', 220)]):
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
