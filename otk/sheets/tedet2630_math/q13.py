"""ข้อ 13 — 8 + 9; 763 is less than 770.

``check`` compares with all possible numbers; e is the 63."""
PARAMS = {'e': 63}
ANSWER = 17
VARIANTS = [{'e': 99}]


def solve(e=63):
    return sum(a for a in range(1, 10) if 100 * a + e > 770)


def check(e=63):
    total = 0
    for a in range(1, 10):
        # other books: 4□9, 57□, 7□8 and 77□ for some digits
        others = min(708 + 10 * d for d in range(10)), min(770 + d for d in range(10)), 409, 570
        total += a if all(100 * a + e > v for v in others) else 0
    return total

