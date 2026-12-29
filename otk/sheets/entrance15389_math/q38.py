"""ข้อ 38 — above Q₃ are 14 workers, a quarter, so N = 56; below P₂₅ also 14, and 8 more to 105.5.

``check`` tries whole x and y."""
PARAMS = {'last': 4}                            # workers in 116–120
ANSWER = 22
VARIANTS = [{'last': 6}, {'last': 8}]


def solve(last=4):
    return 10 + last + 8


def check(last=4):
    for x in range(100):
        for y in range(100):
            f = (1, 3, x, 5, 8, y, 10, last)
            if 4 * sum(f[:4]) == sum(f) and 4 * sum(f[:6]) == 3 * sum(f):
                return sum(f[:5])
