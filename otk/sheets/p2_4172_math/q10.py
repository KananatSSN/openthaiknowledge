"""ข้อ 10 — 568 + 106 = 674 eggs at first (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 568, 'steps': [('+', 106)]}
ANSWER = 674
VARIANTS = [{'start': 605}, {'steps': [('+', 117)]}, {'start': 668, 'steps': [('+', 97)]}]


def solve(start=568, steps=[('+', 106)]):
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


def check(start=568, steps=[('+', 106)]):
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
