"""ข้อ 18 — 20 × 5 = 100 kg, less 25 sold, leaves 75 kg (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 20, 'steps': [('*', 5), ('-', 25)]}
ANSWER = 75
VARIANTS = [{'start': 24}, {'steps': [('*', 5), ('-', 30)]}, {'start': 12, 'steps': [('*', 4), ('-', 9)]}]


def solve(start=20, steps=[('*', 5), ('-', 25)]):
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


def check(start=20, steps=[('*', 5), ('-', 25)]):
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
