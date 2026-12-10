"""ข้อ 5 — 1 + 3 + 5 + 7 − 10 = 6 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1, 'steps': [('+', 3), ('+', 5), ('+', 7), ('-', 10)]}
ANSWER = 6
VARIANTS = [{'start': 2}, {'steps': [('+', 3), ('+', 5), ('+', 7), ('-', 12)]}, {'start': 4, 'steps': [('+', 4), ('+', 4), ('+', 4), ('-', 6)]}]


def solve(start=1, steps=[('+', 3), ('+', 5), ('+', 7), ('-', 10)]):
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


def check(start=1, steps=[('+', 3), ('+', 5), ('+', 7), ('-', 10)]):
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
