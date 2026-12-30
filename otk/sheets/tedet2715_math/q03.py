"""ข้อ 3 — 35, 33, 32, 33 and 28 cm². The answer is the option number.

``check`` works in half centimetres; o lists base and height."""
PARAMS = {'o': ((7, 5), (3, 11), (8, 4), (6, 5.5), (3.5, 8))}
ANSWER = 1
VARIANTS = [{'o': ((3, 11), (7, 5), (8, 4), (6, 5.5), (3.5, 8))}]


def solve(o=((7, 5), (3, 11), (8, 4), (6, 5.5), (3.5, 8))):
    a = [b * h for b, h in o]
    return a.index(max(a)) + 1


def check(o=((7, 5), (3, 11), (8, 4), (6, 5.5), (3.5, 8))):
    small = [int(2 * b) * int(2 * h) for b, h in o]      # quarters of a square centimetre
    return next(k for k, s in enumerate(small, 1) if sum(s <= t for t in small) == 1)

