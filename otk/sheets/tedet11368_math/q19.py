"""ข้อ 19 — 12, 13, 15, 21, 31, 51, 47 and 74.

``check`` counts pairs of digits; s is the number of bars."""
PARAMS = {'s': 7}
ANSWER = 8
VARIANTS = [{'s': 8}]


def solve(s=7):
    bars = (6, 2, 5, 5, 4, 5, 6, 3, 7, 6)
    return sum(bars[n // 10] + bars[n % 10] == s for n in range(10, 100))


def check(s=7):
    ones = {2: 1, 3: 1, 4: 1, 5: 3, 6: 3, 7: 1}
    # a 0 has 6 bars and cannot stand in front
    tens = {**ones, 6: 2}
    return sum(a * b for x, a in tens.items() for y, b in ones.items() if x + y == s)

