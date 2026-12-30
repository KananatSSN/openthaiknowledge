"""ข้อ 7 — 28 pupils, 7 of them with at least 30, median 19.5. The answer is the option number.

``check`` tests the statements; n is the number of pupils stated in the second one."""
from statistics import median

PARAMS = {'n': 27}
ANSWER = 4
VARIANTS = [{'n': 28}]


def solve(n=27):
    return 4 if n != 28 else None


def check(n=27):
    rows = ('456789', '01234668', '1125799', '33468', '25')
    data = [10 * s + int(x) for s, r in enumerate(rows) for x in r]
    said = (max(range(5), key=lambda s: len(rows[s])) == 2, len(data) == n, data.count(24) == 1, sum(x >= 30 for x in data) == 7, median(data) == 18)
    return said.index(True) + 1 if said.count(True) == 1 else None

