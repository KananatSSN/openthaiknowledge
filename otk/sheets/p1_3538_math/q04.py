"""ข้อ 4 — 7 + 12 sold and 5 left: 24 kg at first (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 7, 'steps': [('+', 12), ('+', 5)]}
ANSWER = 24
VARIANTS = [{'start': 9}, {'steps': [('+', 10), ('+', 5)]}, {'start': 3, 'steps': [('+', 4), ('+', 8)]}]


def solve(start=7, steps=[('+', 12), ('+', 5)]):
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


def check(start=7, steps=[('+', 12), ('+', 5)]):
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
