"""ข้อ 16 — (14,490 × 48) + 2,000 = 697,520 baht (option 2). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 14490, 'steps': [('*', 48), ('+', 2000)]}
ANSWER = 697520
VARIANTS = [{'start': 12500}, {'steps': [('*', 60), ('+', 2000)]}, {'start': 8990, 'steps': [('*', 36), ('+', 1500)]}]


def solve(start=14490, steps=[('*', 48), ('+', 2000)]):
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


def check(start=14490, steps=[('*', 48), ('+', 2000)]):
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
