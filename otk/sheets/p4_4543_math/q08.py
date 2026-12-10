"""ข้อ 8 — (1,500,000 − 20,000) + 30,000 = 1,510,000 baht (option 4). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 1500000, 'steps': [('-', 20000), ('+', 30000)]}
ANSWER = 1510000
VARIANTS = [{'start': 1250000}, {'steps': [('-', 45000), ('+', 30000)]}, {'start': 650000, 'steps': [('-', 15000), ('+', 22500)]}]


def solve(start=1500000, steps=[('-', 20000), ('+', 30000)]):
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


def check(start=1500000, steps=[('-', 20000), ('+', 30000)]):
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
