"""ข้อ 12 — 4,405 a day for 7 days is 30,835 oranges (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 4405, 'steps': [('*', 7)]}
ANSWER = 30835
VARIANTS = [{'start': 3999}, {'steps': [('*', 5)]}, {'start': 1250, 'steps': [('*', 9)]}]


def solve(start=4405, steps=[('*', 7)]):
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


def check(start=4405, steps=[('*', 7)]):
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
