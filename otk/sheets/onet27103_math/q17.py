"""ข้อ 17 — Deaths are under 5 million; 22.7 million is not 4.9 million; the USA leads both lists; only 3 countries passed 400,000 deaths: 1 statement.

The answer is the number of correct statements. ``check`` tests each part separately."""

CASES = (46089415, 34126682, 21680489, 8589737, 8094825)
DEATHS = (751792, 604303, 452844, 285347, 226353)                # USA first in both lists
PARAMS = {'infected': 242793711, 'cured': 220075338, 'dead': 4937510}
ANSWER = 1
VARIANTS = [{'dead': 5937510}, {'cured': 237856201}, {'cured': 237793711, 'dead': 5000000}]


def solve(infected=242793711, cured=220075338, dead=4937510):
    million = 10 ** 6
    return sum((infected > 242 * million and dead > 5 * million, infected - cured == dead,
                CASES[0] == max(CASES) and DEATHS[0] == max(DEATHS),
                sum(c > 20 * million for c in CASES) == 3 and sum(d > 400000 for d in DEATHS) == 5))


def check(infected=242793711, cured=220075338, dead=4937510):
    right = 4
    if infected / 1e6 <= 242 or dead / 1e6 <= 5:
        right -= 1
    if cured + dead != infected:
        right -= 1
    if sorted(CASES)[-1] != CASES[0] or sorted(DEATHS)[-1] != DEATHS[0]:
        right -= 1
    if len([c for c in CASES if c // 10 ** 7 >= 2]) != 3 or min(DEATHS) <= 400000:
        right -= 1
    return right
