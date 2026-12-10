"""ข้อ 6 — 345,760 + 521,780 = 867,540 baht (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 345760, 'steps': [('+', 521780)]}
ANSWER = 867540
VARIANTS = [{'start': 400000}, {'steps': [('+', 600500)]}, {'start': 12345, 'steps': [('+', 54321)]}]


def solve(start=345760, steps=[('+', 521780)]):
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


def check(start=345760, steps=[('+', 521780)]):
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
