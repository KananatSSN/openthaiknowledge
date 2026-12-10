"""ข้อ 3 — 341 + 214 = 555 rugs (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 341, 'steps': [('+', 214)]}
ANSWER = 555
VARIANTS = [{'start': 450}, {'steps': [('+', 215)]}, {'start': 123, 'steps': [('+', 456)]}]


def solve(start=341, steps=[('+', 214)]):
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


def check(start=341, steps=[('+', 214)]):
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
