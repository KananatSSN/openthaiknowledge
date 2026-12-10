"""ข้อ 1 — 430 + 226 = 656 eggs (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 430, 'steps': [('+', 226)]}
ANSWER = 656
VARIANTS = [{'start': 467}, {'steps': [('+', 237)]}, {'start': 530, 'steps': [('+', 217)]}]


def solve(start=430, steps=[('+', 226)]):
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


def check(start=430, steps=[('+', 226)]):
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
