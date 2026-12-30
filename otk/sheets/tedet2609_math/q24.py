"""ข้อ 24 — 610 people took the elephant tour. The answer is the option number.

``check`` tests the statements in tens; n lists culture, elephants, temples and boats."""
PARAMS = {'n': (470, 610, 350, 530)}
ANSWER = 2
VARIANTS = [{'n': (470, 590, 280, 530)}]


def solve(n=(470, 610, 350, 530)):
    a, b, c, d = n
    true = (a == max(n), b > 600, 2 * c < b, a - d == 60, False)          # nothing is said about a whole year
    return true.index(True) + 1 if sum(true) == 1 else None


def check(n=(470, 610, 350, 530)):
    tens = [v // 10 for v in n]
    right = [1] * all(tens[0] >= v for v in tens) + [2] * (tens[1] > 60) + [3] * (tens[2] + tens[2] < tens[1]) + [4] * (tens[3] + 6 == tens[0])
    return right[0] if len(right) == 1 else None

