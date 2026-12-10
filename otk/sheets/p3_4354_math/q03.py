"""ข้อ 3 — 15,690 + 13,710 = 29,400 baht (option 4); like the key, the two years' amounts are read as separate deposits to add.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 15690, 'steps': [('+', 13710)]}
ANSWER = 29400
VARIANTS = [{'start': 16000}, {'steps': [('+', 12500)]}, {'start': 2250, 'steps': [('+', 1875)]}]


def solve(start=15690, steps=[('+', 13710)]):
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


def check(start=15690, steps=[('+', 13710)]):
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
