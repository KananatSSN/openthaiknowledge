"""ข้อ 18 — 888 − 496 = 392.

``check`` subtracts column by column; d lists the printed digits of the second number."""
PARAMS = {'d': (9, 6)}
ANSWER = 4
VARIANTS = [{'d': (8, 6)}]


def solve(d=(9, 6)):
    found = {b for a in range(1, 10) for b in range(1, 10) for c in range(10) if 111 * a - (100 * b + 10 * d[0] + d[1]) == 390 + c}
    return found.pop() if len(found) == 1 else None


def check(d=(9, 6)):
    found = []
    for a in range(1, 10):
        lend = int(a < d[1])
        tens = a - lend - d[0]
        if tens % 10 == 9:
            found.append(a - int(tens < 0) - 3)
    return found[0] if len(found) == 1 else None

