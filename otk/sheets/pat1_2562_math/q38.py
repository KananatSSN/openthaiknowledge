"""ข้อ 38 — comparing x³ gives b = −1, and then a = 0; f(−1) + g(0) = 2 + 0 = 2.

f(x) = x² + px + a and g(x) = x² + bx commute only for b = p, a = 0. ``check`` tries whole a and b and compares the two
compositions at enough points for a quartic."""
PARAMS = {'p': -1}
ANSWER = 2
VARIANTS = [{'p': 2}, {'p': 3}, {'p': -4}]


def solve(p):
    return 2 * p * p                                     # f(p) + g(0) with a = 0


def check(p):
    found = []
    for a in range(-12, 13):
        for b in range(-12, 13):
            f, g = (lambda x: x * x + p * x + a), (lambda x: x * x + b * x)
            if all(f(g(x)) == g(f(x)) for x in range(-3, 4)):
                found.append(f(b) + g(a))
    return found[0] if len(found) == 1 else None
