"""ข้อ 19 — 47,830 + 36,512 − 25,980 = 58,362 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 47830, 'steps': [('+', 36512), ('-', 25980)]}
ANSWER = 58362
VARIANTS = [{'start': 50000}, {'steps': [('+', 30000), ('-', 25980)]}, {'start': 1234, 'steps': [('+', 5678), ('-', 2345)]}]


def solve(start=47830, steps=[('+', 36512), ('-', 25980)]):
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


def check(start=47830, steps=[('+', 36512), ('-', 25980)]):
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
