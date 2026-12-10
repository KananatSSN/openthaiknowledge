"""ข้อ 8 — 4,506,980 + 1,943,079 = 6,450,059 baht (option 1). The answer is the value of that number sentence.

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 4506980, 'steps': [('+', 1943079)]}
ANSWER = 6450059
VARIANTS = [{'start': 3999999}, {'steps': [('+', 2500001)]}, {'start': 120450, 'steps': [('+', 98765)]}]


def solve(start=4506980, steps=[('+', 1943079)]):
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


def check(start=4506980, steps=[('+', 1943079)]):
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
