"""ข้อ 20 — 260 + 440 + 370 + 230 = 1,300. The answer is the option number.

``check`` tests the statements; h lists large and small houses. The picture tells nothing about people or land."""
PARAMS = {'h': ((2, 6), (4, 4), (3, 7), (2, 3))}
ANSWER = 4
VARIANTS = [{'h': ((2, 6), (2, 6), (3, 7), (2, 3))}]


def solve(h=((2, 6), (4, 4), (3, 7), (2, 3))):
    a, b, c, d = (100 * x + 10 * y for x, y in h)
    true = (c == max(a, b, c, d) and b != a, a == b, False, a + b + c + d == 1300, False)
    return true.index(True) + 1 if sum(true) == 1 else None


def check(h=((2, 6), (4, 4), (3, 7), (2, 3))):
    tens = [10 * x + y for x, y in h]
    right = []
    if sorted(tens)[-1] == tens[2] and tens[0] - tens[1]:
        right.append(1)
    if tens[0] - tens[1] == 0:
        right.append(2)
    if sum(tens) == 130:
        right.append(4)
    return right[0] if len(right) == 1 else None

