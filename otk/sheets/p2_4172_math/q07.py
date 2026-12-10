"""ข้อ 7 — 350 + 650 = 1,000 baht at first (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 350, 'steps': [('+', 650)]}
ANSWER = 1000
VARIANTS = [{'start': 387}, {'steps': [('+', 661)]}, {'start': 450, 'steps': [('+', 641)]}]


def solve(start=350, steps=[('+', 650)]):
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


def check(start=350, steps=[('+', 650)]):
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
