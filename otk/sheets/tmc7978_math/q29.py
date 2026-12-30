"""ข้อ 29 — With x + 13 = d and y + 31 = 403/d the sum is 13d + 31 · 403/d − 1130, largest for d = 1: 13 + 12493 − 1130 = 11376.

``check`` tries all x; a and b are the 13 and the 31."""
PARAMS = {'a': 13, 'b': 31}
ANSWER = 11376
VARIANTS = [{'a': 5, 'b': 7}]


def solve(a=13, b=31):
    # the largest value of a·d + b·ab/d for d from 1 to ab lies at an end
    ends = (a + b * a * b, a * a * b + b)
    return max(ends) - a * a - b * b


def check(a=13, b=31):
    best = None
    for x in range(-a - a * b, a * b - a + 1):
        if x != -a and a * b % (x + a) == 0:
            v = a * x + b * (a * b // (x + a) - b)
            best = v if best is None else max(best, v)
    return best

