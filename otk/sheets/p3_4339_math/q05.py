"""ข้อ 5 — 12,450 − 9,760 = 2,690 kg more (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 12450, 'steps': [('-', 9760)]}
ANSWER = 2690
VARIANTS = [{'start': 13000}, {'steps': [('-', 8750)]}, {'start': 4321, 'steps': [('-', 1234)]}]


def solve(start=12450, steps=[('-', 9760)]):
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


def check(start=12450, steps=[('-', 9760)]):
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
