"""ข้อ 10 — 6 persons reach 80, and 7 have a difference of 10: C and D fail. The answer is the option number.

``check`` counts the points; n is the number stated in D."""
PARAMS = {'n': 6}
ANSWER = 4
VARIANTS = [{'n': 7}]


def solve(n=6):
    return 4 if n != 7 else None


def check(n=6):
    p = ((100, 100), (70, 90), (80, 90), (100, 90), (50, 80), (80, 80), (30, 70), (60, 70), (70, 70), (90, 70), (50, 60), (70, 60), (90, 60),
         (40, 50), (50, 50), (80, 50), (30, 40), (60, 40), (30, 30), (60, 30))
    said = {'A': sum(x == y for x, y in p) == 5, 'B': 100 * sum(y > x for x, y in p) == 40 * len(p), 'C': sum(x + y >= 160 for x, y in p) == 8,
            'D': sum(abs(x - y) == 10 for x, y in p) == n}
    wrong = ''.join(k for k, v in said.items() if not v)
    opts = ('AB', 'AC', 'BD', 'CD', 'BCD')
    return opts.index(wrong) + 1 if wrong in opts and len(p) == 20 else None

