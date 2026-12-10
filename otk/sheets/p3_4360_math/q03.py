"""ข้อ 3 — 15,673 + 3,862 = 19,535 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 15673, 'steps': [('+', 3862)]}
ANSWER = 19535
VARIANTS = [{'start': 16000}, {'steps': [('+', 4250)]}, {'start': 2109, 'steps': [('+', 899)]}]


def solve(start=15673, steps=[('+', 3862)]):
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


def check(start=15673, steps=[('+', 3862)]):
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
