"""ข้อ 17 — 31 + 50 = 81 mangosteens in bags of 9 fill 9 bags (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 31, 'steps': [('+', 50), ('/', 9)]}
ANSWER = 9
VARIANTS = [{'start': 40}, {'steps': [('+', 50), ('/', 3)]}, {'start': 12, 'steps': [('+', 24), ('/', 4)]}]


def solve(start=31, steps=[('+', 50), ('/', 9)]):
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


def check(start=31, steps=[('+', 50), ('/', 9)]):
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
