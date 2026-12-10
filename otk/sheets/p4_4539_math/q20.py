"""ข้อ 20 — 169,230 + 221,142 + 174,239 = 564,611 baht (option 2).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 169230, 'steps': [('+', 221142), ('+', 174239)]}
ANSWER = 564611
VARIANTS = [{'start': 150000}, {'steps': [('+', 200000), ('+', 174239)]}, {'start': 12345, 'steps': [('+', 6789), ('+', 1011)]}]


def solve(start=169230, steps=[('+', 221142), ('+', 174239)]):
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


def check(start=169230, steps=[('+', 221142), ('+', 174239)]):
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
