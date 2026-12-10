"""ข้อ 5 — the Buddhist era is 543 years ahead: 432 + 543 = พ.ศ. 975 (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 432, 'steps': [('+', 543)]}
ANSWER = 975
VARIANTS = [{'start': 1957}, {'steps': [('+', 544)]}, {'start': 2026, 'steps': [('+', 543)]}]


def solve(start=432, steps=[('+', 543)]):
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


def check(start=432, steps=[('+', 543)]):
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
