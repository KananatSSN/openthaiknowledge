"""ข้อ 14 — 6,480 + 12,150 + 5,450 = 24,080 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 6480, 'steps': [('+', 12150), ('+', 5450)]}
ANSWER = 24080
VARIANTS = [{'start': 7000}, {'steps': [('+', 10000), ('+', 5450)]}, {'start': 125, 'steps': [('+', 250), ('+', 375)]}]


def solve(start=6480, steps=[('+', 12150), ('+', 5450)]):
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


def check(start=6480, steps=[('+', 12150), ('+', 5450)]):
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
