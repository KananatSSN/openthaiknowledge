"""ข้อ 10 — 684,720 − 342,000 = 342,720 baht more (option 1).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 684720, 'steps': [('-', 342000)]}
ANSWER = 342720
VARIANTS = [{'start': 700000}, {'steps': [('-', 287500)]}, {'start': 90000, 'steps': [('-', 45001)]}]


def solve(start=684720, steps=[('-', 342000)]):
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


def check(start=684720, steps=[('-', 342000)]):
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
