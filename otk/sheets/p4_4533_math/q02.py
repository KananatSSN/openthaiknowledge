"""ข้อ 2 — 645,900 + 10,850 + 21,570 = 678,320 baht (option 3).

The answer is the result of applying the steps in order. ``check`` does each step by repeated addition or subtraction."""

PARAMS = {'start': 645900, 'steps': [('+', 10850), ('+', 21570)]}
ANSWER = 678320
VARIANTS = [{'start': 599000}, {'steps': [('+', 12990), ('+', 21570)]}, {'start': 45000, 'steps': [('+', 3250), ('+', 8999)]}]


def solve(start=645900, steps=[('+', 10850), ('+', 21570)]):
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


def check(start=645900, steps=[('+', 10850), ('+', 21570)]):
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
