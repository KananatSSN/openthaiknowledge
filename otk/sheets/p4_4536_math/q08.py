"""ข้อ 8 — 252,325 + 132,430 = 384,755 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 252325, 'steps': [('+', 132430)]}
ANSWER = 384755
VARIANTS = [{'start': 300000}, {'steps': [('+', 150505)]}, {'start': 7777, 'steps': [('+', 2223)]}]


def solve(start=252325, steps=[('+', 132430)]):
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


def check(start=252325, steps=[('+', 132430)]):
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
