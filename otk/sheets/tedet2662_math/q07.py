"""ข้อ 7 — 9, 8, 7, 12 and 6. The answer is the option number.

``check`` takes the divisor away again and again; o lists the pairs."""
PARAMS = {'o': ((72, 8), (56, 7), (42, 6), (96, 8), (54, 9))}
ANSWER = 4
VARIANTS = [{'o': ((96, 8), (56, 7), (42, 6), (72, 8), (54, 9))}]


def solve(o=((72, 8), (56, 7), (42, 6), (96, 8), (54, 9))):
    v = [a // b for a, b in o]
    return v.index(max(v)) + 1


def check(o=((72, 8), (56, 7), (42, 6), (96, 8), (54, 9))):
    best, at = 0, None
    for k, (a, b) in enumerate(o, 1):
        steps = 0
        while a >= b:
            a -= b
            steps += 1
        if steps > best:
            best, at = steps, k
    return at

