"""ข้อ 4 — a dozen plates is 12: 12 + 35 = 47 (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12, 'steps': [('+', 35)]}
ANSWER = 47
VARIANTS = [{'start': 14}, {'steps': [('+', 36)]}, {'start': 17, 'steps': [('+', 37)]}]


def solve(start=12, steps=[('+', 35)]):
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


def check(start=12, steps=[('+', 35)]):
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
