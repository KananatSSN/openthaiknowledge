"""ข้อ 12 — 12,180 − 5,420 + 2,520 = 9,280 trees (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12180, 'steps': [('-', 5420), ('+', 2520)]}
ANSWER = 9280
VARIANTS = [{'start': 15000}, {'steps': [('-', 6000), ('+', 2520)]}, {'start': 450, 'steps': [('-', 120), ('+', 75)]}]


def solve(start=12180, steps=[('-', 5420), ('+', 2520)]):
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


def check(start=12180, steps=[('-', 5420), ('+', 2520)]):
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
