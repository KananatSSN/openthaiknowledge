"""ข้อ 13 — 13,500 + 4,590 − 9,950 = 8,140 baht (option 4).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 13500, 'steps': [('+', 4590), ('-', 9950)]}
ANSWER = 8140
VARIANTS = [{'start': 15000}, {'steps': [('+', 4590), ('-', 12000)]}, {'start': 760, 'steps': [('+', 240), ('-', 555)]}]


def solve(start=13500, steps=[('+', 4590), ('-', 9950)]):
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


def check(start=13500, steps=[('+', 4590), ('-', 9950)]):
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
