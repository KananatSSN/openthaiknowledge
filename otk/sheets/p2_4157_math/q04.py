"""ข้อ 4 — 305 + 434 = 739 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 305, 'steps': [('+', 434)]}
ANSWER = 739
VARIANTS = [{'start': 400}, {'steps': [('+', 435)]}, {'start': 88, 'steps': [('+', 12)]}]


def solve(start=305, steps=[('+', 434)]):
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


def check(start=305, steps=[('+', 434)]):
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
