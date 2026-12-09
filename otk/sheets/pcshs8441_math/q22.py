"""ข้อ 22 — a pair of the same animal counts twice its sum and a triple three times: Fah 44 + 2·18 + 14 − 7 = 87; Nam
36 + 12 + 8 + 4 − 5 − 20 = 35. Fah wins by 52.

The answer is the winning margin. Picks use the animals' points. ``solve`` adds base points and extra multiples; ``check`` scores
each group of equal animals as a whole."""

PARAMS = {'fah': (7, 6, 5, 4, 6, 3, 7, 6), 'nam': (6, 5, 7, 4, 2, 4, 2, 6), 'touch': (7, 5), 'fall': 20}
ANSWER = 52
VARIANTS = [{'touch': (3, 9)}, {'fall': 10}, {'nam': (6, 5, 7, 4, 2, 4, 3, 6)}]
NOTE = "'Bonus 2 times the pair's sum' is read as the pair scoring twice its sum, the reading that gives a whole match with the key."


def solve(fah=(7, 6, 5, 4, 6, 3, 7, 6), nam=(6, 5, 7, 4, 2, 4, 2, 6), touch=(7, 5), fall=20):
    from collections import Counter
    def score(picks, touch, fall):
        base = sum(picks)
        extra = sum((n - 1) * v * n for v, n in Counter(picks).items() if n in (2, 3))
        return base + extra - touch - fall
    a = score(fah, touch[0], 0)
    b = score(nam, touch[1], fall)
    return abs(a - b)


def check(fah=(7, 6, 5, 4, 6, 3, 7, 6), nam=(6, 5, 7, 4, 2, 4, 2, 6), touch=(7, 5), fall=20):
    def score(picks, touch, fall):
        total = 0
        for v in set(picks):
            grp = [x for x in picks if x == v]
            mult = len(grp) if len(grp) in (2, 3) else 1
            total += mult * sum(grp)
        return total - touch - fall
    return abs(score(fah, touch[0], 0) - score(nam, touch[1], fall))
