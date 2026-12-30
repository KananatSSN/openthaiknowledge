"""ข้อ 14 — 200, 150, 40 and 100 boxes. The answer is the option number.

``check`` tests the statements one by one; n lists whole and cut melons of each village."""
PARAMS = {'n': ((2, 0), (1, 5), (0, 4), (1, 0))}
ANSWER = 3
VARIANTS = [{'n': ((2, 0), (3, 1), (0, 4), (1, 0))}]


def solve(n=((2, 0), (1, 5), (0, 4), (1, 0))):
    a, b, c, d = (100 * x + 10 * y for x, y in n)
    true = (a == 20, b == max(a, b, c, d), b - d == 50, c == 4, d == min(a, b, c, d))
    return true.index(True) + 1 if sum(true) == 1 else None


def check(n=((2, 0), (1, 5), (0, 4), (1, 0))):
    tens = [10 * x + y for x, y in n]
    right = [1] * (tens[0] == 2) + [2] * (sorted(tens)[-1] == tens[1]) + [3] * (tens[1] == tens[3] + 5) + [5] * (sorted(tens)[0] == tens[3])
    return right[0] if len(right) == 1 else None

